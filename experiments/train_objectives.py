"""
Train one gated agent per OBJECTIVE (see src/problems/objectives.py).

Same machinery as experiments/train.py (V2 env + GatedPPOTrainer, resumable),
but the grid dimension is the training objective instead of the mode order:

    sr            success-first baseline (== CrispHidingProblemV3)
    budget        4× step cost → frugal policies (fewer edits per episode)
    f1            terminal F1(SR, NMI) — the external baselines' scalar objective
    side_effects  terminal 1 − 0.5·(1 − NMI) — linear global-disruption penalty

All objectives share the SAME eval_goal, validation protocol and checkpoint
selection (val SR), so their SR columns are directly comparable; what differs
is which behaviour the reward prefers among policies with similar SR.
Checkpoints land in outputs/training/gated_ppo/{ds}/{alg}/seed_{s}_obj-{objective}/ and are
picked up automatically by experiments/test.py and test_side_effects.py.

Only the full-graph pipeline is supported: NMI-based objectives are undefined
under V3's subgraph-local detection (see objectives.py).

Usage
-----
    python experiments/train_objectives.py                                # all 4 on vote/louvain
    python experiments/train_objectives.py --objectives budget f1 --seeds 0 1 2
"""

import argparse
import itertools
import json
import random
import sys
import time
import traceback
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.environment.full import GraphEnvironmentV2           # noqa: E402
from src.agent.gated_ppo_trainer import GatedPPOTrainer               # noqa: E402
from src.problems.objectives import OBJECTIVES, make_problem          # noqa: E402
from experiments.train import plot_training                           # noqa: E402


def run_one(dataset: str, alg: str, seed: int, objective: str, args) -> dict:
    random.seed(seed); np.random.seed(seed); torch.manual_seed(seed)

    env = GraphEnvironmentV2(
        graph_path=str(ROOT / "dataset" / "data" / f"{dataset}.gml"),
        community_detection_algorithm=alg,
        beta=args.beta, tau=args.tau,
        problem=make_problem(objective),
        original_budget=False,
        budget_cap=400,
    )
    trainer = GatedPPOTrainer(env, seed=seed, mode_order="free",
                              run_tag=f"obj-{objective}",
                              method_label=f"GatedDual-{objective}")
    trainer._config["objective"] = objective   # self-describing checkpoints

    out_dir = Path(trainer.get_log_dir())
    if args.resume and (out_dir / "training_results.json").exists():
        print(f"  [skip] {out_dir} — already trained")
        return {"skipped": True, "dir": str(out_dir)}

    rnd = trainer.validate(policy="random")
    print(f"  budget={env.edge_budget} | random floor SR={rnd['sr']:.3f}")

    t0 = time.time()
    log = trainer.train(args.episodes)
    log["objective"] = objective
    log["random_baseline_val"] = rnd
    log["wallclock_s"] = time.time() - t0
    trainer._save_log(log)
    plot_training(log, out_dir,
                  title=f"GatedPPO[{objective}] — {dataset}/{alg} "
                        f"τ={args.tau} β={args.beta or chr(8734)} seed={seed}")

    final = log["val"][-1] if log["val"] else {}
    print(f"  done in {log['wallclock_s']/60:.1f} min | val SR={final.get('sr', float('nan')):.3f}")
    return {"skipped": False, "dir": str(out_dir), "val_sr": final.get("sr")}


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--objectives", nargs="+", default=sorted(OBJECTIVES),
                   choices=sorted(OBJECTIVES))
    p.add_argument("--datasets",   nargs="+", default=["vote"])
    p.add_argument("--algs",       nargs="+", default=["louvain"])
    p.add_argument("--seeds",      nargs="+", type=int, default=[0])
    p.add_argument("--episodes",   type=int, default=8000)
    p.add_argument("--tau",        type=float, default=0.5)
    p.add_argument("--beta",       default="none",
                   help="'none' (default) = unbounded training budget; a float "
                        "trains under ⌊β·2E/N⌋. See experiments/train.py.")
    p.add_argument("--no-resume",  dest="resume", action="store_false")
    args = p.parse_args()
    args.beta = None if str(args.beta).lower() in ("none", "unbounded") else float(args.beta)

    grid = list(itertools.product(args.datasets, args.algs, args.seeds,
                                  args.objectives))
    print(f"Objective-training grid: {len(grid)} run(s)")
    results = []
    for i, (ds, alg, seed, obj) in enumerate(grid):
        print(f"\n[{i+1}/{len(grid)}] {ds} / {alg} / seed {seed} / obj={obj}")
        try:
            results.append(run_one(ds, alg, seed, obj, args))
        except Exception:
            traceback.print_exc()
            results.append({"error": True, "dir": f"{ds}/{alg}/seed_{seed}/obj-{obj}"})

    print("\n" + "=" * 70)
    for r in results:
        state = "FAILED " if r.get("error") else ("skipped" if r.get("skipped") else "ok     ")
        print(f"  {state} {r['dir']}"
              + (f"  val SR {r['val_sr']:.3f}" if r.get("val_sr") is not None else ""))
    print("\nEvaluate with: python experiments/test_side_effects.py")


if __name__ == "__main__":
    main()
