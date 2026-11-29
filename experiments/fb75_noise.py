"""
How much of the fb-75/Louvain result is detection noise? (`sec:res-fb75-home`)

Two numbers on the cell's own episodes (the budget-free, per-step test.py run of
the policy trained on fb-75):

  * zero-edit: on the same targets, how often a fresh Louvain run already
    declares the target hidden with no edit at all, over `REPEATS` runs (the
    rate itself moves from run to run: 0.40 and 0.23 in two single probes);
  * false stops: test.py stops an episode at the first detection run that says
    "hidden" and scores it with ANOTHER run. A failure that stopped before its
    limit (the horizon, or deg_int(u) for the trivial) is a stop that the scoring
    run did not confirm.

Writes `outputs/evaluation/gated/{model}/fb-75/louvain/node_hiding/tau_0.5/beta_none/gc_1/noise.json`.

Usage
-----
    python experiments/fb75_noise.py
"""

import json
import random
import sys
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).parent))

from test import build_trainer          # noqa: E402

CELL = (ROOT / "outputs" / "evaluation" / "gated" / "fb-75-louvain-seed_0" / "fb-75" / "louvain" / "node_hiding"
        / "tau_0.5" / "beta_none" / "gc_1")
REPEATS = 5


def main(seed: int = 42):
    d = json.loads((CELL / "evaluation_node_hiding.json").read_text())
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    trainer, env = build_trainer(d["env"]["model_path"], "fb-75", "louvain", 0.5, None)
    cap = trainer.env.budget_cap if hasattr(trainer.env, "budget_cap") else 400

    rates = []
    for _ in range(REPEATS):
        zero = []
        for u in d["Agent"]["target_node"]:
            trainer._set_task(u)
            env.reset()
            env.new_community_structure = env.detection.compute_community(env.graph)
            zero.append(int(env.problem.eval_goal(env)[0]))
        rates.append(float(np.mean(zero)))

    out = {"zero_edit_hidden": rates, "n": len(zero)}
    for m in ("Agent", "Random", "Trivial"):
        r = d[m]
        horizon = [min(cap, max(10, int(np.ceil(2 * k)))) for k in r["degree"]]
        limit = r["intra_degree"] if m == "Trivial" else horizon
        fails = [(s, lim) for s, g, lim in zip(r["steps"], r["goal"], limit) if not g]
        both = [(a, t) for a, t, ga, gt in zip(d["Agent"]["steps"], d["Trivial"]["steps"],
                                              d["Agent"]["goal"], d["Trivial"]["goal"])
                if ga and gt]
        out[m] = {"sr": float(np.mean(r["goal"])), "failures": len(fails),
                  "false_stops": sum(1 for s, lim in fails if s < lim)}
    out["both_hidden"] = {"n": len(both),
                          "agent_edits": float(np.mean([a for a, _ in both])),
                          "trivial_edits": float(np.mean([t for _, t in both]))}
    (CELL / "noise.json").write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
