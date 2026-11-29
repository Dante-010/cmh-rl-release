"""
How many nodes can a mean-degree budget even reach?

The argument
------------
Under the admissible action set, leaving a community means severing the edges
that hold you in it. A node whose intra-community degree exceeds the budget
therefore cannot sever them all: for that node the hiding task is not *hard*,
it is structurally out of reach, no matter how good the policy is.

The budget is `⌊β · 2E/N⌋` — a single graph-level constant. Intra-community
degree, meanwhile, follows the graph's degree distribution, which in real
networks has a heavy tail. So the constant sits somewhere in the middle of a
long-tailed distribution and silently declares everything above it unreachable.

This has a consequence for TRAINING that is worse than the consequence for
evaluation. If the agent is trained under the budget, those unreachable nodes
stay in the sampling pool but every episode on them returns the failure return
no matter which actions were chosen: the gradient they contribute carries no
information about *how* to hide such a node, only variance. The policy is
shaped entirely by the reachable, low-intra-degree nodes — and high-degree
nodes are exactly the ones a real deployment cares about. Training without a
budget removes the problem: every node is reachable, so every episode carries
signal about how to hide it, and the budget becomes an evaluation-time question.

This script measures the effect. For each dataset it reports, per detection
algorithm, the fraction of eligible nodes that are structurally unreachable at
β ∈ {0.5, 1, 2}, under both the corrected 2E/N budget and the original E/N one,
plus how the unreachable nodes differ in degree from the reachable ones.

Note this is a NECESSARY condition only — a node with intra-degree ≤ budget may
still be impossible to hide. The fractions below are therefore lower bounds on
structural infeasibility, which makes the argument conservative.

Usage
-----
    python analysis/diagnostics/budget_feasibility.py
    python analysis/diagnostics/budget_feasibility.py --datasets vote fb-75 email --algs louvain
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import argparse
import json

import numpy as np

ROOT = Path(__file__).resolve().parents[2]

OUT_DIR = ROOT / "outputs" / "analysis"
TAB_DIR = ROOT / "latex" / "tesis_rollback" / "tables"

DEFAULT_DATASETS = ["kar", "football", "words", "polb", "celegans", "vote",
                    "email", "polblogs", "nets", "ca-grqc", "fb-ego", "pow",
                    "p2p", "fb-75", "erdos", "ca-hepth"]
BETAS = [0.5, 1.0, 2.0]


def _one_run(graph, alg, n, m) -> dict:
    """Feasibility fractions for ONE detection run."""
    import numpy as np
    from src.community_algs.detection_algs import CommunityDetectionAlgorithm

    part = CommunityDetectionAlgorithm(alg).compute_community(graph)

    membership = np.full(n, -1, dtype=np.int64)
    for i, c in enumerate(part.communities):
        membership[list(c)] = i
    eligible = np.array(sorted(
        v for c in part.communities if len(c) > 1 for v in c), dtype=np.int64)

    edges = np.asarray(graph.get_edgelist(), dtype=np.int64)
    intra = np.zeros(n, dtype=np.int64)
    if edges.size:
        same = membership[edges[:, 0]] == membership[edges[:, 1]]
        np.add.at(intra, edges[same, 0], 1)
        np.add.at(intra, edges[same, 1], 1)
    deg = np.asarray(graph.degree(), dtype=np.int64)

    row = {"n_eligible": int(eligible.size),
           "max_intra": int(intra[eligible].max()),
           "median_intra": float(np.median(intra[eligible]))}

    for beta in BETAS:
        for tag, factor in (("", 2.0), ("_orig", 1.0)):
            budget = max(1, int(factor * m / n * beta))
            unreachable = intra[eligible] > budget
            key = f"beta{beta}{tag}"
            row[f"{key}_budget"] = budget
            row[f"{key}_unreachable"] = float(unreachable.mean())
        # how different are the unreachable nodes?
        budget = max(1, int(2.0 * m / n * beta))
        un = intra[eligible] > budget
        row[f"beta{beta}_deg_reachable"] = float(deg[eligible][~un].mean()) \
            if (~un).any() else float("nan")
        row[f"beta{beta}_deg_unreachable"] = float(deg[eligible][un].mean()) \
            if un.any() else float("nan")
    return row


def analyse(dataset: str, alg: str, repeats: int = 10) -> dict:
    """Average the feasibility fractions over `repeats` detection runs.

    Louvain (and every other modularity heuristic here) is STOCHASTIC: the
    partition, and with it every node's intra-community degree, moves between
    runs. A single run therefore gives a number that does not reproduce — the
    fractions below shifted by up to 2.6 points between two runs on `football`.
    Reporting mean ± sd over repeats makes the table stable and states the
    uncertainty instead of hiding it.
    """
    import igraph as ig
    import networkx as nx

    path = ROOT / "dataset" / "data" / f"{dataset}.gml"
    if not path.exists():
        raise FileNotFoundError(path)
    # Delegate to the env's loader (largest connected component, relabelled):
    # a local nx.read_gml copy skipped the LCC rule and read fb-75 as 6386
    # nodes instead of the 6370 every other table uses.
    from src.environment.base import load_graph
    graph = ig.Graph.from_networkx(load_graph(str(path)))
    n, m = graph.vcount(), graph.ecount()

    runs = [_one_run(graph, alg, n, m) for _ in range(repeats)]
    row = {"dataset": dataset, "alg": alg, "n": n, "e": m,
           "mean_degree": round(2 * m / n, 2), "repeats": repeats,
           "max_degree": int(np.asarray(graph.degree()).max())}
    for key in runs[0]:
        vals = np.array([r[key] for r in runs], dtype=float)
        if key.endswith("_budget"):
            row[key] = int(vals[0])                       # deterministic
            continue
        row[key] = round(float(np.nanmean(vals)), 4)
        if key.endswith("_unreachable") or key.startswith("beta"):
            row[key + "_sd"] = round(float(np.nanstd(vals)), 4)
    return row


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--datasets", nargs="+", default=DEFAULT_DATASETS)
    p.add_argument("--algs", nargs="+", default=["louvain"])
    p.add_argument("--latex-datasets", nargs="+",
                   default=["football", "vote", "email", "polblogs", "fb-ego",
                            "pow", "fb-75", "erdos"],
                   help="rows to emit in the LaTeX table (thesis order)")
    p.add_argument("--repeats", type=int, default=10,
                   help="detection runs to average over (the algorithms are "
                        "stochastic; one run does not reproduce)")
    args = p.parse_args()

    rows = []
    for ds in args.datasets:
        for alg in args.algs:
            try:
                rows.append(analyse(ds, alg, repeats=args.repeats))
            except FileNotFoundError:
                print(f"  [skip] {ds} — not in dataset/data/")
            except Exception as exc:
                print(f"  [fail] {ds}/{alg}: {type(exc).__name__}: {exc}")

    if not rows:
        sys.exit("nothing analysed")
    rows.sort(key=lambda r: r["n"])

    hdr = (f"{'dataset':<10} {'alg':<9} {'N':>7} {'2E/N':>6} "
           f"{'maxDeg':>7} {'maxIntra':>9} | "
           + " ".join(f"{'β='+str(b):>19}" for b in BETAS))
    print(f"\n(mean ± sd over {args.repeats} detection runs)")
    print("\n" + hdr)
    print("-" * len(hdr))
    for r in rows:
        cells = []
        for b in BETAS:
            cells.append(f"{r[f'beta{b}_budget']:>3} → "
                         f"{100*r[f'beta{b}_unreachable']:>5.1f}"
                         f"±{100*r[f'beta{b}_unreachable_sd']:.1f}%")
        print(f"{r['dataset']:<10} {r['alg']:<9} {r['n']:>7} "
              f"{r['mean_degree']:>6.2f} {r['max_degree']:>7} "
              f"{r['max_intra']:>9} | " + " ".join(f"{c:>19}" for c in cells))

    print("\nMean degree of reachable vs unreachable nodes (β=1, 2E/N):")
    for r in rows:
        print(f"  {r['dataset']:<10} reachable {r['beta1.0_deg_reachable']:>7.1f} "
              f"| unreachable {r['beta1.0_deg_unreachable']:>7.1f}")

    print("\nSame table under the ORIGINAL E/N convention (β=1):")
    for r in rows:
        print(f"  {r['dataset']:<10} budget {r['beta1.0_orig_budget']:>3} → "
              f"{100*r['beta1.0_orig_unreachable']:>5.1f}% unreachable "
              f"(vs {100*r['beta1.0_unreachable']:>5.1f}% at 2E/N)")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "budget_feasibility.json").write_text(json.dumps(rows, indent=2))
    print(f"\n→ {(OUT_DIR / 'budget_feasibility.json').relative_to(ROOT)}")

    tex = emit_latex(rows, args.latex_datasets, args.repeats)
    (OUT_DIR / "budget_feasibility_table.tex").write_text(tex)
    print(f"→ {(OUT_DIR / 'budget_feasibility_table.tex').relative_to(ROOT)}")
    # R20: the thesis reads this file directly, so the table cannot drift from
    # the measurement. Only written when every requested row is present.
    missing = [ds for ds in args.latex_datasets
               if ds not in {r["dataset"] for r in rows}]
    if missing:
        print(f"  (tables/budget_unreachable.tex: no se escribe, faltan {missing})")
    else:
        TAB_DIR.mkdir(parents=True, exist_ok=True)
        (TAB_DIR / "budget_unreachable.tex").write_text(tex)
        print(f"→ {(TAB_DIR / 'budget_unreachable.tex').relative_to(ROOT)}")


def emit_latex(rows, wanted, repeats) -> str:
    """The thesis table, generated from the measurement so the two cannot drift.

    Spanish decimal comma and thousands separator, matching the document."""
    def num(x, dec=1):
        return f"{x:,.{dec}f}".replace(",", "@").replace(".", "{,}").replace("@", ".")

    by_ds = {r["dataset"]: r for r in rows}
    lines = [
        r"% GENERATED by analysis/diagnostics/budget_feasibility.py — do not edit by hand.",
        f"% mean over {repeats} detection runs (Louvain is stochastic).",
        r"\begin{tabular}{lrrrrrr}", r"\toprule",
        # "Inalcanzables" is the word this very analysis REFUTED (49–63 % of these
        # nodes are hidden inside that budget, analysis/reports/infeasibility_check.py).
        # What the column measures is the loss of the GUARANTEE that the
        # degenerate strategy provides, not impossibility — say that, or the
        # refuted claim comes back the next time someone regenerates the table.
        # R25: encabezados con palabras completas, y la unidad repetida en cada
        # subcolumna. Las dos últimas columnas son el grado TOTAL de cada grupo
        # (`deg[eligible]` en _one_run), no el grado intra-comunitario: escribir
        # "intra-comunitario" ahí sería falso, y de hecho fb-ego da 99,8 contra
        # un grado medio global de 43,7, que ningún grado intra puede superar.
        r"& & \multicolumn{3}{c}{Fracción de nodos sin garantía} & "
        r"\multicolumn{2}{c}{Grado medio ($\beta{=}1$)} \\",
        r"\cmidrule(lr){3-5}\cmidrule(lr){6-7}",
        r"Dataset & $N$ & $\beta{=}0{,}5$ & $\beta{=}1$ & $\beta{=}2$ & "
        r"con garantía & sin garantía \\", r"\midrule",
    ]
    for ds in wanted:
        r = by_ds.get(ds)
        if r is None:
            continue
        cells = " & ".join(num(100 * r[f"beta{b}_unreachable"]) + r"\%" for b in BETAS)
        un = r["beta1.0_deg_unreachable"]
        lines.append(
            f"\\texttt{{{ds}}} & {num(r['n'], 0)} & {cells} & "
            f"{num(r['beta1.0_deg_reachable'])} & "
            # R11: una celda sin dato lleva "n/d", nunca una raya. Pasa cuando
            # NINGÚN nodo elegible pierde la garantía (football a β=1): no hay
            # población sobre la que promediar un grado.
            + ("n/d" if un != un else num(un)) + r" \\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    main()
