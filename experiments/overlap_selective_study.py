"""
Overlapping communities, round 1 (2026-11-19): selective hiding, no training.

Question. With an overlapping detector a user u belongs to several communities M(u). The
thesis studied hiding from one of them (C_i) or from all. A third, more realistic task is
SELECTIVE hiding: leave C_i while staying recognised in every other community of M(u).
Edges are shared between memberships (a neighbour can sit in C_i and in C_j), so a cut
that helps hide from C_i can cost the membership in C_j. This script measures that
tension with fixed edit sequences, so it needs no agent.

Per (graph, detector): cover statistics (share of nodes in >= 2 communities, nodes left
out), then for up to --users overlap nodes, a target C_i in M(u) and these sequences:
  cut_rand     cut u's ties into C_i in random order (the thesis trivial)
  cut_excl     cut ties to neighbours that are ONLY in C_i first, shared ones last
  cut_shared   shared neighbours first (worst case for retention)
  reinforce    add ties to the highest-degree non-neighbours of u's OTHER communities
  excl_reinf   alternate cut_excl and reinforce
  add_out      add ties to hubs of the best community u is not in (trivial-add)
After every edit the cover is recomputed (majority over R runs for stochastic detectors):
  hidden    max_{C' containing u} Dice(C_i - u, C' - u) <= tau
  retained  share of the other memberships C_j with max_{C' containing u} Dice(C_j - u, C' - u) > tau
Stopping at the first hidden step gives HE = (1 - t/d)^+; selective HE = HE * retained.

Output: analysis/output/overlap/<ds>_<alg>.json
"""
import argparse, json, random, sys, time, warnings
from collections import defaultdict
from pathlib import Path

import networkx as nx
import numpy as np

warnings.filterwarnings("ignore")
ROOT = Path(__file__).resolve().parent.parent
STOCH = {"demon", "slpa", "angel"}


def load(ds):
    g = nx.read_gml(str(ROOT / "dataset" / "data" / f"{ds}.gml"), label="id")
    g = nx.Graph(g); g.remove_edges_from(nx.selfloop_edges(g))
    return nx.convert_node_labels_to_integers(g)


def cover(g, alg, seed):
    from cdlib import algorithms as A
    random.seed(seed); np.random.seed(seed)
    if alg == "demon":
        c = A.demon(g, epsilon=0.5, min_com_size=3)
    elif alg == "slpa":
        c = A.slpa(g, t=21, r=0.1)
    elif alg == "kclique3":
        c = A.kclique(g, k=3)
    elif alg == "kclique4":
        c = A.kclique(g, k=4)
    elif alg == "angel":
        c = A.angel(g, threshold=0.25, min_community_size=3)
    return [set(x) for x in c.communities if len(x) >= 3]


def memberships(comms, u):
    return [c for c in comms if u in c]


def dice(a, b):
    return 2 * len(a & b) / (len(a) + len(b)) if (a or b) else 0.0


def best_sim(comms, u, ref):
    ref = ref - {u}
    return max([dice(ref, c - {u}) for c in comms if u in c] + [0.0])


def evaluate(g, alg, u, Ci, others, R, tau):
    runs = R if alg in STOCH else 1
    hid, ret = [], []
    for r in range(runs):
        comms = cover(g, alg, 1000 + r)
        hid.append(best_sim(comms, u, Ci) <= tau)
        ret.append(np.mean([best_sim(comms, u, Cj) > tau for Cj in others]) if others else 1.0)
    return int(np.mean(hid) > 0.5), float(np.mean(ret))


def sequences(g, comms, u, Ci, others, deg, rng):
    nb = set(g.neighbors(u))
    other_union = set().union(*others) if others else set()
    in_ci = [v for v in nb if v in Ci]
    excl = [v for v in in_ci if v not in other_union]
    shared = [v for v in in_ci if v in other_union]
    rng.shuffle(excl); rng.shuffle(shared)
    rand = in_ci[:]; rng.shuffle(rand)
    hubs_own = sorted([v for v in other_union - nb - Ci - {u}], key=lambda v: -deg[v])
    member = set().union(*memberships(comms, u))
    pull = defaultdict(int)
    for v in nb:
        for j, c in enumerate(comms):
            if v in c and u not in c:
                pull[j] += 1
    seqs = {"cut_rand": [("rem", v) for v in rand],
            "cut_excl": [("rem", v) for v in excl + shared],
            "cut_shared": [("rem", v) for v in shared + excl],
            "reinforce": [("add", v) for v in hubs_own]}
    mix, ce, rf = [], [("rem", v) for v in excl + shared], [("add", v) for v in hubs_own]
    for i in range(max(len(ce), len(rf))):
        if i < len(ce): mix.append(ce[i])
        if i < len(rf): mix.append(rf[i])
    seqs["excl_reinf"] = mix
    if pull:
        j = max(pull, key=pull.get)
        seqs["add_out"] = [("add", v) for v in sorted(comms[j] - nb - member - {u}, key=lambda v: -deg[v])]
    return seqs, len(excl), len(shared)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ds", required=True); ap.add_argument("--alg", required=True)
    ap.add_argument("--users", type=int, default=80)
    ap.add_argument("--R", type=int, default=3)
    ap.add_argument("--tau", type=float, default=0.5)
    ap.add_argument("--seed", type=int, default=42)
    a = ap.parse_args()
    t0 = time.time()
    g0 = load(a.ds)
    comms0 = cover(g0, a.alg, 0)
    n = g0.number_of_nodes()
    mcount = defaultdict(int)
    for c in comms0:
        for v in c:
            mcount[v] += 1
    stats = {"n": n, "m": g0.number_of_edges(), "n_comms": len(comms0),
             "share_overlap": sum(1 for v in range(n) if mcount[v] >= 2) / n,
             "share_uncovered": sum(1 for v in range(n) if mcount[v] == 0) / n,
             "mean_memberships_covered": float(np.mean([mcount[v] for v in range(n) if mcount[v] > 0])) if mcount else 0.0}
    if a.alg in STOCH:  # stability of the overlap status across runs
        alt = cover(g0, a.alg, 1)
        mc2 = defaultdict(int)
        for c in alt:
            for v in c:
                mc2[v] += 1
        stats["overlap_status_agreement"] = float(np.mean([(mcount[v] >= 2) == (mc2[v] >= 2) for v in range(n)]))
    deg = dict(g0.degree())
    rng = random.Random(a.seed)
    cand = [u for u in range(n) if mcount[u] >= 2]
    users = sorted(rng.sample(cand, min(a.users, len(cand))))
    recs = []
    for u in users:
        M = memberships(comms0, u)
        Ci = rng.choice(M)
        others = [c for c in M if c is not Ci and dice(c - {u}, Ci - {u}) <= a.tau]  # distinct memberships only
        d = deg[u]
        seqs, n_excl, n_shared = sequences(g0, comms0, u, Ci, others, deg, rng)
        h0, r0 = evaluate(g0, a.alg, u, Ci, others, a.R, a.tau)
        rec = {"u": u, "d": d, "n_memb": len(M), "n_others": len(others), "n_excl": n_excl, "n_shared": n_shared,
               "h0": h0, "r0": r0, "seqs": {}}
        for name, seq in seqs.items():
            g = g0.copy()
            steps = []
            for t, (op, v) in enumerate(seq[:d], start=1):
                if op == "rem":
                    g.remove_edge(u, v)
                else:
                    g.add_edge(u, v)
                h, r = evaluate(g, a.alg, u, Ci, others, a.R, a.tau)
                nb_now = set(g.neighbors(u))
                k_other = (np.mean([len(set(g0.neighbors(u)) & Cj & nb_now) / max(1, len(set(g0.neighbors(u)) & Cj))
                                    for Cj in others]) if others else 1.0)
                steps.append({"t": t, "h": h, "r": r, "k_other": float(k_other)})
                if h:
                    break
            rec["seqs"][name] = steps
        recs.append(rec)
    out = {"ds": a.ds, "alg": a.alg, "R": a.R, "tau": a.tau, "stats": stats, "n_users": len(users),
           "seconds": time.time() - t0, "records": recs}
    d = ROOT / "analysis" / "output" / "overlap"; d.mkdir(parents=True, exist_ok=True)
    (d / f"{a.ds}_{a.alg}.json").write_text(json.dumps(out))
    print(a.ds, a.alg, stats, "users", len(users), "s", round(time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
