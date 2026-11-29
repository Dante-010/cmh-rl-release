"""
Goal-check impact study — how much does the eval-time stop-check schedule
(GraphEnvironment.goal_check, see docs/PROJECT.md "Goal-check schedule") trade
compute cost against stopping precision for a FIXED trained checkpoint?

The schedule only affects trainer.test()'s greedy rollout (src/environment
/base.py act()) for full-graph (non --local) models — training always
detects every step for the reward, and --local models run their own per-step
local detection. This script re-evaluates one checkpoint under several
schedules on the SAME fresh-random-target sequence (same seed), so any
difference in SR/steps/side-effects is attributable to the schedule alone:

    log     detection at steps 1, 2, 4, 8, … + the final step (default)
    final   detection only once the budget is exhausted (cheapest, most edits)
    k       every k steps

More edits (overshooting a schedule that checks late) can also worsen the
side-effect metrics (CDF/NCP/EPR/SCL), which this script also reports.

Usage
-----
    python analysis/diagnostics/goal_check_impact.py --model outputs/training/gated_ppo/vote/greedy/seed_0/best.pth
    python analysis/diagnostics/goal_check_impact.py --model <ckpt> --schedules log final 2 4 8
    python analysis/diagnostics/goal_check_impact.py --model <ckpt> --eval-steps 200
Outputs → outputs/analysis/goal_check_impact.md + .png (+ printed table)
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import argparse
import random
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
# Siblings under experiments/ are imported by module name (the repo has no
# package __init__), matching hard_regime.py / ablation_features.py.
sys.path.insert(0, str(ROOT / "experiments"))

from experiments.test import build_trainer                                # noqa: E402
from experiments.side_effects import eval_episode                         # noqa: E402

OUT_DIR = ROOT / "outputs" / "analysis"


def infer_dataset_alg(ckpt_path: str):
    parts = Path(ckpt_path).parts
    i = parts.index("gated_ppo")
    return parts[i + 1], parts[i + 2]


def parse_schedule(s: str):
    return s if s in ("log", "final") else int(s)


def run(ckpt_path: str, dataset: str, alg: str, tau: float, beta: float,
        schedules: list, eval_steps: int, seed: int) -> list:
    rows = []
    for sched in schedules:
        gc = parse_schedule(sched)
        trainer, env = build_trainer(ckpt_path, dataset, alg, tau, beta, goal_check=gc)
        if trainer._config.get("local"):
            sys.exit(f"{ckpt_path} is a --local checkpoint — goal_check only "
                      "applies to full-graph models (local models run their "
                      "own per-step local detection).")
        eligible = sorted(env.node_community)
        rng = random.Random(seed)   # same target sequence across schedules

        goals, steps_l, times, cdfs, ncps, eprs, scls = [], [], [], [], [], [], []
        for _ in range(eval_steps):
            node = rng.choice(eligible)
            env.change_target_node(node=node)
            rec = eval_episode(trainer, env, ckpt_path)
            goals.append(rec["goal"]); steps_l.append(rec["steps"]); times.append(rec["time"])
            cdfs.append(rec["cdf"]); ncps.append(rec["ncp"]); eprs.append(rec["epr"]); scls.append(rec["scl"])

        row = {
            "schedule": sched, "sr": float(np.mean(goals)),
            "mean_steps": float(np.mean(steps_l)), "s_per_episode": float(np.mean(times)),
            "cdf": float(np.mean(cdfs)), "ncp": float(np.mean(ncps)),
            "epr": float(np.mean(eprs)), "scl": float(np.mean(scls)),
            "n": eval_steps,
        }
        rows.append(row)
        print(f"  schedule={sched:<6} SR={row['sr']:.3f} steps={row['mean_steps']:.2f} "
              f"s/ep={row['s_per_episode']:.3f} CDF={row['cdf']:.3f} SCL={row['scl']:.3f}")
    return rows


def plot(rows: list, out_path: Path, title: str):
    labels = [str(r["schedule"]) for r in rows]
    x = np.arange(len(rows))
    fig, axes = plt.subplots(1, 2, figsize=(10, 4), constrained_layout=True)
    fig.suptitle(title, fontsize=11)

    ax = axes[0]
    ax.bar(x - 0.15, [r["sr"] for r in rows], width=0.3, color="#1B4F8A", label="SR")
    ax2 = ax.twinx()
    ax2.bar(x + 0.15, [r["mean_steps"] for r in rows], width=0.3, color="#D97706", label="mean steps")
    ax.set_xticks(x); ax.set_xticklabels(labels); ax.set_ylabel("SR", color="#1B4F8A")
    ax2.set_ylabel("mean steps", color="#D97706")
    ax.set_ylim(-0.02, 1.02)

    ax = axes[1]
    ax.plot(x, [r["s_per_episode"] for r in rows], "o-", color="#6A0DAD", label="s/episode (compute cost)")
    ax.set_xticks(x); ax.set_xticklabels(labels)
    ax.set_ylabel("seconds/episode"); ax.legend(fontsize=8, frameon=False)
    ax.grid(alpha=0.2)

    fig.savefig(out_path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def to_markdown(rows: list) -> str:
    cols = ["schedule", "sr", "mean_steps", "s_per_episode", "cdf", "ncp", "epr", "scl", "n"]
    header = "| " + " | ".join(cols) + " |"
    sep = "|" + "|".join("---" for _ in cols) + "|"
    body = ["| " + " | ".join(
        f"{r[c]:.4f}" if isinstance(r[c], float) else str(r[c]) for c in cols
    ) + " |" for r in rows]
    return "\n".join(["# Goal-check schedule impact", "", header, sep, *body])


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--model", required=True, help="path to a full-graph checkpoint (best.pth)")
    p.add_argument("--dataset", default=None, help="default: inferred from checkpoint path")
    p.add_argument("--alg", default=None, help="default: inferred from checkpoint path")
    p.add_argument("--tau", type=float, default=0.5)
    p.add_argument("--beta", type=float, default=1.0)
    p.add_argument("--schedules", nargs="+", default=["log", "final", "1", "2", "4"])
    p.add_argument("--eval-steps", type=int, default=100)
    p.add_argument("--seed", type=int, default=42)
    args = p.parse_args()

    ds_default, alg_default = infer_dataset_alg(args.model)
    dataset, alg = args.dataset or ds_default, args.alg or alg_default

    print(f"Goal-check impact: {args.model}\n  {dataset}/{alg} τ={args.tau} β={args.beta}"
          f"  schedules={args.schedules}")
    rows = run(args.model, dataset, alg, args.tau, args.beta,
               args.schedules, args.eval_steps, args.seed)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    # vote/greedy is tab:gc and keeps the name make_figures/paper_tables read;
    # any other cell (e.g. the dense polblogs check) gets its own file.
    stem = ("goal_check_impact" if (dataset, alg) == ("vote", "greedy")
            else f"goal_check_impact_{dataset}_{alg}")
    title = f"Goal-check impact — {dataset}/{alg} τ={args.tau} β={args.beta}"
    plot(rows, OUT_DIR / f"{stem}.png", title)
    text = to_markdown(rows).replace("# Goal-check schedule impact",
                                     f"# Goal-check schedule impact\n\n`{args.model}` on "
                                     f"{dataset}/{alg}, τ={args.tau}, β={args.beta}, "
                                     f"{args.eval_steps} episodes")
    (OUT_DIR / f"{stem}.md").write_text(text)
    print("\n" + text)
    print(f"\n→ {OUT_DIR/(stem + '.md')}, {OUT_DIR/(stem + '.png')}")


if __name__ == "__main__":
    main()
