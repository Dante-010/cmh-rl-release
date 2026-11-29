"""
Hard-regime finder — locate a (tau, beta) cell where learning is VISIBLE,
then train/test there.

At vote's default cell (τ=0.5, β=1) the random floor is ~0.7 and the advantage
signal is mostly detection noise. This script sweeps τ × β measuring, per cell:

    random floor SR      (uniform valid-action policy, per-step goal checks)
    oracle SR            (one-step greedy lookahead — the headroom ceiling)

and recommends cells whose floor sits in [--floor-lo, --floor-hi] (default
0.15–0.45: hard but feasible), ranked by oracle−random headroom. With --run it
then launches experiments/train.py and experiments/test.py on the winning cell
(runs get a tau/beta-tagged log dir, so they never collide with default runs).

Usage
-----
    python experiments/hard_regime.py                                   # sweep only
    python experiments/hard_regime.py --dataset vote --alg louvain \
        --taus 0.2 0.3 0.4 0.5 --betas 0.5 1
    python experiments/hard_regime.py --run --seeds 0 1 2 --episodes 8000
    python experiments/hard_regime.py --tau 0.3 --beta 0.5 --run        # skip sweep,
                                                                        # force the cell
"""

import argparse
import json
import random
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).parent))

from diagnose import build_env, manual_episode, sample_targets, sr  # noqa: E402

OUT_DIR = ROOT / "outputs" / "analysis" / "hard_regime"


def sweep_cell(dataset, alg, tau, beta, args) -> dict:
    rng = random.Random(args.seed)
    env = build_env(dataset, alg, tau, beta)
    targets = sample_targets(env, args.floor_targets, args.seed)
    rand = [manual_episode(env, t, "random", args.max_cands, rng) for t in targets]
    orac = [manual_episode(env, t, "oracle", args.max_cands, rng)
            for t in targets[:args.oracle_targets]]
    return dict(tau=tau, beta=beta, budget=env.edge_budget,
                random_sr=sr(rand), oracle_sr=sr(orac),
                headroom=sr(orac) - sr(rand),
                n_floor=len(targets), n_oracle=min(args.oracle_targets, len(targets)))


def pick_cell(rows, lo, hi):
    """Hard-but-feasible floor, then maximum headroom."""
    ok = [r for r in rows if lo <= r["random_sr"] <= hi]
    pool = ok or rows
    return max(pool, key=lambda r: r["headroom"]), bool(ok)


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--dataset", default="vote")
    p.add_argument("--alg", default="greedy")
    p.add_argument("--taus", nargs="+", type=float, default=[0.2, 0.3, 0.4, 0.5])
    p.add_argument("--betas", nargs="+", type=float, default=[0.5, 1.0])
    p.add_argument("--tau", type=float, default=None,
                   help="skip the sweep and use this cell (with --beta)")
    p.add_argument("--beta", type=float, default=None)
    p.add_argument("--floor-targets", type=int, default=100)
    p.add_argument("--oracle-targets", type=int, default=25)
    p.add_argument("--max-cands", type=int, default=48)
    p.add_argument("--floor-lo", type=float, default=0.15)
    p.add_argument("--floor-hi", type=float, default=0.45)
    p.add_argument("--seed", type=int, default=0)
    # train/test stage
    p.add_argument("--run", action="store_true",
                   help="train + test on the chosen cell")
    p.add_argument("--seeds", nargs="+", type=int, default=[0])
    p.add_argument("--episodes", type=int, default=8000)
    p.add_argument("--mode-orders", nargs="+", default=["free"])
    args = p.parse_args()

    if (args.tau is None) != (args.beta is None):
        p.error("--tau and --beta must be given together")

    if args.tau is not None:
        best = dict(tau=args.tau, beta=args.beta)
        print(f"Cell forced: τ={args.tau} β={args.beta} (sweep skipped)")
    else:
        print(f"Sweeping {args.dataset}/{args.alg}: "
              f"τ ∈ {args.taus} × β ∈ {args.betas} "
              f"({args.floor_targets} floor / {args.oracle_targets} oracle targets)\n")
        print(f"  {'τ':>5} {'β':>5} {'budget':>6} {'random':>7} {'oracle':>7} {'headroom':>9}")
        rows = []
        for tau in args.taus:
            for beta in args.betas:
                r = sweep_cell(args.dataset, args.alg, tau, beta, args)
                rows.append(r)
                print(f"  {tau:>5} {beta:>5} {r['budget']:>6} "
                      f"{r['random_sr']:>7.3f} {r['oracle_sr']:>7.3f} "
                      f"{r['headroom']:>+9.3f}")

        best, in_band = pick_cell(rows, args.floor_lo, args.floor_hi)
        band = (f"floor in [{args.floor_lo}, {args.floor_hi}]" if in_band
                else "NO cell in the floor band — best headroom overall")
        print(f"\nRecommended cell: τ={best['tau']} β={best['beta']}  "
              f"(random {best['random_sr']:.3f}, oracle {best['oracle_sr']:.3f}, "
              f"headroom {best['headroom']:+.3f}; {band})")
        if best["headroom"] < 0.1:
            print("WARNING: headroom < 0.1 everywhere — the action space has little "
                  "exploitable structure on this dataset/alg; training here is "
                  "unlikely to beat random regardless of the model.")

        OUT_DIR.mkdir(parents=True, exist_ok=True)
        out = OUT_DIR / f"{args.dataset}_{args.alg}.json"
        out.write_text(json.dumps(dict(dataset=args.dataset, alg=args.alg,
                                       seed=args.seed, cells=rows,
                                       recommended=best), indent=2))
        print(f"Sweep saved → {out.relative_to(ROOT)}")

    train_cmd = [sys.executable, "experiments/train.py",
                 "--datasets", args.dataset, "--algs", args.alg,
                 "--tau", str(best["tau"]), "--beta", str(best["beta"]),
                 "--seeds", *map(str, args.seeds),
                 "--mode-orders", *args.mode_orders,
                 "--episodes", str(args.episodes)]
    test_cmd = [sys.executable, "experiments/test.py",
                "--datasets", args.dataset, "--algs", args.alg,
                "--taus", str(best["tau"]), "--betas", str(best["beta"]),
                "--goal-check", "1", "--random-baseline"]

    if args.run:
        for cmd in (train_cmd, test_cmd):
            print(f"\n$ {' '.join(cmd)}")
            subprocess.run(cmd, cwd=ROOT, check=True)
    else:
        print("\nNext (or rerun with --run):")
        print("  " + " ".join(train_cmd))
        print("  " + " ".join(test_cmd))


if __name__ == "__main__":
    main()
