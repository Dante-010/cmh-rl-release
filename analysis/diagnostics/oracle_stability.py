"""
Is the minimum-cost oracle real, or is it cashing in on detector noise?

`analysis/diagnostics/cost_ceiling.py` finds c_min(u) by trying single edits and asking the
detector once whether the target is hidden. Under a DETERMINISTIC detector
(FastGreedy) that answer is the truth. Under a STOCHASTIC one (Louvain) it is
one draw: an edit that hides the target in this run need not hide it in the
next, and an oracle that keeps the first success it sees is therefore optimistic
— it reports a ceiling no policy can actually hold.

TWO GUARDS, and the second was missing until 2026-08-30. First, a stochastic
detector makes "hidden" a property of a detector RUN, so each optimal edit set is
replayed --repeats times. Second, a beam that FAILS on a node must not certify
HE = 0 there: that is a fact about the search, not the node. Pass --model and the
agent's own cost replaces the beam's failure (`c_best = min(oracle, agent)`).
Measured on vote/FastGreedy: the beam missed 19 of 120 nodes that the agent
hides, so the unguarded ceiling reads 0.400 against an agent at 0.406 — below a
score already achieved, which is exactly the error the guard exists to prevent.

This matters because the two detectors disagree about how much headroom is
left. Measured on vote (seed 0, 178 validation nodes, oracle depth 3):

    greedy   ceiling 0.436, agent 0.390, agent at oracle cost on 83 % of nodes
    louvain  ceiling 0.506, agent 0.346, agent at oracle cost on 53 % of nodes

Read naively that says the policy has 0.16 of HE left on the table under
Louvain. This script tests the alternative: the Louvain ceiling is inflated
because the oracle's solutions do not REPLICATE.

Method: take each node's oracle-optimal edit set, re-apply it, and re-run
detection `--repeats` times. `hold_rate` is the fraction of re-runs that still
call the target hidden. A deterministic detector gives 1.000 by construction;
anything below that is the ceiling's error bar, and

    ceiling_replicable = E[max(0, 1 - c_min/deg) · hold_rate]

is the ceiling a policy could actually be held to.

Usage
-----
    python analysis/diagnostics/oracle_stability.py --dataset vote --alg louvain --repeats 10
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import argparse
import json

import numpy as np

ROOT = Path(__file__).resolve().parents[2]

from src.environment.base import ADD, REMOVE                    # noqa: E402
from src.environment.full import GraphEnvironmentV2          # noqa: E402
from src.problems.crisp_hiding_v3 import CrispHidingProblemV3        # noqa: E402
from src.agent.gated_ppo_trainer import GatedPPOTrainer              # noqa: E402
from analysis.diagnostics.cost_ceiling import min_cost, _hidden                  # noqa: E402

OUT = ROOT / "outputs" / "analysis"


# ── the thesis table (R20: generated, never typed) ───────────────────────────

def emit_tex(cells=(("vote", "greedy", "FastGreedy"),
                    ("vote", "louvain", "Louvain")), seed=0):
    """`tab:oraculo-estabilidad`, from the JSONs this script already wrote.

    Read-only: `--tables-only` writes the table without replaying a single
    detection, which matters because the study itself is expensive and the
    table was typed by hand until 2026-09-21 for exactly that reason.

    The agent row comes from `cost_ceiling`'s per-node `c_agent` restricted to
    THESE nodes, not from any pooled HE: the caption promises "the agent over
    those same nodes", and a mean over a different sample would not be that.
    """
    import json as _json
    tab = ROOT / "latex" / "tesis_rollback" / "tables" / "oraculo_estabilidad.tex"
    cols, missing = [], []
    for ds, alg, _ in cells:
        f = OUT / f"oracle_stability_{ds}_{alg}_seed{seed}.json"
        g = OUT / f"cost_ceiling_{ds}_{alg}_seed{seed}.json"
        if not f.exists():
            missing.append(f.name)
            continue
        d = _json.loads(f.read_text())
        agent = None
        if g.exists():
            ca = {r["node"]: (r["degree"], r["c_agent"])
                  for r in _json.loads(g.read_text())["rows"]}
            here = [ca[r["node"]] for r in d["rows"] if r["node"] in ca]
            if len(here) == len(d["rows"]) and here:
                agent = float(np.mean([0.0 if c is None
                                       else max(0.0, 1 - c / max(1, deg))
                                       for deg, c in here]))
        cols.append((d, agent))
    if missing or not cols:
        print(f"  (tabla no generada: faltan {', '.join(missing) or 'datos'})")
        return False
    n = {len(d["rows"]) for d, _ in cols}

    def row(label, get, nd=3, bold=False):
        def one(d, a):
            v = get(d, a)
            if v is None:
                return "---"
            t = f"{v:.{nd}f}".replace(".", "{,}")
            return rf"$\mathbf{{{t}}}$" if bold else f"${t}$"
        return f"{label} & " + " & ".join(one(d, a) for d, a in cols) + r" \\"

    # Two labelled groups (retention, then HE), so every rule in the table separates
    # named blocks rather than unlabelled runs of rows.
    def group(title):
        k = len(cols) + 1
        return rf"\multicolumn{{{k}}}{{@{{}}l}}{{\textit{{{title}}}}} \\" + "\n" + rf"\cmidrule(l){{1-{k}}}"
    body = [
        group("Retención, sobre 10 corridas del algoritmo de detección"),
        row(r"Retención media de la solución óptima",
            lambda d, a: d["mean_hold_rate"]),
        row(r"Nodos con retención $10/10$",
            lambda d, a: d["frac_solutions_always_hold"]),
        row(r"Nodos con retención $< 5/10$",
            lambda d, a: d["frac_solutions_below_half"]),
        r"\midrule",
        group("HE"),
        row(r"Nivel alcanzable, una sola corrida (sin corregir)",
            lambda d, a: d["he_ceiling_naive_guarded"]),
        # The line the section turns on: bold in the thesis, bold here.
        row(r"\textbf{Nivel alcanzable replicable}",
            lambda d, a: d["he_ceiling_replicable_guarded"], bold=True),
        row(rf"Agente, sobre esos mismos ${max(n)}$ nodos", lambda d, a: a),
    ]
    head = " & ".join(rf"\textbf{{{name}}}" for _, _, name in cells)
    kind = " & ".join("(determinista)" if alg == "greedy" else "(estocástico)"
                      for _, alg, _ in cells)
    tex = "\n".join([
        r"% GENERATED by analysis/diagnostics/oracle_stability.py — do not edit by hand.",
        r"\begin{tabular}{l" + "c" * len(cols) + "}", r"\toprule",
        f" & {head} \\\\", f" & {kind} \\\\", r"\midrule",
        *body, r"\bottomrule", r"\end{tabular}"]) + "\n"
    tab.parent.mkdir(parents=True, exist_ok=True)
    tab.write_text(tex, encoding="utf-8")
    print(f"  → {tab.relative_to(ROOT)}")
    from analysis.plotdata import dump
    dump("oraculo", [{k: v for k, v in d.items() if k != "rows"}
                     | {"agent_he": a, "name": name,
                        "hold": [r["hold_rate"] for r in d["rows"]
                                 if r.get("hold_rate") is not None]}
                     for (d, a), (_, _, name) in zip(cols, cells)])
    return True


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--dataset", default="vote")
    p.add_argument("--alg", default="louvain")
    p.add_argument("--tau", type=float, default=0.5)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--repeats", type=int, default=10,
                   help="re-detections per oracle solution")
    p.add_argument("--max-cost", type=int, default=3)
    p.add_argument("--add-sample", type=int, default=40)
    p.add_argument("--beam", type=int, default=3)
    p.add_argument("--max-nodes", type=int, default=120)
    p.add_argument("--tables-only", action="store_true",
                   help="no re-detection: write tab:oraculo-estabilidad from "
                        "the JSONs already in outputs/analysis/")
    p.add_argument("--model", default=None,
                   help="checkpoint whose policy supplies the CEILING GUARD: a beam "
                        "that fails on a node must not certify HE 0 there when a real "
                        "policy hides it. Without it the reported ceiling can fall "
                        "BELOW an achieved score (measured: greedy 0.400 against an "
                        "agent at 0.406 on the same 120 nodes).")
    args = p.parse_args()

    if args.tables_only:              # read-only: no detection, no checkpoint
        emit_tex(seed=args.seed)
        return

    env = GraphEnvironmentV2(graph_path=str(ROOT / "dataset" / "data" / f"{args.dataset}.gml"),
                             community_detection_algorithm=args.alg, beta=None,
                             tau=args.tau, problem=CrispHidingProblemV3(),
                             original_budget=False)
    trainer = GatedPPOTrainer(env, hidden_size=128, num_layers=2, heads=4, seed=args.seed)
    if args.model:
        trainer.load_checkpoint(args.model)
    import random
    rng = random.Random(args.seed)
    nodes = trainer.val_nodes
    if args.max_nodes and len(nodes) > args.max_nodes:
        nodes = sorted(rng.sample(nodes, args.max_nodes))
    degs = dict(zip(nodes, trainer._degrees_of(nodes)))

    rows = []
    for i, n in enumerate(nodes):
        # Re-run the search, but keep the winning edit set so it can be replayed.
        env.change_target_node(node=n)
        env.reset()                    # rebuilds inside_set/outside_set — see cost_ceiling.py
        u = env.node_target
        nbrs = set(env.graph.neighbors(u))
        remove_cands = sorted(nbrs & env.inside_set)
        add_pool = sorted(env.outside_set - nbrs)
        winner, cost = None, None
        frontier = [[]]
        for depth in range(1, args.max_cost + 1):
            scored = []
            for prefix in frontier:
                touched = {v for _, v in prefix}
                cands = ([(REMOVE, v) for v in remove_cands if v not in touched] +
                         [(ADD, v) for v in
                          (add_pool if len(add_pool) <= args.add_sample
                           else rng.sample(add_pool, args.add_sample))
                          if v not in touched])
                for edit in cands:
                    ok, sim = _hidden(env, prefix + [edit])
                    if ok:
                        winner, cost = prefix + [edit], depth
                        break
                    scored.append((sim, prefix + [edit]))
                if winner:
                    break
            if winner or not scored:
                break
            scored.sort(key=lambda t: t[0])
            frontier = [pr for _, pr in scored[:args.beam]]

        hold = None
        if winner is not None:
            env.change_target_node(node=n)
            env.reset()
            hits = sum(_hidden(env, winner)[0] for _ in range(args.repeats))
            hold = hits / args.repeats
        # CEILING GUARD (the same one cost_ceiling.py applies). When the beam
        # fails within --max-cost, scoring the node 0 asserts "no policy hides
        # this", which is a claim about the SEARCH, not about the node. Replace
        # it with the agent's own cost when the agent does hide it, and measure
        # that solution's hold rate the same way.
        c_agent, hold_agent = None, None
        if args.model and (cost is None):
            env.change_target_node(node=n)
            env.reset()
            c_agent, _, _ = trainer.cost_of(n, policy="greedy")
            if c_agent is not None:
                acts = trainer._action_sequence(n, policy="greedy")[:c_agent]
                env.change_target_node(node=n)
                env.reset()
                hold_agent = sum(_hidden(env, acts)[0]
                                 for _ in range(args.repeats)) / args.repeats
        c_best = cost if cost is not None else c_agent
        h_best = hold if cost is not None else hold_agent
        rows.append({"node": n, "degree": degs[n], "c_oracle": cost,
                     "hold_rate": hold, "c_agent_fallback": c_agent,
                     "c_best": c_best, "hold_best": h_best})
        if (i + 1) % 30 == 0:
            print(f"  {i+1}/{len(nodes)}", flush=True)

    solved = [r for r in rows if r["c_oracle"] is not None]
    d = np.array([r["degree"] for r in rows], dtype=float)
    c = np.array([np.inf if r["c_oracle"] is None else r["c_oracle"] for r in rows], dtype=float)
    h = np.array([0.0 if r["hold_rate"] is None else r["hold_rate"] for r in rows])
    gain = np.maximum(0.0, 1.0 - c / d)
    # guarded versions: c_best = min(oracle, agent) — never certify a ceiling
    # below a cost that was actually achieved.
    cb = np.array([np.inf if r["c_best"] is None else r["c_best"] for r in rows], dtype=float)
    hb = np.array([0.0 if r["hold_best"] is None else r["hold_best"] for r in rows])
    gain_b = np.maximum(0.0, 1.0 - cb / d)
    n_rescued = int(sum(1 for r in rows
                        if r["c_oracle"] is None and r["c_best"] is not None))

    res = {
        "dataset": args.dataset, "alg": args.alg, "tau": args.tau, "seed": args.seed,
        "repeats": args.repeats, "n_nodes": len(rows), "n_solved": len(solved),
        "mean_hold_rate": float(np.mean([r["hold_rate"] for r in solved])) if solved else None,
        "frac_solutions_always_hold": float(np.mean([r["hold_rate"] == 1.0 for r in solved])) if solved else None,
        "frac_solutions_below_half": float(np.mean([r["hold_rate"] < 0.5 for r in solved])) if solved else None,
        "he_ceiling_naive": float(np.mean(gain)),
        "he_ceiling_replicable": float(np.mean(gain * h)),
        # The two numbers to quote when --model is given: the beam alone is not
        # a ceiling on the nodes it failed to solve.
        "he_ceiling_naive_guarded": float(np.mean(gain_b)),
        "he_ceiling_replicable_guarded": float(np.mean(gain_b * hb)),
        "n_beam_failures_rescued_by_agent": n_rescued,
        "guarded": bool(args.model),
        "rows": rows,
    }
    OUT.mkdir(parents=True, exist_ok=True)
    tag = f"{args.dataset}_{args.alg}_seed{args.seed}"
    (OUT / f"oracle_stability_{tag}.json").write_text(json.dumps(res, indent=2))

    print(f"\n=== {args.dataset}/{args.alg} · {len(rows)} nodes, {len(solved)} solved, "
          f"{args.repeats} re-detections each")
    print(f"  mean hold rate of an oracle solution   {res['mean_hold_rate']:.3f}")
    print(f"  solutions that hold EVERY time         {res['frac_solutions_always_hold']:.3f}")
    print(f"  solutions that hold < half the time    {res['frac_solutions_below_half']:.3f}")
    print(f"  HE ceiling, naive (one draw)           {res['he_ceiling_naive']:.3f}")
    print(f"  HE ceiling, replicable                 {res['he_ceiling_replicable']:.3f}")
    if args.model:
        print(f"  beam failures rescued by the agent     {n_rescued}")
        print(f"  HE ceiling, naive      GUARDED         {res['he_ceiling_naive_guarded']:.3f}")
        print(f"  HE ceiling, replicable GUARDED         {res['he_ceiling_replicable_guarded']:.3f}")
    print(f"  → {OUT / f'oracle_stability_{tag}.json'}")


if __name__ == "__main__":
    main()
