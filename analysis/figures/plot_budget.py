"""
plot_budget.py — the budget section, as figures instead of an argument.

Reads the per-node costs c(u) that `experiments/cost_to_hide.py` measures and
draws the four pictures the budget critique reduces to. Nothing here re-runs an
episode: one unbounded pass per node already determines the success rate under
EVERY budget rule, because

    SR(β) = P[ c(u) ≤ ⌊β·2E/N⌋ ]     graph-level (the original rule)
    H(b)  = P[ c(u) ≤ b·deg(u) ]      per-node   (the HE family)

Figure
------
HE by degree decile: where the policy gains over the baselines and the
low-degree blind spot that HE has by construction. The SR-vs-budget and
cost-distribution panels were removed at the author's request (2026-10-29).

Usage
-----
    python analysis/figures/plot_budget.py
    python analysis/figures/plot_budget.py --dataset vote --alg greedy
Outputs → latex/figures/budget_*.pdf (+ .png) and a printed summary.
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import argparse
import json
import re
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
TEST_ROOT = ROOT / "outputs" / "evaluation" / "gated"
FIG_DIR = ROOT / "latex" / "figures"
OUT_DIR = ROOT / "outputs" / "analysis"

METHODS = ("Agent", "Random", "Trivial")
COLORS = {"Agent": "#1B4F8A", "Random": "#9CA3AF", "Trivial": "#B45309"}
STYLES = {"Agent": "-", "Random": "--", "Trivial": ":"}
# The JSON keys stay English (they are data); every string that reaches the
# FIGURE is Spanish — UBA theses do not accept English in figures.
ES = {"Agent": "Agente", "Random": "Aleatoria", "Trivial": "Trivial"}


def run_variant(model: str) -> str:
    """`vote-greedy-seed_0` → 'single'; `vote-greedy-seed_0_beta1.0` →
    'beta1.0'; `generalist-seed_0` → 'generalist'.

    Same rule as `analysis/transfer_report.variant_of`, and here for the same
    reason: a `train.py` tag names a DIFFERENT training regime, and pooling it
    into the default rows silently widens the population. It bit this script —
    the three `_beta1.0` (budget-TRAINED) runs measure the same 400 nodes as the
    three unbounded ones, so the node-sample guard below could not see them and
    the "Agente" curve was an average over two training regimes. Ditto fb-75,
    where a generalist checkpoint was averaged with two specialists.
    """
    if re.fullmatch(r"generalist-seed_\d+", model or ""):
        return "generalist"
    if model.startswith("generalist"):
        return model                       # a tagged retrain: its own variant"
    m = re.search(r"seed_\d+(?:_(.+))?$", model or "")
    tag = m.group(1) if m else None
    return tag if tag else "single"


def _es_num(x, nd=3):
    """A number for a FIGURE: Spanish decimal comma, like `_es_ticks_all` does
    for the tick labels. The legend of panel (a) printed `HE 0.373` next to an
    axis reading `0,8` until this was added (2026-09-21)."""
    return f"{x:.{nd}f}".replace(".", ",")


def _es_ticks_all(axes, nd=3):
    """Spanish decimal comma on both axes of every panel."""
    from matplotlib.ticker import FuncFormatter

    def _f(v, _):
        t = f"{v:.{nd}f}"
        if "." in t:                      # "100" with nd=0 must not become "1"
            t = t.rstrip("0").rstrip(".")
        return (t or "0").replace(".", ",")

    fmt = FuncFormatter(_f)
    for ax in np.atleast_1d(axes).ravel():
        ax.xaxis.set_major_formatter(fmt)
        ax.yaxis.set_major_formatter(fmt)


def load(dataset=None, alg=None, variants=("single",), include_pilot=False):
    """Group cost runs by (dataset, alg); seeds of the same cell are pooled.

    TWO filters, and both were live defects:

    1. Same TRAINING REGIME. Only runs whose model tag is in `variants` are
       pooled (default: the plain `seed_N` single-head unbounded runs). See
       `run_variant`.
    2. Same NODE SAMPLE. c(u) is a per-node quantity and the curves are averaged
       pointwise, so mixing a 400-node sample with a 60-node one is not an
       average, it is an error (and was: a leftover 60-node pilot run silently
       sat in the same cell as the real 400-node ones). Within a cell we keep the
       largest group sharing a node sample and report what was dropped.

    Seed 90 is `run_all.sh`'s undertrained pilot and is excluded by default, the
    same as in every other report.
    """
    raw = defaultdict(list)
    for f in sorted(TEST_ROOT.glob("**/cost_to_hide.json")):
        d = json.loads(f.read_text())
        env = d["env"]
        if dataset and env["dataset"] != dataset:
            continue
        if alg and env["detection_alg"] != alg:
            continue
        model = env.get("model", "")
        if not include_pilot and re.search(r"seed_90(?:_|$)", model):
            continue
        if variants and run_variant(model) not in variants:
            continue
        raw[(env["dataset"], env["detection_alg"])].append(d)

    cells = {}
    for cell, runs in raw.items():
        by_sample = defaultdict(list)
        for r in runs:
            by_sample[tuple(r["nodes"])].append(r)
        keep = max(by_sample.values(), key=len)
        if len(by_sample) > 1:
            dropped = sum(len(v) for v in by_sample.values()) - len(keep)
            print(f"  note: {cell[0]}/{cell[1]} — {dropped} run(s) on a different "
                  f"node sample excluded; kept the {len(keep)} on "
                  f"{len(keep[0]['nodes'])} nodes")
        cells[cell] = keep
    return cells


def sr_vs_beta(cost, weight, n, e, betas):
    """SR(β) under the graph-level rule, both budget conventions.

    2E/N is the undirected mean degree — the quantity the definition intends.
    E//N is what the reference implementation computes: half of it, floored.
    """
    w = np.asarray(weight, dtype=float)
    w = w / w.sum()
    c = np.array([np.inf if x is None else x for x in cost], dtype=float)
    out = {}
    for label, mean_deg in (("2E/N", 2 * e / n), ("E/N (agente original)", e / n)):
        out[label] = ([int(np.floor(b * mean_deg)) for b in betas],
                      [float(w[c <= np.floor(b * mean_deg)].sum()) for b in betas])
    return out


def figure(cell, runs, out_stem):
    degree = runs[0]["degree"]
    fig, ax = plt.subplots(figsize=(6.3, 3.2), layout="constrained")
    axes = np.array([ax])
    _es_ticks_all(axes)

    # HE by degree decile
    #
    # Computed HERE from the per-node arrays, NOT read from the JSON's
    # `he_by_degree_decile`. That field buckets by the SAMPLING stratum, and
    # `cost_to_hide.py --stratify uniform` (the default, and what every run on
    # disk used) assigns every node to stratum 0 — so the field held a single
    # bucket and this panel drew ONE point on a ±0.04 axis, under an annotation
    # about "deciles 0–1" that had nothing to draw. The degrees are in the file;
    # bucketing by degree rank is a property of the nodes, not of how they were
    # drawn, so it is right for a stratified run too.
    deg = np.asarray(degree, dtype=float)
    order = np.argsort(deg, kind="stable")
    dec_of = np.empty(deg.size, dtype=int)
    dec_of[order] = np.minimum((np.arange(deg.size) * 10) // max(1, deg.size), 9)
    present = sorted(set(dec_of.tolist()))
    for m in METHODS:
        if m not in runs[0]:
            continue
        per_run = []
        for r in runs:
            if m not in r:
                continue
            c = np.array([np.inf if x is None else x for x in r[m]["cost"]],
                         dtype=float)
            he_node = np.maximum(0.0, 1.0 - c / np.maximum(1.0, deg))
            he_node[~np.isfinite(c)] = 0.0
            per_run.append([float(he_node[dec_of == h].mean()) for h in present])
        vals = np.mean(per_run, axis=0)
        ax.plot(present, vals, STYLES[m], color=COLORS[m], lw=1.8,
                marker="o", markersize=3.5, label=ES[m])
    ax.set_xlabel("decil de grado (0 = el más bajo)")
    ax.set_ylabel("HE")
    ax.set_xticks(present)
    ax.legend(fontsize=9, frameon=False)

    for a in axes.ravel():
        a.grid(True, alpha=0.2)
        for sp in ("top", "right"):
            a.spines[sp].set_visible(False)

    # No suptitle: the caption gives the cell, tau, sample and seeds.
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(FIG_DIR / f"{out_stem}.{ext}", dpi=150,
                    bbox_inches="tight")
    plt.close(fig)
    return FIG_DIR / f"{out_stem}.pdf"


def summary_rows(cell, runs):
    ds, alg = cell
    env = runs[0]["env"]
    n, e = env["n"], env["e"]
    weight = runs[0]["weight"]
    lines = []
    for m in METHODS:
        if m not in runs[0]:
            continue
        he = np.mean([r[m]["summary"]["hiding_efficiency"] for r in runs])
        cov = np.mean([r[m]["summary"]["coverage"] for r in runs])
        mc = np.mean([r[m]["summary"]["mean_cost"] for r in runs])
        srs = {}
        for b in (0.5, 1.0, 2.0):
            two = sr_vs_beta(runs[0][m]["cost"], weight, n, e, [b])["2E/N"][1][0]
            org = sr_vs_beta(runs[0][m]["cost"], weight, n, e, [b])["E/N (agente original)"][1][0]
            srs[b] = (two, org)
        lines.append((ds, alg, m, he, cov, mc, srs))
    return lines


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--dataset", default=None)
    p.add_argument("--alg", default=None)
    args = p.parse_args()

    cells = load(args.dataset, args.alg)
    if not cells:
        print("No cost_to_hide.json found. Run experiments/cost_to_hide.py first.")
        return

    report = ["# Budget report", "",
              "Every number derives from per-node c(u) measured ONCE per node "
              "under an unbounded budget: the SR at any β is a property of that "
              "distribution, not a separate experiment.", ""]
    for cell, runs in sorted(cells.items()):
        path = figure(cell, runs, f"budget_{cell[0]}_{cell[1]}")
        print(f"→ {path}  ({len(runs)} seed(s))")
        report += [f"## {cell[0]} / {cell[1]}  ({len(runs)} seeds)", "",
                   "| method | HE | coverage | mean c(u) | SR(β=0.5) | SR(β=1) | SR(β=2) |",
                   "|---|---|---|---|---|---|---|"]
        for ds, alg, m, he, cov, mc, srs in summary_rows(cell, runs):
            cellstr = " | ".join(
                f"{srs[b][0]:.3f} *({srs[b][1]:.3f})*" for b in (0.5, 1.0, 2.0))
            report.append(f"| {m} | {he:.3f} | {cov:.3f} | {mc:.2f} | {cellstr} |")
        report += ["", "*Italic* = the original halved `E/N` budget convention.", ""]

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "budget_report.md").write_text("\n".join(report) + "\n")
    print("\n".join(report))
    print(f"\n→ {OUT_DIR / 'budget_report.md'}")


if __name__ == "__main__":
    main()
