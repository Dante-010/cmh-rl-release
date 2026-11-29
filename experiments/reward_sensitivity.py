"""Short paired retraining test for the fixed-step-cost reward.

This is deliberately smaller than the thesis grid.  It compares the production
reward against a horizon-normalized reward while holding graph, detector,
targets, seed, architecture, PPO recipe, validation protocol and horizon fixed.

Defaults target polblogs/FastGreedy because stored evaluations contain many
successful trajectories beyond the fixed reward's 21-step zero crossing.  The
cap is 800, above 2*max_degree(polblogs)=702, so reward and cap effects are not
confounded.  Two seeds and 1,200 episodes are a screening experiment, not a new
headline result.

Examples
--------
    python experiments/reward_sensitivity.py
    python experiments/reward_sensitivity.py --episodes 300 --seeds 70
    python experiments/reward_sensitivity.py --datasets email --algs greedy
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

from experiments.train import plot_training  # noqa: E402
from src.agent.gated_ppo_trainer import GatedPPOTrainer  # noqa: E402
from src.environment.full import GraphEnvironmentV2  # noqa: E402
from src.problems.crisp_hiding_v3 import (                       # noqa: E402
    FixedStepCrispHidingProblemV3,
)
from src.problems.horizon_normalized_hiding import (  # noqa: E402
    HorizonNormalizedHidingProblem,
)


REWARDS = {
    "fixed": FixedStepCrispHidingProblemV3,
    "normalized": HorizonNormalizedHidingProblem,
}


def _run_tag(reward: str, cap: int, episodes: int, tau: float) -> str:
    # Episode count is part of the identity: a short screening run must never
    # make a later full run resume from an undertrained artifact.
    return f"sens-reward-{reward}-cap{cap}-ep{episodes}-tau{tau}"


def run_one(dataset: str, alg: str, seed: int, reward: str, args) -> dict:
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)

    graph_path = ROOT / "dataset" / "data" / f"{dataset}.gml"
    if not graph_path.exists():
        raise FileNotFoundError(graph_path)

    problem = REWARDS[reward]()
    env = GraphEnvironmentV2(
        graph_path=str(graph_path),
        community_detection_algorithm=alg,
        beta=None,
        tau=args.tau,
        problem=problem,
        original_budget=False,
        budget_cap=args.budget_cap,
        horizon_factor=args.horizon_factor,
        horizon_min=args.horizon_min,
        patience=args.patience,
    )
    run_tag = _run_tag(reward, args.budget_cap, args.episodes, args.tau)
    trainer = GatedPPOTrainer(
        env,
        seed=seed,
        mode_order="free",
        run_tag=run_tag,
        method_label=f"GatedDual-reward-{reward}",
        val_fraction=args.val_fraction,
        val_max_nodes=args.val_max_nodes,
        val_every_updates=args.val_every_updates,
        minibatch_size=args.minibatch_size,
        max_batch_edges=args.max_batch_edges,
        eval_goal_check="1",
    )
    trainer._config.update({
        "sensitivity_experiment": "reward",
        "reward_scheme": reward,
        "reward_total_failure_cost": (
            1.0 if reward == "normalized" else None),
        "budget_cap": args.budget_cap,
        "horizon_factor": args.horizon_factor,
        "horizon_min": args.horizon_min,
        "patience": args.patience,
    })

    out_dir = Path(trainer.get_log_dir())
    out_file = out_dir / "training_results.json"
    if args.resume and out_file.exists():
        previous = json.loads(out_file.read_text()).get("config", {})
        if (previous.get("total_episodes") == args.episodes
                and previous.get("reward_scheme") == reward
                and previous.get("budget_cap") == args.budget_cap
                and previous.get("tau") == args.tau
                and previous.get("horizon_factor") == args.horizon_factor
                and previous.get("horizon_min") == args.horizon_min
                and previous.get("patience") == args.patience):
            print(f"  [skip] {out_dir} — matching run exists")
            return {"state": "skipped", "dir": str(out_dir)}

    print(f"  reward={reward} cap={args.budget_cap} "
          f"train={len(trainer.train_nodes)} val={len(trainer.val_nodes)}")
    random_floor = trainer.validate(policy="random")
    trivial_floor = trainer.validate(policy="trivial")

    started = time.time()
    log = trainer.train(args.episodes)
    log["sensitivity_experiment"] = "reward"
    log["reward_scheme"] = reward
    log["random_baseline_val"] = random_floor
    log["trivial_baseline_val"] = trivial_floor
    log["wallclock_s"] = time.time() - started
    trainer._save_log(log)
    plot_training(
        log,
        out_dir,
        title=(f"Reward sensitivity — {dataset}/{alg} seed={seed} "
               f"reward={reward} cap={args.budget_cap}"),
    )

    best = max(
        log["val"],
        key=lambda row: (row.get("hiding_efficiency", -1.0),
                         -row.get("mean_sim", float("inf"))),
        default={},
    )
    return {
        "state": "ok",
        "dir": str(out_dir),
        "he": best.get("hiding_efficiency"),
        "coverage": best.get("coverage", best.get("sr")),
        "mean_cost": best.get("mean_cost"),
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--datasets", nargs="+", default=["polblogs"])
    parser.add_argument("--algs", nargs="+", default=["greedy"])
    parser.add_argument("--seeds", nargs="+", type=int, default=[70, 71])
    parser.add_argument("--rewards", nargs="+", choices=sorted(REWARDS),
                        default=["fixed", "normalized"])
    parser.add_argument("--episodes", type=int, default=1200)
    parser.add_argument("--tau", type=float, default=0.5)
    parser.add_argument("--budget-cap", type=int, default=800,
                        help="held fixed across reward variants; 800 exceeds "
                             "2*max_degree on the default polblogs graph")
    parser.add_argument("--horizon-factor", type=float, default=2.0)
    parser.add_argument("--horizon-min", type=int, default=10)
    parser.add_argument("--patience", type=int, default=None)
    parser.add_argument("--val-fraction", type=float, default=0.2)
    parser.add_argument("--val-max-nodes", type=int, default=80)
    parser.add_argument("--val-every-updates", type=int, default=16)
    parser.add_argument("--minibatch-size", type=int, default=32)
    parser.add_argument("--max-batch-edges", type=int, default=300_000)
    parser.add_argument("--no-resume", dest="resume", action="store_false")
    args = parser.parse_args()

    grid = list(itertools.product(
        args.datasets, args.algs, args.seeds, args.rewards))
    print(f"Reward sensitivity: {len(grid)} paired run(s)")
    results = []
    for i, (dataset, alg, seed, reward) in enumerate(grid, 1):
        print(f"\n[{i}/{len(grid)}] {dataset}/{alg} seed={seed} {reward}")
        try:
            results.append(run_one(dataset, alg, seed, reward, args))
        except Exception as exc:
            traceback.print_exc()
            results.append({"state": "failed", "dir": f"{dataset}/{alg}",
                            "error": str(exc)})

    print("\n" + "=" * 72)
    for result in results:
        metrics = ""
        if result.get("he") is not None:
            metrics = (f" HE={result['he']:.3f} "
                       f"coverage={result['coverage']:.3f} "
                       f"cost={result['mean_cost']:.2f}")
        print(f"  {result['state']:<7} {result['dir']}{metrics}")
    print("\nAnalyze with: python analysis/reports/reward_horizon_sensitivity.py")


if __name__ == "__main__":
    main()
