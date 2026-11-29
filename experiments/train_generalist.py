"""
train_generalist.py — train ONE policy (final-agent's single actor by default) over a pool of
(graph × detector) environments so it transfers across datasets AND detection
algorithms, instead of overfitting a single training graph.

Pipeline
--------
* Pool = small/medium real graphs + LFR synthetics, each × several cheap crisp
  detectors. Held-out graphs (never trained on) form the transfer validation set.
* Per training episode: sample (graph, detector), randomize (τ, β), run the FULL
  UNBOUNDED budget and the success-first V3 reward (+1 on success,
  −1/H(u) on unsuccessful steps): the
  generalist, like every other agent here, is trained to hide in as FEW edits as
  possible, and the budget is imposed at evaluation time.
* Checkpoint on mean per-graph HELD-OUT SR (equal weight per graph); the random
  floor is measured once and reported as lift.

Run from the repo root:
    python experiments/train_generalist.py --episodes 8000 --seed 0
    python experiments/train_generalist.py --detectors louvain greedy walktrap
    python experiments/train_generalist.py --train-graphs vote words polb nets erdos \
                                           --val-graphs pow
"""

import argparse
import random
import sys
import math
import time
from pathlib import Path

import networkx as nx
import numpy as np
import torch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.environment.full import GraphEnvironmentV2                 # noqa: E402
from src.problems.crisp_hiding_v3 import CrispHidingProblemV3  # noqa: E402
from src.agent.multi_env_gated_ppo_trainer import MultiEnvGatedPPOTrainer  # noqa: E402

LFR_DIR = ROOT / "dataset" / "generated_lfr"


# ── LFR pool builder ──────────────────────────────────────────────────────────

def make_lfr(n, mu, avg_deg, max_deg, min_comm, max_comm, seed) -> str:
    """Generate one LFR benchmark graph across a chosen regime and save it as a
    weighted edgelist (.txt — the loader's primary format). Returns the path.
    Retries with a bumped seed if the generator fails to converge."""
    LFR_DIR.mkdir(parents=True, exist_ok=True)
    tag = f"lfr_n{n}_mu{mu}_k{avg_deg}_c{min_comm}-{max_comm}_s{seed}"
    path = LFR_DIR / f"{tag}.txt"
    if path.exists():
        return str(path)
    for attempt in range(8):
        try:
            g = nx.generators.community.LFR_benchmark_graph(
                n=n, tau1=2.5, tau2=1.5, mu=mu, average_degree=avg_deg,
                max_degree=max_deg, min_community=min_comm,
                max_community=max_comm, max_iters=5000, seed=seed + attempt)
            break
        except nx.ExceededMaxIterations:
            continue
    else:
        raise RuntimeError(f"LFR generation failed for {tag}")
    g.remove_edges_from(nx.selfloop_edges(g))
    with open(path, "w") as f:
        for u, v in g.edges():
            f.write(f"{u} {v} 1\n")
    return str(path)


# Dense regimes for the destinations where the generalist loses to the
# specialists (polblogs, mean degree 27; email, 33). networkx's LFR overshoots the
# requested mean degree: these come out at 39.2 and 54.2 (9.8k and 16.3k edges),
# between email and fb-75 (68). Distinct n keep the env names distinct.
DENSE_SPECS = [
    (500, 0.30, 30, 120, 30, 150),
    (600, 0.45, 40, 150, 50, 200),
]


def lfr_pool(seed: int, dense: bool = False):
    """A small grid of regimes: sparse↔dense, small↔large communities. `train`
    and `val` use DISJOINT seeds so validation graphs are genuinely unseen.
    `dense` adds DENSE_SPECS to the training side only, so validation is the
    same pool with or without it."""
    specs = [  # (n, mu, avg_deg, max_deg, min_comm, max_comm)
        (250, 0.35, 6,  20,  10,  40),   # baseline
        (300, 0.55, 12, 40,  20,  80),   # denser, larger communities
        (200, 0.25, 5,  15,  8,   30),   # sparse, small communities
        (400, 0.50, 20, 80,  40, 120),   # dense hub regime (fb-75-like locally)
    ]
    train = [make_lfr(*s, seed=100 + i) for i, s in enumerate(specs)]
    if dense:
        train += [make_lfr(*s, seed=200 + i) for i, s in enumerate(DENSE_SPECS)]
    val   = [make_lfr(*s, seed=900 + i) for i, s in enumerate(specs[:2])]
    return train, val


# ── env pool ──────────────────────────────────────────────────────────────────

def graph_path(name: str) -> str:
    return str(ROOT / "dataset" / "data" / f"{name}.gml")


def build_env(path: str, alg: str, tau: float, beta: float,
              budget_cap: int = 400):
    return GraphEnvironmentV2(
        graph_path=path, community_detection_algorithm=alg,
        beta=beta, tau=tau, problem=CrispHidingProblemV3(),
        original_budget=False, budget_cap=budget_cap)


def build_pool(train_graphs, val_graphs, detectors, seed, tau, beta,
               budget_cap, dense_lfr=False):
    train_paths = [graph_path(g) for g in train_graphs]
    val_paths = [graph_path(g) for g in val_graphs]
    lfr_train, lfr_val = lfr_pool(seed, dense=dense_lfr)
    train_paths += lfr_train
    val_paths += lfr_val

    print(f"  building {len(train_paths)}×{len(detectors)} train envs, "
          f"{len(val_paths)}×{len(detectors)} val envs "
          f"(fixed val τ={tau} β={beta}) …")
    # Val envs keep FIXED τ/β (comparable val SR across updates); train envs get
    # randomized per episode by the trainer, so their init τ/β are placeholders.
    train_envs = [build_env(p, d, tau, beta, budget_cap)
                  for p in train_paths for d in detectors]
    val_envs = [build_env(p, d, tau, beta, budget_cap)
                for p in val_paths for d in detectors]
    return train_envs, val_envs


# ── main ──────────────────────────────────────────────────────────────────────

def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--train-graphs", nargs="+",
                   default=["vote", "words", "polb", "nets", "erdos"])
    p.add_argument("--val-graphs", nargs="+", default=["pow"])
    p.add_argument("--detectors", nargs="+", default=["louvain", "greedy", "walktrap"])
    p.add_argument("--episodes", type=int, default=8000)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--tau-range", nargs=2, type=float, default=[0.3, 0.8])
    p.add_argument("--beta-range", nargs=2, default=["none", "none"],
                   help="per-episode β ~ U(lo,hi). DEFAULT 'none none' = "
                        "UNBOUNDED training budget (see experiments/train.py); "
                        "pass two floats to randomize a real budget instead.")
    p.add_argument("--val-tau", type=float, default=0.5,
                   help="fixed τ for the held-out validation envs")
    p.add_argument("--val-beta", default="none",
                   help="fixed β for the held-out validation envs")
    p.add_argument("--val-pool-size", type=int, default=60)
    p.add_argument("--budget-cap", type=int, default=400,
                   help="absolute safety ceiling on the node-scaled horizon")
    p.add_argument("--val-every-updates", type=int, default=8,
                   help="validate every N PPO updates (32 episodes each). The "
                        "default of 8 (= every 256 episodes) is calibrated for "
                        "an 8000-episode single-graph run, ~30 passes. On a "
                        "30000-episode generalist it would be 117 passes over "
                        "|val_graphs|x|detectors| environments, and validation "
                        "then costs FOUR TIMES the training it is measuring "
                        "(measured: 5.3 min a pass vs 0.29 s an episode). Scale "
                        "it with the episode count.")
    p.add_argument("--arch", choices=["single", "gated-dual"], default="single",
                   help="'single' is final-agent's network. The two 2026-09-08 "
                        "checkpoints (outputs/training/gated_ppo/generalist/seed_{0,1}) were "
                        "trained when this script defaulted to gated-dual.")
    p.add_argument("--dense-lfr", action="store_true",
                   help="add the DENSE_SPECS LFR graphs (mean degree 30, 40) to "
                        "the training pool")
    p.add_argument("--run-tag", default="",
                   help="never 'single': the analysis reads an untagged run as the "
                        "'single' variant, so that tag would be pooled with it")
    args = p.parse_args()
    if args.run_tag == "single":
        p.error("--run-tag single collides with the untagged run (variant 'single'); pick another name")
    _none = lambda v: None if str(v).lower() in ("none", "unbounded") else float(v)
    args.val_beta = _none(args.val_beta)
    args.beta_range = (None if _none(args.beta_range[0]) is None
                       else (float(args.beta_range[0]), float(args.beta_range[1])))

    # Global seeding — this script previously set none. `random`/`np.random`
    # feed episode/graph/detector sampling in some code paths and (since
    # src/community_algs/detection_algs.py redirects igraph's own RNG through
    # `random`) Louvain's partition; `torch.manual_seed` fixes the network's
    # weight initialization AND the PPO rollout's action sampling, neither of
    # which MultiEnvGatedPPOTrainer's internal `random.Random(seed)` touches.
    # Without this, no two runs of the generalist — THE headline model — were
    # reproducible, even at identical --seed.
    random.seed(args.seed)
    np.random.seed(args.seed)
    torch.manual_seed(args.seed)

    print(f"Generalist training | train={args.train_graphs}+LFR "
          f"val={args.val_graphs}+LFR | detectors={args.detectors}")
    train_envs, val_envs = build_pool(
        args.train_graphs, args.val_graphs, args.detectors,
        args.seed, args.val_tau, args.val_beta, args.budget_cap,
        dense_lfr=args.dense_lfr)

    trainer = MultiEnvGatedPPOTrainer(
        train_envs=train_envs, val_envs=val_envs,
        tau_range=tuple(args.tau_range), beta_range=args.beta_range,
        val_pool_size=args.val_pool_size, seed=args.seed, run_tag=args.run_tag,
        val_every_updates=args.val_every_updates, arch=args.arch,
        method_label={"single": "SingleActor-Generalist",
                      "gated-dual": "GatedDual-Generalist"}[args.arch])

    floor = sum(f for f in trainer._floor.values()) / len(trainer._floor)
    # Project the validation bill in SECONDS, not episodes. The two are not
    # interchangeable: validation runs on the HELD-OUT graphs, which are the big
    # ones, so a validation episode costs several times a training episode. The
    # floor measurement just played exactly one pass, so its wall-clock is a
    # measured per-pass cost rather than a guess.
    per_pass_s = getattr(trainer, "_floor_seconds", float("nan"))
    n_passes = math.ceil(args.episodes / (32 * args.val_every_updates))
    eps_per_pass = sum(len(v) for v in trainer._val_nodes.values())
    print(f"  held-out random floor (full-budget): SR≈{floor:.3f}")
    print(f"  validation: {n_passes} passes x {eps_per_pass} episodes "
          f"= {n_passes * eps_per_pass} episodes"
          + (f", ~{n_passes * per_pass_s / 3600:.1f} h "
             f"({per_pass_s / 60:.1f} min a pass)" if per_pass_s == per_pass_s else ""))
    print(f"  --val-every-updates {args.val_every_updates}: raise it if that "
          f"projection is a large share of the run — validation must MEASURE "
          f"the training, not dominate it.")
    print(f"  log dir: {trainer.get_log_dir()}")

    t0 = time.time()
    log = trainer.train(args.episodes)
    log["wallclock_s"] = time.time() - t0
    trainer._save_log(log)

    final = log["val"][-1] if log["val"] else {}
    print(f"\ndone in {log['wallclock_s']/60:.1f} min | "
          f"held-out SR={final.get('sr', float('nan')):.3f} "
          f"lift={final.get('lift', float('nan')):+.3f} "
          f"HE={final.get('hiding_efficiency', float('nan')):.3f}")
    for e in final.get("per_env", []):
        print(f"    {e['graph']:>16}:{e['alg']:<9} "
              f"SR={e['sr']:.3f}  floor={e['floor']:.3f}  lift={e['lift']:+.3f}"
              f"  HE={e['hiding_efficiency']:.3f}  (floor {e['floor_he']:.3f})"
              f"  cost={e['mean_cost']:.1f}")


if __name__ == "__main__":
    main()
