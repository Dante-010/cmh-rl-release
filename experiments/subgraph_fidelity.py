"""
Per-node fidelity of Policy-Guided Subgraphing (paper task X6, WSDM review R2 #12).

The thesis reports subgraph fidelity as averages over targets (`fig:topk`: global SR, local/global
agreement, trivially-hidden rate). A reviewer asked for the worst case and for how often the
best move is excluded. This script records, PER TARGET:

  subgraph run (GraphEnvironmentV3, the policy's top-K anchors):
      local verdict, global verdict (full-graph detection on the same edits), trivially_hidden,
      edits, subgraph size
  full-graph run (--full; GraphEnvironmentV2, same checkpoint, same target, goal checked every
  step): global verdict, edits, and every node the policy chose

and from the two: which full-graph choices fall OUTSIDE the subgraph node set built for that
target (the moves the subgraph could never have offered), and whether the full graph hides a
node the subgraph run does not (the per-node loss behind the mean SR retention).

    python experiments/subgraph_fidelity.py --model outputs/training/gated_ppo/vote/greedy/seed_0/best.pth \\
        --dataset vote --alg greedy --top-ks 5 20 --full
    python experiments/subgraph_fidelity.py --model outputs/training/gated_ppo/vote/louvain/seed_0/best.pth \\
        --dataset amz --alg louvain --top-ks 20 --nodes 200          # no --full on amz (RAM)

Output: outputs/evaluation/subgraph_fidelity/{model_id}/{ds}/{alg}/tau_{t}/beta_{b}/k_{K}.json
Read with analysis/reports/subgraph_fidelity_report.py.
"""

import argparse
import json
import random
import sys
import time
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from experiments.test import build_trainer, model_id                     # noqa: E402

OUT_ROOT = ROOT / "outputs" / "evaluation" / "subgraph_fidelity"


def full_graph_episode(trainer, env, node, model_path):
    """The greedy full-graph episode, recording each chosen node (global ids on V2)."""
    if trainer._loaded_path != model_path:
        trainer.load_checkpoint(model_path)
    trainer.policy.eval()
    env.change_target_node(node=node)
    env.reset()
    chosen, done, steps = [], False, 0
    while not done and steps < env.max_steps:
        with torch.no_grad():
            sel = trainer._select(greedy=True)
        if sel is None:
            break
        chosen.append(int(sel["node"]))
        _, done = env.act(sel["node"])
        steps += 1
    env.new_community_structure = env.detection.compute_community(env.graph)
    goal, _ = env.problem.eval_goal(env)
    return int(goal), steps, chosen


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--model", required=True)
    p.add_argument("--dataset", required=True)
    p.add_argument("--alg", required=True)
    p.add_argument("--tau", type=float, default=0.5)
    p.add_argument("--beta", type=float, default=1.0, help="0 for unbounded")
    p.add_argument("--top-ks", type=int, nargs="+", default=[20])
    p.add_argument("--nodes", type=int, default=None, help="first N validation nodes")
    p.add_argument("--full", action="store_true", help="also run the full-graph episode")
    p.add_argument("--seed", type=int, default=42)
    args = p.parse_args()
    beta = None if args.beta == 0 else args.beta

    random.seed(args.seed); np.random.seed(args.seed); torch.manual_seed(args.seed)
    mid = model_id(args.model)
    full = {}
    if args.full:
        tr_f, env_f = build_trainer(args.model, args.dataset, args.alg, args.tau, beta,
                                    goal_check=1)
    for K in args.top_ks:
        random.seed(args.seed); np.random.seed(args.seed); torch.manual_seed(args.seed)
        tr_l, env_l = build_trainer(args.model, args.dataset, args.alg, args.tau, beta,
                                    top_k=K, force_local=True)
        tr_l.policy.eval()
        nodes = tr_l.val_nodes[: args.nodes] if args.nodes else list(tr_l.val_nodes)
        recs, t0 = {}, time.time()
        for i, node in enumerate(nodes, 1):
            goal_l, _, steps_l = tr_l._play_episode(node, policy="greedy")
            triv = bool(env_l.trivially_hidden)
            goal_g, _ = env_l.global_eval()
            sub = set(int(g) for g in env_l.global_map)
            rec = {"local": int(goal_l), "global": int(goal_g), "trivially_hidden": triv,
                   "edits": int(steps_l), "subgraph_size": len(sub),
                   "degree": int(env_l.full_graph.degree(node))}
            if args.full:
                if node not in full:
                    full[node] = full_graph_episode(tr_f, env_f, node, args.model)
                g_f, st_f, chosen = full[node]
                rec.update(full_global=g_f, full_edits=st_f,
                           full_chosen=len(chosen),
                           full_chosen_outside=int(sum(c not in sub for c in chosen)),
                           full_first_outside=bool(chosen and chosen[0] not in sub))
            recs[str(node)] = rec
            if i % max(1, len(nodes) // 10) == 0:
                print(f"\r  K={K}: {i}/{len(nodes)}  global SR "
                      f"{np.mean([r['global'] for r in recs.values()]):.3f}", end="", flush=True)
        print(f"  ({time.time() - t0:.0f} s)")
        out = (OUT_ROOT / mid / args.dataset / args.alg / f"tau_{args.tau}"
               / f"beta_{'none' if beta is None else beta}" / f"k_{K}.json")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps({"nodes": recs, "env": {
            "model": mid, "model_path": args.model, "dataset": args.dataset, "alg": args.alg,
            "tau": args.tau, "beta": beta, "top_k": K, "seed": args.seed,
            "full_graph_run": bool(args.full), "n": len(recs)}}, indent=2))
        print(f"  → {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
