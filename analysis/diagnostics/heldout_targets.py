"""
Seen vs never-seen targets in the in-domain evaluations (paper task X3, WSDM review R1 #4).

`experiments/test.py` samples evaluation targets from every eligible node, so an in-domain
evaluation mixes nodes the policy was trained on with nodes it never trained on. Each training
run holds out a validation split (`GatedPPOTrainer`: `random.Random(seed).sample(sorted(
eligible), n_val)`, n_val = min(round(0.2 * |eligible|), 400)); validation nodes are never
trained on, only used to pick the checkpoint. This script rebuilds that split for every
in-domain FastGreedy run, checks its size against the `n_val_nodes` the run recorded, and
splits the existing evaluation results into training targets and validation targets.

Only FastGreedy: it is deterministic, so the eligible set (nodes in non-singleton communities)
rebuilt here is the one the trainer saw. With Louvain it would depend on the detector's RNG.

The comparison that matters is the lift over the trivial baseline ON THE SAME SUBSET, since the
two subsets are different random nodes: if the agent had memorised its training targets, its
lift would be larger on them than on the never-seen ones.

Read-only. Reads outputs/evaluation/gated/{ds}-greedy-seed_{s}/{ds}/greedy/ and outputs/training/gated_ppo/.

    python analysis/diagnostics/heldout_targets.py

Outputs: outputs/analysis/heldout_targets.{md,json}
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import json
import random
import re

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "outputs" / "analysis"
PILOT_SEEDS = {"90"}


def eligible_nodes(ds: str, alg: str) -> list:
    from src.environment.full import GraphEnvironmentV2
    from src.problems.crisp_hiding_v3 import CrispHidingProblemV3
    env = GraphEnvironmentV2(graph_path=str(ROOT / f"dataset/data/{ds}.gml"),
                             community_detection_algorithm=alg, beta=None, tau=0.5,
                             problem=CrispHidingProblemV3(), original_budget=False)
    return sorted(env.node_community)


def val_split(eligible, seed, val_fraction=0.2, val_max_nodes=400):
    n_val = min(len(eligible), max(1, round(val_fraction * len(eligible))))
    n_val = min(n_val, val_max_nodes)
    return set(random.Random(seed).sample(eligible, n_val))


def he_of(costs, degs):
    c = np.array([np.inf if (x is None or x < 0) else x for x in costs], float)
    d = np.array(degs, float)
    return float(np.mean(np.maximum(0.0, 1.0 - c / d))) if len(c) else float("nan")


def main():
    rows = []
    for mdir in sorted((ROOT / "outputs" / "evaluation" / "gated").glob("*-greedy-seed_*")):
        m = re.fullmatch(r"(.+)-greedy-seed_(\d+)", mdir.name)
        if not m or m.group(2) in PILOT_SEEDS:
            continue                                   # tagged variants and the pilot out
        ds, seed = m.group(1), int(m.group(2))
        log = ROOT / "outputs" / "training" / "gated_ppo" / ds / "greedy" / f"seed_{seed}" / "training_results.json"
        if not log.exists():
            continue
        cfg = json.loads(log.read_text())["config"]
        elig = eligible_nodes(ds, "greedy")
        val = val_split(elig, cfg["seed"])
        if len(val) != cfg["n_val_nodes"]:
            print(f"  {mdir.name}: rebuilt split has {len(val)} nodes, run recorded "
                  f"{cfg['n_val_nodes']}: skipped")
            continue
        row = {"model": mdir.name, "dataset": ds, "seed": seed, "n_val": len(val),
               "n_eligible": len(elig)}

        cost_f = mdir / ds / "greedy" / "cost" / "tau_0.5" / "cost_to_hide.json"
        if cost_f.exists():
            d = json.loads(cost_f.read_text())
            nodes, deg = d["nodes"], d["degree"]
            for part, keep in (("seen", lambda n: n not in val), ("unseen", lambda n: n in val)):
                idx = [i for i, n in enumerate(nodes) if keep(n)]
                row[f"n_{part}_cost"] = len(idx)
                for pol in ("Agent", "Trivial", "Random"):
                    if pol in d:
                        row[f"he_{pol.lower()}_{part}"] = he_of(
                            [d[pol]["cost"][i] for i in idx], [deg[i] for i in idx])

        sr_f = mdir / ds / "greedy" / "node_hiding" / "tau_0.5" / "beta_1.0" / "evaluation_node_hiding.json"
        if sr_f.exists():
            d = json.loads(sr_f.read_text())
            for pol in ("Agent", "Trivial", "Random"):
                if pol not in d:
                    continue
                tn, goal = d[pol]["target_node"], d[pol]["goal"]
                for part, keep in (("seen", lambda n: n not in val), ("unseen", lambda n: n in val)):
                    g = [goal[i] for i, n in enumerate(tn) if keep(n)]
                    row[f"sr_{pol.lower()}_{part}"] = float(np.mean(g)) if g else float("nan")
                    if pol == "Agent":
                        row[f"n_{part}_sr"] = len(g)
        rows.append(row)
        print(f"  {mdir.name}: {row.get('n_seen_cost', 0)} seen / {row.get('n_unseen_cost', 0)} "
              f"never-seen cost targets")

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "heldout_targets.json").write_text(json.dumps(rows, indent=2))

    def lift(r, part, metric):
        a, t = r.get(f"{metric}_agent_{part}"), r.get(f"{metric}_trivial_{part}")
        return None if a is None or t is None else a - t

    lines = ["# Seen vs never-seen targets (FastGreedy, tau = 0.5)", "",
             "Generated by `analysis/diagnostics/heldout_targets.py`. *Seen*: training targets. *Never seen*: "
             "the run's validation nodes (never trained on, used only to pick the checkpoint). "
             "HE: unbounded budget, `cost_to_hide.json`. SR: beta = 1, `evaluation_node_hiding.json`. "
             "Lift = agent minus trivial on the same subset.", "",
             "| Run | n seen / never | HE agent seen | HE agent never | HE lift seen | HE lift never "
             "| SR agent seen | SR agent never | SR lift seen | SR lift never |",
             "|---|---|---|---|---|---|---|---|---|---|"]
    f = lambda x: "—" if x is None or (isinstance(x, float) and np.isnan(x)) else f"{x:.3f}"
    for r in rows:
        lines.append(f"| {r['model']} | {r.get('n_seen_cost','—')} / {r.get('n_unseen_cost','—')} "
                     f"| {f(r.get('he_agent_seen'))} | {f(r.get('he_agent_unseen'))} "
                     f"| {f(lift(r,'seen','he'))} | {f(lift(r,'unseen','he'))} "
                     f"| {f(r.get('sr_agent_seen'))} | {f(r.get('sr_agent_unseen'))} "
                     f"| {f(lift(r,'seen','sr'))} | {f(lift(r,'unseen','sr'))} |")

    # Pooled over runs: difference of lifts (never-seen minus seen), sign-flip permutation test.
    lines += ["", "## Pooled over runs", ""]
    rng = np.random.default_rng(0)
    for metric in ("he", "sr"):
        diffs = np.array([lift(r, "unseen", metric) - lift(r, "seen", metric) for r in rows
                          if lift(r, "unseen", metric) is not None and lift(r, "seen", metric) is not None])
        if not len(diffs):
            continue
        obs = diffs.mean()
        perm = np.array([(diffs * rng.choice([-1, 1], len(diffs))).mean() for _ in range(20000)])
        p = float(np.mean(np.abs(perm) >= abs(obs)))
        lines.append(f"- {metric.upper()} lift, never-seen minus seen: mean {obs:+.4f} over "
                     f"{len(diffs)} runs (sign-flip permutation p = {p:.3f}); "
                     f"never-seen lift larger in {int((diffs > 0).sum())}/{len(diffs)}.")
    (OUT / "heldout_targets.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines[-3:]))


if __name__ == "__main__":
    main()
