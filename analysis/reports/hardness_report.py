"""
Hardness report — stratifies the per-cell outcome by structural covariates.

Rationale: the evaluation protocol samples targets uniformly (unbiased SR),
so "hardness" belongs in the ANALYSIS, not in the sampling.

THE METRIC DEPENDS ON THE REGIME, and the report switches automatically on
`env["beta"]`:

  budgeted (β a number)   SR, stratified by feasibility — the strata below.
                          Failure is possible, so a binary success carries
                          information.
  unbounded (β = None)    SR saturates (measured: 1.000 in every intra-degree
                          bin on vote/greedy), and a table of 1.00s says
                          nothing about which nodes are hard. Report HE and
                          RELATIVE COST instead, stratified on the same axis,
                          and correlate the covariates against ĉ(u) rather than
                          against a constant goal.

The budgeted strata:

  feasible        intra_degree ≤ edge_budget — the node can disconnect from its
                  entire community within budget, so hiding is near-trivial
                  (remove every intra edge). SR here mostly measures the floor.
  infeasible      intra_degree > edge_budget — the interesting population:
                  success requires the detection algorithm to relabel the node
                  while intra edges remain. Report SR here as the headline.
  intra-degree bins   finer view of the same axis
  correlations    point-biserial (Pearson vs the binary goal) for each covariate,
                  linking failures to standard node statistics.

Reads every per-episode JSON produced by experiments/test.py
(evaluation_node_hiding.json) and experiments/test_side_effects.py
(side_effects.json) — both log target_node, degree, intra_degree, community_len.

Usage
-----
    python analysis/reports/hardness_report.py [--dataset vote] [--alg louvain]
Outputs → outputs/analysis/hardness_report.md (+ printed table)
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import argparse
import json

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
TEST_ROOT = ROOT / "outputs" / "evaluation" / "gated"
OUT_DIR = ROOT / "outputs" / "analysis"

COVARIATES = ["degree", "intra_degree", "community_len", "embeddedness"]

# Overlapping detectors have a different goal (sec:overlapping, an appendix of
# its own); pooling their cells into the crisp table is the defect
# paper_tables.OVERLAPPING_ALGS already guards against. Found 2026-10-05: the
# thesis said "cinco algoritmos de detección" for tab:hardness-corr because
# DEMON and SLPA cells were in it, against the three that ch:background names.
OVERLAPPING_ALGS = {"bigclam", "slpa", "demon"}


def load_cells(dataset=None, alg=None):
    """Yield (label, env_dict, per-episode dict) for every result JSON."""
    for path in sorted(TEST_ROOT.glob("**/*.json")):
        if path.name not in ("evaluation_node_hiding.json", "side_effects.json"):
            continue
        data = json.loads(path.read_text())
        env = data.get("env", {})
        if dataset and env.get("dataset") != dataset:
            continue
        if alg and env.get("detection_alg") != alg:
            continue
        agent = data.get("Agent", {})
        if "intra_degree" not in agent:      # produced before covariate logging
            continue
        # The side-effects run and the node-hiding run of the same cell share
        # every field in the label; without the source they print as duplicates.
        kind = "side-effects" if path.name == "side_effects.json" else "node-hiding"
        label = (f"{env.get('model')} | {env.get('dataset')}/{env.get('detection_alg')} "
                 f"τ={env.get('tau')} β={env.get('beta')}"
                 + (f" gc={env['goal_check']}" if "goal_check" in env else "")
                 + f" [{kind}]")
        yield label, env, agent


def sr(goals):
    return float(np.mean(goals)) if len(goals) else float("nan")


def _bins(x):
    """Quartile edges over the observed values; returns (edges, bin index)."""
    edges = np.unique(np.quantile(x, [0, .25, .5, .75, 1.0]))
    if len(edges) <= 2:
        return None, None
    return edges, np.digitize(x, edges[1:-1], right=True)


def _corr(y, cov):
    out = {}
    for name, x in cov.items():
        out[name] = (float("nan") if y.std() == 0 or x.std() == 0
                     else float(np.corrcoef(y, x)[0, 1]))
    return out


def analyse(env, a):
    goal = np.asarray(a["goal"], dtype=float)
    intra = np.asarray(a["intra_degree"], dtype=float)
    deg = np.asarray(a["degree"], dtype=float)
    cov = {
        "degree": deg,
        "intra_degree": intra,
        "community_len": np.asarray(a["community_len"], dtype=float),
        "embeddedness": intra / np.maximum(deg, 1),   # share of edges inside C
    }
    if env.get("beta") is None:
        return _analyse_unbounded(env, a, goal, intra, deg, cov)
    return _analyse_budgeted(env, goal, intra, cov)


def _analyse_budgeted(env, goal, intra, cov):
    """SR stratified by feasibility. Valid because a budget makes failure possible."""
    budget = env["edge_budget"]
    feas = intra <= budget

    lines = [f"n={len(goal)}  SR={sr(goal):.3f}  budget={budget}",
             f"  feasible   (intra≤{budget}): SR={sr(goal[feas]):.3f}  (n={int(feas.sum())})",
             f"  infeasible (intra>{budget}): SR={sr(goal[~feas]):.3f}  (n={int((~feas).sum())})"]

    edges, bins = _bins(intra)
    if edges is not None:
        parts = [f"[{edges[b]:.0f}-{edges[b + 1]:.0f}]: {sr(goal[bins == b]):.2f}"
                 f" (n={int((bins == b).sum())})" for b in range(len(edges) - 1)]
        lines.append("  SR by intra-degree bin: " + "  ".join(parts))

    lines.append("  corr(goal, ·): " + "  ".join(
        f"{k}={v:+.2f}" for k, v in _corr(goal, cov).items()))
    return lines


def _analyse_unbounded(env, a, goal, intra, deg, cov):
    """HE + relative cost stratified by intra-degree.

    There is no budget, so `feasible/infeasible` is not a partition of anything
    and SR is ~1 everywhere. The quantity that still separates nodes is how
    EXPENSIVE hiding was: ĉ(u) = steps / deg(u), and HE = mean(max(0, 1 − ĉ)),
    with a failed episode scoring 0 (never dropped — that omission is the
    selection bias HE exists to avoid).
    """
    steps = np.asarray(a.get("steps", []), dtype=float)
    if steps.size != goal.size:
        return [f"n={len(goal)}  SR={sr(goal):.3f}  (unbounded; no per-episode "
                f"`steps` logged, so cost cannot be stratified)"]

    rel = steps / np.maximum(deg, 1)
    he = np.where(goal > 0, np.maximum(0.0, 1.0 - rel), 0.0)

    gc = env.get("goal_check", "log")
    caveat = "" if gc in (1, "1") else (
        f"   [!] goal_check={gc}: a success at step k is only NOTICED at the next "
        f"scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. "
        f"Absolute HE comes from experiments/cost_to_hide.py (per-step).")

    lines = [f"n={len(goal)}  coverage={sr(goal):.3f}  HE={he.mean():.3f}  "
             f"mean rel-cost={rel[goal > 0].mean():.3f} (over successes)"]
    if caveat:
        lines.append(caveat)

    edges, bins = _bins(intra)
    if edges is not None:
        parts = [f"[{edges[b]:.0f}-{edges[b + 1]:.0f}]: HE={he[bins == b].mean():.2f}"
                 f" (n={int((bins == b).sum())})" for b in range(len(edges) - 1)]
        lines.append("  HE by intra-degree bin: " + "  ".join(parts))

    edges, bins = _bins(deg)
    if edges is not None:
        parts = [f"[{edges[b]:.0f}-{edges[b + 1]:.0f}]: HE={he[bins == b].mean():.2f}"
                 f" (n={int((bins == b).sum())})" for b in range(len(edges) - 1)]
        lines.append("  HE by degree bin:       " + "  ".join(parts))

    # Against ĉ, not against the goal: the goal is constant here, so a
    # correlation with it is undefined (it printed as NaN before this split).
    corr = _corr(rel, cov)
    CORR_ROWS.append((env, corr))
    lines.append("  corr(rel_cost, ·): " + "  ".join(
        f"{k}={v:+.2f}" for k, v in corr.items()))
    return lines


CORR_ROWS = []

# The covariate names as `tab:hardness-corr` prints them.
ES_COV = {"embeddedness": r"\emph{Embeddedness}",
          "degree": "Grado",
          "intra_degree": "Grado intra-comunitario",
          "community_len": "Tamaño de comunidad"}


def _is_canonical(env) -> bool:
    """Default-architecture, non-pilot runs only — the same rule every other
    generator applies.

    This table used to be hand-typed and pooled EVERY run tag: `_gated`,
    `_remfirst`, `_beta1.0`, `_h64`, `_enc-gcn`, `_feat-*`, `_obj-*`. That is
    540 cells under a caption saying "modelo x dataset x detector", and it is
    the exact defect `transfer_report.variant_of` and `paper_tables.canonical`
    exist to prevent, one level up in the aggregation.
    """
    model = str(env.get("model", ""))
    if "-seed_" not in model:
        return False
    run = model.split("-seed_", 1)[1]
    seed, _, tag = run.partition("_")
    if not seed.isdigit() or int(seed) == 90:
        return False
    return tag == ""


def correlation_table(rows):
    """`tab:hardness-corr`: each covariate vs the relative cost, over cells.

    Restricted to the unbounded cells with PER-STEP checking, which is the
    schedule every HE number in the thesis is measured under; the logarithmic
    schedule inflates `steps`, and a correlation against an inflated quantity is
    not the same measurement.
    """
    crisp = [(e, c) for e, c in rows
             if e.get("detection_alg") not in OVERLAPPING_ALGS
             and str(e.get("goal_check")) == "1"]
    sel = [(e, c) for e, c in crisp if _is_canonical(e)]
    if not sel:
        return [], None
    out = [r"% GENERATED by analysis/reports/hardness_report.py — do not edit by hand.",
           r"\begin{tabular}{lrrrr}", r"\toprule",
           r" & \multicolumn{3}{c}{Correlación de Pearson con $\hat{c}(u)$} & \\", r"\cmidrule(lr){2-4}",
           r"Covariable & Media & Mediana & Rango & Signo consistente \\",
           r"\midrule"]
    md = ["", f"## Correlaciones agregadas ({len(sel)} celdas canónicas, gc=1)", "",
          "| covariable | media | mediana | rango | signo consistente |",
          "|---|---|---|---|---|"]
    order = ["embeddedness", "degree", "intra_degree", "community_len"]
    for k in order:
        v = np.array([c[k] for _, c in sel if np.isfinite(c.get(k, np.nan))])
        if v.size == 0:
            continue
        med = float(np.median(v))
        same = int(np.sum(np.sign(v) == np.sign(med)))
        bold = (lambda x: rf"\mathbf{{{x}}}") if k == "embeddedness" else (lambda x: x)
        def es(x, nd=3):
            return f"{x:+.{nd}f}".replace(".", "{,}").replace("+", "+")
        out.append(f"{ES_COV[k]} & ${bold(es(float(v.mean())))}$ & ${es(med)}$ "
                   f"& $[{es(float(v.min()), 2)};\\,{es(float(v.max()), 2)}]$ "
                   f"& ${bold(str(same))}/{len(v)}$ \\\\")
        md.append(f"| {k} | {v.mean():+.3f} | {med:+.3f} | "
                  f"[{v.min():+.2f}; {v.max():+.2f}] | {same}/{len(v)} |")
    out += [r"\bottomrule", r"\end{tabular}"]
    from analysis.plotdata import dump
    dump("hardness_corr", {k: [float(c[k]) for _, c in sel if np.isfinite(c.get(k, np.nan))]
                           for k in order})
    # The robustness check the prose quotes: the same embeddedness count over
    # EVERY trained variant (still crisp, still gc=1, pilot excluded).
    allv = np.array([c["embeddedness"] for e, c in crisp
                     if "-seed_90" not in str(e.get("model", ""))
                     and np.isfinite(c.get("embeddedness", np.nan))])
    if allv.size:
        md += ["", f"All variants (crisp, gc=1, no pilot): embeddedness mean "
                   f"{allv.mean():+.3f}, positive in {int((allv > 0).sum())}/{allv.size}"]
    algs = sorted({e.get("detection_alg") for e, _ in sel})
    dsets = sorted({e.get("dataset") for e, _ in sel})
    md += [f"Canonical cells cover {len(algs)} algorithms {algs} and {len(dsets)} datasets"]
    return md, "\n".join(out) + "\n"


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--dataset", default=None)
    p.add_argument("--alg", default=None)
    args = p.parse_args()

    report = ["# Hardness report", ""]
    n = 0
    for label, env, agent in load_cells(args.dataset, args.alg):
        report += [f"## {label}", ""] + analyse(env, agent) + [""]
        n += 1
    if n == 0:
        report.append("No result JSONs with hardness covariates found under outputs/evaluation/gated/. "
                      "Run experiments/test.py or experiments/test_side_effects.py first.")

    md, tex = correlation_table(CORR_ROWS)
    report = report[:2] + md + [""] + report[2:]

    text = "\n".join(report)
    print(text)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "hardness_report.md").write_text(text + "\n")
    print(f"\n→ {OUT_DIR / 'hardness_report.md'}")
    if tex:
        tab = ROOT / "latex" / "tesis_rollback" / "tables" / "hardness_corr.tex"
        tab.parent.mkdir(parents=True, exist_ok=True)
        tab.write_text(tex)
        print(f"→ {tab}")


if __name__ == "__main__":
    main()
