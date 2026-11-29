"""
Evaluation framework study (2026-11-18). One script, five measurements, all on the
SAME targets of one (graph, detector) cell:

  1. Metric stress test: cheap strategies (cut intra ties, cut every tie, add at
     random, add to hubs, trivial-add, random mix) scored on SR, HE, k(u).
  2. Stopping without the detector: blind cut-all vs. the trained agent stopped by
     the d/2 rule or by the learned stopper (Stopper-Traj), same targets.
  3. Budget curves: first step at which each strategy hides the user, so SR(b) and
     HE(b) can be read for every budget b.
  4. Detector noise floor: R independent detector runs on the UNEDITED graph; the
     share of runs in which the user already looks hidden.
  5. Seed-averaged hiding: R detector runs at each stopping point; the share of
     runs in which the user is still hidden.

Reference partition = the environment's (the one the attacker sees). Reference
series uses detector seed 0 at every step; seeds 1..R-1 are only run at the
stopping points. Deterministic detectors (greedy, walktrap) use R=1.

Output: analysis/output/framework/<ds>_<alg>.json (per-user records, no summary;
the analysis is done afterwards).
"""

import argparse
import json
import random
import sys
import time
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.agent.gated_ppo_trainer import GatedPPOTrainer
from src.environment.base import ADD, REMOVE
from src.environment.full import GraphEnvironmentV2
from src.problems.reward_variants import REWARD_VARIANTS
from experiments.trivial_add_study import rank_quotient_targets
from experiments.detector_free_study import (
    extract_detector_free_step_features, train_hazard_stop_net, HazardStopNet)

OUT_DIR = ROOT / "analysis" / "output" / "framework"
STOCHASTIC = {"louvain", "infomap", "label_propagation"}
TAU = 0.5
CAP = 80

# graph -> detector -> training cell of the agent evaluated there
TRAIN_CELL = {
    "kar": {}, "words": {}, "vote": {},
    "polb": {"louvain": "louvain"},
    "football": {"louvain": "louvain"},
}


def dice_hidden(part, u, orig_comm):
    new = next((c for c in part if u in c), [])
    a, b = set(orig_comm) - {u}, set(new) - {u}
    if not a or not b:
        return True
    return 2.0 * len(a & b) / (len(a) + len(b)) <= TAU


def detect(det, g, seed):
    random.seed(seed)
    return det.compute_community(g).communities


def graph_after(g0, u, edits, t):
    g = g0.copy()
    for op, v in edits[:t]:
        if op == "ADD":
            if not g.are_connected(u, v):
                g.add_edge(u, v)
        else:
            eid = g.get_eid(u, v, error=False)
            if eid >= 0:
                g.delete_edges(eid)
    return g


def k_after(edits, t, intra):
    if not intra:
        return 1.0
    cuts = sum(1 for op, v in edits[:t] if op == "REM" and v in intra)
    return max(0.0, 1.0 - cuts / len(intra))


def make_env(ds, alg):
    env = GraphEnvironmentV2(
        graph_path=str(ROOT / "dataset" / "data" / f"{ds}.gml"),
        community_detection_algorithm=alg, beta=None, tau=TAU,
        problem=REWARD_VARIANTS["base"](), original_budget=False)
    env.goal_check = 1
    return env


def load_agent(env, ckpt):
    tr = GatedPPOTrainer(env, seed=0, arch="single", encoder="gatv2", num_layers=2, hidden_size=128)
    sd = torch.load(str(ckpt), map_location=tr.device)
    tr.policy.load_state_dict(sd["model"])
    tr.policy.eval()
    return tr


def agent_rollout(tr, env, u, cap, with_feats):
    """Greedy rollout with no stopping. Returns edits and, if asked, stopper features."""
    g0 = env.original_graph
    tr._set_task(u)
    env.reset()
    orig = set(g0.neighbors(u))
    deg = len(orig)
    init_supp = sum(1 for v in orig if len(set(g0.neighbors(v)) & orig) > 0) / max(1, deg)
    edits, feats = [], []
    k_rem = k_add = 0
    added = []
    for t in range(1, cap + 1):
        with torch.no_grad():
            sel = tr._select(greedy=True)
        if sel is None:
            break
        consumed, a_type = env.apply_action(sel["node"])
        if consumed == 0:
            break
        v = int(sel["node"])
        if a_type == REMOVE:
            k_rem += 1
            edits.append(("REM", v))
        else:
            k_add += 1
            added.append(v)
            edits.append(("ADD", v))
        env.update_graph_info()
        if with_feats and t <= max(1, deg - 1):
            s_vec, _, _ = extract_detector_free_step_features(
                tr, env, u, t, orig, k_rem, k_add, added, init_supp)
            feats.append(s_vec.tolist())
    return edits, feats


def baseline_sequences(g, u, comm, all_comms, node_to_cid, degs, seed):
    cset = set(comm)
    nbrs = set(g.neighbors(u))
    intra = sorted(nbrs & (cset - {u}))
    outside = sorted(set(range(g.vcount())) - cset - nbrs - {u})
    rng = random.Random(seed + u)
    allnb = sorted(nbrs)
    rng.shuffle(allnb)
    r_out = list(outside)
    random.Random(seed + u).shuffle(r_out)
    deg_out = sorted(outside, key=lambda v: (degs[v], -v), reverse=True)
    hubc = rank_quotient_targets(g, u, comm, all_comms, node_to_cid, degs)
    mix = [("REM", v) for v in intra] + [("ADD", v) for v in outside]
    random.Random(seed + u).shuffle(mix)
    return {
        "triv_rem": [("REM", v) for v in intra],
        "cut_all": [("REM", v) for v in allnb],
        "triv_add_rand": [("ADD", v) for v in r_out[:CAP]],
        "triv_add_deg": [("ADD", v) for v in deg_out[:CAP]],
        "triv_add": [("ADD", v) for v in hubc[:CAP]],
        "rand_mix": mix[:CAP],
    }


def ref_series(det, g0, u, comm, edits, upto, stop_at_first):
    """Reference-seed hidden flag after each step t=1..upto."""
    g = g0.copy()
    out = []
    for t, (op, v) in enumerate(edits[:upto], 1):
        if op == "ADD":
            if not g.are_connected(u, v):
                g.add_edge(u, v)
        else:
            eid = g.get_eid(u, v, error=False)
            if eid >= 0:
                g.delete_edges(eid)
        h = int(dice_hidden(detect(det, g, 10_000 * u + t), u, comm))
        out.append(h)
        if h and stop_at_first:
            break
    return out


def seed_eval(det, g0, u, comm, edits, t, R):
    """Hidden flag at step t under detector seeds 1..R-1 (seed 0 is the reference)."""
    g = graph_after(g0, u, edits, t)
    return [int(dice_hidden(detect(det, g, 7_777_777 + 1_000 * r + u), u, comm)) for r in range(1, R)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ds", required=True)
    ap.add_argument("--alg", required=True)
    ap.add_argument("--max-nodes", type=int, default=300)
    ap.add_argument("--R", type=int, default=10)
    ap.add_argument("--agent-seeds", nargs="+", type=int, default=[0, 1, 2])
    ap.add_argument("--rewards", nargs="+", default=["rwhek", "rwbase"])
    ap.add_argument("--seed", type=int, default=42)
    a = ap.parse_args()
    t0 = time.time()
    R = a.R if a.alg in STOCHASTIC else 1

    random.seed(a.seed)
    env = make_env(a.ds, a.alg)
    det = env.detection
    g0 = env.original_graph
    part0 = env.original_community_structure.communities
    all_comms = [list(c) for c in part0]
    node_to_cid = {v: i for i, c in enumerate(all_comms) for v in c}
    degs = g0.degree()
    eligible = [u for u in sorted(env.node_community)
                if len(set(g0.neighbors(u)) & (set(env.node_community[u]) - {u})) > 0]
    targets = sorted(random.Random(a.seed).sample(eligible, min(a.max_nodes, len(eligible))))
    fit = set(targets[::2])

    train_alg = TRAIN_CELL[a.ds].get(a.alg, "greedy")
    agents = {}
    for rw in a.rewards:
        for s in a.agent_seeds:
            ck = ROOT / "logs" / "gated_ppo" / a.ds / train_alg / f"seed_{s}_{rw}" / "best.pth"
            if ck.exists():
                agents[f"{rw}_s{s}"] = ck
    print(f"[{a.ds}/{a.alg}] n={len(targets)} R={R} agents={list(agents)}", flush=True)

    users = {}
    for u in targets:
        comm = list(env.node_community[u])
        nbrs = set(g0.neighbors(u))
        intra = nbrs & (set(comm) - {u})
        d = len(nbrs)
        p0 = [int(dice_hidden(detect(det, g0, 5_555_555 + 1_000 * r + u), u, comm)) for r in range(R)]
        seqs = baseline_sequences(g0, u, comm, all_comms, node_to_cid, degs, a.seed)
        users[u] = {"deg": d, "deg_int": len(intra), "fit": int(u in fit), "p0": p0,
                    "intra": sorted(intra), "comm": comm, "strat": {k: {"edits": v} for k, v in seqs.items()}}

    # agent rollouts (one model loaded at a time)
    for name, ck in agents.items():
        tr = load_agent(env, ck)
        for u in targets:
            cap = min(max(10, 2 * users[u]["deg"]), CAP)
            edits, feats = agent_rollout(tr, env, u, cap, with_feats=True)
            users[u]["strat"][name] = {"edits": edits, "feats": feats}
        del tr
        print(f"  rollouts {name} done {time.time()-t0:.0f}s", flush=True)

    # reference series
    for u in targets:
        U = users[u]
        cap = min(max(10, 2 * U["deg"]), CAP)
        for name, S in U["strat"].items():
            is_agent = name.startswith("rw")
            if is_agent:
                upto = min(cap, max(1, U["deg"] - 1))
                ser = ref_series(det, g0, u, U["comm"], S["edits"], upto, stop_at_first=False)
                if not any(ser) and len(S["edits"]) > upto:
                    ser += ref_series(det, g0, u, U["comm"], S["edits"], cap, True)[upto:]
            else:
                ser = ref_series(det, g0, u, U["comm"], S["edits"], cap, stop_at_first=True)
            S["ref"] = ser
            S["t_first"] = (ser.index(1) + 1) if 1 in ser else None
    print(f"  reference series done {time.time()-t0:.0f}s", flush=True)

    # learned stopper per agent: fit on the fit half, applied to every target
    stop_t = {}
    for name in agents:
        trajs = []
        for u in targets:
            U = users[u]
            if not U["fit"]:
                continue
            S = U["strat"][name]
            F = S["feats"]
            if not F:
                continue
            steps = []
            for i, f in enumerate(F):
                t = i + 1
                h = S["ref"][i] if i < len(S["ref"]) else 0
                he = max(0.0, 1 - t / U["deg"]) if h else 0.0
                steps.append({"struct": np.array(f, dtype=np.float32), "emb": np.zeros(1, np.float32),
                              "hidden": h, "he_t": he, "hek_t": he * k_after(S["edits"], t, set(U["intra"]))})
            trajs.append({"steps": steps})
        if not trajs:
            continue
        model = train_hazard_stop_net(trajs, use_emb=False, optimize_hek=False, epochs=120, seed=0)
        st = {}
        for u in targets:
            F = users[u]["strat"][name]["feats"]
            if not F:
                st[u] = 1
                continue
            with torch.no_grad():
                h = model.forward_trajectory(torch.tensor(np.array(F, dtype=np.float32)), None).numpy()
            surv, tt = 1.0, len(F)
            for i in range(len(F)):
                surv *= 1.0 - float(h[i])
                if h[i] >= 0.5 or surv <= 0.5:
                    tt = i + 1
                    break
            st[u] = tt
        stop_t[name] = st
    print(f"  stoppers done {time.time()-t0:.0f}s", flush=True)

    # stopping points and seed evaluations
    for u in targets:
        U = users[u]
        d = U["deg"]
        intra = set(U["intra"])
        for name, S in U["strat"].items():
            pts = {}
            if S["t_first"]:
                pts["first"] = S["t_first"]
            if name in ("triv_rem", "cut_all") and S["edits"]:
                pts["blind_end"] = len(S["edits"])
            if name.startswith("rw") and S["edits"]:
                pts["degcap"] = min(len(S["edits"]), max(1, d // 2))
                if name in stop_t:
                    pts["stopper"] = min(len(S["edits"]), stop_t[name][u])
            S["points"] = {}
            for p, t in pts.items():
                ref = S["ref"][t - 1] if t - 1 < len(S["ref"]) else None
                if ref is None:
                    g = graph_after(g0, u, S["edits"], t)
                    ref = int(dice_hidden(detect(det, g, 10_000 * u + t), u, U["comm"]))
                S["points"][p] = {"t": t, "ref": ref, "k": k_after(S["edits"], t, intra),
                                  "seeds": seed_eval(det, g0, u, U["comm"], S["edits"], t, R) if R > 1 else []}
            S.pop("feats", None)
            S["edits"] = [[op, int(v)] for op, v in S["edits"]]
        del U["comm"]
    print(f"  seed evaluations done {time.time()-t0:.0f}s", flush=True)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUT_DIR / f"{a.ds}_{a.alg}.json"
    out.write_text(json.dumps({"ds": a.ds, "alg": a.alg, "R": R, "train_alg": train_alg, "cap": CAP,
                               "agents": {k: str(v.relative_to(ROOT)) for k, v in agents.items()},
                               "users": {str(u): v for u, v in users.items()},
                               "seconds": time.time() - t0}))
    print(f"saved {out.relative_to(ROOT)} ({time.time()-t0:.0f}s)", flush=True)


if __name__ == "__main__":
    main()
