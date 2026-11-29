"""
Side-effect evaluation — per-episode CDF/NCP/EPR/SCL + NMI + hardness covariates
for trained checkpoints (definitions: docs/PROJECT.md §Side-Effect Metrics, code:
src/community_algs/metrics/side_effects.py).

Reuses experiments/test.py's model discovery / env reconstruction and the same
protocol (fresh uniform-random target per episode), adding what that script
does not capture: the four side-effect metrics, computed from the original vs
edited edge sets and partitions after each greedy episode.

Goal-check schedule (--goal-check): when does the evaluation loop run community
detection to decide "hidden, stop"?  This trades compute time against stopping
precision — checking less often means fewer detection calls but potentially
overshooting (more edits than needed → worse side effects):

    log     detection at steps 1, 2, 4, 8, … and the final step (default)
    final   detection only when the budget is exhausted (cheapest, most edits)
    k       every k steps (e.g. 2)

The schedule only applies to full-graph (V2) checkpoints; --local models drive
their own per-step local detection.

Output: outputs/evaluation/gated/{model_id}/{ds}/{alg}/side_effects/tau_{τ}/beta_{β}/gc_{sched}/
        side_effects.json   (same list-per-metric schema as evaluation_node_hiding.json)

Usage
-----
    python experiments/test_side_effects.py                       # all discovered models
    python experiments/test_side_effects.py --goal-check final --eval-steps 200
    python experiments/test_side_effects.py --datasets vote --algs louvain --taus 0.3 0.5
Analyze with: python analysis/reports/objectives_report.py  (and analysis/reports/hardness_report.py)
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

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from experiments.test import discover_models, model_id, build_trainer   # noqa: E402
from src.community_algs.metrics.side_effects import compute_side_effects # noqa: E402

TEST_ROOT = ROOT / "outputs" / "evaluation" / "gated"


def eval_episode(trainer, env, model_path: str) -> dict:
    """One greedy episode → goal, nmi, side-effect metrics, steps, seconds."""
    t0 = time.time()
    new_graph = trainer.test(model_path)                    # greedy rollout
    env.new_community_structure = env.detection.compute_community(new_graph)
    dt = time.time() - t0

    goal, _ = env.problem.eval_goal(env)
    orig_graph = getattr(env, "full_graph", None) or env.original_graph
    se = compute_side_effects(
        orig_graph, new_graph,
        env.original_community_structure.communities,
        env.new_community_structure.communities,
        env.node_target,
    )
    return {"goal": int(goal), "nmi": float(env.calculate_nmi()),
            "steps": int(env.used_edge_budget), "time": dt, **se}


def run_cell(ckpt_path: str, dataset: str, alg: str, tau: float, beta: float,
             args) -> str:
    mid = model_id(ckpt_path)
    gc_tag = str(args.goal_check)
    out_dir = (TEST_ROOT / mid / dataset / alg / "side_effects"
               / f"tau_{tau}" / f"beta_{beta if beta is not None else 'none'}"
               / f"gc_{gc_tag}")
    if args.top_k is not None:
        out_dir = out_dir / f"topk_{args.top_k}"
    out_file = out_dir / "side_effects.json"
    if args.resume and out_file.exists():
        return "skipped"

    goal_check = (args.goal_check if args.goal_check in ("log", "final")
                  else int(args.goal_check))
    trainer, env = build_trainer(ckpt_path, dataset, alg, tau, beta,
                                 top_k=args.top_k, goal_check=goal_check)
    eligible = sorted(env.node_community)
    rng = random.Random(args.seed)
    # The restricted-random baseline draws its ACTIONS from the GLOBAL `random`
    # module (see eval_random_episode / GatedPPOTrainer._play_episode), which
    # this script used to leave unseeded: the target sequence was reproducible
    # but the baseline's rollout was not, so two runs of the same command
    # returned different floors. Seed it per cell, so the whole evaluation —
    # agent, random and trivial — is a function of (--seed, cell).
    random.seed(args.seed)

    keys = ["goal", "nmi", "steps", "time", "cdf", "ncp", "epr", "scl",
            "target_node", "community_len", "degree", "intra_degree"]
    log = {"Agent": {k: [] for k in keys}}

    for _ in range(args.eval_steps):
        node = rng.choice(eligible)
        env.change_target_node(node=node)
        rec = eval_episode(trainer, env, ckpt_path)
        rec.update(target_node=int(node),
                   community_len=len(env.node_community[node]),
                   degree=env.original_graph.degree(node),
                   intra_degree=trainer._intra_deg[node])
        for k in keys:
            log["Agent"][k].append(rec[k])

    log["env"] = {
        "dataset": dataset, "detection_alg": alg, "tau": tau, "beta": beta,
        "edge_budget": env.edge_budget, "goal_check": gc_tag,
        "model": mid, "model_path": ckpt_path,
        "agent_type": trainer.method_label,
        "objective": trainer._config.get("objective", "sr"),
        "eval_steps": args.eval_steps, "seed": args.seed,
        "top_k": trainer._config.get("top_k"),
    }
    out_file.parent.mkdir(parents=True, exist_ok=True)
    with open(out_file, "w") as f:
        json.dump(log, f, indent=2)

    a = log["Agent"]
    print(f"    SR {np.mean(a['goal']):.3f} | steps {np.mean(a['steps']):.2f} "
          f"| NMI {np.mean(a['nmi']):.3f} | CDF {np.mean(a['cdf']):.3f} "
          f"| SCL {np.mean(a['scl']):.3f} → {out_file.relative_to(ROOT)}")
    return "ok"


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--models",   nargs="+", default=None)
    p.add_argument("--datasets", nargs="+", default=None)
    p.add_argument("--algs",     nargs="+", default=None)
    p.add_argument("--taus",     nargs="+", type=float, default=[0.5])
    p.add_argument("--betas",    nargs="+", default=["1.0"],
                   help='budget factors; "none" evaluates unbounded (results '
                        'land under beta_none/), matching how the agents are '
                        'trained. A float imposes the mean-degree budget.')
    p.add_argument("--goal-check", default="log",
                   help='"log" (default), "final", or an integer k (every k steps)')
    p.add_argument("--top-k",    type=int, default=None,
                   help="override the checkpoint's trained top-K anchor count "
                        "(--local models only); default: use the trained value")
    p.add_argument("--eval-steps", type=int, default=100)
    p.add_argument("--seed",     type=int, default=42)
    p.add_argument("--no-resume", dest="resume", action="store_false")
    args = p.parse_args()
    args.betas = [None if str(b).lower() in ("none", "unbounded") else float(b)
                  for b in args.betas]

    models = args.models or discover_models()
    if not models:
        sys.exit("No checkpoints found under outputs/training/gated_ppo/. Train first.")

    cells = []
    for m in models:
        parts = Path(m).parts
        i = parts.index("gated_ppo") if "gated_ppo" in parts else None
        train_ds = parts[i + 1] if i is not None else None
        train_alg = parts[i + 2] if i is not None else None
        for ds, alg, tau, beta in itertools.product(
                args.datasets or [train_ds], args.algs or [train_alg],
                args.taus, args.betas):
            if ds and alg:
                cells.append((m, ds, alg, tau, beta))

    print(f"Side-effect grid: {len(cells)} cell(s), {args.eval_steps} episodes each, "
          f"goal_check={args.goal_check}")
    counts = {"ok": 0, "skipped": 0, "failed": 0}
    for i, (m, ds, alg, tau, beta) in enumerate(cells):
        print(f"[{i+1}/{len(cells)}] {model_id(m)} → {ds}/{alg} τ={tau} β={beta}")
        try:
            counts[run_cell(m, ds, alg, tau, beta, args)] += 1
        except Exception:
            traceback.print_exc()
            counts["failed"] += 1
    print(f"\ndone: {counts}")
    print("Analyze with: python analysis/reports/objectives_report.py")


if __name__ == "__main__":
    main()
