"""
Study of Subgraph & Community-Supernode Alternatives (Alt-A, Alt-B, Alt-A+B)
across Modularity AND Non-Modularity Detectors, both WITH Local Detection and
WITHOUT Detection (Blind Rollout), from medium to massive graphs.

Methods compared on the exact same target nodes:
  1. full         : Full-graph GNN + Full-graph detection (reference full-graph agent).
  2. ours_v3      : Top-K anchor communities via full-graph GNN snapshot;
                    node-induced subgraph (drops outside graph).
  3. alt_a        : Volume-Preserving Coarsened Subgraph — keeps V_sub at node
                    level and collapses boundary communities + background volume
                    into loop-free weighted 2-node super-dipoles so total edge
                    volume 2M and border degrees are preserved during local
                    detection.
  4. alt_b1       : Community-Quotient Selector — represents each community C_j
                    as ONE node in the Quotient Graph G_C, selects top-K target
                    communities directly from quotient-graph affinity (edges to u,
                    cut weight to C_i, community density/size) with ZERO
                    full-graph GNN pass, then runs the node-level policy on V_sub.
  5. alt_ab       : Combined Alt-A + Alt-B1 — Quotient-graph community selection
                    (zero full-graph GNN pass) + Volume-Preserving Coarsened
                    Subgraph for local detection.
  6. alt_b2       : Community-Supernode Action Policy — selects the target
                    community C_j on the quotient graph and wires u to the
                    highest-internal-degree available hub inside C_j (concentrating
                    multiple additions into the same destination community).

Every method is also evaluated in BLIND mode (0 detection queries during the
episode, stopping at degcap:0.5) and verified by a single ground-truth global
detection at the end, testing whether community-focused subgraphing improves
detector-free hiding.

Crucially, wall-clock timings are measured cleanly and separately:
  - anchor_ms : time to select top-K anchors (1 full-graph GNN pass for ours_v3/alt_a;
                O(deg(C_i)) quotient lookup for alt_b1/alt_ab/alt_b2)
  - online_ms : anchor_ms + subgraph build + per-step GNN + per-step local detection
                up to online stopping (EXCLUDING post-hoc ground-truth verification!)
  - blind_ms  : anchor_ms + subgraph build + per-step GNN up to 0.5*deg(u) steps
                with ZERO detection calls during the rollout!

Outputs:
    outputs/analysis/subgraph_alternatives.json (or --out-prefix)
    outputs/analysis/subgraph_alternatives.md
"""

import argparse
import json
import math
import random
import sys
import time
from collections import defaultdict
from pathlib import Path
from typing import Tuple

import igraph as ig
import numpy as np
import torch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from experiments.test import build_trainer
from src.community_algs.detection_algs import CommunityDetectionAlgorithm
from src.environment.base import ADD, REMOVE


def detect_communities(det: CommunityDetectionAlgorithm, g: ig.Graph, weighted: bool = False):
    """Run detector on g; if weighted=True and g has 'weight', pass edge weights."""
    alg = det.alg_name
    has_w = weighted and g.ecount() > 0 and "weight" in g.edge_attributes()
    w = g.es["weight"] if has_w else None
    if alg == "louvain":
        cl = g.community_multilevel(weights=w)
    elif alg == "greedy":
        cl = g.community_fastgreedy(weights=w).as_clustering()
    elif alg == "walktrap":
        cl = g.community_walktrap(weights=w).as_clustering()
    elif alg == "label_propagation":
        cl = g.community_label_propagation(weights=w)
    elif alg == "infomap":
        cl = g.community_infomap(edge_weights=w)
    elif alg == "eigenvector":
        opts = ig.ARPACKOptions()
        opts.maxiter = 100000
        cl = g.community_leading_eigenvector(weights=w, arpack_options=opts)
    else:
        return det.compute_community(g).communities
    return [list(c) for c in cl]


def is_hidden_partition(communities, target: int, orig_comm: list, tau: float) -> Tuple[int, float]:
    new_comm = next((c for c in communities if target in c), [])
    orig_clean = set(orig_comm) - {target}
    new_clean = set(new_comm) - {target}
    if not orig_clean or not new_clean:
        return 1, 0.0
    sim = 2.0 * len(orig_clean & new_clean) / (len(orig_clean) + len(new_clean))
    return (1 if sim <= tau else 0), sim


def select_anchors_policy(trainer, env, k: int) -> list:
    """Standard V3 anchor selection: 1 full-graph GNN forward pass -> top-K outside nodes."""
    if k <= 0:
        return []
    data = env.full_snapshot()
    u = env.node_target_global if hasattr(env, "node_target_global") else env.node_target
    c_i = env.community_target_global if hasattr(env, "community_target_global") else env.community_target
    with torch.no_grad():
        _, add_logits, _, _ = trainer.policy(
            data.x, data.edge_index, u, context=env.episode_context
        )
    nbrs = set(env.original_graph.neighbors(u))
    banned = set(c_i) | nbrs | {u}
    scores = add_logits.detach().cpu().clone()
    for b in banned:
        if 0 <= b < scores.numel():
            scores[b] = float("-inf")
    valid = int((scores > float("-inf")).sum().item())
    if valid == 0:
        return []
    top = torch.topk(scores, min(k, valid)).indices.tolist()
    return top


def select_communities_quotient(g: ig.Graph, u: int, orig_comm: list,
                                all_comms: list, node_to_comm_idx: dict,
                                comm_hub_node: list, k_comms: int) -> list:
    """Alt-B: Represent each community C_j as ONE node in the Quotient Graph G_C.

    Ranks external communities C_j by their structural pull potential on u and C_i:
      1. Direct connections from u to C_j: e(u, C_j)
      2. Cut weight between C_i and C_j: e(C_i, C_j) / sqrt(|C_j|)
      3. Log community size
    Requires ZERO GNN forward passes on the full graph (O(deg(C_i)) time).
    Returns representative anchor nodes (1 per selected community).
    """
    c_i_set = set(orig_comm)
    u_nbrs = g.neighbors(u)

    e_u = defaultdict(int)
    for v in u_nbrs:
        if v not in c_i_set:
            cid = node_to_comm_idx.get(v)
            if cid is not None:
                e_u[cid] += 1

    e_ci = defaultdict(int)
    # Cap scan if C_i is giant on massive graphs so quotient lookup stays < 1 ms
    scan_nodes = orig_comm if len(orig_comm) <= 400 else orig_comm[:400]
    for v in scan_nodes:
        for w in g.neighbors(v):
            if w not in c_i_set:
                cid = node_to_comm_idx.get(w)
                if cid is not None:
                    e_ci[cid] += 1

    candidates = set(e_u.keys()) | set(e_ci.keys())
    if len(candidates) < k_comms:
        for cid, comm in enumerate(all_comms):
            if len(comm) > 1 and u not in comm:
                candidates.add(cid)
            if len(candidates) >= k_comms * 3:
                break

    scored = []
    for cid in candidates:
        comm = all_comms[cid]
        if u in comm or len(comm) <= 1:
            continue
        sz = len(comm)
        score = (3.0 * e_u[cid]) + (1.0 * e_ci[cid] / math.sqrt(max(1, sz))) + 0.05 * math.log1p(sz)
        scored.append((score, cid))

    scored.sort(reverse=True)
    chosen_cids = [cid for _, cid in scored[:k_comms]]
    return [comm_hub_node[cid] for cid in chosen_cids]


def build_coarsened_detection_graph(full_g: ig.Graph, sub_nodes: list,
                                    local_g: ig.Graph, node_to_comm_idx: dict,
                                    all_comms: list, comm_deg_sum: list,
                                    full_degs: list, total_edges_full: float) -> ig.Graph:
    """Alt-A: Take the current local_g (on sub_nodes) and append loop-free weighted
    2-node super-dipoles for boundary communities + background graph volume in O(|E_sub|).
    """
    sub_set = set(sub_nodes)
    n_sub = len(sub_nodes)

    boundary_edges = defaultdict(lambda: defaultdict(float))
    touched_cids = set()
    sub_deg_in_comm = defaultdict(int)

    for local_i, g_u in enumerate(sub_nodes):
        cid_u = node_to_comm_idx.get(g_u, -1)
        if cid_u >= 0:
            sub_deg_in_comm[cid_u] += full_degs[g_u]
        for g_v in full_g.neighbors(g_u):
            if g_v not in sub_set:
                cid = node_to_comm_idx.get(g_v, -1)
                boundary_edges[cid][local_i] += 1.0
                touched_cids.add(cid)

    if len(touched_cids) > 25:
        ranked = sorted(touched_cids, key=lambda c: sum(boundary_edges[c].values()), reverse=True)
        keep_cids = set(ranked[:25])
    else:
        keep_cids = touched_cids

    edges = list(local_g.get_edgelist())
    weights = [1.0] * len(edges)
    next_vid = n_sub

    accounted_edges = float(local_g.ecount())

    bg_cut = defaultdict(float)
    for cid in touched_cids:
        if cid not in keep_cids or cid < 0 or cid >= len(all_comms):
            for local_i, w in boundary_edges[cid].items():
                bg_cut[local_i] += w
            continue
        # O(1) degree sum of nodes in community `cid` that lie outside `sub_set`
        deg_sum_rem = comm_deg_sum[cid] - sub_deg_in_comm.get(cid, 0)
        cut_w = sum(boundary_edges[cid].values())
        w_in = max(1.0, (deg_sum_rem - cut_w) / 2.0)

        s1, s2 = next_vid, next_vid + 1
        next_vid += 2
        edges.append((s1, s2))
        weights.append(float(w_in))
        accounted_edges += w_in

        for local_i, w in boundary_edges[cid].items():
            edges.append((local_i, s1))
            weights.append(float(w))
            accounted_edges += w

    rem_volume = max(1.0, total_edges_full - accounted_edges - sum(bg_cut.values()))
    bg1, bg2 = next_vid, next_vid + 1
    next_vid += 2
    edges.append((bg1, bg2))
    weights.append(float(rem_volume))
    for local_i, w in bg_cut.items():
        edges.append((local_i, bg1))
        weights.append(float(w))

    cg = ig.Graph(n=next_vid, edges=edges, directed=False)
    cg.es["weight"] = weights
    return cg


def begin_episode_fast(env_v3, anchor_nodes: list, run_step0_default_det: bool = False):
    """Fast replacement for env_v3.begin_episode(anchor_nodes) that avoids running
    redundant step-0 community detections during setup."""
    env_v3._anchors = list(anchor_nodes)
    target_g = env_v3.node_target_global

    sub_nodes = set(env_v3.community_target_global)
    sub_nodes.update(env_v3.full_graph.neighbors(target_g))
    for a in env_v3._anchors:
        sub_nodes.update(env_v3.node_community.get(a, [a]))
    sub_nodes.add(target_g)

    env_v3.global_map = sorted(sub_nodes)
    env_v3._local_of = {g: i for i, g in enumerate(env_v3.global_map)}
    env_v3.graph = env_v3.full_graph.induced_subgraph(env_v3.global_map)
    env_v3.node_target = env_v3._local_of[target_g]
    env_v3.community_target = [env_v3._local_of[g] for g in env_v3.community_target_global]
    env_v3._edits = []

    env_v3.used_edge_budget = 0
    env_v3.stop_episode = False
    env_v3._next_goal_check = 1

    n_local = env_v3.graph.vcount()
    env_v3.inside_set = set(env_v3.community_target) - {env_v3.node_target}
    env_v3.outside_set = set(range(n_local)) - set(env_v3.community_target)

    target_deg = len(env_v3.graph.neighbors(env_v3.node_target))
    nbrs = set(env_v3.graph.neighbors(env_v3.node_target))
    outside_frac = len(nbrs - set(env_v3.community_target)) / max(1, target_deg)
    env_v3.episode_context = torch.tensor(
        [len(env_v3.community_target) / max(1, env_v3._n_full),
         target_deg / max(1, env_v3._n_full),
         outside_frac],
        dtype=torch.float32, device=env_v3.device,
    )

    env_v3.static_features = env_v3.compute_static_features()
    from torch_geometric.data import Data
    env_v3.pyg_data = Data()
    env_v3.pyg_data.x = torch.zeros((n_local, env_v3.feature_dim), device=env_v3.device)
    env_v3.update_graph_info()
    if run_step0_default_det:
        env_v3.new_community_structure = env_v3.detection.compute_community(env_v3.graph)
    return env_v3.pyg_data


def run_subgraph_episode(trainer, env_v3, node: int, anchors: list, anchor_time_s: float,
                         use_coarsened_det: bool, all_comms: list,
                         node_to_comm_idx: dict, comm_deg_sum: list,
                         full_degs: list, total_edges_full: float,
                         supernode_action_mode: bool = False):
    """Run one episode on V3, cleanly separating:
      - online_ms (anchor_time_s + subgraph setup + GNN steps + local detection up to stop)
      - blind_ms  (anchor_time_s + subgraph setup + GNN steps up to blind_k, 0 detections)
      - post-hoc ground-truth global verification (excluded from method runtime).
    """
    t_setup0 = time.perf_counter()
    env_v3.change_target_node(node=node)
    begin_episode_fast(env_v3, anchor_nodes=anchors, run_step0_default_det=False)

    full_g = env_v3.full_graph
    det = env_v3.detection
    u_local = env_v3.node_target
    c_i_local = env_v3.community_target
    tau = env_v3.tau

    local_comm_hubs = defaultdict(list)
    if supernode_action_mode:
        degs_local = env_v3.graph.degree()
        for local_idx, g_id in enumerate(env_v3.global_map):
            if local_idx not in set(c_i_local):
                cid = node_to_comm_idx.get(g_id, -1)
                local_comm_hubs[cid].append((degs_local[local_idx], local_idx))
        for cid in local_comm_hubs:
            local_comm_hubs[cid].sort(reverse=True)
    setup_time_s = time.perf_counter() - t_setup0

    def check_local():
        if use_coarsened_det:
            cg = build_coarsened_detection_graph(
                full_g, env_v3.global_map, env_v3.graph, node_to_comm_idx,
                all_comms, comm_deg_sum, full_degs, total_edges_full
            )
            comms = detect_communities(det, cg, weighted=True)
        else:
            comms = detect_communities(det, env_v3.graph, weighted=False)
        goal, _ = is_hidden_partition(comms, u_local, c_i_local, tau)
        return bool(goal)

    t_det0 = time.perf_counter()
    triv_hid = check_local()
    det_time_online_s = time.perf_counter() - t_det0

    local_stop_step = 0 if triv_hid else None
    edits_at_local_stop = []

    max_steps = env_v3.max_steps
    deg_u = full_degs[node]
    blind_k = max(1, int(0.5 * deg_u))

    step_gnn_online_s = 0.0
    step_gnn_blind_s = 0.0

    for step_idx in range(1, max_steps + 1):
        t_s0 = time.perf_counter()
        with torch.no_grad():
            sel = trainer._select(greedy=True)
        if sel is None:
            break
        chosen_local = sel["node"]

        if supernode_action_mode and chosen_local in env_v3.outside_set:
            g_id = env_v3.global_map[chosen_local]
            cid = node_to_comm_idx.get(g_id, -1)
            for _, hub_local in local_comm_hubs.get(cid, []):
                if hub_local in env_v3.outside_set and not env_v3.graph.are_connected(u_local, hub_local):
                    chosen_local = hub_local
                    break

        consumed, _ = env_v3.apply_action(chosen_local)
        if consumed == 0:
            break
        env_v3.update_graph_info()
        dt_step = time.perf_counter() - t_s0

        if local_stop_step is None:
            step_gnn_online_s += dt_step
        if step_idx <= blind_k:
            step_gnn_blind_s += dt_step

        if local_stop_step is None:
            t_d = time.perf_counter()
            is_hid = check_local()
            det_time_online_s += time.perf_counter() - t_d
            if is_hid:
                local_stop_step = step_idx
                edits_at_local_stop = list(env_v3._edits)

        if local_stop_step is not None and step_idx >= blind_k:
            break

    online_time_s = anchor_time_s + setup_time_s + step_gnn_online_s + det_time_online_s
    blind_time_s = anchor_time_s + setup_time_s + step_gnn_blind_s

    all_edits = list(env_v3._edits)
    if local_stop_step is None:
        edits_online = all_edits
        sr_local = 0
    else:
        edits_online = edits_at_local_stop
        sr_local = 1

    edits_blind = all_edits[:blind_k]

    orig_comm_g = env_v3.community_target_global
    orig_nbrs_g = set(full_g.neighbors(node))
    orig_intra_g = orig_nbrs_g & (set(orig_comm_g) - {node})
    n_intra = len(orig_intra_g)

    def eval_global_edits(edit_list):
        applied = []
        for a_type, u_g, v_g in edit_list:
            if a_type == ADD and not full_g.are_connected(u_g, v_g):
                full_g.add_edge(u_g, v_g, weight=1.0)
                applied.append((ADD, u_g, v_g))
            elif a_type == REMOVE:
                eid = full_g.get_eid(u_g, v_g, error=False)
                if eid >= 0:
                    full_g.delete_edges(eid)
                    applied.append((REMOVE, u_g, v_g))
        try:
            comms = detect_communities(det, full_g, weighted=False)
            goal, _ = is_hidden_partition(comms, node, orig_comm_g, tau)
            now_nbrs = set(full_g.neighbors(node))
            cut = len(orig_intra_g - (now_nbrs & orig_intra_g))
            k_u = max(0.0, 1.0 - cut / n_intra) if n_intra > 0 else 1.0
            c = len(applied)
            he = max(0.0, 1.0 - c / max(1, deg_u)) if goal else 0.0
            return int(goal), float(k_u), float(he), float(he * k_u), c
        finally:
            for a_type, u_g, v_g in reversed(applied):
                if a_type == ADD:
                    eid = full_g.get_eid(u_g, v_g, error=False)
                    if eid >= 0:
                        full_g.delete_edges(eid)
                else:
                    full_g.add_edge(u_g, v_g, weight=1.0)

    sr_glob, k_on, he_on, hek_on, c_on = eval_global_edits(edits_online)
    sr_blind, k_bl, he_bl, hek_bl, c_bl = eval_global_edits(edits_blind)

    return {
        "sr_local": int(sr_local),
        "sr_global": int(sr_glob),
        "agreement": int(sr_local == sr_glob),
        "trivially_hidden": int(triv_hid),
        "cost": int(c_on),
        "k": float(k_on),
        "he": float(he_on),
        "he_k": float(hek_on),
        "blind_sr": int(sr_blind),
        "blind_k": float(k_bl),
        "blind_he": float(he_bl),
        "blind_he_k": float(hek_bl),
        "anchor_ms": float(anchor_time_s * 1000.0),
        "time_s": float(online_time_s),
        "blind_time_s": float(blind_time_s),
        "v_sub": int(len(env_v3.global_map)),
    }


def run_full_graph_episode(trainer_v2, env_v2, node: int):
    t_setup0 = time.perf_counter()
    trainer_v2._set_task(node)
    env_v2.reset()
    setup_s = time.perf_counter() - t_setup0

    full_g = env_v2.original_graph
    det = env_v2.detection
    tau = env_v2.tau
    orig_comm = list(env_v2.community_target)
    orig_nbrs = set(full_g.neighbors(node))
    orig_intra = orig_nbrs & (set(orig_comm) - {node})
    n_intra = len(orig_intra)
    deg_u = full_g.degree(node)
    blind_k = max(1, int(0.5 * deg_u))

    online_stop = None
    online_he = 0.0
    online_k = 1.0
    blind_res = None

    gnn_online_s = 0.0
    det_online_s = 0.0
    gnn_blind_s = 0.0

    for step_idx in range(1, env_v2.max_steps + 1):
        t_s0 = time.perf_counter()
        with torch.no_grad():
            sel = trainer_v2._select(greedy=True)
        if sel is None:
            break
        consumed, _ = env_v2.apply_action(sel["node"])
        if consumed == 0:
            break
        env_v2.update_graph_info()
        dt_step = time.perf_counter() - t_s0

        if online_stop is None:
            gnn_online_s += dt_step
        if step_idx <= blind_k:
            gnn_blind_s += dt_step

        if online_stop is None or step_idx == blind_k:
            t_d0 = time.perf_counter()
            comms = detect_communities(det, env_v2.graph, weighted=False)
            goal, _ = is_hidden_partition(comms, node, orig_comm, tau)
            dt_d = time.perf_counter() - t_d0
            if online_stop is None:
                det_online_s += dt_d

            now_nbrs = set(env_v2.graph.neighbors(node))
            cut = len(orig_intra - (now_nbrs & orig_intra))
            k_u = max(0.0, 1.0 - cut / n_intra) if n_intra > 0 else 1.0
            he = max(0.0, 1.0 - step_idx / max(1, deg_u)) if goal else 0.0
            if online_stop is None and goal:
                online_stop = step_idx
                online_he = he
                online_k = k_u
            if step_idx == blind_k:
                blind_res = (int(goal), float(k_u), float(he), float(he * k_u))

        if online_stop is not None and step_idx >= blind_k:
            break

    if blind_res is None:
        comms = detect_communities(det, env_v2.graph, weighted=False)
        goal, _ = is_hidden_partition(comms, node, orig_comm, tau)
        now_nbrs = set(env_v2.graph.neighbors(node))
        cut = len(orig_intra - (now_nbrs & orig_intra))
        k_u = max(0.0, 1.0 - cut / n_intra) if n_intra > 0 else 1.0
        he = max(0.0, 1.0 - env_v2.used_edge_budget / max(1, deg_u)) if goal else 0.0
        blind_res = (int(goal), float(k_u), float(he), float(he * k_u))

    sr_glob = 1 if online_stop is not None else 0
    return {
        "sr_local": sr_glob,
        "sr_global": sr_glob,
        "agreement": 1,
        "trivially_hidden": 0,
        "cost": int(online_stop if online_stop is not None else env_v2.used_edge_budget),
        "k": float(online_k),
        "he": float(online_he),
        "he_k": float(online_he * online_k),
        "blind_sr": blind_res[0],
        "blind_k": blind_res[1],
        "blind_he": blind_res[2],
        "blind_he_k": blind_res[3],
        "anchor_ms": 0.0,
        "time_s": float(setup_s + gnn_online_s + det_online_s),
        "blind_time_s": float(setup_s + gnn_blind_s),
        "v_sub": int(full_g.vcount()),
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--datasets", nargs="+", default=["vote"])
    p.add_argument("--algs", nargs="+", default=["greedy", "louvain", "walktrap", "infomap", "label_propagation"])
    p.add_argument("--model", default="outputs/training/gated_ppo/vote/greedy/seed_0/best.pth")
    p.add_argument("--top-k", type=int, default=10)
    p.add_argument("--max-nodes", type=int, default=60)
    p.add_argument("--full-max-nodes", type=int, default=None,
                   help="Cap number of nodes run with full-graph V2 when full-graph is very slow; defaults to max-nodes")
    p.add_argument("--tau", type=float, default=0.5)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--skip-full", action="store_true")
    p.add_argument("--out-prefix", default="subgraph_alternatives")
    p.add_argument("--methods", nargs="+", default=["ours_v3", "alt_a", "alt_b1", "alt_ab", "alt_b2"],
                   help="subset of subgraph variants to run (full is controlled by --skip-full)")
    args = p.parse_args()

    out_json = ROOT / "outputs" / "analysis" / f"{args.out_prefix}.json"
    out_md = ROOT / "outputs" / "analysis" / f"{args.out_prefix}.md"

    out_data = {}
    md = [
        f"# Subgraph & Quotient-Graph Alternatives (`{args.out_prefix}`, K={args.top_k})",
        "",
        "Comparing Full-Graph Agent (`full`), V3 Subgraph (`ours_v3`), Volume-Preserving Coarsened Subgraph (`alt_a`),",
        "Quotient-Graph Community Selector (`alt_b1`, 0 full-graph GNN passes), Combined `alt_ab`,",
        "and Quotient Supernode Hub-Attachment (`alt_b2`), with clean online and blind wall-clock timings.",
        "",
    ]

    for dataset in args.datasets:
        for alg in args.algs:
            print(f"\n=== {dataset} / {alg} (K={args.top_k}, max_nodes={args.max_nodes}) ===")
            random.seed(args.seed)
            np.random.seed(args.seed)
            torch.manual_seed(args.seed)

            trainer_v3, env_v3 = build_trainer(
                str(ROOT / args.model), dataset, alg, args.tau, None,
                top_k=args.top_k, goal_check=1, force_local=True,
            )
            # Automatically skip full-graph V2 if graph has > 25,000 nodes unless explicitly requested
            n_full = env_v3.full_graph.vcount()
            m_full = env_v3.full_graph.ecount()
            run_full = (not args.skip_full) and (n_full <= 25000)
            trainer_v2, env_v2 = (None, None) if not run_full else build_trainer(
                str(ROOT / args.model), dataset, alg, args.tau, None, top_k=None, goal_check=1
            )

            all_comms = [list(c) for c in env_v3.original_community_structure.communities]
            node_to_comm_idx = {u: cid for cid, comm in enumerate(all_comms) for u in comm}
            full_degs = env_v3.full_graph.degree()
            total_edges_full = float(m_full)
            comm_deg_sum = [sum(full_degs[u] for u in comm) for comm in all_comms]
            comm_hub_node = [
                max(comm, key=lambda u: full_degs[u]) if comm else 0
                for comm in all_comms
            ]

            eligible = [
                u for u in sorted(env_v3.node_community)
                if len(set(env_v3.full_graph.neighbors(u)) & (set(env_v3.node_community[u]) - {u})) > 0
            ]
            rng = random.Random(args.seed)
            nodes = sorted(rng.sample(eligible, min(args.max_nodes, len(eligible))))
            full_limit = args.full_max_nodes if args.full_max_nodes is not None else len(nodes)

            methods = list(args.methods)
            if run_full:
                methods = ["full"] + methods

            recs = {m: [] for m in methods}
            for idx, u in enumerate(nodes, 1):
                random.seed(args.seed + u)
                if run_full and idx <= full_limit:
                    recs["full"].append(run_full_graph_episode(trainer_v2, env_v2, u))

                # 1. Policy top-K anchors (1 full-graph GNN pass) — timed!
                env_v3.change_target_node(node=u)
                t_a0 = time.perf_counter()
                anchors_pol = select_anchors_policy(trainer_v3, env_v3, args.top_k)
                dt_anchor_pol = time.perf_counter() - t_a0

                # 2. Quotient-graph top-K community anchors (0 full-graph GNN passes!) — timed!
                t_q0 = time.perf_counter()
                anchors_quot = select_communities_quotient(
                    env_v3.full_graph, u, env_v3.community_target_global,
                    all_comms, node_to_comm_idx, comm_hub_node, args.top_k
                )
                dt_anchor_quot = time.perf_counter() - t_q0

                random.seed(args.seed + u)
                if "ours_v3" in methods: recs["ours_v3"].append(run_subgraph_episode(
                    trainer_v3, env_v3, u, anchors_pol, dt_anchor_pol,
                    False, all_comms, node_to_comm_idx, comm_deg_sum, full_degs, total_edges_full, False
                ))
                random.seed(args.seed + u)
                if "alt_a" in methods: recs["alt_a"].append(run_subgraph_episode(
                    trainer_v3, env_v3, u, anchors_pol, dt_anchor_pol,
                    True, all_comms, node_to_comm_idx, comm_deg_sum, full_degs, total_edges_full, False
                ))
                random.seed(args.seed + u)
                if "alt_b1" in methods: recs["alt_b1"].append(run_subgraph_episode(
                    trainer_v3, env_v3, u, anchors_quot, dt_anchor_quot,
                    False, all_comms, node_to_comm_idx, comm_deg_sum, full_degs, total_edges_full, False
                ))
                random.seed(args.seed + u)
                if "alt_ab" in methods: recs["alt_ab"].append(run_subgraph_episode(
                    trainer_v3, env_v3, u, anchors_quot, dt_anchor_quot,
                    True, all_comms, node_to_comm_idx, comm_deg_sum, full_degs, total_edges_full, False
                ))
                random.seed(args.seed + u)
                if "alt_b2" in methods: recs["alt_b2"].append(run_subgraph_episode(
                    trainer_v3, env_v3, u, anchors_quot, dt_anchor_quot,
                    True, all_comms, node_to_comm_idx, comm_deg_sum, full_degs, total_edges_full, True
                ))

                if idx % max(1, len(nodes) // 5) == 0:
                    print(f"  {idx}/{len(nodes)} nodes done...")

            key = f"{dataset}/{alg}"
            out_data[key] = {
                "n_full": n_full,
                "m_full": m_full,
                "n_comms": len(all_comms),
                "methods": {},
            }
            md.append(f"## `{dataset}` ({n_full:,} nodes, {m_full:,} edges) / `{alg}` ({len(nodes)} targets, K={args.top_k})")
            md.append("")
            md.append("| Variant | |V_sub| | Global SR ↑ | Agree ↑ | Triv.Hid ↓ | HE ↑ | k(u) ↑ | HE_k ↑ | Blind HE_k ↑ | Anchor ms ↓ | Online ms/ep ↓ | Blind ms/ep ↓ |")
            md.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")

            for m in methods:
                r = recs[m]
                if not r:
                    continue
                s = {k: float(np.mean([x[k] for x in r])) for k in r[0]}
                out_data[key]["methods"][m] = s
                out_data[key].setdefault("episodes", {})[m] = [{k: (float(v) if isinstance(v, (int, float, np.floating, np.integer)) else v) for k, v in x.items()} for x in r]
                print(
                    f"  {m:8s} | |V_sub|={s['v_sub']:5.0f} | SR={s['sr_global']:.3f} Agree={s['agreement']:.3f} TrivHid={s['trivially_hidden']:.3f} "
                    f"| HE={s['he']:.3f} HE_k={s['he_k']:.3f} | BlindHE_k={s['blind_he_k']:.3f} "
                    f"| Anchor={s['anchor_ms']:.1f}ms Online={s['time_s']*1000:.1f}ms Blind={s['blind_time_s']*1000:.1f}ms"
                )
                md.append(
                    f"| `{m}` | {s['v_sub']:.0f} | {s['sr_global']:.3f} | {s['agreement']:.3f} | {s['trivially_hidden']:.3f} "
                    f"| {s['he']:.3f} | {s['k']:.3f} | **{s['he_k']:.3f}** | **{s['blind_he_k']:.3f}** "
                    f"| {s['anchor_ms']:.1f} | **{s['time_s']*1000:.1f}** | {s['blind_time_s']*1000:.1f} |"
                )
            md.append("")

            out_json.parent.mkdir(parents=True, exist_ok=True)
            out_json.write_text(json.dumps(out_data, indent=2))
            out_md.write_text("\n".join(md) + "\n")

    print(f"Saved → {out_json.relative_to(ROOT)} and {out_md.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
