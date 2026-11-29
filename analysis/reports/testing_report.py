"""
Testing report — aggregates every outputs/evaluation/gated/**/evaluation_node_hiding.json
produced by experiments/test.py.

Data-only: reads evaluation JSONs, produces
  - a summary table (Markdown) with SR + Wilson 95% CI, NMI, steps, time
    per (model, dataset, alg, τ, β) and per method (Agent / Random),
  - SR bar charts per dataset (models side by side),
  - a τ×β SR heatmap per (model, dataset, alg) when the sweep grid has ≥ 4 cells
    (this absorbs the plotting half of the legacy sweep.py).

Usage
-----
    python analysis/reports/testing_report.py
    python analysis/reports/testing_report.py --dataset vote --alg greedy
    python analysis/reports/testing_report.py --model <model_id>   # per-dataset SR/F1 table
                                                             # for one model, all datasets
                                                             # it was tested on
Outputs → outputs/analysis/testing_report.md + PNGs
    (--model additionally writes outputs/analysis/model_report_<model_id>.md)
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import argparse
import json
import re
import math
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
TEST_ROOT = ROOT / "outputs" / "evaluation" / "gated"
OUT_DIR = ROOT / "outputs" / "analysis"

METHOD_COLORS = {"Agent": "#1B4F8A", "Random": "#9CA3AF"}
METRIC_COLORS = {"SR": "#1B4F8A", "F1": "#D97706"}


def wilson_ci(successes: int, n: int, z: float = 1.96):
    if n == 0:
        return float("nan"), float("nan")
    phat = successes / n
    denom = 1 + z * z / n
    center = (phat + z * z / (2 * n)) / denom
    half = z * math.sqrt(phat * (1 - phat) / n + z * z / (4 * n * n)) / denom
    return center - half, center + half


# Seed 90 is RESERVED for `run_all.sh --stages pilot`: a 1500-episode throwaway
# whose numbers are undertrained BY CONSTRUCTION ("read the shape, never the
# value", docs/PROJECT.md). Left in, it competes in the results tables on equal
# footing with properly trained runs — and it wins cells, because a short run on
# an easy destination gets lucky. Excluded everywhere by default.
PILOT_SEEDS = {90}


def is_pilot_model(model_id: str) -> bool:
    """'vote-greedy-seed_90_gated' → True; 'vote-greedy-seed_9' → False."""
    m = re.search(r"seed_(\d+)", model_id or "")
    return bool(m) and int(m.group(1)) in PILOT_SEEDS


def load_cells(dataset_filter=None, alg_filter=None, model_filter=None,
               include_pilot=False, include_full_budget=False):
    """Every evaluation JSON under outputs/evaluation/gated, as (env, data).

    `test.py --full-budget` cells (…/full_budget/) are EXCLUDED by default. They
    share model, dataset, detector, τ and β with the normal stop-at-success cell,
    so nothing downstream can tell them apart: when sec:res-fullbudget's cells
    landed (2026-09-17), tab:regimen's vote/greedy "sin presupuesto" SR silently
    became the mean of both protocols (0.858 → 0.818). Ask for them explicitly.
    """
    cells = []
    for f in sorted(TEST_ROOT.glob("**/evaluation_node_hiding.json")):
        with open(f) as fh:
            data = json.load(fh)
        env = data.get("env", {})
        if dataset_filter and env.get("dataset") not in dataset_filter:
            continue
        if alg_filter and env.get("detection_alg") not in alg_filter:
            continue
        if model_filter and env.get("model") not in model_filter:
            continue
        if not include_pilot and is_pilot_model(env.get("model")):
            continue
        if not include_full_budget and env.get("full_budget"):
            continue
        cells.append((env, data))
    return cells


def summarize(cells):
    rows = []
    for env, data in cells:
        for method, m in data.items():
            if method == "env" or not isinstance(m, dict) or "goal" not in m:
                continue
            goals = m["goal"]
            n = len(goals)
            lo, hi = wilson_ci(sum(goals), n)
            sr = float(np.mean(goals)) if n else float("nan")
            nmi = float(np.mean(m["nmi"])) if m.get("nmi") else float("nan")
            f1 = 2 * sr * nmi / (sr + nmi) if (sr + nmi) > 0 else float("nan")
            # HIDING EFFICIENCY — the budget-free headline metric. Derived from
            # the per-episode fields test.py already logs, so nothing had to
            # change upstream. Definition and rationale:
            # GatedPPOTrainer.cost_metrics. Only meaningful when the run was
            # unbounded (beta is None); with a budget, SR is the right metric
            # and HE is reported as a secondary efficiency column.
            #
            # CAVEAT — the goal-check schedule inflates `steps`, hence deflates
            # HE. Under the default "log" schedule detection runs at steps
            # 1,2,4,8,…, so an episode that actually succeeded at step 3 is only
            # noticed at step 4 and logs 4. The bias is systematic and grows
            # with c(u). It cancels in a COMPARISON (the baselines share the
            # schedule), but an absolute HE from a "log" run is a LOWER BOUND.
            # For an absolute number use experiments/cost_to_hide.py (per-step,
            # exact) or evaluate with --goal-check 1. `he_exact` below records
            # which it was.
            he = coverage = rel_cost = float("nan")
            if m.get("steps") and m.get("degree"):
                g = np.asarray(goals, dtype=float)
                st = np.asarray(m["steps"], dtype=float)
                dg = np.asarray(m["degree"], dtype=float).clip(min=1.0)
                per_node = np.where(g > 0, np.clip(1.0 - st / dg, 0.0, 1.0), 0.0)
                he = float(per_node.mean())
                coverage = float((g > 0).mean())
                rel_cost = float((st / dg)[g > 0].mean()) if (g > 0).any() else float("nan")
            rows.append({
                "model": env.get("model", "?"),
                "dataset": env.get("dataset"), "alg": env.get("detection_alg"),
                "tau": env.get("tau"), "beta": env.get("beta"),
                "method": method, "n": n,
                "sr": sr,
                "sr_lo": lo, "sr_hi": hi,
                "nmi": nmi, "f1": f1,
                "he": he, "coverage": coverage, "rel_cost": rel_cost,
                # True only when cost was measured with per-step detection;
                # otherwise `he` is a lower bound — see the note above.
                "he_exact": str(env.get("goal_check")) in ("1", "None"),
                "steps": float(np.mean(m["steps"])) if m.get("steps") else float("nan"),
                "time": float(np.mean(m["time"])) if m.get("time") else float("nan"),
            })
    return rows


def write_markdown(rows, out_file: Path):
    cols = ["model", "dataset", "alg", "tau", "beta", "method",
            "n", "he", "coverage", "rel_cost",
            "sr", "sr_lo", "sr_hi", "nmi", "f1", "steps", "time"]
    lines = ["# Testing report", "",
             "| " + " | ".join(cols) + " |",
             "|" + "---|" * len(cols)]
    # beta is None for the UNBOUNDED cells, which cannot be compared with a
    # float, so sort them together and first (unbounded is the analysis regime;
    # the budgeted rows are the comparison regime and read below them).
    for r in sorted(rows, key=lambda r: (r["dataset"], r["alg"], r["model"],
                                         r["tau"], r["beta"] is not None,
                                         r["beta"] or 0.0, r["method"])):
        cells = [f"{r[c]:.3f}" if isinstance(r[c], float) else str(r[c])
                 for c in cols]
        lines.append("| " + " | ".join(cells) + " |")
    out_file.write_text("\n".join(lines) + "\n")


def write_model_report(rows, model: str, out_file: Path):
    """Per-dataset SR/F1 breakdown for one model (Agent method), every
    dataset/alg/τ/β cell it was tested on."""
    rs = [r for r in rows if r["model"] == model and r["method"] == "Agent"]
    if not rs:
        return
    cols = ["dataset", "alg", "tau", "beta", "n", "sr", "sr_lo", "sr_hi", "nmi", "f1"]
    lines = [f"# Model report — {model}", "",
             "| " + " | ".join(cols) + " |",
             "|" + "---|" * len(cols)]
    for r in sorted(rs, key=lambda r: (r["dataset"], r["alg"], r["tau"],
                                       r["beta"] is not None, r["beta"] or 0.0)):
        cells = [f"{r[c]:.3f}" if isinstance(r[c], float) else str(r[c])
                 for c in cols]
        lines.append("| " + " | ".join(cells) + " |")
    out_file.write_text("\n".join(lines) + "\n")


METHOD_HATCH = {"Agent": None, "Random": "///"}


def plot_sr_f1_bars(rows, out_dir: Path):
    """One figure per (model, alg, τ, β): SR and F1 for Agent and Random
    across all datasets that combination was tested on, all in the same plot."""
    keyed = defaultdict(list)
    for r in rows:
        keyed[(r["model"], r["alg"], r["tau"], r["beta"])].append(r)

    for (mod, alg, tau, beta), rs in keyed.items():
        datasets = sorted({r["dataset"] for r in rs})
        metrics = ["SR", "F1"]
        methods = [m for m in ("Agent", "Random") if any(r["method"] == m for r in rs)]
        bars = [(method, metric) for method in methods for metric in metrics]
        if not bars or not datasets:
            # A cell can legitimately carry neither Agent nor Random rows — e.g.
            # the Trivial-only overlapping cells. Nothing to draw, and it must
            # not take the whole report down with a ZeroDivisionError.
            continue
        x = np.arange(len(datasets))
        width = 0.72 / len(bars)

        fig, ax = plt.subplots(figsize=(max(5, 1.6 * len(datasets) + 2), 3.8))
        for j, (method, metric) in enumerate(bars):
            vals, errs = [], []
            for ds in datasets:
                rr = next((r for r in rs if r["dataset"] == ds and r["method"] == method), None)
                if rr is None:
                    vals.append(np.nan); errs.append((0, 0)); continue
                if metric == "SR":
                    vals.append(rr["sr"])
                    # Clamp errors to 0.0 to prevent ValueError on floating point negs
                    lower_err = max(0.0, rr["sr"] - rr["sr_lo"])
                    upper_err = max(0.0, rr["sr_hi"] - rr["sr"])
                    errs.append((lower_err, upper_err))
                else:
                    vals.append(rr["f1"])
                    errs.append((0, 0))
            pos = x + (j - (len(bars) - 1) / 2) * width
            ax.bar(pos, vals, width * 0.92,
                   yerr=np.array(errs).T, capsize=3,
                   color=METRIC_COLORS.get(metric, "#555555"),
                   hatch=METHOD_HATCH.get(method), edgecolor="white",
                   label=f"{method} {metric}")
        ax.set_xticks(x)
        ax.set_xticklabels(datasets, rotation=20, ha="right", fontsize=7)
        ax.set_ylabel("Score")
        ax.set_ylim(0, 1.05)
        ax.set_title(f"{mod} / {alg} — τ={tau} β={beta}", fontsize=10)
        ax.grid(True, axis="y", alpha=0.2)
        ax.legend(fontsize=7, frameon=False, ncol=len(methods))
        for spine in ("top", "right"):
            ax.spines[spine].set_visible(False)
        fig.tight_layout()
        fig.savefig(out_dir / f"sr_f1_{mod}_{alg}_tau{tau}_beta{beta}.png", dpi=150)
        plt.close(fig)

def plot_tau_beta_heatmaps(rows, out_dir: Path):
    """τ×β SR heatmap per (model, dataset, alg) when the grid has ≥ 4 cells.

    BUDGETED cells only. SR is the metric of the budgeted regime; the unbounded
    cells (β = None) have no place on a β axis and their SR saturates, so
    putting them in the same picture would read as "the agent is better at
    β = ∞" when it only means the constraint is gone. Read HE for those.
    """
    keyed = defaultdict(dict)
    for r in rows:
        if r["method"] != "Agent" or r["beta"] is None:
            continue
        keyed[(r["model"], r["dataset"], r["alg"])][(r["tau"], r["beta"])] = r["sr"]

    for (mod, ds, alg), grid in keyed.items():
        taus = sorted({t for t, _ in grid})
        betas = sorted({b for _, b in grid})
        if len(taus) * len(betas) < 4:
            continue
        mat = np.full((len(taus), len(betas)), np.nan)
        for (t, b), sr in grid.items():
            mat[taus.index(t), betas.index(b)] = sr

        fig, ax = plt.subplots(figsize=(1.1 * len(betas) + 2.5, 0.9 * len(taus) + 2))
        im = ax.imshow(mat, cmap="Blues", vmin=0, vmax=1, aspect="auto")
        ax.set_xticks(range(len(betas)), [str(b) for b in betas], fontsize=8)
        ax.set_yticks(range(len(taus)), [str(t) for t in taus], fontsize=8)
        ax.set_xlabel("β (budget multiplier)", fontsize=9)
        ax.set_ylabel("τ (similarity threshold)", fontsize=9)
        ax.set_title(f"SR — {mod} on {ds}/{alg}", fontsize=9)
        for i in range(len(taus)):
            for j in range(len(betas)):
                if not np.isnan(mat[i, j]):
                    ax.text(j, i, f"{mat[i, j]:.2f}", ha="center", va="center",
                            fontsize=8,
                            color="white" if mat[i, j] > 0.6 else "#1a1a1a")
        fig.colorbar(im, ax=ax, shrink=0.85)
        fig.tight_layout()
        fig.savefig(out_dir / f"heatmap_{mod}_{ds}_{alg}.png", dpi=150)
        plt.close(fig)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--dataset", nargs="+", default=None)
    p.add_argument("--alg", nargs="+", default=None)
    p.add_argument("--model", nargs="+", default=None,
                   help="filter to these model id(s); each also gets its own "
                        "per-dataset SR/F1 report (outputs/analysis/model_report_<model>.md)")
    p.add_argument("--include-pilot", action="store_true",
                   help="include reserved seed 90 (pipeline smoke reports only)")
    args = p.parse_args()

    cells = load_cells(args.dataset, args.alg, args.model,
                       include_pilot=args.include_pilot)
    if not cells:
        sys.exit(f"No evaluation_node_hiding.json found under {TEST_ROOT}. "
                 "Run experiments/test.py first.")
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    rows = summarize(cells)
    write_markdown(rows, OUT_DIR / "testing_report.md")
    plot_sr_f1_bars(rows, OUT_DIR)
    plot_tau_beta_heatmaps(rows, OUT_DIR)

    print(f"{len(cells)} cell(s), {len(rows)} rows → {OUT_DIR}")
    for r in sorted(rows, key=lambda r: (r["dataset"], r["method"])):
        print(f"  {r['model']:<28} {r['dataset']:>6}/{r['alg']:<8} "
              f"τ={r['tau']} β={r['beta']} {r['method']:<6} "
              f"SR {r['sr']:.3f} [{r['sr_lo']:.3f},{r['sr_hi']:.3f}] F1 {r['f1']:.3f}")

    if args.model:
        for model in args.model:
            out_file = OUT_DIR / f"model_report_{model}.md"
            write_model_report(rows, model, out_file)
            print(f"model report → {out_file}")


if __name__ == "__main__":
    main()
