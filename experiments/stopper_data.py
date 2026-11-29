"""
Stopper data (2026-11-19). For one (graph, detector) cell, roll out the trained agent with
no stopping and record, after every step t = 0..min(d(u)-1, cap):

  * features the attacker can compute WITHOUT querying the platform's detector and without
    knowing the platform's communities (see FEATURES below);
  * labels: hidden or not under the platform's detector, for R detector seeds (soft label).

Two information modes for the AGENT itself:
  known : the agent's action sets use the platform's community C_i (as in training);
  proxy : the agent only knows a local community estimated by the attacker
          (2-hop personalised PageRank + conductance sweep, detector_free_study.local_ego_community).
Labels always use the platform's C_i.

Output: analysis/output/stopper_data/<ds>_<alg>.npz (+ .json with feature names and meta).
"""

import argparse
import json
import math
import random
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.environment.base import ADD, REMOVE
from experiments.framework_study import make_env, load_agent, dice_hidden, detect, TRAIN_CELL
from experiments.detector_free_study import local_ego_community

OUT_DIR = ROOT / "analysis" / "output" / "stopper_data"
STOCHASTIC = {"louvain", "infomap", "label_propagation"}

FEATURES = [
    # progress and budget
    "t_over_d", "he_if_hidden", "cuts_over_d", "adds_over_d", "inv_d", "log_d", "t",
    # neighbourhood change
    "orig_share_now", "jaccard_orig", "add_ratio",
    # triangles and clustering around u
    "tri_frac_now", "tri_drop", "clust_now", "add_cohesion",
    # attacker's own local community estimate P (computed once on the unedited graph)
    "share_in_P", "kept_P_edges", "share_in_P_drop", "Pnow_dice", "Pnow_hidden",
    # attacker's own surrogate partition (one Louvain run on the unedited graph)
    "sur_share_own", "sur_dq_margin", "sur_moved", "sur_n_comms", "sur_entropy", "sur_max_other",
    # agent
    "critic_v",
    # attacker's own run of each standard algorithm on the edited graph (fixed seed), Dice with
    # its own run on the unedited graph; the platform's algorithm is dropped when held out
    "own_greedy", "own_louvain", "own_walktrap", "own_infomap", "own_label_propagation",
    "own_greedy_hid", "own_louvain_hid", "own_walktrap_hid", "own_infomap_hid", "own_label_propagation_hid",
]
OWN_ALGS = ["greedy", "louvain", "walktrap", "infomap", "label_propagation"]


def tri_stats(g, u, nbrs):
    nb = list(nbrs)
    supp, tri = 0, 0
    for i, vi in enumerate(nb):
        hc = False
        for j, vj in enumerate(nb):
            if i != j and g.are_connected(vi, vj):
                hc = True
                if j > i:
                    tri += 1
        supp += hc
    d = max(1, len(nb))
    return supp / d, 2.0 * tri / max(1, d * (d - 1))


def cohesion(g, u, added):
    if len(added) < 2:
        return 0.5 if added else 0.0
    pairs = conn = 0
    for i in range(len(added)):
        ni = set(g.neighbors(added[i])) - {u}
        for j in range(i + 1, len(added)):
            pairs += 1
            if g.are_connected(added[i], added[j]) or ni & (set(g.neighbors(added[j])) - {u}):
                conn += 1
    return conn / pairs


def dice(a, b):
    a, b = set(a), set(b)
    if not a or not b:
        return 0.0
    return 2.0 * len(a & b) / (len(a) + len(b))


class Surrogate:
    """Attacker's own partition of the unedited graph; local-move margin of u under it."""

    def __init__(self, g0, seed):
        random.seed(seed)
        self.memb = g0.community_multilevel().membership
        self.vol = defaultdict(float)
        for v, dv in enumerate(g0.degree()):
            self.vol[self.memb[v]] += dv
        self.m0 = g0.ecount()

    def feats(self, u, nbrs_now, edits, own0):
        vol = defaultdict(float)
        m = self.m0
        for op, v in edits:
            c = self.memb[v]
            vol[c] += 1 if op == "ADD" else -1
            m += 1 if op == "ADD" else -1
        ku = max(1, len(nbrs_now))
        cnt = Counter(self.memb[v] for v in nbrs_now)
        gains = {}
        for c, kc in cnt.items():
            tot = self.vol[c] + vol[c] - (ku if c == own0 else 0)
            gains[c] = (kc - tot * ku / (2.0 * m)) / ku
        own = gains.get(own0, 0.0)
        others = [gv for c, gv in gains.items() if c != own0]
        best_other = max(others + [0.0])
        p = np.array(list(cnt.values()), dtype=float) / ku
        ent = float(-(p * np.log(p)).sum()) if len(p) else 0.0
        max_other = max([kc for c, kc in cnt.items() if c != own0] + [0]) / ku
        return [cnt.get(own0, 0) / ku, best_other - own, float(best_other > own), len(cnt) / ku, ent, max_other]


class OwnDetectors:
    """The attacker's own copies of standard algorithms (not the platform's runs)."""

    def __init__(self, g0):
        from src.community_algs.detection_algs import CommunityDetectionAlgorithm
        self.dets = {a: CommunityDetectionAlgorithm(a) for a in OWN_ALGS}
        self.part0 = {a: detect(self.dets[a], g0, 424242) for a in OWN_ALGS}
        self.comm0 = {a: {v: c for c in self.part0[a] for v in c} for a in OWN_ALGS}

    def feats(self, g, u, t):
        if t == 0:
            return [1.0] * 5 + [0.0] * 5
        sims = []
        for a in OWN_ALGS:
            part = detect(self.dets[a], g, 424242)
            new = next((c for c in part if u in c), [])
            sims.append(dice(set(self.comm0[a].get(u, [])) - {u}, set(new) - {u}))
        return sims + [float(x <= 0.5) for x in sims]


def rollout_with_features(tr, env, u, proxy, sur, cap, own):
    g0 = env.original_graph
    if proxy is not None:
        env.change_target_node(node=u, community=proxy)
    else:
        tr._set_task(u)
    env.reset()
    orig = set(g0.neighbors(u))
    d = len(orig)
    P = set(local_ego_community(g0, u)) - {u}
    P_edges0 = orig & P
    share_P0 = len(P_edges0) / max(1, d)
    tri0, _ = tri_stats(g0, u, orig)
    own0 = sur.memb[u]
    edits, added = [], []
    rows = []

    def row(t):
        g = env.graph
        now = set(g.neighbors(u))
        dn = max(1, len(now))
        cuts = len(orig - now)
        adds = len(now - orig)
        tri, cl = tri_stats(g, u, now)
        if t == 0:
            pnow_d = 1.0
        else:
            Pn = set(local_ego_community(g, u)) - {u}
            pnow_d = dice(P, Pn)
        with torch.no_grad():
            x, ei = env.pyg_data.x, env.pyg_data.edge_index
            h = tr.policy.encoder(x, ei)
            ctx = env.episode_context.to(h.device)
            v = float(tr.policy.critic(torch.cat([h[u], h.mean(0), ctx], 0)).squeeze().item())
        share_P = len(now & P) / dn
        f = [t / d, max(0.0, 1 - t / d), cuts / d, adds / d, 1 / d, math.log1p(d), t,
             len(now & orig) / dn, len(now & orig) / max(1, len(now | orig)), adds / max(1, len(now & orig) + adds),
             tri, max(0.0, tri0 - tri), cl, cohesion(g, u, added),
             share_P, len(now & P_edges0) / max(1, len(P_edges0)), max(0.0, share_P0 - share_P), pnow_d, float(pnow_d <= 0.5)]
        f += sur.feats(u, now, edits, own0)
        f.append(max(-1.0, min(1.5, v)))
        f += own.feats(g, u, t)
        return f

    rows.append(row(0))
    tmax = min(cap, max(1, d - 1))
    for t in range(1, tmax + 1):
        with torch.no_grad():
            sel = tr._select(greedy=True)
        if sel is None:
            break
        consumed, a_type = env.apply_action(sel["node"])
        if consumed == 0:
            break
        vtx = int(sel["node"])
        if a_type == REMOVE:
            edits.append(("REM", vtx))
        else:
            edits.append(("ADD", vtx))
            added.append(vtx)
        env.update_graph_info()
        rows.append(row(t))
    return edits, rows


def labels_for(det, g0, u, comm, edits, R):
    g = g0.copy()
    out = []
    for t in range(0, len(edits) + 1):
        if t > 0:
            op, v = edits[t - 1]
            if op == "ADD":
                if not g.are_connected(u, v):
                    g.add_edge(u, v)
            else:
                eid = g.get_eid(u, v, error=False)
                if eid >= 0:
                    g.delete_edges(eid)
        out.append([int(dice_hidden(detect(det, g, 1_000_003 * r + 10_007 * u + t), u, comm)) for r in range(R)])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ds", required=True)
    ap.add_argument("--alg", required=True)
    ap.add_argument("--max-nodes", type=int, default=400)
    ap.add_argument("--R", type=int, default=5)
    ap.add_argument("--cap", type=int, default=40)
    ap.add_argument("--agent-seeds", nargs="+", type=int, default=[0, 1, 2])
    ap.add_argument("--reward", default="rwhek")
    ap.add_argument("--modes", nargs="+", default=["known", "proxy"])
    ap.add_argument("--seed", type=int, default=42)
    a = ap.parse_args()
    t0 = time.time()
    R = a.R if a.alg in STOCHASTIC else 1
    random.seed(a.seed)
    env = make_env(a.ds, a.alg)
    det, g0 = env.detection, env.original_graph
    sur = Surrogate(g0, seed=12345)
    own = OwnDetectors(g0)
    eligible = [u for u in sorted(env.node_community)
                if len(set(g0.neighbors(u)) & (set(env.node_community[u]) - {u})) > 0 and g0.degree(u) >= 2]
    targets = sorted(random.Random(a.seed).sample(eligible, min(a.max_nodes, len(eligible))))
    train_alg = TRAIN_CELL[a.ds].get(a.alg, "greedy")
    proxies = {u: local_ego_community(g0, u) for u in targets}

    cols = defaultdict(list)
    n_traj = 0
    for s in a.agent_seeds:
        ck = ROOT / "logs" / "gated_ppo" / a.ds / train_alg / f"seed_{s}_{a.reward}" / "best.pth"
        if not ck.exists():
            print(f"missing {ck}", flush=True)
            continue
        tr = load_agent(env, ck)
        for mode in a.modes:
            for u in targets:
                comm = list(env.node_community[u])
                edits, rows = rollout_with_features(tr, env, u, proxies[u] if mode == "proxy" else None, sur, a.cap, own)
                lab = labels_for(det, g0, u, comm, edits, R)
                n_traj += 1
                for t, (f, l) in enumerate(zip(rows, lab)):
                    cols["X"].append(f)
                    cols["y"].append(l + [l[0]] * (5 - len(l)) if len(l) < 5 else l[:5])
                    cols["u"].append(u); cols["t"].append(t); cols["d"].append(g0.degree(u))
                    cols["seed"].append(s); cols["mode"].append(0 if mode == "known" else 1)
                    cols["traj"].append(n_traj)
            print(f"  agent s{s} {mode} done {time.time()-t0:.0f}s", flush=True)
        del tr

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUT_DIR / f"{a.ds}_{a.alg}"
    np.savez_compressed(str(out) + ".npz", **{k: np.array(v, dtype=np.float32 if k == "X" else np.int32) for k, v in cols.items()})
    (out.with_suffix(".json")).write_text(json.dumps({"ds": a.ds, "alg": a.alg, "R": R, "features": FEATURES,
                                                      "train_alg": train_alg, "reward": a.reward, "n_targets": len(targets),
                                                      "seconds": time.time() - t0}))
    print(f"saved {out.name} rows={len(cols['t'])} ({time.time()-t0:.0f}s)", flush=True)


if __name__ == "__main__":
    main()
