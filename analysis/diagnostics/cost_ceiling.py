"""
The ACHIEVABLE ceiling of Hiding Efficiency, and how much of it the agent takes.

HE lives in [0, 1] but 1 is not reachable on any real graph, and reporting an
absolute HE against 1.0 is the same mistake as reporting a raw transfer score
against the destination: it measures the GRAPH, not the policy.

Two ceilings, both computed here:

  structural   c(u) >= 1 edit, always. So HE <= E[1 - 1/deg(u)] on the node pool,
               with no detection calls at all. On vote's validation pool that is
               0.598, not 1.0 — 23 % of eligible nodes have degree 1 and score
               HE = 0 for EVERY policy including the optimum.

  achievable   the minimum-cost search, truncated at `--max-cost` edits: every
               single edit is tried (all REMOVE candidates, plus a sample of ADD
               candidates), then the search is extended from the best surviving
               prefixes. It EXHIBITS a solution of cost c_min(u), so
               c_min(u) >= c_opt(u) — a beam can miss the optimum.

               Mind the direction: max(0, 1 - c/deg) DECREASES in c, so
               E[max(0, 1 - c_min/deg)] is a LOWER bound on the optimal policy's
               HE, not an upper one. It is a level that is demonstrably
               achievable (we have the edits), and the true optimum is bracketed
               between it and the structural bound above. That is still the
               useful comparison: below a demonstrably achievable level there is
               room, and the per-node comparison says where.

The headline the thesis wants is not "the agent scores 0.39" but

    captured = (HE_agent - HE_floor) / (HE_ceiling - HE_floor)

— the share of the reachable headroom the policy actually takes.

Usage
-----
    python analysis/diagnostics/cost_ceiling.py --dataset vote --alg greedy
    python analysis/diagnostics/cost_ceiling.py --dataset vote --alg greedy \
        --model outputs/training/gated_ppo/vote/greedy/seed_0/best.pth --max-cost 2
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import argparse
import json
import random
import time

import numpy as np
import torch

ROOT = Path(__file__).resolve().parents[2]

from src.environment.base import ADD, REMOVE                    # noqa: E402
from src.environment.full import GraphEnvironmentV2          # noqa: E402
from src.problems.crisp_hiding_v3 import CrispHidingProblemV3        # noqa: E402
from src.agent.gated_ppo_trainer import GatedPPOTrainer              # noqa: E402

OUT = ROOT / "outputs" / "analysis"


def _hidden(env, edits) -> bool:
    """One detection call: is the target hidden after applying `edits`?

    Same primitive as GatedPPOTrainer._hidden_after — the graph and the
    detector, never the observation, so a probe costs one detection.
    """
    g = env.original_graph.copy()
    u = env.node_target
    for a_type, v in edits:
        if a_type == REMOVE:
            eid = g.get_eid(u, v, error=False)
            if eid >= 0:
                g.delete_edges(eid)
        elif not g.are_connected(u, v):
            g.add_edge(u, v, weight=1.0)
    env.new_community_structure = env.detection.compute_community(g)
    goal, sim = env.problem.eval_goal(env)
    return bool(goal), float(sim)


def min_cost(env, node, max_cost: int, add_sample: int, rng, beam: int):
    """Exhaustive-then-beam search for the fewest edits that hide `node`.

    Depth 1 is exhaustive over REMOVE and a sample of ADD. Deeper levels keep
    the `beam` lowest-similarity prefixes and extend each the same way, so the
    result is an UPPER bound on the true minimum (a beam can miss the optimum);
    it is exactly the minimum whenever the optimum is found within the beam.

    Returns (cost or None, detections_used).
    """
    # reset(), not just change_target_node(): the ADD/REMOVE candidate supports
    # are rebuilt in reset() (GraphEnvironment.build_action_sets), so setting the
    # target alone leaves inside_set/outside_set describing the PREVIOUS target
    # and the search would explore the wrong node's candidates.
    env.change_target_node(node=node)
    env.reset()
    u = env.node_target
    nbrs = set(env.graph.neighbors(u))
    remove_cands = sorted(nbrs & env.inside_set)
    add_pool = sorted(env.outside_set - nbrs)
    calls = 0

    frontier = [[]]                                  # prefixes to extend
    for depth in range(1, max_cost + 1):
        scored = []
        for prefix in frontier:
            touched = {v for _, v in prefix}
            cands = ([(REMOVE, v) for v in remove_cands if v not in touched] +
                     [(ADD, v) for v in
                      (add_pool if len(add_pool) <= add_sample
                       else rng.sample(add_pool, add_sample))
                      if v not in touched])
            for edit in cands:
                calls += 1
                ok, sim = _hidden(env, prefix + [edit])
                if ok:
                    return depth, calls
                scored.append((sim, prefix + [edit]))
        if not scored:
            break
        scored.sort(key=lambda t: t[0])
        frontier = [p for _, p in scored[:beam]]
    return None, calls


# ── the thesis table (R20: generated, never typed) ───────────────────────────

CEILING_CELLS = (("vote", "greedy", "FastGreedy"), ("vote", "louvain", "Louvain"),
                 ("polb", "greedy", "FastGreedy"), ("football", "greedy", "FastGreedy"))


def _floors(model_path):
    """The two baseline rows, from the run's own validation floors.

    They are NOT recomputable from the cost cells: those measure a 400-node
    sample of the whole eligible pool, while this table lives on the run's 178
    validation nodes (measured: only 83 nodes overlap). The trainer already
    scored both baselines on exactly those nodes and stored it, so that is the
    number, and the two rows cannot drift from the agent row above them."""
    import json as _json
    if not model_path:
        return None, None
    f = Path(model_path).parent / "training_results.json"
    if not f.exists():
        return None, None
    d = _json.loads(f.read_text())
    get = lambda k: (d.get(k) or {}).get("hiding_efficiency")
    return get("trivial_baseline_val"), get("random_baseline_val")


def emit_tex(cells=CEILING_CELLS, seed=0):
    """`tab:techo`, from the JSONs this script already wrote (+ the floors).

    `--tables-only` writes it without a single beam search, which is the point:
    the study costs hours and the table was hand-typed because of it.
    """
    import json as _json
    tab = ROOT / "latex" / "tesis_rollback" / "tables" / "techo.tex"
    cols = []
    for ds, alg, _ in cells:
        f = OUT / f"cost_ceiling_{ds}_{alg}_seed{seed}.json"
        if not f.exists():
            print(f"  (tabla no generada: falta {f.name})")
            return False
        d = _json.loads(f.read_text())
        if not d.get("model") or d.get("he_agent") is None:
            # An unguarded beam certifies HE 0 on the nodes it failed and can
            # print a "ceiling" below an achieved score. docs/PROJECT.md: --model is
            # not optional on this script, and a run without it has no agent
            # row to print either.
            print(f"  (tabla no generada: {f.name} se corrió sin --model)")
            return False
        d["trivial_he"], d["random_he"] = _floors(d.get("model"))
        cols.append(d)

    def row(label, key, nd=3, bold=False, signed=False):
        out = []
        for d in cols:
            v = d.get(key)
            if v is None:
                out.append("---")
                continue
            t = (f"{v:+.{nd}f}" if signed else f"{v:.{nd}f}").replace(".", "{,}")
            out.append(rf"$\mathbf{{{t}}}$" if bold else f"${t}$")
        return f"{label} & " + " & ".join(out) + r" \\"

    # Header: one \multicolumn per dataset, the detector underneath.
    groups, order = {}, []
    for ds, _, name in cells:
        if ds not in groups:
            groups[ds] = 0
            order.append(ds)
        groups[ds] += 1
    head = " & ".join(rf"\multicolumn{{{groups[ds]}}}{{c}}{{\texttt{{{ds}}}}}"
                      if groups[ds] > 1 else rf"\texttt{{{ds}}}" for ds in order)
    rules, at = [], 2
    for ds in order:
        if groups[ds] > 1:
            rules.append(rf"\cmidrule(lr){{{at}-{at + groups[ds] - 1}}}")
        at += groups[ds]
    algs = " & ".join(rf"\textbf{{{name}}}" for _, _, name in cells)
    maxc = {d["max_cost"] for d in cols}
    body = [
        # R24: sin el \eqref, que la prosa de sec:techo ya cita y que hacía
        # desbordar la tabla 26,9pt fuera del margen derecho.
        row(r"Cota superior estructural",
            "he_ceiling_structural"),
        row(rf"Nivel alcanzable por búsqueda ($c_{{\min}} \le {max(maxc)}$)",
            "he_ceiling_oracle"),
        row(r"\textbf{HE del agente}", "he_agent", bold=True),
        row(r"Baseline trivial", "trivial_he"),
        row(r"Baseline aleatoria", "random_he"),
        r"\midrule",
        row(r"Nodos ocultables con $1$ modificación", "frac_hideable_in_1"),
        row(r"Nodos en los que el agente es óptimo", "frac_agent_optimal"),
        row(r"Modificaciones de más, en promedio", "mean_excess_edits", nd=2,
            signed=True),
    ]
    tex = "\n".join([
        r"% GENERATED by analysis/diagnostics/cost_ceiling.py — do not edit by hand.",
        r"\begin{tabular}{l" + "c" * len(cols) + "}", r"\toprule",
        f" & {head} \\\\", "".join(rules),
        f" & {algs} \\\\", r"\midrule",
        *body, r"\bottomrule", r"\end{tabular}"]) + "\n"
    tab.parent.mkdir(parents=True, exist_ok=True)
    tab.write_text(tex, encoding="utf-8")
    print(f"  → {tab.relative_to(ROOT)}")
    from analysis.plotdata import dump
    dump("techo", [{k: v for k, v in d.items() if k != "rows"} | {"name": name}
                   for d, (_, _, name) in zip(cols, cells)])
    return True


def emit_hubs_tex(dataset="vote", alg="greedy", seed=0):
    """The two-population split of `sec:techo` (`tab:techo-hubs` in spirit: the
    inline table right under `tab:techo`), from the same per-node rows.

    The cut is the beam's own verdict — did it solve the node at its depth —
    which is why it belongs to this script and not to a cost cell: no other
    artifact knows which nodes the search failed on.
    """
    import json as _json
    f = OUT / f"cost_ceiling_{dataset}_{alg}_seed{seed}.json"
    if not f.exists():
        print(f"  (tabla no generada: falta {f.name})")
        return False
    d = _json.loads(f.read_text())
    tab = ROOT / "latex" / "tesis_rollback" / "tables" / "techo_hubs.tex"
    body = []
    for label, keep in ((rf"Búsqueda resuelve ($c \le {d['max_cost']}$)",
                         lambda r: r["c_oracle"] is not None),
                        (r"Búsqueda no resuelve",
                         lambda r: r["c_oracle"] is None)):
        rs = [r for r in d["rows"] if keep(r)]
        if not rs:
            continue
        deg = np.array([r["degree"] for r in rs], dtype=float)
        intra = np.array([r["intra_degree"] for r in rs], dtype=float)
        cost = np.array([np.inf if r["c_agent"] is None else r["c_agent"]
                         for r in rs], dtype=float)
        he = np.maximum(0.0, 1.0 - cost / np.maximum(1.0, deg))
        he[~np.isfinite(cost)] = 0.0
        ok = np.isfinite(cost)
        num = lambda x, nd: f"{x:.{nd}f}".replace(".", "{,}")
        body.append(f"{label} & ${len(rs)}$ & ${num(deg.mean(), 1)}$ & "
                    f"${num(intra.mean(), 1)}$ & "
                    f"${num(float(cost[ok].mean()), 2)}$ & "
                    f"${num(float(he.mean()), 3)}$ \\\\")
    tex = "\n".join([
        r"% GENERATED by analysis/diagnostics/cost_ceiling.py — do not edit by hand.",
        r"\begin{tabular}{lccccc}", r"\toprule",
        r" & \textbf{Nodos} & \textbf{Grado} & \textbf{Grado intra} & "
        r"\textbf{Costo medio} & \textbf{HE} \\",
        r"\midrule", *body, r"\bottomrule", r"\end{tabular}"]) + "\n"
    tab.write_text(tex, encoding="utf-8")
    print(f"  → {tab.relative_to(ROOT)}")
    return True


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--dataset", default="vote")
    p.add_argument("--alg", default="greedy")
    p.add_argument("--tau", type=float, default=0.5)
    p.add_argument("--seed", type=int, default=0,
                   help="must match the checkpoint's training seed — it is what "
                        "fixes the held-out validation split")
    p.add_argument("--model", default=None,
                   help="checkpoint whose per-node cost is compared against the "
                        "oracle; default: structural ceiling + oracle only")
    p.add_argument("--max-cost", type=int, default=2,
                   help="search depth: the oracle reports c_min <= this, and "
                        "falls back to the agent's own cost beyond it")
    p.add_argument("--add-sample", type=int, default=60,
                   help="ADD candidates tried per prefix (the ADD support is the "
                        "whole outside set; REMOVE is always exhaustive)")
    p.add_argument("--beam", type=int, default=4)
    p.add_argument("--max-nodes", type=int, default=None)
    p.add_argument("--tables-only", action="store_true",
                   help="no beam search: write tab:techo from the JSONs "
                        "already in outputs/analysis/")
    args = p.parse_args()

    if args.tables_only:
        emit_tex(seed=args.seed)
        emit_hubs_tex(seed=args.seed)
        return

    env = GraphEnvironmentV2(graph_path=str(ROOT / "dataset" / "data" / f"{args.dataset}.gml"),
                             community_detection_algorithm=args.alg, beta=None,
                             tau=args.tau, problem=CrispHidingProblemV3(),
                             original_budget=False)
    trainer = GatedPPOTrainer(env, hidden_size=128, num_layers=2, heads=4,
                              seed=args.seed)
    if args.model:
        trainer.load_checkpoint(args.model)

    nodes = trainer.val_nodes
    if args.max_nodes:
        nodes = sorted(random.Random(args.seed).sample(nodes, min(args.max_nodes, len(nodes))))
    degs = dict(zip(nodes, trainer._degrees_of(nodes)))

    rng = random.Random(args.seed)
    rows, calls_total = [], 0
    t0 = time.time()
    for i, n in enumerate(nodes):
        c_or, calls = min_cost(env, n, args.max_cost, args.add_sample, rng, args.beam)
        calls_total += calls
        c_ag = None
        if args.model:
            env.change_target_node(node=n)
            env.reset()
            c_ag, _, _ = trainer.cost_of(n, policy="greedy", schedule="exact")
        rows.append({"node": n, "degree": degs[n], "intra_degree": trainer._intra_deg[n],
                     "c_oracle": c_or, "c_agent": c_ag})
        if (i + 1) % 25 == 0:
            print(f"  {i+1}/{len(nodes)} nodes, {calls_total} detections, "
                  f"{time.time()-t0:.0f}s", flush=True)

    d = np.array([r["degree"] for r in rows], dtype=float)
    structural = float(np.mean(1.0 - 1.0 / d))

    def he_of(key):
        c = np.array([np.inf if r[key] is None else r[key] for r in rows], dtype=float)
        return float(np.mean(np.maximum(0.0, 1.0 - c / d)))

    # The oracle is an upper bound only if it is never WORSE than a policy we
    # have actually run: a beam search that misses the optimum must not be
    # allowed to certify a ceiling below the agent's measured cost.
    if args.model:
        for r in rows:
            best = [c for c in (r["c_oracle"], r["c_agent"]) if c is not None]
            r["c_best"] = min(best) if best else None
    else:
        for r in rows:
            r["c_best"] = r["c_oracle"]

    res = {
        "dataset": args.dataset, "alg": args.alg, "tau": args.tau, "seed": args.seed,
        "model": args.model, "n_nodes": len(rows), "max_cost": args.max_cost,
        "add_sample": args.add_sample, "beam": args.beam,
        "detections": calls_total, "seconds": round(time.time() - t0, 1),
        "mean_degree": float(d.mean()), "frac_degree_1": float((d == 1).mean()),
        "he_ceiling_structural": structural,
        "he_ceiling_oracle": he_of("c_best"),
        "frac_hideable_in_1": float(np.mean([r["c_oracle"] == 1 for r in rows])),
        "frac_hideable_within_max": float(np.mean([r["c_oracle"] is not None for r in rows])),
        "rows": rows,
    }
    if args.model:
        res["he_agent"] = he_of("c_agent")
        ca = [r["c_agent"] for r in rows if r["c_agent"] is not None]
        res["mean_cost_agent"] = float(np.mean(ca)) if ca else None
        opt = [r for r in rows if r["c_oracle"] is not None and r["c_agent"] is not None]
        res["frac_agent_optimal"] = (float(np.mean([r["c_agent"] <= r["c_oracle"] for r in opt]))
                                     if opt else None)
        res["mean_excess_edits"] = (float(np.mean([r["c_agent"] - r["c_oracle"] for r in opt]))
                                    if opt else None)

    OUT.mkdir(parents=True, exist_ok=True)
    tag = f"{args.dataset}_{args.alg}_seed{args.seed}"
    (OUT / f"cost_ceiling_{tag}.json").write_text(json.dumps(res, indent=2))

    print(f"\n=== {args.dataset}/{args.alg} τ={args.tau} · {len(rows)} val nodes "
          f"· {calls_total} detections in {res['seconds']}s")
    print(f"  mean degree {res['mean_degree']:.2f}, degree-1 share {res['frac_degree_1']:.3f}")
    print(f"  HE ceiling (structural, c>=1)     {structural:.3f}")
    print(f"  HE ceiling (oracle, c<={args.max_cost})        {res['he_ceiling_oracle']:.3f}")
    print(f"  hideable in 1 edit                {res['frac_hideable_in_1']:.3f}")
    print(f"  hideable within {args.max_cost} edits            {res['frac_hideable_within_max']:.3f}")
    if args.model:
        print(f"  HE agent                          {res['he_agent']:.3f}"
              f"   (mean cost {res['mean_cost_agent']:.2f})")
        print(f"  agent at oracle cost              {res['frac_agent_optimal']:.3f}"
              f"   (mean excess {res['mean_excess_edits']:+.2f} edits)")
    print(f"  → {OUT / f'cost_ceiling_{tag}.json'}")


if __name__ == "__main__":
    main()
