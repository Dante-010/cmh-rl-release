"""
What does the O(log c) cost schedule buy, and what does it cost?

The measurement
---------------
c(u) — edits until the node is hidden — is DEFINED by checking after every
edit, which is one community detection per step. Detection is the bottleneck at
scale (FastGreedy on amz: 106 s per call), so on a large graph the definition is
unaffordable and `experiments/cost_to_hide.py --schedule bisect` is used instead:
roll the episode out with no detection at all, then binary-search the first
prefix that is hidden.

That is exact **if the goal predicate is monotone in the prefix length** — once
hidden, still hidden. It need not be: community detection is unstable under
single edits, so a node can be hidden at step 3 and not at step 5. When that
happens the search can only land on a LATER crossing, so bisect over-estimates
c(u) and therefore UNDER-estimates hiding efficiency: the approximation is
conservative, never flattering.

This script measures the gap on the SAME nodes, the same policy, both
schedules, and reports agreement, the cost error, the resulting HE gap, and the
detection calls actually saved. Same treatment the top-K heuristic gets in
`analysis/diagnostics/topk_impact.py` — a heuristic is only usable once its fidelity is a
measured number.

Usage
-----
    python analysis/diagnostics/cost_schedule_impact.py --model outputs/training/gated_ppo/vote/louvain/seed_0/best.pth
    python analysis/diagnostics/cost_schedule_impact.py --model <ckpt> --dataset polblogs \
        --policies greedy random trivial --max-nodes 150
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import argparse
import json
import time

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "experiments"))

OUT_DIR = ROOT / "outputs" / "analysis" / "cost_schedule"


def main():
    import random
    from experiments.test import build_trainer, model_id            # noqa: E402

    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--model", required=True)
    p.add_argument("--dataset", default=None, help="default: the model's own")
    p.add_argument("--alg", default=None)
    p.add_argument("--tau", type=float, default=0.5)
    p.add_argument("--policies", nargs="+", default=["greedy", "random", "trivial"])
    p.add_argument("--max-nodes", type=int, default=150)
    p.add_argument("--seed", type=int, default=42)
    args = p.parse_args()

    parts = Path(args.model).parts
    i = parts.index("gated_ppo")
    ds = args.dataset or parts[i + 1]
    alg = args.alg or parts[i + 2]

    trainer, env = build_trainer(args.model, ds, alg, args.tau, None)
    eligible = sorted(env.node_community)
    if len(eligible) > args.max_nodes:
        eligible = sorted(random.Random(args.seed).sample(eligible, args.max_nodes))
    degrees = np.array([env.original_graph.degree(n) for n in eligible], float)

    rows = []
    for policy in args.policies:
        res = {}
        for schedule in ("exact", "bisect"):
            random.seed(args.seed)
            costs, calls = [], []
            t0 = time.time()
            for node in eligible:
                c, _, n_calls = trainer.cost_of(node, policy=policy, schedule=schedule)
                costs.append(c)
                calls.append(n_calls)
            res[schedule] = {
                "cost": costs, "calls": calls, "seconds": time.time() - t0,
                "he": float(np.mean([
                    0.0 if c is None else max(0.0, 1 - c / max(1.0, d))
                    for c, d in zip(costs, degrees)])),
            }

        e, b = res["exact"]["cost"], res["bisect"]["cost"]
        both = [(x, y) for x, y in zip(e, b) if x is not None and y is not None]
        agree = float(np.mean([x == y for x, y in zip(e, b)]))
        cov_e = float(np.mean([c is not None for c in e]))
        cov_b = float(np.mean([c is not None for c in b]))
        diff = np.array([y - x for x, y in both], float) if both else np.array([0.0])

        row = {
            "policy": policy, "n_nodes": len(eligible),
            "agreement": round(agree, 4),
            "coverage_exact": round(cov_e, 4), "coverage_bisect": round(cov_b, 4),
            "he_exact": round(res["exact"]["he"], 4),
            "he_bisect": round(res["bisect"]["he"], 4),
            "he_gap": round(res["bisect"]["he"] - res["exact"]["he"], 4),
            "mean_cost_error": round(float(diff.mean()), 3),
            "max_cost_error": int(diff.max()) if both else 0,
            "frac_overestimated": round(float((diff > 0).mean()), 4),
            "frac_underestimated": round(float((diff < 0).mean()), 4),
            "detections_exact": round(float(np.mean(res["exact"]["calls"])), 2),
            "detections_bisect": round(float(np.mean(res["bisect"]["calls"])), 2),
            "seconds_exact": round(res["exact"]["seconds"], 1),
            "seconds_bisect": round(res["bisect"]["seconds"], 1),
        }
        row["detection_saving"] = round(
            row["detections_exact"] / max(1e-9, row["detections_bisect"]), 2)
        row["speedup"] = round(row["seconds_exact"] / max(1e-9, row["seconds_bisect"]), 2)
        rows.append(row)

    hdr = (f"{'policy':<9}{'agree':>7}{'HE exact':>10}{'HE bisect':>11}{'gap':>8}"
           f"{'Δcost':>8}{'det/node':>10}{'saved':>8}{'speedup':>9}")
    print(f"\n{ds}/{alg} τ={args.tau} — {len(eligible)} nodes\n")
    print(hdr)
    print("-" * len(hdr))
    for r in rows:
        print(f"{r['policy']:<9}{r['agreement']:>7.3f}{r['he_exact']:>10.4f}"
              f"{r['he_bisect']:>11.4f}{r['he_gap']:>8.4f}"
              f"{r['mean_cost_error']:>8.2f}"
              f"{r['detections_exact']:>6.1f}→{r['detections_bisect']:<3.0f}"
              f"{r['detection_saving']:>8.1f}x{r['speedup']:>8.1f}x")

    print("\nΔcost > 0 means bisect over-estimated c(u) (the conservative direction).")
    out = {"env": {"dataset": ds, "alg": alg, "tau": args.tau,
                   "model": model_id(args.model), "n_nodes": len(eligible),
                   "seed": args.seed}, "rows": rows}
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    f = OUT_DIR / f"{model_id(args.model)}_{ds}_{alg}_tau{args.tau}.json"
    f.write_text(json.dumps(out, indent=2))
    print(f"\n→ {f.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
