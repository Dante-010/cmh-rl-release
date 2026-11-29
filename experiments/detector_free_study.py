"""
Operating WITHOUT the Detection Algorithm:
  1. Differentiable Hazard Stopping Network (`HazardStopNet`):
     Directly trained end-to-end to maximize Expected Hiding Efficiency:
         E_u[ sum_{t=1}^T P_stop(t | s_{1..t}) * HE(u, t) ]
     where P_stop(t) = h_t * prod_{j < t} (1 - h_j) and h_t = sigmoid(f_theta(s_t)).
     All structural progress features are bounded in [0, 1] and 100% detector-free
     (they do NOT require the community partition C_i).
  2. Evaluated across:
     - Unseen held-out test nodes on `vote/greedy`
     - Zero-shot transfer to NON-MODULARITY detectors (`walktrap`, `infomap`,
       `label_propagation`), `louvain`, and other graphs (`polb`, `football`)
     - TRUE Zero-Detector Mode (`t=0..T`): 0 calls to the detector even at `t=0`
       (uses a local 2-hop PPR/conductance community proxy around `u` + `HazardStopNet`).

Outputs:
    outputs/analysis/detector_free_study.json
    outputs/analysis/detector_free_study.md
"""

import argparse
import json
import math
import random
import sys
from collections import defaultdict
from pathlib import Path

import igraph as ig
import numpy as np
import torch
import torch.nn as nn

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from experiments.test import build_trainer
from src.environment.base import ADD, REMOVE

OUT_JSON = ROOT / "outputs" / "analysis" / "detector_free_study.json"
OUT_MD = ROOT / "outputs" / "analysis" / "detector_free_study.md"


def local_ego_community(g: ig.Graph, u: int) -> list:
    """Purely topological, detector-free local community estimation around u (O(deg(u)^2)).
    Uses 2-hop personalized PageRank + conductance sweep around u.
    """
    nbrs1 = g.neighbors(u)
    if not nbrs1:
        return [u]
    cand = {u} | set(nbrs1)
    for v in nbrs1:
        cand.update(g.neighbors(v))

    scores = defaultdict(float)
    scores[u] = 1.0
    alpha = 0.20
    for _ in range(5):
        nxt = defaultdict(float)
        nxt[u] += alpha
        for v, s in list(scores.items()):
            ns = g.neighbors(v)
            if not ns:
                continue
            share = (1.0 - alpha) * s / len(ns)
            for w in ns:
                if w in cand:
                    nxt[w] += share
        scores = nxt

    ranked = sorted(
        cand,
        key=lambda v: (1e9 if v == u else scores[v] / (max(1, g.degree(v)) ** 0.65)),
        reverse=True,
    )

    best_S = [u] + list(nbrs1)
    best_cond = float("inf")
    S = set()
    vol_S = 0.0
    cut_S = 0.0
    total_vol = 2.0 * max(1, g.ecount())

    max_k = min(len(ranked), max(8, int(3.0 * len(nbrs1)) + 6))
    min_k = min(len(ranked), max(3, int(0.6 * len(nbrs1)) + 1))

    for k, v in enumerate(ranked[:max_k], 1):
        deg_v = g.degree(v)
        vol_S += deg_v
        for w in g.neighbors(v):
            if w in S:
                cut_S -= 1.0
            else:
                cut_S += 1.0
        S.add(v)
        if k >= min_k:
            denom = min(vol_S, max(1.0, total_vol - vol_S))
            cond = cut_S / max(1.0, denom)
            if cond < best_cond:
                best_cond = cond
                best_S = list(S)

    return best_S


def extract_detector_free_step_features(trainer, env, u: int, step_idx: int,
                                        orig_nbrs: set, k_rem: int, k_add: int,
                                        added_nodes: list, init_tri_frac: float) -> tuple:
    """12 bounded, 100% detector-free topological progress features in [0, 1] + GNN state."""
    g = env.graph
    deg0 = max(1, len(orig_nbrs))
    now_nbrs = set(g.neighbors(u))
    deg_now = max(1, len(now_nbrs))
    rem_orig = len(now_nbrs & orig_nbrs)

    # Triangle-supported neighbors of u in current graph
    supp_nbrs = 0
    tri_edges = 0
    nbr_list = list(now_nbrs)
    for i in range(len(nbr_list)):
        vi = nbr_list[i]
        has_common = False
        for j in range(len(nbr_list)):
            if i != j and g.are_connected(vi, nbr_list[j]):
                has_common = True
                if j > i:
                    tri_edges += 1
        if has_common:
            supp_nbrs += 1

    tri_frac_now = supp_nbrs / deg_now
    clust_now = 2.0 * tri_edges / max(1, deg_now * (deg_now - 1))

    # Cohesion among added nodes (do added edges point into the same external cluster?)
    if len(added_nodes) >= 2:
        add_pairs = 0
        add_conn = 0
        for i in range(len(added_nodes)):
            ni = set(g.neighbors(added_nodes[i])) - {u}
            for j in range(i + 1, len(added_nodes)):
                add_pairs += 1
                nj = set(g.neighbors(added_nodes[j])) - {u}
                if g.are_connected(added_nodes[i], added_nodes[j]) or len(ni & nj) > 0:
                    add_conn += 1
        add_cohesion = add_conn / max(1, add_pairs)
    elif len(added_nodes) == 1:
        add_cohesion = 0.5
    else:
        add_cohesion = 0.0

    with torch.no_grad():
        x = env.pyg_data.x
        edge_index = env.pyg_data.edge_index
        h = trainer.policy.encoder(x, edge_index)
        z_u = h[u]
        z_g = h.mean(dim=0)
        ctx = env.episode_context.to(h.device)
        state_emb = torch.cat([z_u, z_g, ctx], dim=0)
        post_val = float(trainer.policy.critic(state_emb).squeeze().item())

    # Every feature is naturally scaled ~[0, 1] and independent of C_i!
    struct_vec = np.array([
        min(1.0, step_idx / deg0),                 # 0: total relative edits c / deg(u)
        1.0 - min(1.0, step_idx / deg0),           # 1: remaining potential HE (1 - c/deg(u))
        min(1.0, k_rem / deg0),                    # 2: fraction of original edges cut
        min(1.0, k_add / deg0),                    # 3: relative edges added
        rem_orig / deg_now,                        # 4: share of current neighbors that are original
        k_add / max(1, rem_orig + k_add),          # 5: external pull ratio k_add / deg_now
        tri_frac_now,                              # 6: current triangle-supported neighbor fraction
        max(0.0, init_tri_frac - tri_frac_now),    # 7: drop in triangle support since t=0
        clust_now,                                 # 8: current local clustering of u
        add_cohesion,                              # 9: cluster cohesion of added targets
        1.0 / deg0,                                # 10: step cost 1/deg(u)
        max(-1.0, min(1.5, post_val)),             # 11: post-action critic V(s_t)
    ], dtype=np.float32)

    emb_vec = torch.cat([z_u, z_g], dim=0).detach().cpu().numpy().astype(np.float32)
    return struct_vec, emb_vec, post_val


class HazardStopNet(nn.Module):
    """Differentiable Sequential Stopping Network.

    Outputs step hazard logit l_t -> h_t = sigmoid(l_t) = P(stop at t | survived to t).
    Trained directly by gradient ascent on Expected HE:
        J(theta) = E_u[ sum_{t=1}^T P_stop(t) * HE(u, t) ]
    """
    def __init__(self, struct_dim: int = 12, emb_dim: int = 256, use_emb: bool = False):
        super().__init__()
        self.use_emb = use_emb
        if use_emb:
            self.emb_proj = nn.Sequential(
                nn.LayerNorm(emb_dim),
                nn.Linear(emb_dim, 12),
                nn.Tanh(),
            )
            in_dim = struct_dim + 12
        else:
            in_dim = struct_dim

        self.mlp = nn.Sequential(
            nn.Linear(in_dim, 32),
            nn.ELU(),
            nn.Linear(32, 16),
            nn.ELU(),
            nn.Linear(16, 1),
        )
        # Recurrent cell over the step sequence so the stopping head tracks cumulative progress
        self.gru = nn.GRU(in_dim, 16, batch_first=True)
        self.out = nn.Linear(32, 1)

    def forward_trajectory(self, s_seq: torch.Tensor, e_seq: torch.Tensor = None) -> torch.Tensor:
        """s_seq: [T, struct_dim], e_seq: [T, emb_dim] -> hazard probs h: [T]."""
        if self.use_emb and e_seq is not None:
            x = torch.cat([s_seq, self.emb_proj(e_seq)], dim=-1)
        else:
            x = s_seq
        mlp_h = self.mlp[:-1](x)                      # [T, 16]
        gru_h, _ = self.gru(x.unsqueeze(0))           # [1, T, 16]
        comb = torch.cat([mlp_h, gru_h.squeeze(0)], dim=-1)  # [T, 32]
        logits = self.out(comb).squeeze(-1)           # [T]
        return torch.sigmoid(logits)

    def stop_distribution(self, s_seq: torch.Tensor, e_seq: torch.Tensor = None) -> torch.Tensor:
        h = self.forward_trajectory(s_seq, e_seq)     # [T]
        T = h.shape[0]
        if T == 1:
            return torch.ones(1, device=h.device)
        one_minus_h = (1.0 - h).clamp(min=1e-6)
        surv = torch.cumprod(one_minus_h, dim=0)
        surv_prev = torch.cat([torch.ones(1, device=h.device), surv[:-1]], dim=0)
        p_stop = h * surv_prev
        # Remaining survival probability stops at the last step T
        p_stop = torch.cat([p_stop[:-1], p_stop[-1:] + surv[-1:]], dim=0)
        return p_stop


def collect_trajectories(trainer, env, nodes: list, zero_detector_init: bool = False):
    full_g = env.original_graph
    det = env.detection
    tau = env.tau

    trajs = []
    for u in nodes:
        true_comm = list(env.node_community[u])
        orig_nbrs = set(full_g.neighbors(u))
        true_intra = orig_nbrs & (set(true_comm) - {u})
        if not true_intra:
            continue

        if zero_detector_init:
            proxy_comm = local_ego_community(full_g, u)
            env.change_target_node(node=u, community=proxy_comm)
        else:
            trainer._set_task(u)
        env.reset()

        deg_u = len(orig_nbrs)
        # Initial triangle-supported fraction
        init_supp = sum(
            1 for v in orig_nbrs if len(set(full_g.neighbors(v)) & orig_nbrs) > 0
        ) / max(1, deg_u)

        # Since HE = max(0, 1 - t/deg(u)) is strictly 0 for t >= deg(u), any
        # stopping rule maximizing HE need only consider t in 1 .. max(1, deg(u) - 1)!
        cap = min(env.max_steps, max(1, deg_u - 1))

        steps_data = []
        k_rem, k_add = 0, 0
        added_nodes = []
        for t in range(1, cap + 1):
            with torch.no_grad():
                sel = trainer._select(greedy=True)
            if sel is None:
                break
            pre_val = float(sel["value"])
            consumed, a_type = env.apply_action(sel["node"])
            if consumed == 0:
                break
            if a_type == REMOVE:
                k_rem += 1
            elif a_type == ADD:
                k_add += 1
                added_nodes.append(int(sel["node"]))
            env.update_graph_info()

            s_vec, e_vec, post_val = extract_detector_free_step_features(
                trainer, env, u, t, orig_nbrs, k_rem, k_add, added_nodes, init_supp
            )

            part_t = det.compute_community(env.graph).communities
            new_c = next((c for c in part_t if u in c), [])
            o_clean = set(true_comm) - {u}
            n_clean = set(new_c) - {u}
            sim = (2.0 * len(o_clean & n_clean) / (len(o_clean) + len(n_clean))) if (o_clean and n_clean) else 0.0
            hidden = int(sim <= tau)

            now_nbrs = set(env.graph.neighbors(u))
            true_cut = len(true_intra - (now_nbrs & true_intra))
            k_true = max(0.0, 1.0 - true_cut / len(true_intra))
            he_t = max(0.0, 1.0 - t / max(1, deg_u)) if hidden else 0.0

            steps_data.append({
                "t": t,
                "struct": s_vec,
                "emb": e_vec,
                "pre_val": pre_val,
                "post_val": post_val,
                "hidden": hidden,
                "k_true": float(k_true),
                "he_t": float(he_t),
                "hek_t": float(he_t * k_true),
            })

        if steps_data:
            trajs.append({
                "node": int(u),
                "deg": deg_u,
                "intra_deg": len(true_intra),
                "max_steps": env.max_steps,
                "steps": steps_data,
            })
    return trajs


def train_hazard_stop_net(train_trajs: list, use_emb: bool = False,
                          optimize_hek: bool = False, epochs: int = 120, seed: int = 0):
    torch.manual_seed(seed)
    np.random.seed(seed)
    struct_dim = train_trajs[0]["steps"][0]["struct"].shape[0]
    emb_dim = train_trajs[0]["steps"][0]["emb"].shape[0]
    model = HazardStopNet(struct_dim=struct_dim, emb_dim=emb_dim, use_emb=use_emb)
    opt = torch.optim.AdamW(model.parameters(), lr=4e-3, weight_decay=1e-3)

    # Pre-tensorize trajectories
    t_list = []
    for tr in train_trajs:
        s_seq = torch.tensor(np.array([st["struct"] for st in tr["steps"]]), dtype=torch.float32)
        e_seq = torch.tensor(np.array([st["emb"] for st in tr["steps"]]), dtype=torch.float32)
        rew = torch.tensor(
            np.array([st["hek_t"] if optimize_hek else st["he_t"] for st in tr["steps"]]),
            dtype=torch.float32,
        )
        hid = torch.tensor(np.array([st["hidden"] for st in tr["steps"]]), dtype=torch.float32)
        t_list.append((s_seq, e_seq, rew, hid))

    for _ in range(epochs):
        total_obj = 0.0
        for s_seq, e_seq, rew, hid in t_list:
            p_stop = model.stop_distribution(s_seq, e_seq)
            # Maximize expected HE (plus a small auxiliary reward for stopping on any hidden step)
            exp_he = (p_stop * (rew + 0.15 * hid)).sum()
            total_obj = total_obj - exp_he
        loss = total_obj / max(1, len(t_list))
        opt.zero_grad()
        loss.backward()
        opt.step()

    model.eval()
    return model


def choose_stop_step(tr: dict, rule: str, model: HazardStopNet = None, slack: float = 1.0) -> int:
    steps = tr["steps"]
    deg = tr["deg"]
    if rule == "oracle":
        for st in steps:
            if st["hidden"]:
                return st["t"]
        return steps[-1]["t"]
    if rule == "critic":
        thr = 1.0 - slack / max(1, tr["max_steps"])
        for st in steps:
            if st["pre_val"] >= thr:
                return st["t"]
        return steps[-1]["t"]
    if rule.startswith("degcap:"):
        frac = float(rule.split(":")[1])
        target_t = max(1, int(frac * deg))
        return min(steps[-1]["t"], target_t)
    if rule == "fixed:1":
        return 1
    if rule.startswith("hazard"):
        with torch.no_grad():
            s_seq = torch.tensor(np.array([st["struct"] for st in steps]), dtype=torch.float32)
            e_seq = torch.tensor(np.array([st["emb"] for st in steps]), dtype=torch.float32)
            h = model.forward_trajectory(s_seq, e_seq).numpy()
        # Causal online stopping: track survival S_t = prod_{j=1}^t (1 - h_j)
        # and stop as soon as S_t <= 0.50 (median stopping time) or h_t >= 0.50!
        surv = 1.0
        for i, st in enumerate(steps):
            surv *= (1.0 - float(h[i]))
            if h[i] >= 0.50 or surv <= 0.50:
                return st["t"]
        return steps[-1]["t"]
    raise ValueError(rule)


def eval_stopping_rule(trajs: list, rule: str, model: HazardStopNet = None):
    hes, he_ks, covs, ks_hid, costs = [], [], [], [], []
    eps = []
    for tr in trajs:
        deg = tr["deg"]
        t_stop = choose_stop_step(tr, rule, model=model)
        st = tr["steps"][min(t_stop - 1, len(tr["steps"]) - 1)]
        hid = st["hidden"]
        t_actual = st["t"]
        he = max(0.0, 1.0 - t_actual / max(1, deg)) if hid else 0.0
        k_u = st["k_true"]
        hes.append(he)
        he_ks.append(he * k_u)
        covs.append(hid)
        eps.append({"u": int(tr.get("u", -1)), "deg": int(deg), "hidden": int(hid), "t": int(t_actual), "he": float(he), "k": float(k_u)})
        if hid:
            ks_hid.append(k_u)
            costs.append(t_actual)
    return {
        "episodes": eps,
        "he": float(np.mean(hes)),
        "he_k": float(np.mean(he_ks)),
        "coverage": float(np.mean(covs)),
        "k_hid": float(np.mean(ks_hid)) if ks_hid else float("nan"),
        "mean_cost": float(np.mean(costs)) if costs else float("nan"),
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--max-nodes", type=int, default=160)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--out-suffix", default="")
    p.add_argument("--fit-ds", default=None, help="fit and evaluate HazardStopNet on this graph (FastGreedy policy) instead of vote")
    p.add_argument("--fit-ckpts", nargs=2, default=None, help="two policy checkpoints for --fit-ds (relative to repo root)")
    args = p.parse_args()
    global OUT_JSON, OUT_MD
    if args.out_suffix:
        OUT_JSON = OUT_JSON.with_name(f"detector_free_study_{args.out_suffix}.json")
        OUT_MD = OUT_MD.with_name(f"detector_free_study_{args.out_suffix}.md")

    random.seed(args.seed)
    np.random.seed(args.seed)
    torch.manual_seed(args.seed)

    # Train HazardStopNet on fit_nodes of vote/greedy using BOTH an ADD-dominant seed (seed_7)
    # and a mixed seed (seed_4) so it sees both ADD and REMOVE trajectories!
    fit_ds = args.fit_ds or "vote"
    ck_a, ck_b = args.fit_ckpts or ("outputs/training/gated_ppo/vote/greedy/seed_7/best.pth", "outputs/training/gated_ppo/vote/greedy/seed_4/best.pth")
    print(f"Collecting fit trajectories on {fit_ds}/greedy ({ck_a}, {ck_b})...")
    tr7, env7 = build_trainer(str(ROOT / ck_a), fit_ds, "greedy", 0.5, None, goal_check=1)
    tr4, env4 = build_trainer(str(ROOT / ck_b), fit_ds, "greedy", 0.5, None, goal_check=1)
    eligible = sorted(env7.node_community)
    rng = random.Random(args.seed)
    sample_nodes = sorted(rng.sample(eligible, min(args.max_nodes, len(eligible))))
    fit_nodes = sample_nodes[::2]
    test_nodes = sample_nodes[1::2]

    fit_trajs = (
        collect_trajectories(tr7, env7, fit_nodes, zero_detector_init=False)
        + collect_trajectories(tr4, env4, fit_nodes, zero_detector_init=False)
        + collect_trajectories(tr7, env7, fit_nodes[:40], zero_detector_init=True)
    )

    print(f"Training Differentiable HazardStopNet on {len(fit_trajs)} trajectories...")
    hazard_struct = train_hazard_stop_net(fit_trajs, use_emb=False, optimize_hek=False, epochs=120)
    hazard_full = train_hazard_stop_net(fit_trajs, use_emb=True, optimize_hek=False, epochs=120)

    eval_cells = [
        ("vote", "greedy", "outputs/training/gated_ppo/vote/greedy/seed_7/best.pth", test_nodes, False),
        ("vote", "greedy", "outputs/training/gated_ppo/vote/greedy/seed_7/best.pth", test_nodes, True),
        ("vote", "walktrap", "outputs/training/gated_ppo/vote/greedy/seed_7/best.pth", test_nodes, False),
        ("vote", "walktrap", "outputs/training/gated_ppo/vote/greedy/seed_7/best.pth", test_nodes, True),
        ("vote", "infomap", "outputs/training/gated_ppo/vote/greedy/seed_7/best.pth", test_nodes, False),
        ("vote", "infomap", "outputs/training/gated_ppo/vote/greedy/seed_7/best.pth", test_nodes, True),
        ("vote", "label_propagation", "outputs/training/gated_ppo/vote/greedy/seed_7/best.pth", test_nodes, False),
        ("vote", "label_propagation", "outputs/training/gated_ppo/vote/greedy/seed_7/best.pth", test_nodes, True),
        ("polb", "greedy", "outputs/training/gated_ppo/polb/greedy/seed_0/best.pth", None, False),
        ("polb", "greedy", "outputs/training/gated_ppo/polb/greedy/seed_0/best.pth", None, True),
        ("polb", "walktrap", "outputs/training/gated_ppo/polb/greedy/seed_0/best.pth", None, False),
        ("polb", "infomap", "outputs/training/gated_ppo/polb/greedy/seed_0/best.pth", None, False),
        ("football", "greedy", "outputs/training/gated_ppo/football/greedy/seed_2/best.pth", None, False),
        ("football", "greedy", "outputs/training/gated_ppo/football/greedy/seed_2/best.pth", None, True),
        ("football", "walktrap", "outputs/training/gated_ppo/football/greedy/seed_2/best.pth", None, False),
        ("football", "infomap", "outputs/training/gated_ppo/football/greedy/seed_2/best.pth", None, False),
    ]

    if args.fit_ds:
        eval_cells = [(fit_ds, al, ck_a, test_nodes, False) for al in ("greedy", "louvain", "walktrap", "infomap", "label_propagation")]
        eval_cells.append((fit_ds, "greedy", ck_a, test_nodes, True))

    all_res = {}
    md = [
        "# Operating Without the Detection Algorithm: Differentiable HazardStopNet & True Zero-Detector Mode",
        "",
        "`HazardStopNet` is trained ONLY on `fit_nodes` of `vote/greedy` by direct gradient ascent on Expected HE,",
        "and evaluated zero-shot across:",
        "1. Held-out `test_nodes` of `vote/greedy`.",
        "2. **Non-modularity detectors** (`walktrap`, `infomap`, `label_propagation`) and unseen graphs (`polb`, `football`).",
        "3. **TRUE Zero-Detector Mode (`t=0..T`)**: 0 detector calls even at `t=0` (local 2-hop PPR/conductance community proxy + `HazardStopNet`).",
        "",
    ]

    for ds, alg, ckpt_rel, nodes_override, zero_det in eval_cells:
        tag = f"{ds}/{alg}" + (" [TRUE ZERO-DETECTOR t=0..T]" if zero_det else " [No per-step detector]")
        print(f"\n=== Evaluating {tag} ===")
        random.seed(args.seed)
        np.random.seed(args.seed)
        torch.manual_seed(args.seed)
        tr_c, env_c = build_trainer(str(ROOT / ckpt_rel), ds, alg, 0.5, None, goal_check=1)
        if nodes_override is None:
            elig = sorted(env_c.node_community)
            r_c = random.Random(args.seed)
            eval_nds = sorted(r_c.sample(elig, min(105, len(elig))))
        else:
            elig = set(env_c.node_community)
            eval_nds = [u for u in nodes_override if u in elig]

        trajs = collect_trajectories(tr_c, env_c, eval_nds, zero_detector_init=zero_det)
        rules = [
            ("Oracle (detector every step)", "oracle", None),
            ("HazardStopNet (Struct-only)", "hazard_struct", hazard_struct),
            ("HazardStopNet (GNN+Struct)", "hazard_full", hazard_full),
            ("Heuristic: degcap:0.5", "degcap:0.5", None),
            ("Heuristic: Critic V(s)", "critic", None),
            ("Heuristic: fixed:1", "fixed:1", None),
        ]
        cell_out = {}
        oracle_he = None
        md.append(f"## {tag} (n={len(trajs)})")
        md.append("")
        md.append("| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |")
        md.append("|---|---:|---:|---:|---:|---:|---:|")
        for rlabel, rcode, model_obj in rules:
            s = eval_stopping_rule(trajs, rcode, model=model_obj)
            if oracle_he is None:
                oracle_he = max(1e-9, s["he"])
            ret = 100.0 * s["he"] / oracle_he
            s["retention_pct"] = float(ret)
            cell_out[rlabel] = s
            print(f"  {rlabel:30s}: HE={s['he']:.3f} ({ret:5.1f}%) | HE_k={s['he_k']:.3f} | Cov={s['coverage']:.3f} | Cost={s['mean_cost']:.2f}")
            md.append(
                f"| {rlabel} | **{s['he']:.3f}** | {ret:.1f}% | **{s['he_k']:.3f}** "
                f"| {s['coverage']:.3f} | {s['k_hid']:.3f} | {s['mean_cost']:.2f} |"
            )
        md.append("")
        all_res[tag] = cell_out

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(all_res, indent=2))
    OUT_MD.write_text("\n".join(md) + "\n")
    print(f"Saved → {OUT_JSON.relative_to(ROOT)} and {OUT_MD.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
