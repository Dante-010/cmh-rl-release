"""
Training report — aggregates every outputs/training/gated_ppo/**/training_results.json.

Data-only: reads training logs, produces a summary table (Markdown) and an
overlay figure of validation-SR curves. No models are run.

Per run it reports:
    final/best validation SR, lift over the random-policy floor,
    feasible vs infeasible SR split, and — for --local runs — the
    local↔global agreement and trivially-hidden rates (heuristic fidelity).

Usage
-----
    python analysis/reports/training_report.py
    python analysis/reports/training_report.py --dataset vote     # filter
Outputs → outputs/analysis/training_report.md + training_val_curves.png
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import argparse
import json
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[2]

LOG_ROOT = ROOT / "outputs" / "training" / "gated_ppo"
OUT_DIR = ROOT / "outputs" / "analysis"

# fixed categorical order for run variants (identity, never cycled)
VARIANT_COLORS = {
    "free":         "#1B4F8A",
    "remove_first": "#D97706",
}


PILOT_SEEDS = {90}   # run_all.sh --stages pilot; see analysis/reports/testing_report.py


def load_runs(dataset_filter=None, include_pilot=False):
    runs = []
    for f in sorted(LOG_ROOT.glob("**/training_results.json")):
        parts = f.relative_to(LOG_ROOT).parts   # (dataset, alg, seed_x[_tag], file)
        if len(parts) != 4:
            continue
        dataset, alg, run_dir = parts[0], parts[1], parts[2]
        # seed 90 is the pilot slice (see analysis/reports/testing_report.py)
        m = re.match(r"seed_(\d+)", run_dir)
        if m and int(m.group(1)) in PILOT_SEEDS and not include_pilot:
            continue
        if dataset_filter and dataset not in dataset_filter:
            continue
        with open(f) as fh:
            log = json.load(fh)
        runs.append({"dataset": dataset, "alg": alg, "run": run_dir,
                     "log": log, "path": f})
    return runs


def summarize(run):
    log = run["log"]
    cfg = log.get("config", {})
    val = log.get("val", [])
    rnd = log.get("random_baseline_val", {})
    last = val[-1] if val else {}
    best = max((v.get("sr", float("nan")) for v in val), default=float("nan"))
    row = {
        "dataset": run["dataset"], "alg": run["alg"], "run": run["run"],
        "mode": cfg.get("mode_order", "?"),
        "episodes": log["episodes"][-1] if log.get("episodes") else 0,
        "train_sr_final": float(np.mean(log["train_sr"][-10:])) if log.get("train_sr") else float("nan"),
        "val_sr_final": last.get("sr", float("nan")),
        "val_sr_best": best,
        "random_sr": rnd.get("sr", float("nan")),
        "val_he": last.get("hiding_efficiency", float("nan")),
        "random_he": rnd.get("hiding_efficiency", float("nan")),
        "val_coverage": last.get("coverage", float("nan")),
        "val_cost": last.get("mean_cost", float("nan")),
        "random_cost": rnd.get("mean_cost", float("nan")),
        "sr_feasible": last.get("sr_feasible", float("nan")),
        "sr_infeasible": last.get("sr_infeasible", float("nan")),
        "agreement": last.get("agreement"),
        "trivially_hidden": last.get("trivially_hidden"),
        "wallclock_min": log.get("wallclock_s", float("nan")) / 60,
    }
    row["lift"] = row["val_sr_final"] - row["random_sr"]
    # Under the default UNBOUNDED training budget SR saturates. The headline
    # comparison is HIDING EFFICIENCY (higher = better, failures score 0);
    # cost saving is kept as a readable diagnostic.
    row["he_lift"] = row["val_he"] - row["random_he"]
    row["cost_saving"] = row["random_cost"] - row["val_cost"]
    return row


def write_markdown(rows, out_file: Path):
    cols = ["dataset", "alg", "run", "mode", "episodes", "train_sr_final",
            "val_he", "random_he", "he_lift", "val_coverage",
            "val_sr_final", "val_sr_best", "random_sr", "lift",
            "val_cost", "random_cost", "cost_saving",
            "sr_feasible", "sr_infeasible", "agreement", "trivially_hidden",
            "wallclock_min"]
    lines = ["# Training report", "",
             "| " + " | ".join(cols) + " |",
             "|" + "---|" * len(cols)]
    for r in rows:
        cells = []
        for c in cols:
            v = r[c]
            if v is None:
                cells.append("—")
            elif isinstance(v, float):
                cells.append(f"{v:.3f}" if not np.isnan(v) else "—")
            else:
                cells.append(str(v))
        lines.append("| " + " | ".join(cells) + " |")
    out_file.write_text("\n".join(lines) + "\n")


def plot_val_curves(runs, out_file: Path):
    datasets = sorted({r["dataset"] for r in runs})
    ncols = min(3, max(1, len(datasets)))
    nrows = (len(datasets) + ncols - 1) // ncols
    fig, axes = plt.subplots(nrows, ncols, figsize=(5 * ncols, 3.6 * nrows),
                             squeeze=False, constrained_layout=True)

    for ax, ds in zip(axes.flat, datasets):
        for r in [x for x in runs if x["dataset"] == ds]:
            val = r["log"].get("val", [])
            if not val:
                continue
            mode = r["log"].get("config", {}).get("mode_order", "free")
            color = VARIANT_COLORS.get(mode, "#555555")
            ax.plot([v["episode"] for v in val], [v["sr"] for v in val],
                    color=color, linewidth=1.4, marker="o", markersize=2.5,
                    alpha=0.85, label=f"{r['alg']}/{r['run']}")
            rnd = r["log"].get("random_baseline_val", {}).get("sr")
            if rnd is not None:
                ax.axhline(rnd, color="#888888", linewidth=0.8, linestyle="--")
        ax.set_title(ds, fontsize=10)
        ax.set_xlabel("Episode", fontsize=8)
        ax.set_ylabel("Validation SR", fontsize=8)
        ax.set_ylim(-0.02, 1.02)
        ax.grid(True, alpha=0.2)
        ax.legend(fontsize=6, frameon=False)
        for spine in ("top", "right"):
            ax.spines[spine].set_visible(False)
    for ax in axes.flat[len(datasets):]:
        ax.set_visible(False)

    fig.savefig(out_file, dpi=150, bbox_inches="tight")
    plt.close(fig)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--dataset", nargs="+", default=None)
    p.add_argument("--include-pilot", action="store_true",
                   help="include reserved seed 90 (pipeline smoke reports only)")
    args = p.parse_args()

    runs = load_runs(args.dataset, include_pilot=args.include_pilot)
    if not runs:
        sys.exit(f"No training_results.json found under {LOG_ROOT}")
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    rows = sorted((summarize(r) for r in runs),
                  key=lambda r: (r["dataset"], r["alg"], r["run"]))
    write_markdown(rows, OUT_DIR / "training_report.md")
    plot_val_curves(runs, OUT_DIR / "training_val_curves.png")

    print(f"{len(rows)} run(s) → {OUT_DIR / 'training_report.md'}")
    for r in rows:
        print(f"  {r['dataset']:>6}/{r['alg']:<8} {r['run']:<22} "
              f"HE {r['val_he']:.3f} (random {r['random_he']:.3f}, "
              f"lift {r['he_lift']:+.3f}) | cov {r['val_coverage']:.2f} "
              f"cost {r['val_cost']:.2f} (random {r['random_cost']:.2f})")


if __name__ == "__main__":
    main()
