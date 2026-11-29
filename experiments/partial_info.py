"""
Can the agent still hide a node if it can see the whole graph but cannot query
the community-detection algorithm to check whether it worked?

Every other experiment in this thesis hands the agent an oracle: after each
edit it may ask the defender's own detection algorithm whether the target is
hidden yet (`env.act`'s goal-check schedule). That is the strong assumption —
running the defender's own algorithm on the defender's own graph already
assumes more access than the attack itself needs. This script keeps the whole
graph visible (unlike an earlier, wider version of this probe that also
restricted visibility to the target's neighbourhood — retired, see
`sec:futuro` in the thesis) and asks only: with no detection calls at all, how
does the agent decide when to stop, and how good are the alternatives?

On an ALREADY TRAINED checkpoint, no retraining, no new reward:

    detector    per-step goal check — the oracle, and the reference row: this
                is what every other number in the thesis assumes.
    critic      NO detection call. The episode is rolled out blind and the
                CRITIC decides. Under the horizon-normalized reward with
                γ = 1 the undiscounted return of a success in `r` more steps
                is 1 − r/max_steps, so V(s) already predicts "how many more
                edits do I need": stop at the first state whose V exceeds
                1 − slack/max_steps.
    degcap:f    stop after f*deg(u) edits, f < 1 (f >= 1 is degenerate: HE
                scores 0 past deg(u) by definition).
    fixed:k     stop after exactly k edits. The dumb control.

`detector:r` (r consecutive agreeing runs before stopping) also exists but
answers a different, separate question this script also hosts for
`sec:res-heuristics`/`tab:stop-confirm`: robustness to a STOCHASTIC detection
algorithm, with the detector still available — not "no detector at all". Not
part of the comparison above; see `--out-tag stopk` below.

Scoring is identical in every row, and the detection call is the EVALUATOR's,
never the agent's: whatever k the rule chose, we apply the first k actions and
run ONE detection. c(u) = k if that hides the node, ∞ otherwise, so HE,
coverage and mean cost are the same quantities the rest of the thesis reports.

Usage
-----
    python experiments/partial_info.py --model outputs/training/gated_ppo/vote/greedy/seed_0/best.pth
    python experiments/partial_info.py --datasets vote polb --max-nodes 200
    python experiments/partial_info.py --stopping detector critic degcap:0.5

Output
------
    outputs/evaluation/partial_info/{model_id}/{ds}/{alg}/partial_info.json
    → read by analysis/reports/partial_info_report.py

Status: WIP. This is the reduced-scope version of the probe (2026-09-18) —
the visibility axis and the partial-detector-query rules (`detector:r`,
`detlim:m`) it used to carry were retired along with it (`sec:futuro`). No
run of this reduced version exists yet; the numbers in the thesis section it
feeds are a placeholder pending a machine with the checkpoints on it.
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

from experiments.test import build_trainer, model_id, discover_models   # noqa: E402
from src.environment.base import REMOVE                            # noqa: E402

OUT_ROOT = ROOT / "outputs" / "evaluation" / "partial_info"


# ── the blind rollout ─────────────────────────────────────────────────────────

def blind_rollout(trainer, env, node):
    """Roll the policy out to the horizon with ZERO detection calls.

    Returns (actions, values) where values[t] is the critic's estimate of the
    state the t-th action was taken FROM. Mirrors
    `GatedPPOTrainer._action_sequence`, with the critic trace added (the only
    extra thing the stopping rules need). The graph stays fully visible
    throughout — that is the one assumption this probe keeps.
    """
    trainer._set_task(node)
    env.reset()
    actions, values = [], []
    for _ in range(env.max_steps):
        with torch.no_grad():
            sel = trainer._select(greedy=True)
        if sel is None:
            break
        consumed, a_type = env.apply_action(sel["node"])
        if consumed == 0:
            break
        actions.append((a_type, sel["node"]))
        values.append(sel["value"])
        env.update_graph_info()
    return actions, values


def trivial_rollout(trainer, env, node):
    """The trivial baseline's sequence: every intra-community cut, in the same
    sorted order test.py's trivial uses. No policy, no detection. With
    `--trivial` the `detector:r` rules apply to this sequence, so the agent and
    the trivial face the same stopping rule (2026-10-28, fb-75)."""
    trainer._set_task(node)
    env.reset()
    acts = [(REMOVE, a[1]) for a in sorted(env.possible_actions[REMOVE])]
    return acts[:env.max_steps], [0.0] * min(len(acts), env.max_steps)


# ── stopping rules ────────────────────────────────────────────────────────────

def stop_index(rule, actions, values, env, trainer, node, slack):
    """How many of `actions` the agent keeps. None = it never stops (failure).

    Only `detector` may call the detection algorithm. Every other rule is a
    function of the rollout and of the GRAPH alone (the policy's own value
    trace, or the target's degree) — nothing that would need the partition.
    A rule that spends deg_int(u) edits was dropped on 2026-09-19 for exactly
    that reason: the intra-community degree is only computable from a
    partition, so it does not belong in a comparison whose premise is that the
    attacker has the graph and nothing else.
    """
    if not actions:
        return None
    if rule == "detector" or rule.startswith("detector:"):
        # The oracle: the smallest prefix that hides. Exactly c(u), and exactly
        # what the rest of the thesis measures.
        #
        # `detector:r` asks for r CONSECUTIVE detection runs to agree before
        # stopping (sec:res-heuristics, tab:stop-confirm — a separate, already
        # measured question from the one this script's docstring poses: it is
        # about robustness to a STOCHASTIC detection algorithm, not about
        # doing without one). Under a stochastic algorithm one positive run
        # can be luck: the evaluator re-detects and the node is back with its
        # community. r > 1 buys robustness with extra edits. With a
        # deterministic algorithm every r gives the identical answer, by
        # construction.
        reps = 1 if rule == "detector" else int(rule.split(":", 1)[1])
        for k in range(1, len(actions) + 1):
            if all(trainer._hidden_after(actions, k) for _ in range(reps)):
                return k
        return None
    if rule == "critic":
        thr = 1.0 - slack / max(1, env.max_steps)
        for t, v in enumerate(values):
            if v >= thr:
                return t + 1          # act once more, then stop
        return len(actions)           # never confident: spend the horizon
    if rule == "degcap" or rule.startswith("degcap:"):
        # Spend up to deg(u) edits and stop, without asking anything. deg(u) is
        # the natural cap: an attacker that rewires u knows its degree, and HE
        # pays nothing beyond that point (c(u) >= deg(u) scores 0), so a rule
        # that keeps editing past it cannot help. `degcap:f` spends f*deg(u);
        # f >= 1 is degenerate FOR HE, not for this policy: HE = max(0, 1 -
        # c/deg), so any rule that always spends deg(u) or more scores 0
        # whatever it does. Only f < 1 is informative.
        frac = 1.0 if rule == "degcap" else float(rule.split(":", 1)[1])
        g = getattr(env, "full_graph", None) or env.original_graph
        return min(len(actions), max(1, int(frac * g.degree(node))))
    if rule.startswith("fixed:"):
        return min(len(actions), int(rule.split(":", 1)[1]))
    raise ValueError(f"unknown stopping rule {rule!r}")


# ── one (model, dataset, alg) cell ────────────────────────────────────────────

def run_cell(ckpt, ds, alg, args) -> str:
    mid = model_id(ckpt)
    out_dir = OUT_ROOT / mid / ds / alg
    out_file = out_dir / (f"partial_info_{args.out_tag}.json" if args.out_tag
                          else "partial_info.json")
    if args.resume and out_file.exists():
        try:
            prev = json.loads(out_file.read_text()).get("env", {})
            if (prev.get("max_nodes") == args.max_nodes
                    and prev.get("seed") == args.seed
                    and prev.get("stopping") == args.stopping):
                return "skipped"
        except Exception:
            pass

    trainer, env = build_trainer(ckpt, ds, alg, args.tau, None, goal_check=1)
    rng = random.Random(args.seed)
    random.seed(args.seed)
    eligible = sorted(env.node_community)
    nodes = sorted(rng.sample(eligible, min(args.max_nodes, len(eligible))))

    results = {}
    for rule in args.stopping:
        recs = []
        t0 = time.time()
        for node in nodes:
            actions, values = (trivial_rollout if args.trivial else blind_rollout)(
                trainer, env, node)
            k = stop_index(rule, actions, values, env, trainer, node, args.slack)
            hidden = bool(k is not None and trainer._hidden_after(actions, k))
            recs.append({"node": int(node),
                         "degree": int(env.original_graph.degree(node)),
                         "intra_degree": int(trainer._intra_deg[node]),
                         "rolled_out": len(actions),
                         "stopped_at": (int(k) if k is not None else None),
                         "hidden": int(hidden)})
        he = float(np.mean([
            max(0.0, 1.0 - r["stopped_at"] / max(1, r["degree"]))
            if r["hidden"] else 0.0 for r in recs]))
        cov = float(np.mean([r["hidden"] for r in recs]))
        cost = [r["stopped_at"] for r in recs if r["hidden"]]
        results[rule] = {
            "stopping": rule, "episodes": recs,
            "he": he, "coverage": cov,
            "mean_cost": float(np.mean(cost)) if cost else float("nan"),
            "seconds": time.time() - t0,
        }
        print(f"    {rule:12s}  HE {he:.3f}  cobertura {cov:.3f}  "
              f"costo {np.mean(cost) if cost else float('nan'):.2f}  "
              f"({time.time() - t0:.0f}s)")

    log = {"cells": results,
           "env": {"dataset": ds, "detection_alg": alg, "tau": args.tau,
                   "beta": None, "model": mid, "model_path": ckpt,
                   "seed": args.seed, "max_nodes": args.max_nodes,
                   "n_nodes": len(nodes), "slack": args.slack,
                   "stopping": args.stopping,
                   "max_steps_note": "unbounded: node-scaled horizon"}}
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file.write_text(json.dumps(log, indent=2))
    print(f"    → {out_file.relative_to(ROOT)}")
    return "ok"


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--models", nargs="+", default=None)
    p.add_argument("--datasets", nargs="+", default=["vote"])
    p.add_argument("--algs", nargs="+", default=["greedy"])
    p.add_argument("--tau", type=float, default=0.5)
    p.add_argument("--stopping", nargs="+",
                   default=["detector", "critic", "degcap:0.5", "fixed:1"],
                   help="detector (oracle) | detector:r (r agreeing runs, "
                        "sec:res-heuristics) | critic | degcap[:f] | fixed:k")
    p.add_argument("--out-tag", default="",
                   help="suffix for the output file, e.g. --out-tag stopk writes "
                        "partial_info_stopk.json; keeps a side study from overwriting "
                        "the main grid's cell")
    p.add_argument("--slack", type=float, default=1.0,
                   help="critic rule: stop when V >= 1 - slack/max_steps")
    p.add_argument("--max-nodes", type=int, default=200)
    p.add_argument("--trivial", action="store_true",
                   help="roll out the trivial baseline instead of the policy "
                        "(use with detector rules and its own --out-tag)")
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--no-resume", dest="resume", action="store_false")
    args = p.parse_args()

    models = args.models or [m for m in discover_models()
                             if "/seed_0/" in m or "\\seed_0\\" in m]
    if not models:
        sys.exit("No checkpoints. Train first, or pass --models.")
    np.random.seed(args.seed)
    torch.manual_seed(args.seed)

    for ckpt in models:
        for ds in args.datasets:
            for alg in args.algs:
                print(f"\n[{model_id(ckpt)}] {ds}/{alg}")
                try:
                    print("   ", run_cell(ckpt, ds, alg, args))
                except Exception as e:
                    print(f"    FAILED: {type(e).__name__}: {e}")


if __name__ == "__main__":
    main()
