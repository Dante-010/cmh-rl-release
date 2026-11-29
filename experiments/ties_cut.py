"""
How many of the target's ties to its own community does each policy cut?

Why this script exists
----------------------
The trivial baseline hides u by deleting its edges into C_i, which are the
relationships the user presumably wants to keep. `analysis/reports/signature_check.py`
could only bound the agent's share from `cost_to_hide.json` (its cost mixes
ADDs and REMOVEs in an unknown proportion). This script measures it.

Replaying the stored episodes does not work: on CPU the agent's c(u) differs
from the stored (GPU) one on up to half the nodes of football/FastGreedy, and
under Louvain the rebuilt env does not even see the same C_i. So the
measurement is self-contained: on the SAME node sample as the cell's
`cost_to_hide.json`, play one unbounded, per-step-detection episode per node
with the agent and with the trivial baseline (`cost_of`, exact schedule, the
protocol of `cost_to_hide.py`), and read the edit off the final graph:

    ties_cut(u) = |N_0(u) ∩ C_i| - |N_T(u) ∩ C_i|    (REMOVE only touches these)
    added(u)    = |N_T(u) \\ N_0(u)|

The stored c(u) is kept beside the new one so the analysis can report how far
the two runs agree.

Output: next to the cost file,
    outputs/evaluation/gated/{model_id}/{ds}/{alg}/cost/tau_{τ}/ties_cut.json

fb-75 has no `cost_to_hide.json` (too expensive for that script), so
`--eval-files` takes the node sample of an unbounded per-step evaluation instead
(`node_hiding/tau_{τ}/beta_none/gc_1/evaluation_node_hiding.json`, the runs
behind `tab:fb75`) and writes `ties_cut.json` next to it. Under Louvain the
replay's c(u) differs from the stored one (the detector is stochastic); the
stored value is kept beside it, as for the cost cells.

Usage
-----
    python experiments/ties_cut.py                    # every canonical crisp cell
    python experiments/ties_cut.py --datasets vote
    python experiments/ties_cut.py --eval-files outputs/evaluation/gated/fb-75-louvain-seed_0/fb-75/louvain/node_hiding/tau_0.5/beta_none/gc_1/evaluation_node_hiding.json
"""

import argparse
import json
import random
import re
import sys
import traceback
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).parent))

from test import build_trainer                      # noqa: E402

TEST_ROOT = ROOT / "outputs" / "evaluation" / "gated"
OVERLAPPING_ALGS = {"demon", "slpa", "bigclam"}
POLICIES = {"Agent": "greedy", "Trivial": "trivial"}


def canonical(model: str) -> bool:
    """Untagged, non-pilot runs: `{ds}-{alg}-seed_N` (same rule as signature_check)."""
    m = re.fullmatch(r".+-seed_(\d+)", model)
    return bool(m) and m.group(1) != "90"


def edit_of(env, original_nbrs: set, inside: set) -> tuple:
    """(ties to C_i cut, edges added) by the episode that just ended.

    `inside` must be captured at reset: `env.inside_set` shrinks as REMOVEs
    consume it.
    """
    now = set(env.graph.neighbors(env.node_target))
    return (len(original_nbrs & inside) - len(now & inside), len(now - original_nbrs))


def from_eval(eval_file: Path) -> dict:
    """An `evaluation_node_hiding.json` in the shape `run_cell` reads from a cost file."""
    e = json.loads(eval_file.read_text())
    a = e["Agent"]
    stored = {m: {"cost": [s if g > 0 else None for g, s in zip(e[m]["goal"], e[m]["steps"])]}
              for m in POLICIES}
    return {"env": {"model_path": e["env"]["model_path"], "dataset": e["env"]["dataset"],
                    "detection_alg": e["env"]["detection_alg"], "tau": e["env"]["tau"]},
            "nodes": a["target_node"], "degree": a["degree"], **stored}


def run_cell(cost_file: Path, args) -> str:
    out_file = cost_file.parent / "ties_cut.json"
    if args.resume and out_file.exists():
        return "skipped"
    d = (from_eval(cost_file) if cost_file.name == "evaluation_node_hiding.json"
         else json.loads(cost_file.read_text()))
    cfg = d["env"]
    random.seed(args.seed)
    np.random.seed(args.seed)
    torch.manual_seed(args.seed)
    trainer, env = build_trainer(cfg["model_path"], cfg["dataset"],
                                 cfg["detection_alg"], cfg["tau"], None)

    out = {"nodes": d["nodes"], "intra_degree": [], "degree": d["degree"],
           "source": str(cost_file.relative_to(ROOT)), "seed": args.seed}
    for method, policy in POLICIES.items():
        cost, ties, added = [], [], []
        for node in d["nodes"]:
            trainer._set_task(node)
            env.reset()
            orig = set(env.graph.neighbors(env.node_target))
            inside = set(env.inside_set)
            if method == "Agent":
                out["intra_degree"].append(len(orig & inside))
            c, _, _ = trainer.cost_of(node, policy=policy, schedule="exact")
            t, a = edit_of(env, orig, inside)
            cost.append(c)
            ties.append(t)
            added.append(a)
        out[method] = {"cost": cost, "ties_cut": ties, "added": added,
                       "stored_cost": d[method]["cost"]}
        hid = [c is not None for c in cost]
        print(f"    {method}: hides {np.mean(hid):.3f}, ties cut "
              f"{np.mean([t for t, h in zip(ties, hid) if h]):.2f} per hide")
    out_file.write_text(json.dumps(out))
    print(f"    → {out_file.relative_to(ROOT)}")
    return "ok"


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--datasets", nargs="+", default=None)
    p.add_argument("--tau", type=float, default=0.5)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--no-resume", dest="resume", action="store_false")
    p.add_argument("--eval-files", nargs="+", type=Path, default=None,
                   help="evaluation_node_hiding.json files to use instead of the cost cells")
    args = p.parse_args()

    files = [f.resolve() for f in args.eval_files or []]
    for f in [] if files else sorted(TEST_ROOT.glob(f"*/*/*/cost/tau_{args.tau}/cost_to_hide.json")):
        model, ds, alg = f.parts[-6], f.parts[-5], f.parts[-4]
        if not canonical(model) or alg in OVERLAPPING_ALGS:
            continue
        if args.datasets and ds not in args.datasets:
            continue
        if not {"Agent", "Trivial"} <= set(json.loads(f.read_text())):
            continue
        files.append(f)

    print(f"ties-cut: {len(files)} cell(s)")
    results = []
    for i, f in enumerate(files, 1):
        print(f"[{i}/{len(files)}] {f.relative_to(ROOT)}")
        try:
            results.append(run_cell(f, args))
        except Exception:
            traceback.print_exc()
            results.append("failed")
    for state in ("ok", "skipped", "failed"):
        if results.count(state):
            print(f"  {state}: {results.count(state)}")


if __name__ == "__main__":
    main()
