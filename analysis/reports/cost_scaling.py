"""How the cost of hiding scales with internal and external degree (`sec:hardness`).

`sec:hardness` correlates the RELATIVE cost ĉ(u) = c(u)/deg(u) with structural
covariates, and the normalisation by deg(u) mixes the two parts of the degree:
the edges that tie u to its community and the ones that point out of it. This
script separates them. Per policy and cell (the canonical `cost_to_hide.py` runs
that `tab:costo-crudo` reads), on the nodes that policy hides with at least one
edit, it fits

    log c(u) = a + b_int · log deg_int(u) + b_ext · log(1 + deg_ext(u))

by least squares (weighted by the stratified-sample weights where the sample
was stratified). b_int is the elasticity of the edit count to the internal
degree with the external degree held fixed: 1 means doubling the internal edges
doubles the edits, below 1 the cost grows slower than the internal degree.

The trivial baseline is the reference: its only move is to cut internal edges,
so b_int ≈ 1 is what "cutting until hidden" costs. The agent's b_int, paired
with the trivial's on the same nodes of the same run, says whether it escapes
that linear growth. Paired test: Wilcoxon signed-rank over runs.

Output: outputs/analysis/cost_scaling.md. The thesis quotes its numbers in one paragraph
of `sec:hardness` (a table was tried and cost two pages, 2026-10-16).

Usage
-----
    python analysis/reports/cost_scaling.py [--tau 0.5] [--min-nodes 30]
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import argparse

import numpy as np
from scipy import stats

ROOT = Path(__file__).resolve().parents[2]

from analysis.reports.signature_check import cells  # canonical cost_to_hide runs, same filter as tab:costo-crudo

OUT_MD = ROOT / "outputs" / "analysis" / "cost_scaling.md"
POLICIES = ("Agent", "Trivial")


def fit(d, policy, min_nodes):
    """(b_int, b_ext, n) for one policy on one run, or None if too few nodes."""
    deg = np.asarray(d["degree"], float)
    di = np.asarray(d["intra_degree"], float)
    de = deg - di
    w = np.asarray(d.get("weight") or np.ones(len(deg)), float)
    c = np.asarray(d[policy]["cost"], float)
    ok = np.asarray(d[policy]["hidden"], bool) & np.isfinite(c) & (c >= 1) & (di >= 1)
    if ok.sum() < min_nodes:
        return None
    X = np.column_stack([np.ones(ok.sum()), np.log(di[ok]), np.log1p(de[ok])])
    sw = np.sqrt(w[ok])
    b = np.linalg.lstsq(X * sw[:, None], np.log(c[ok]) * sw, rcond=None)[0]
    return float(b[1]), float(b[2]), int(ok.sum())


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tau", type=float, default=0.5)
    ap.add_argument("--min-nodes", type=int, default=30)
    args = ap.parse_args()

    runs = []                                  # (model, dataset, alg, {policy: fit})
    for model, env, d in cells(args.tau):
        f = {p: fit(d, p, args.min_nodes) for p in POLICIES}
        if all(f.values()):
            runs.append((model, env["dataset"], env["detection_alg"], f))
    if not runs:
        sys.exit("No canonical cost_to_hide runs with enough hidden nodes.")
    ncells = len({(ds, alg) for _, ds, alg, _ in runs})

    bi = {p: np.array([f[p][0] for *_, f in runs]) for p in POLICIES}
    be = {p: np.array([f[p][1] for *_, f in runs]) for p in POLICIES}
    diff = bi["Agent"] - bi["Trivial"]
    p_w = float(stats.wilcoxon(diff).pvalue)
    lower = int((diff < 0).sum())

    md = ["# Cost scaling with internal and external degree (`analysis/reports/cost_scaling.py`)", "",
          f"τ = {args.tau}; {len(runs)} runs over {ncells} cells; nodes hidden with ≥1 edit, "
          f"≥{args.min_nodes} per run.", "",
          "| policy | b_int median | IQR | b_ext median | IQR | b_ext < 0 |", "|---|---|---|---|---|---|"]
    for p in POLICIES:
        q = np.percentile(bi[p], [25, 50, 75]); r = np.percentile(be[p], [25, 50, 75])
        md.append(f"| {p} | {q[1]:.3f} | [{q[0]:.3f}, {q[2]:.3f}] | {r[1]:.3f} | "
                  f"[{r[0]:.3f}, {r[2]:.3f}] | {(be[p] < 0).sum()}/{len(runs)} |")
    md += ["", f"Agent b_int − trivial b_int: median {np.median(diff):+.3f}, agent lower in "
           f"{lower}/{len(runs)}, Wilcoxon p = {p_w:.2e}", "",
           "| run | dataset | alg | n agent | b_int ag | b_ext ag | n triv | b_int triv | b_ext triv |",
           "|---|---|---|---|---|---|---|---|---|"]
    for model, ds, alg, f in sorted(runs):
        a, t = f["Agent"], f["Trivial"]
        md.append(f"| {model} | {ds} | {alg} | {a[2]} | {a[0]:.3f} | {a[1]:.3f} | "
                  f"{t[2]} | {t[0]:.3f} | {t[1]:.3f} |")
    OUT_MD.write_text("\n".join(md) + "\n")

    print("\n".join(md[:8]))
    print(f"-> {OUT_MD.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
