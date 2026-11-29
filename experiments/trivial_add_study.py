"""
Evaluate ADD-Only Trivial Baselines vs REMOVE-Only Trivial vs Restricted Random vs Our Agent
across Modularity (`greedy`, `louvain`) AND Non-Modularity (`walktrap`, `infomap`, `label_propagation`)
detectors on `kar`, `words`, `polb`, `football`, `vote`, and `pow`.

Baselines compared on the exact same targets and unbounded horizon (T(u) = max(10, 2*deg(u))):
  1. Trivial-Remove  : Cut u's internal edges to C_i one by one (fixed order).
  2. Trivial-Add-Rand: Add edges from u to random outside nodes (V \ C_i) one by one.
  3. Trivial-Add-Deg : Add edges from u to highest-degree outside nodes (V \ C_i) one by one.
  4. Trivial-Add-HubC: Pick the external community C_j most connected to u/C_i (Quotient G_C),
                       and add edges from u to the highest-degree nodes inside C_j!
  5. Random (Valid)  : Uniform random over valid actions (ADD outside U REMOVE inside).
  6. Ours (Agent)    : Trained GATv2 policy (or transferred from vote/greedy).

Outputs:
  outputs/analysis/trivial_add_study.json
  outputs/analysis/trivial_add_study.md
"""

import json
import math
import random
import sys
from collections import defaultdict
from pathlib import Path

import igraph as ig
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.community_algs.detection_algs import CommunityDetectionAlgorithm
from src.environment.base import load_graph

OUT_JSON = ROOT / "outputs" / "analysis" / "trivial_add_study.json"
OUT_MD = ROOT / "outputs" / "analysis" / "trivial_add_study.md"


def detect_communities(det: CommunityDetectionAlgorithm, g: ig.Graph):
    alg = det.alg_name
    if alg == "louvain":
        cl = g.community_multilevel()
    elif alg == "greedy":
        cl = g.community_fastgreedy().as_clustering()
    elif alg == "walktrap":
        cl = g.community_walktrap().as_clustering()
    elif alg == "label_propagation":
        cl = g.community_label_propagation()
    elif alg == "infomap":
        cl = g.community_infomap()
    else:
        return det.compute_community(g).communities
    return [list(c) for c in cl]


def is_hidden(comms, u: int, orig_comm: list, tau: float = 0.5) -> bool:
    new_comm = next((c for c in comms if u in c), [])
    a = set(orig_comm) - {u}
    b = set(new_comm) - {u}
    if not a or not b:
        return True
    sim = 2.0 * len(a & b) / (len(a) + len(b))
    return sim <= tau


def rank_quotient_targets(g: ig.Graph, u: int, orig_comm: list, all_comms: list,
                          node_to_cid: dict, degs: list) -> list:
    """Order outside nodes by concentrating on the top Quotient-Graph community C_j first,
    ordered by degree inside C_j."""
    c_i_set = set(orig_comm)
    u_nbrs = set(g.neighbors(u))
    e_u = defaultdict(int)
    for v in u_nbrs:
        if v not in c_i_set:
            cid = node_to_cid.get(v, -1)
            if cid >= 0:
                e_u[cid] += 1
    e_ci = defaultdict(int)
    for v in orig_comm:
        for w in g.neighbors(v):
            if w not in c_i_set:
                cid = node_to_cid.get(w, -1)
                if cid >= 0:
                    e_ci[cid] += 1

    scored_comms = []
    for cid, comm in enumerate(all_comms):
        if u in comm or len(comm) == 0:
            continue
        sz = len(comm)
        sc = 3.0 * e_u[cid] + 1.0 * e_ci[cid] / math.sqrt(max(1, sz)) + 0.05 * math.log1p(sz)
        scored_comms.append((sc, cid))
    scored_comms.sort(reverse=True)

    ordered = []
    for _, cid in scored_comms:
        nodes_c = [v for v in all_comms[cid] if v not in c_i_set and v not in u_nbrs and v != u]
        nodes_c.sort(key=lambda v: degs[v], reverse=True)
        ordered.extend(nodes_c)
    return ordered


def run_sequence(g_orig: ig.Graph, det: CommunityDetectionAlgorithm, u: int,
                 orig_comm: list, edits: list, max_steps: int, tau: float = 0.5,
                 budget_b1: int = 6):
    """Apply edits (list of ('ADD', v) or ('REM', v)) up to max_steps, checking detector each step."""
    g = g_orig.copy()
    orig_nbrs = set(g_orig.neighbors(u))
    orig_intra = orig_nbrs & (set(orig_comm) - {u})
    deg0 = max(1, len(orig_nbrs))
    idg0 = max(1, len(orig_intra))

    cuts = 0
    for step_idx, (op, v) in enumerate(edits[:max_steps], 1):
        if op == "ADD":
            if not g.are_connected(u, v):
                g.add_edge(u, v)
        else:
            eid = g.get_eid(u, v, error=False)
            if eid >= 0:
                g.delete_edges(eid)
                if v in orig_intra:
                    cuts += 1

        comms = detect_communities(det, g)
        if is_hidden(comms, u, orig_comm, tau):
            k_u = max(0.0, 1.0 - cuts / idg0)
            he_u = max(0.0, 1.0 - step_idx / deg0)
            sr_b1 = 1 if step_idx <= budget_b1 else 0
            return {
                "sr_unb": 1,
                "sr_b1": sr_b1,
                "sr_k_b1": float(sr_b1 * k_u),
                "he": float(he_u),
                "k": float(k_u),
                "he_k": float(he_u * k_u),
                "cost": int(step_idx),
            }

    k_u = max(0.0, 1.0 - cuts / idg0)
    return {
        "sr_unb": 0,
        "sr_b1": 0,
        "sr_k_b1": 0.0,
        "he": 0.0,
        "k": float(k_u),
        "he_k": 0.0,
        "cost": int(min(len(edits), max_steps)),
    }


def main():
    import argparse
    global OUT_JSON, OUT_MD
    ap = argparse.ArgumentParser()
    ap.add_argument("--datasets", nargs="+", default=["kar", "words", "polb", "football", "vote"])
    ap.add_argument("--algs", nargs="+", default=["greedy", "louvain", "walktrap", "infomap", "label_propagation"])
    ap.add_argument("--max-nodes", type=int, default=80)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--out-suffix", default="")
    a = ap.parse_args()
    datasets, algs, max_nodes, seed = a.datasets, a.algs, a.max_nodes, a.seed
    if a.out_suffix:
        OUT_JSON = OUT_JSON.with_name(f"trivial_add_study_{a.out_suffix}.json")
        OUT_MD = OUT_MD.with_name(f"trivial_add_study_{a.out_suffix}.md")

    out_data = {}
    md = [
        "# Trivial-Remove vs. Trivial-Add Baselines (`Trivial-Add-Rand`, `Trivial-Add-Deg`, `Trivial-Add-HubComm`)",
        "",
        "Testing the Sapienza suggestion: what happens if a non-learning baseline **ONLY ADDS** external edges",
        "(randomly, to global hubs, or concentrated into the single closest external community `C_j`) instead of",
        "cutting internal ties (`Trivial-Remove`)?",
        "",
    ]

    for ds in datasets:
        g_nx = load_graph(str(ROOT / "dataset" / "data" / f"{ds}.gml"))
        g = ig.Graph.from_networkx(g_nx)
        if not g.es or "weight" not in g.edge_attributes():
            g.es["weight"] = 1.0
        degs = g.degree()
        budget_b1 = max(1, int(2.0 * g.ecount() / g.vcount()))

        for alg in algs:
            random.seed(seed)
            det = CommunityDetectionAlgorithm(alg)
            all_comms = detect_communities(det, g)
            node_to_cid = {u: cid for cid, comm in enumerate(all_comms) for u in comm}
            node_comm = {u: comm for comm in all_comms for u in comm}

            eligible = [
                u for u in range(g.vcount())
                if len(set(g.neighbors(u)) & (set(node_comm.get(u, [])) - {u})) > 0
                and len(node_comm.get(u, [])) > 1
            ]
            rng = random.Random(seed)
            targets = sorted(rng.sample(eligible, min(max_nodes, len(eligible))))

            methods = ["triv_rem", "triv_add_rand", "triv_add_deg", "triv_add_hubc", "rand_mix"]
            recs = {m: [] for m in methods}

            for u in targets:
                c_i = node_comm[u]
                c_i_set = set(c_i)
                u_nbrs = set(g.neighbors(u))
                intra_nbrs = sorted(u_nbrs & (c_i_set - {u}))
                outside_cands = sorted(set(range(g.vcount())) - c_i_set - u_nbrs - {u})
                max_steps = min(60, max(10, 2 * degs[u]))

                # 1. Trivial-Remove
                edits_rem = [("REM", v) for v in intra_nbrs]
                random.seed(seed + u)
                recs["triv_rem"].append(run_sequence(g, det, u, c_i, edits_rem, max_steps, 0.5, budget_b1))

                # 2. Trivial-Add-Rand
                r_out = list(outside_cands)
                random.Random(seed + u).shuffle(r_out)
                edits_add_rand = [("ADD", v) for v in r_out[:max_steps]]
                random.seed(seed + u)
                recs["triv_add_rand"].append(run_sequence(g, det, u, c_i, edits_add_rand, max_steps, 0.5, budget_b1))

                # 3. Trivial-Add-Deg (highest degree outside nodes)
                deg_out = sorted(outside_cands, key=lambda v: (degs[v], -v), reverse=True)
                edits_add_deg = [("ADD", v) for v in deg_out[:max_steps]]
                random.seed(seed + u)
                recs["triv_add_deg"].append(run_sequence(g, det, u, c_i, edits_add_deg, max_steps, 0.5, budget_b1))

                # 4. Trivial-Add-HubComm (concentrate additions into top Quotient community C_j)
                hubc_out = rank_quotient_targets(g, u, c_i, all_comms, node_to_cid, degs)
                edits_add_hubc = [("ADD", v) for v in hubc_out[:max_steps]]
                random.seed(seed + u)
                recs["triv_add_hubc"].append(run_sequence(g, det, u, c_i, edits_add_hubc, max_steps, 0.5, budget_b1))

                # 5. Restricted Random (mix of ADD outside and REM inside)
                pool_mix = [("REM", v) for v in intra_nbrs] + [("ADD", v) for v in outside_cands]
                random.Random(seed + u).shuffle(pool_mix)
                edits_mix = pool_mix[:max_steps]
                random.seed(seed + u)
                recs["rand_mix"].append(run_sequence(g, det, u, c_i, edits_mix, max_steps, 0.5, budget_b1))

            key = f"{ds}/{alg}"
            out_data[key] = {"targets": [int(t) for t in targets], "episodes": {m: recs[m] for m in methods}}
            print(f"=== {key} (B={budget_b1}, n={len(targets)}) ===")
            md.append(f"## `{ds}` / `{alg}` ($\beta=1$ budget = {budget_b1} edits, n = {len(targets)})")
            md.append("")
            md.append("| Baseline | SR ($\beta=1$) ↑ | SR_k ($\beta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |")
            md.append("|---|---:|---:|---:|---:|---:|---:|---:|")

            labels = {
                "triv_rem": "`Trivial-Remove` (Cut C_i)",
                "triv_add_rand": "`Trivial-Add-Rand` (Add random)",
                "triv_add_deg": "`Trivial-Add-Deg` (Add global hubs)",
                "triv_add_hubc": "`Trivial-Add-HubComm` (Add 1 comm C_j)",
                "rand_mix": "`Random-Mix` (Valid ADD+REM)",
            }
            for m in methods:
                r = recs[m]
                s = {k: float(np.mean([x[k] for x in r])) for k in r[0]}
                out_data[key][m] = s
                print(
                    f"  {m:15s} | SR(B)={s['sr_b1']:.3f} SR_k(B)={s['sr_k_b1']:.3f} | "
                    f"Cov={s['sr_unb']:.3f} HE={s['he']:.3f} k={s['k']:.3f} HE_k={s['he_k']:.3f} | cost={s['cost']:.2f}"
                )
                md.append(
                    f"| {labels[m]} | {s['sr_b1']:.3f} | **{s['sr_k_b1']:.3f}** | {s['sr_unb']:.3f} "
                    f"| {s['he']:.3f} | {s['k']:.3f} | **{s['he_k']:.3f}** | {s['cost']:.2f} |"
                )
            md.append("")

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(out_data, indent=2))
    OUT_MD.write_text("\n".join(md) + "\n")
    print(f"Saved -> {OUT_JSON.relative_to(ROOT)} and {OUT_MD.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
