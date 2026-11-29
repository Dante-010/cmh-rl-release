"""Paired evaluation of the unbounded-horizon cap on high-degree nodes.

No retraining is needed: a checkpoint defines the greedy action policy, while
the cap only decides how long its rollout may continue.  Every cap is evaluated
on the exact same nodes.  By default the script selects every degree-above-200
node in polblogs (nine nodes), compares caps 200 and 800, and uses per-step goal
checks so the measured first-success cost is exact.

This is intentionally a tail audit, not a population estimate.  It directly
answers whether cap=200 truncates trajectories on nodes where it can matter.

Examples
--------
    python experiments/horizon_cap_sensitivity.py
    python experiments/horizon_cap_sensitivity.py --caps 200 400 800
    python experiments/horizon_cap_sensitivity.py --dataset fb-75 --alg louvain \
        --min-degree 201 --max-nodes 12 --schedule bisect
"""

import argparse
import json
import random
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "experiments"))

from test import build_trainer, model_id  # noqa: E402


OUT_ROOT = ROOT / "outputs" / "evaluation" / "sensitivity" / "horizon_cap"
POLICIES = {"Agent": "greedy", "Trivial": "trivial"}


def he_score(cost, degree):
    return 0.0 if cost is None else max(0.0, 1.0 - cost / max(1, degree))


def choose_nodes(env, min_degree: int, max_nodes: int, seed: int,
                 selection: str):
    eligible = [
        node for node in env.node_community
        if env.original_graph.degree(node) >= min_degree
    ]
    if selection == "top":
        eligible.sort(key=lambda n: (-env.original_graph.degree(n), n))
        return eligible[:max_nodes] if max_nodes else eligible

    rng = random.Random(seed)
    eligible.sort()
    if max_nodes and len(eligible) > max_nodes:
        eligible = sorted(rng.sample(eligible, max_nodes))
    return eligible


def summarize(costs, degrees):
    scores = [he_score(cost, degree) for cost, degree in zip(costs, degrees)]
    successes = [cost for cost in costs if cost is not None]
    return {
        "n": len(costs),
        "coverage": float(np.mean([cost is not None for cost in costs])),
        "he_tail": float(np.mean(scores)),
        "mean_cost_success": (float(np.mean(successes)) if successes else None),
        "max_cost_success": (max(successes) if successes else None),
    }


def run(args):
    trainer, env = build_trainer(
        args.model, args.dataset, args.alg, args.tau, None, goal_check=1)
    tail_total = sum(
        env.original_graph.degree(node) >= args.min_degree
        for node in env.node_community)
    nodes = choose_nodes(env, args.min_degree, args.max_nodes, args.seed,
                         args.selection)
    if not nodes:
        raise SystemExit(
            f"no eligible nodes with degree >= {args.min_degree} in {args.dataset}")

    degrees = [env.original_graph.degree(node) for node in nodes]
    intra = [trainer._intra_deg[node] for node in nodes]
    output = {
        "config": {
            "model": args.model,
            "model_id": model_id(args.model),
            "dataset": args.dataset,
            "alg": args.alg,
            "tau": args.tau,
            "caps": args.caps,
            "min_degree": args.min_degree,
            "max_nodes": args.max_nodes,
            "selection": args.selection,
            "schedule": args.schedule,
            "seed": args.seed,
            "graph_nodes": env.original_graph.vcount(),
            "eligible_nodes": len(env.node_community),
            "tail_nodes_total": tail_total,
            "tail_fully_enumerated": len(nodes) == tail_total,
        },
        "nodes": nodes,
        "degree": degrees,
        "intra_degree": intra,
        "caps": {},
    }

    for cap in args.caps:
        env.budget_cap = cap
        cap_result = {}
        print(f"\ncap={cap}")
        for label, policy in POLICIES.items():
            costs, rolled, horizons, seconds = [], [], [], []
            for i, node in enumerate(nodes, 1):
                started = time.time()
                cost, steps, _ = trainer.cost_of(
                    node, policy=policy, schedule=args.schedule)
                costs.append(cost)
                rolled.append(steps)
                horizons.append(env.max_steps)
                seconds.append(time.time() - started)
                print(f"  {label:<7} {i:>2}/{len(nodes)} node={node} "
                      f"degree={env.original_graph.degree(node)} "
                      f"H={env.max_steps} cost={cost}")
            cap_result[label] = {
                "cost": costs,
                "steps_rolled": rolled,
                "horizon": horizons,
                "seconds": seconds,
                "summary": summarize(costs, degrees),
            }
        output["caps"][str(cap)] = cap_result

    low, high = str(min(args.caps)), str(max(args.caps))
    output["paired"] = {}
    for label in POLICIES:
        low_cost = output["caps"][low][label]["cost"]
        high_cost = output["caps"][high][label]["cost"]
        output["paired"][label] = {
            "new_successes": sum(
                a is None and b is not None for a, b in zip(low_cost, high_cost)),
            "lost_successes": sum(
                a is not None and b is None for a, b in zip(low_cost, high_cost)),
            "changed_costs": sum(a != b for a, b in zip(low_cost, high_cost)),
            "delta_coverage": (
                output["caps"][high][label]["summary"]["coverage"]
                - output["caps"][low][label]["summary"]["coverage"]),
            "delta_he_tail": (
                output["caps"][high][label]["summary"]["he_tail"]
                - output["caps"][low][label]["summary"]["he_tail"]),
        }

    out_dir = OUT_ROOT / model_id(args.model) / args.dataset / args.alg
    out_dir.mkdir(parents=True, exist_ok=True)
    cap_tag = "-".join(str(cap) for cap in args.caps)
    out_file = out_dir / (
        f"caps{cap_tag}_degree{args.min_degree}_n{len(nodes)}_"
        f"{args.schedule}.json")
    out_file.write_text(json.dumps(output, indent=2))
    print(f"\n→ {out_file.relative_to(ROOT)}")
    return out_file


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument(
        "--model", default="outputs/training/gated_ppo/vote/greedy/seed_0/best.pth")
    parser.add_argument("--dataset", default="polblogs")
    parser.add_argument("--alg", default="greedy")
    parser.add_argument("--tau", type=float, default=0.5)
    parser.add_argument("--caps", nargs="+", type=int, default=[200, 800])
    parser.add_argument("--min-degree", type=int, default=201)
    parser.add_argument("--max-nodes", type=int, default=20,
                        help="0 means every node above --min-degree")
    parser.add_argument("--selection", choices=["top", "random"], default="top")
    parser.add_argument("--schedule", choices=["exact", "bisect"],
                        default="exact")
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    if len(set(args.caps)) < 2:
        parser.error("provide at least two distinct --caps")
    if any(cap < 1 for cap in args.caps):
        parser.error("caps must be positive")
    args.caps = sorted(set(args.caps))
    run(args)
    print("Analyze with: python analysis/reports/reward_horizon_sensitivity.py")


if __name__ == "__main__":
    main()
