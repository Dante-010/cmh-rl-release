"""Balanced ADD/REMOVE prior vs the plain policy (C3, TODO_IN_MAIN_PC §19).

An untrained single-head policy is close to uniform over its candidates, and ADD
candidates outnumber REMOVE ones by orders of magnitude, so ~97% of its first
actions are ADDs. `train.py --mode-prior balanced` adds log(n_add/n_rem) to the
REMOVE logits (INTERNAL_DOCS §48), so the untrained policy picks each operation
half the time. Question: is the agent's ADD preference learned, or inherited from
that imbalance?

Paired by seed with the encoder study's GATv2 runs (`polblogs/greedy/seed_k`,
same config, untagged) at the same episode: validation HE and the ADD share of
training actions (first update, and the mean of the last 5 updates up to it).

Output: outputs/analysis/mode_prior.md. Quoted in one sentence of
`sec:abl-arch` next to `tab:add_fraction`.

Usage
-----
    python analysis/reports/mode_prior_report.py [--episode 1536] [--seeds 0 1 2 3]
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import argparse
import json

import numpy as np
from scipy import stats

ROOT = Path(__file__).resolve().parents[2]
RUNS = ROOT / "outputs" / "training" / "gated_ppo" / "polblogs" / "greedy"
OUT = ROOT / "outputs" / "analysis" / "mode_prior.md"


def at(run, episode):
    r = json.loads((run / "training_results.json").read_text())
    he = {v["episode"]: v["hiding_efficiency"] for v in r["val"]}
    e = max(k for k in he if k <= episode)
    ep, add = np.asarray(r["episodes"]), np.asarray(r["add_ratio"])
    return he[e], float(add[0]), float(add[ep <= episode][-5:].mean())


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--episode", type=int, default=1536)
    p.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2, 3])
    args = p.parse_args()
    md = [f"# Balanced mode prior, polblogs/FastGreedy, episode {args.episode}", "",
          "| seed | val HE ctrl | val HE prior | Δ | ADD% ctrl first→last | "
          "ADD% prior first→last |", "|---|---|---|---|---|---|"]
    c, q = [], []
    for s in args.seeds:
        hc, c0, c1 = at(RUNS / f"seed_{s}", args.episode)
        hp, p0, p1 = at(RUNS / f"seed_{s}_priorbal", args.episode)
        c.append(hc), q.append(hp)
        md.append(f"| {s} | {hc:.3f} | {hp:.3f} | {hp - hc:+.3f} | "
                  f"{c0:.2f}→{c1:.2f} | {p0:.2f}→{p1:.2f} |")
    d = np.asarray(q) - np.asarray(c)
    md += ["", f"**Mean Δ {d.mean():+.3f}**, prior better in {int((d > 0).sum())} of "
               f"{len(d)}, paired t p = {stats.ttest_rel(q, c).pvalue:.2f}."]
    OUT.write_text("\n".join(md) + "\n")
    print("\n".join(md))
    print(f"→ {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
