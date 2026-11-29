"""
Feature ablation — do permutation-invariant community features help?

Trains and tests the gated PPO agent with the community features from
src/environment/community_features.py, everything else identical:

    base        the 8 standard features, no edge_attr (control)
    node        + 4 community node features (embeddedness, comm_size,
                  nbr_diversity, comm_adjacency)
    edge        + intra-community edge flag (GATv2 edge_dim=1)
    node+edge   both
    --per-feature adds one variant per single node feature.

Both stages are RESUMABLE. Training runs land next to the regular grid under
outputs/training/gated_ppo/{ds}/{alg}/seed_{s}_feat-{variant}[..tags]/ and are therefore
also picked up by analysis/reports/training_report.py. Testing uses fresh uniform
targets (the standard protocol), the SAME target sequence for every variant
(paired comparison), per-step goal checks, and a shared random floor.

Usage
-----
    python experiments/ablation_features.py                        # train+test, vote/greedy
    python experiments/ablation_features.py --stage train --seeds 0 1 2
    python experiments/ablation_features.py --stage test --eval-episodes 300
    python experiments/ablation_features.py --variants base edge   # subset
    python experiments/ablation_features.py --per-feature          # granular ablation
    python experiments/ablation_features.py --tau 0.3 --beta 0.5   # hard regime
"""

import argparse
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
sys.path.insert(0, str(Path(__file__).parent))

from src.environment.community_features import (                  # noqa: E402
    GraphEnvironmentV2Features, NODE_FEATURES,
)
from src.agent.gated_ppo_trainer import GatedPPOTrainer              # noqa: E402
from src.problems.crisp_hiding_v3 import CrispHidingProblemV3        # noqa: E402
from train import plot_training                                      # noqa: E402

OUT_DIR = ROOT / "outputs" / "analysis" / "feature_ablation"

VARIANTS = {
    "base":      ([], False),
    "node":      (NODE_FEATURES, False),
    "edge":      ([], True),
    "node+edge": (NODE_FEATURES, True),
    **{f: ([f], False) for f in NODE_FEATURES},   # --per-feature granular cells
}
DEFAULT_VARIANTS = ["base", "node", "edge", "node+edge"]


def make_env(dataset, alg, tau, beta, variant):
    node_feats, edge_flag = VARIANTS[variant]
    return GraphEnvironmentV2Features(
        graph_path=str(ROOT / "dataset" / "data" / f"{dataset}.gml"),
        community_detection_algorithm=alg, beta=beta, tau=tau,
        problem=CrispHidingProblemV3(), original_budget=False,
        budget_cap=400,
        node_features=node_feats, edge_flag=edge_flag)


def run_tag(variant, tau, beta):
    parts = [f"feat-{variant}"]
    if tau != 0.5:
        parts.append(f"tau{tau}")
    if beta != 1.0:
        parts.append(f"beta{beta}")
    return "-".join(parts)


def run_dir(dataset, alg, seed, variant, tau, beta) -> Path:
    return (ROOT / "outputs" / "training" / "gated_ppo" / dataset / alg
            / f"seed_{seed}_{run_tag(variant, tau, beta)}")


# ── train stage ───────────────────────────────────────────────────────────────

def train_one(dataset, alg, seed, variant, args) -> dict:
    out_dir = run_dir(dataset, alg, seed, variant, args.tau, args.beta)
    if args.resume and (out_dir / "training_results.json").exists():
        print(f"  [skip] {out_dir.relative_to(ROOT)} — already trained")
        return {"skipped": True}

    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)

    env = make_env(dataset, alg, args.tau, args.beta, variant)
    trainer = GatedPPOTrainer(env, seed=seed, mode_order="free",
                              run_tag=run_tag(variant, args.tau, args.beta))
    trainer._config["feature_variant"] = variant
    print(f"  feature_dim={env.feature_dim} edge_flag={env.edge_flag} "
          f"budget={env.edge_budget} | val {len(trainer.val_nodes)} nodes")
    rnd = trainer.validate(policy="random")
    print(f"  random floor: SR={rnd['sr']:.3f}")

    t0 = time.time()
    log = trainer.train(args.episodes)
    log["random_baseline_val"] = rnd
    log["wallclock_s"] = time.time() - t0
    trainer._save_log(log)
    plot_training(log, Path(trainer.get_log_dir()),
                  title=f"Features[{variant}] — {dataset}/{alg} "
                        f"τ={args.tau} β={args.beta} seed={seed}")
    final = log["val"][-1] if log["val"] else {}
    print(f"  done in {log['wallclock_s']/60:.1f} min | "
          f"val SR={final.get('sr', float('nan')):.3f} "
          f"| lift {final.get('sr', 0) - rnd['sr']:+.3f}")
    return {"skipped": False, "val_sr": final.get("sr"), "random_sr": rnd["sr"]}


# ── test stage ────────────────────────────────────────────────────────────────

def greedy_episode(trainer, env, target) -> dict:
    """Greedy rollout with per-step goal checks (env.step) — the honest stop."""
    env.change_target_node(node=target)
    env.reset()
    done, goal, steps = False, False, 0
    while not done and steps < env.max_steps:
        with torch.no_grad():
            sel = trainer._select(greedy=True)
        if sel is None:
            break
        _, _, done, goal, _ = env.step(sel["node"])
        steps += 1
    _, sim = env.problem.eval_goal(env)
    return dict(goal=int(goal), sim=sim, steps=steps)


def random_episode(env, target, rng) -> dict:
    from src.environment.base import ADD, REMOVE
    env.change_target_node(node=target)
    env.reset()
    done, goal, steps = False, False, 0
    while not done and steps < env.max_steps:
        acts = list(env.possible_actions[ADD] | env.possible_actions[REMOVE])
        if not acts:
            break
        _, _, done, goal, _ = env.step(rng.choice(acts)[1])
        steps += 1
    _, sim = env.problem.eval_goal(env)
    return dict(goal=int(goal), sim=sim, steps=steps)


def test_stage(dataset, alg, args) -> None:
    # SAME fresh-uniform target sequence for every variant → paired comparison.
    probe = make_env(dataset, alg, args.tau, args.beta, "base")
    rng = random.Random(args.seed)
    pool = sorted(probe.node_community)
    targets = [rng.choice(pool) for _ in range(args.eval_episodes)]

    rows, per_variant = [], {}
    floor = [random_episode(probe, t, rng) for t in targets]
    rows.append(("random", None, floor))

    for variant in args.variants:
        for seed in args.seeds:
            ckpt = run_dir(dataset, alg, seed, variant, args.tau, args.beta) / "best.pth"
            if not ckpt.exists():
                print(f"  [missing] {ckpt.relative_to(ROOT)} — train first")
                continue
            env = make_env(dataset, alg, args.tau, args.beta, variant)
            trainer = GatedPPOTrainer(env, seed=seed, mode_order="free")
            trainer.load_checkpoint(str(ckpt))
            trainer.policy.eval()
            eps = [greedy_episode(trainer, env, t) for t in targets]
            rows.append((variant, seed, eps))
            per_variant.setdefault(variant, []).extend(e["goal"] for e in eps)

    def sr(eps):
        return float(np.mean([e["goal"] for e in eps]))

    base_sr = np.mean(per_variant["base"]) if "base" in per_variant else None
    n = len(targets)
    print(f"\n{'variant':<16} {'seed':>4} {'SR':>7} {'vs random':>10} {'vs base':>8} "
          f"{'steps':>6}   ({n} episodes each)")
    floor_sr = sr(floor)
    for name, seed, eps in rows:
        s = sr(eps)
        vs_base = (f"{s - base_sr:+.3f}"
                   if base_sr is not None and name not in ("random",) else "")
        print(f"{name:<16} {'' if seed is None else seed:>4} {s:>7.3f} "
              f"{s - floor_sr:>+10.3f} {vs_base:>8} "
              f"{np.mean([e['steps'] for e in eps]):>6.1f}")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUT_DIR / f"{dataset}_{alg}_tau{args.tau}_beta{args.beta}.json"
    out.write_text(json.dumps(dict(
        dataset=dataset, alg=alg, tau=args.tau, beta=args.beta,
        eval_episodes=n, seed=args.seed, random_sr=floor_sr,
        results=[dict(variant=name, seed=seed, sr=sr(eps),
                      mean_steps=float(np.mean([e["steps"] for e in eps])),
                      mean_sim=float(np.mean([e["sim"] for e in eps])))
                 for name, seed, eps in rows],
    ), indent=2))
    print(f"\nSaved → {out.relative_to(ROOT)}")


# ── main ──────────────────────────────────────────────────────────────────────

def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--dataset", default="vote")
    p.add_argument("--alg", default="greedy")
    p.add_argument("--tau", type=float, default=0.5)
    p.add_argument("--beta", type=float, default=1.0)
    p.add_argument("--stage", choices=["train", "test", "all"], default="all")
    p.add_argument("--variants", nargs="+", default=None,
                   choices=sorted(VARIANTS), help=f"default: {DEFAULT_VARIANTS}")
    p.add_argument("--per-feature", action="store_true",
                   help="also ablate each node feature individually")
    p.add_argument("--seeds", nargs="+", type=int, default=[0])
    p.add_argument("--episodes", type=int, default=8000)
    p.add_argument("--eval-episodes", type=int, default=200)
    p.add_argument("--seed", type=int, default=42, help="eval-target sampling seed")
    p.add_argument("--no-resume", dest="resume", action="store_false")
    args = p.parse_args()

    args.variants = args.variants or list(DEFAULT_VARIANTS)
    if args.per_feature:
        args.variants += [f for f in NODE_FEATURES if f not in args.variants]

    if args.stage in ("train", "all"):
        grid = [(v, s) for v in args.variants for s in args.seeds]
        print(f"Feature-ablation training grid: {len(grid)} run(s) — "
              f"{args.dataset}/{args.alg} τ={args.tau} β={args.beta}")
        for i, (variant, seed) in enumerate(grid):
            print(f"\n[{i+1}/{len(grid)}] variant={variant} seed={seed}")
            try:
                train_one(args.dataset, args.alg, seed, variant, args)
            except Exception:
                traceback.print_exc()

    if args.stage in ("test", "all"):
        print(f"\nFeature-ablation test — {args.eval_episodes} paired episodes/variant")
        test_stage(args.dataset, args.alg, args)


if __name__ == "__main__":
    main()
