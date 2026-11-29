"""
Subgraph study, second round (2026-11-19). Separates the two decisions of the subgraph
pipeline and measures them against the full graph:

  * destination choice: GNN anchors (thesis) vs. Quotient (community-level graph);
    Hubs = Quotient + every addition redirected to the hub of its community.
  * in-episode "is u hidden?" check, all computed on the SAME trajectory:
      plain : detector on the induced subgraph (thesis);
      X     : detector on the subgraph plus two stand-in nodes per outside community
              (build_coarsened_detection_graph);
      dq    : exact Louvain local-move test for u with full-graph totals, other nodes frozen.

The agent's moves never depend on the check (it only decides when to stop), so one
rollout per destination choice serves every check. The rollout runs to the horizon.

Full-graph verdicts:
  --full-every-step : detector on the edited full graph after every step (agreement
                      study and oracle stopping). Otherwise only at each check's stop.
  --R               : extra detector seeds at each stop (stochastic detectors).
Noise floor: R runs of the detector on the unedited full graph, shared by all users.

Output: analysis/output/subgraph_checks/<ds>_<alg>_m<seed>.json (per-episode records).
"""

import argparse
import json
import math
import pickle
import random
import sys
import time
from collections import defaultdict
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from experiments.test import build_trainer
from experiments.subgraph_alternatives_study import (
    select_anchors_policy, select_communities_quotient, build_coarsened_detection_graph,
    begin_episode_fast, detect_communities, is_hidden_partition)
from src.environment.base import ADD, REMOVE

OUT_DIR = ROOT / "analysis" / "output" / "subgraph_checks"
STOCHASTIC = {"louvain", "infomap", "label_propagation"}


def install_partition_cache(ds, alg):
    """The environment detects communities on the unedited full graph at start-up. On Amazon
    with FastGreedy that is slow, so reuse a stored membership when the graph is unedited."""
    from src.community_algs import detection_algs as da
    cache = ROOT / "logs" / "q1119" / f"{ds}_{alg}_membership.pkl"
    if not cache.exists():
        return
    orig = da.CommunityDetectionAlgorithm.compute_community
    memb = pickle.load(open(cache, "rb"))
    state = {"used": False}

    def patched(self, graph, args=None):
        if not state["used"] and self.alg_name == alg and graph.vcount() == len(memb):
            state["used"] = True
            import cdlib
            comms = defaultdict(list)
            for v, c in enumerate(memb):
                comms[c].append(v)
            return cdlib.NodeClustering(list(comms.values()), graph, alg)
        return orig(self, graph, args)
    da.CommunityDetectionAlgorithm.compute_community = patched
    print(f"partition cache: {cache.name}", flush=True)


class DeltaQCheck:
    """Louvain local-move test for u with full-graph totals; every other node keeps its
    reference community. Hidden if u's best move is out of C_i."""

    def __init__(self, full_g, node_to_cid, comm_vol, m):
        self.g, self.cid, self.vol0, self.m0 = full_g, node_to_cid, comm_vol, m

    def hidden(self, u, ci, edits):
        nb = set(self.g.neighbors(u))
        vol = defaultdict(float)
        m = self.m0
        for a, _, v in edits:
            c = self.cid.get(v, -1)
            if a == ADD and v not in nb:
                nb.add(v); vol[c] += 1; m += 1
            elif a == REMOVE and v in nb:
                nb.discard(v); vol[c] -= 1; m -= 1
        ku = len(nb)
        if ku == 0:
            return True
        k_in = defaultdict(int)
        for v in nb:
            k_in[self.cid.get(v, -1)] += 1
        k_in.pop(-1, None)
        best_c, best = None, 0.0  # staying alone has gain 0
        for c, kc in k_in.items():
            tot = self.vol0[c] + vol[c]
            if c == ci:
                tot -= ku  # u's own (current) degree is not part of the rest of C_i
            gain = kc - tot * ku / (2.0 * m)
            if gain > best:
                best, best_c = gain, c
        return best_c != ci


def full_verdict(full_g, det, node, comm, edits, seed):
    applied = []
    for a, ug, vg in edits:
        if a == ADD and not full_g.are_connected(ug, vg):
            full_g.add_edge(ug, vg); applied.append((ADD, ug, vg))
        elif a == REMOVE:
            eid = full_g.get_eid(ug, vg, error=False)
            if eid >= 0:
                full_g.delete_edges(eid); applied.append((REMOVE, ug, vg))
    try:
        random.seed(seed)
        comms = detect_communities(det, full_g, weighted=False)
        return int(is_hidden_partition(comms, node, comm, 0.5)[0])
    finally:
        for a, ug, vg in reversed(applied):
            if a == ADD:
                eid = full_g.get_eid(ug, vg, error=False)
                if eid >= 0:
                    full_g.delete_edges(eid)
            else:
                full_g.add_edge(ug, vg)


def rollout(trainer, env, u, anchors, hubs, ctx, checks, cap):
    """Greedy rollout to the horizon; local verdict of every check after every step."""
    full_g, det, n2c, all_comms, comm_deg_sum, full_degs, m_full, dq, k_x = ctx
    t0 = time.perf_counter()
    env.change_target_node(node=u)
    begin_episode_fast(env, anchor_nodes=anchors, run_step0_default_det=False)
    u_l, ci_l = env.node_target, env.community_target
    ci_g = env.community_target_global
    ci_id = n2c[u]
    hub_of = defaultdict(list)
    if hubs:
        dl = env.graph.degree()
        cis = set(ci_l)
        for li, gid in enumerate(env.global_map):
            if li not in cis:
                hub_of[n2c.get(gid, -1)].append((dl[li], li))
        for c in hub_of:
            hub_of[c].sort(reverse=True)
    setup_s = time.perf_counter() - t0
    tcheck = defaultdict(float)

    def verdicts():
        out = {}
        for ch in checks:
            t = time.perf_counter()
            if ch == "plain":
                comms = detect_communities(det, env.graph, weighted=False)
                out[ch] = int(is_hidden_partition(comms, u_l, ci_l, 0.5)[0])
            elif ch == "X":
                cg = build_coarsened_detection_graph(full_g, env.global_map, env.graph, n2c, all_comms,
                                                     comm_deg_sum, full_degs, m_full)
                comms = detect_communities(det, cg, weighted=True)
                out[ch] = int(is_hidden_partition(comms, u_l, ci_l, 0.5)[0])
            elif ch == "dq":
                out[ch] = int(dq.hidden(u, ci_id, env._edits))
            tcheck[ch] += time.perf_counter() - t
        return out

    ser = [verdicts()]
    gnn_s = 0.0
    for step in range(1, cap + 1):
        t = time.perf_counter()
        with torch.no_grad():
            sel = trainer._select(greedy=True)
        if sel is None:
            break
        ch_l = sel["node"]
        if hubs and ch_l in env.outside_set:
            cid = n2c.get(env.global_map[ch_l], -1)
            for _, hl in hub_of.get(cid, []):
                if hl in env.outside_set and not env.graph.are_connected(u_l, hl):
                    ch_l = hl
                    break
        consumed, _ = env.apply_action(ch_l)
        if consumed == 0:
            break
        env.update_graph_info()
        gnn_s += time.perf_counter() - t
        ser.append(verdicts())
    n_calls = len(ser)
    return {
        "edits": [[int(a), int(x), int(y)] for a, x, y in env._edits],
        "local": {ch: [s[ch] for s in ser] for ch in checks},
        "v_sub": len(env.global_map), "setup_s": setup_s, "gnn_step_s": gnn_s / max(1, n_calls - 1),
        "check_s": {ch: tcheck[ch] / n_calls for ch in checks},
        "ci": [int(x) for x in ci_g],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ds", default="amz")
    ap.add_argument("--alg", default="louvain")
    ap.add_argument("--model-seed", type=int, default=0)
    ap.add_argument("--max-nodes", type=int, default=100)
    ap.add_argument("--top-k", type=int, default=10)
    ap.add_argument("--cap", type=int, default=30)
    ap.add_argument("--R", type=int, default=5)
    ap.add_argument("--floor-runs", type=int, default=10)
    ap.add_argument("--choices", nargs="+", default=["gnn", "quot", "hubs"])
    ap.add_argument("--checks", nargs="+", default=["plain", "X", "dq"])
    ap.add_argument("--full-every-step", action="store_true")
    ap.add_argument("--no-full", action="store_true", help="skip every full-graph verdict (timing runs)")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--tag", default="")
    a = ap.parse_args()
    t_all = time.time()
    install_partition_cache(a.ds, a.alg)
    random.seed(a.seed); np.random.seed(a.seed); torch.manual_seed(a.seed)
    model = ROOT / "logs" / "gated_ppo" / "vote" / "greedy" / f"seed_{a.model_seed}" / "best.pth"
    trainer, env = build_trainer(str(model), a.ds, a.alg, 0.5, None, top_k=a.top_k, goal_check=1, force_local=True)
    print(f"env ready {time.time()-t_all:.0f}s", flush=True)
    full_g, det = env.full_graph, env.detection
    all_comms = [list(c) for c in env.original_community_structure.communities]
    n2c = {v: i for i, c in enumerate(all_comms) for v in c}
    full_degs = full_g.degree()
    m_full = float(full_g.ecount())
    comm_deg_sum = [sum(full_degs[v] for v in c) for c in all_comms]
    comm_hub = [max(c, key=lambda v: full_degs[v]) if c else 0 for c in all_comms]
    dq = DeltaQCheck(full_g, n2c, comm_deg_sum, m_full)
    ctx = (full_g, det, n2c, all_comms, comm_deg_sum, full_degs, m_full, dq, None)
    R = a.R if a.alg in STOCHASTIC else 1

    eligible = [v for v in sorted(env.node_community)
                if len(set(full_g.neighbors(v)) & (set(env.node_community[v]) - {v})) > 0]
    targets = sorted(random.Random(a.seed).sample(eligible, min(a.max_nodes, len(eligible))))

    # noise floor: R detector runs on the unedited graph, shared by all targets
    floor = {u: [] for u in targets}
    if not a.no_full:
        nf = a.floor_runs if a.alg in STOCHASTIC else 1
        t = time.time()
        for r in range(nf):
            random.seed(900_000 + r)
            comms = detect_communities(det, full_g, weighted=False)
            for u in targets:
                floor[u].append(int(is_hidden_partition(comms, u, env.node_community[u], 0.5)[0]))
        full_det_s = (time.time() - t) / nf
        print(f"noise floor done, {full_det_s:.1f}s per full detection", flush=True)
    else:
        full_det_s = None

    recs = []
    for i, u in enumerate(targets, 1):
        cap = min(a.cap, max(10, 2 * full_degs[u]))
        rec = {"u": u, "deg": full_degs[u], "floor": floor[u], "choices": {}}
        env.change_target_node(node=u)
        t = time.perf_counter(); anc_g = select_anchors_policy(trainer, env, a.top_k); t_g = time.perf_counter() - t
        t = time.perf_counter()
        anc_q = select_communities_quotient(full_g, u, env.community_target_global, all_comms, n2c, comm_hub, a.top_k)
        t_q = time.perf_counter() - t
        for ch in a.choices:
            anchors, t_anchor = (anc_g, t_g) if ch == "gnn" else (anc_q, t_q)
            random.seed(a.seed + u)
            ro = rollout(trainer, env, u, anchors, ch == "hubs", ctx, a.checks, cap)
            ro["anchor_s"] = t_anchor
            comm = env.node_community[u]
            edits = [tuple(e) for e in ro["edits"]]
            stops = {}
            for chk in a.checks:
                ser = ro["local"][chk]
                stops[chk] = ser.index(1) if 1 in ser else None  # 0 = stops before editing
            ro["stops"] = stops
            if not a.no_full:
                memo = {}

                def fv(t, seed):
                    if (t, seed) not in memo:
                        memo[(t, seed)] = full_verdict(full_g, det, u, comm, edits[:t], seed)
                    return memo[(t, seed)]
                if a.full_every_step:
                    ro["full"] = [fv(t, 10_000 * u + t) for t in range(0, len(edits) + 1)]
                    ro["stops"]["oracle"] = ro["full"].index(1) if 1 in ro["full"] else None
                ro["at_stop"] = {}
                for chk, t in ro["stops"].items():
                    if t is None:
                        continue
                    ref = fv(t, 10_000 * u + t)
                    extra = [fv(t, 7_000_000 + 1000 * r + u) for r in range(1, R)]
                    ro["at_stop"][chk] = [ref] + extra
            rec["choices"][ch] = ro
        recs.append(rec)
        if i % 10 == 0:
            print(f"  {i}/{len(targets)} {time.time()-t_all:.0f}s", flush=True)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUT_DIR / f"{a.ds}_{a.alg}_m{a.model_seed}{a.tag}.json"
    out.write_text(json.dumps({"ds": a.ds, "alg": a.alg, "model_seed": a.model_seed, "top_k": a.top_k,
                               "R": R, "full_det_s": full_det_s, "records": recs,
                               "seconds": time.time() - t_all}))
    print(f"saved {out.relative_to(ROOT)} ({time.time()-t_all:.0f}s)", flush=True)


if __name__ == "__main__":
    main()
