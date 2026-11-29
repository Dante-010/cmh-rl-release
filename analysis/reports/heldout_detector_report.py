"""Detectors no policy was trained on (C4, TODO_IN_MAIN_PC §19).

`test.py --out-root outputs/evaluation/heldout_detector` evaluated, under Infomap and leading
eigenvector, the general policy (`generalist-seed_{0,1}`, trained with Louvain,
FastGreedy and Walktrap) and each graph's Louvain specialist (`{ds}-louvain-seed_k`)
on the `tab:gen-vs-home` graphs. Neither detector is in any training pool.
Second comparison, both unseen (`queue_c4b.sh`): the general policy against the
vote/Louvain specialists on graphs neither trained on (email, polblogs, ca-grqc;
p2p is the general policy's validation graph, flagged).

Per (graph, detector) and policy: gain = HE(agent) − max(HE(random), HE(trivial))
(eq:transfer-lift), unbounded budget, τ = 0.5, goal check every step; each side is
the mean over its own seeds. Leading eigenvector does not converge (ARPACK) on
email and vote, so those cells are missing.

Output: outputs/analysis/heldout_detector.md, and plotdata `heldout_det` for
`fig:heldout-det` (drawn by cap5_plots.py) in `sec:res-2x2`.

Usage
-----
    python analysis/reports/heldout_detector_report.py [--tau 0.5]
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import argparse
import re
from collections import defaultdict

import numpy as np

ROOT = Path(__file__).resolve().parents[2]

from analysis.reports import testing_report  # noqa: E402

RESULTS = ROOT / "outputs" / "evaluation" / "heldout_detector"
OUT = ROOT / "outputs" / "analysis" / "heldout_detector.md"
# first comparison: the graphs of queue_c4.sh, each with its own Louvain specialist
HOME_GRAPHS = {"words", "football", "vote", "polb", "celegans", "email", "polblogs"}


def gains(tau):
    """{(ds, alg): {"gen": [gain per seed], "home": [...]}}"""
    testing_report.TEST_ROOT = RESULTS
    rows = [r for r in testing_report.summarize(testing_report.load_cells())
            if r["beta"] is None and r["tau"] == tau and r["he_exact"]]
    he = defaultdict(dict)
    for r in rows:
        he[(r["dataset"], r["alg"], r["model"])][r["method"]] = r["he"]
    out = defaultdict(lambda: {"gen": [], "home": [], "vote": []})
    for (ds, alg, model), v in he.items():
        if not {"Agent", "Random", "Trivial"} <= set(v):
            continue
        g = v["Agent"] - max(v["Random"], v["Trivial"])
        if re.fullmatch(r"generalist-seed_\d+", model):
            out[(ds, alg)]["gen"].append(g)
        elif re.fullmatch(rf"{re.escape(ds)}-louvain-seed_\d+", model):
            out[(ds, alg)]["home"].append(g)
        elif re.fullmatch(r"vote-louvain-seed_\d+", model):
            out[(ds, alg)]["vote"].append(g)
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--tau", type=float, default=0.5)
    args = p.parse_args()
    cells = gains(args.tau)
    if not cells:
        sys.exit(f"No evaluation under {RESULTS}")
    md = ["# Held-out detectors: general policy vs Louvain specialist", "",
          f"τ={args.tau}, unbounded budget, gain over max(random, trivial). "
          "Means over each side's seeds.", "",
          "| graph/detector | general (n) | specialist (n) | Δ |", "|---|---|---|---|"]
    gen_m, home_m = [], []
    for (ds, alg), c in sorted(cells.items()):
        if ds not in HOME_GRAPHS:
            continue
        g = float(np.mean(c["gen"])) if c["gen"] else None
        h = float(np.mean(c["home"])) if c["home"] else None
        if g is not None:
            gen_m.append(g)
        if h is not None:
            home_m.append(h)
        f = lambda x, n: f"{x:+.3f} ({n})" if x is not None else "--"
        d = f"{g - h:+.3f}" if g is not None and h is not None else ""
        md.append(f"| {ds}/{alg} | {f(g, len(c['gen']))} | {f(h, len(c['home']))} | {d} |")
    md += ["",
           f"**General:** mean gain {np.mean(gen_m):+.3f}, positive in "
           f"{sum(x > 0 for x in gen_m)} of {len(gen_m)} cells.",
           f"**Specialist:** mean gain {np.mean(home_m):+.3f}, positive in "
           f"{sum(x > 0 for x in home_m)} of {len(home_m)} cells."]
    both = {k: c for k, c in cells.items() if c["vote"] and c["gen"]}
    if both:
        md += ["", "## Both unseen: general vs vote/Louvain specialists", "",
               "| graph/detector | general (n) | vote specialists (n) | Δ |", "|---|---|---|---|"]
        d = []
        for (ds, alg), c in sorted(both.items()):
            g, v = float(np.mean(c["gen"])), float(np.mean(c["vote"]))
            d.append((g, v))
            mark = " (val)" if ds == "p2p" else ""
            md.append(f"| {ds}/{alg}{mark} | {g:+.3f} ({len(c['gen'])}) | "
                      f"{v:+.3f} ({len(c['vote'])}) | {g - v:+.3f} |")
        gm, vm = np.mean([x for x, _ in d]), np.mean([y for _, y in d])
        md += ["", f"**General** mean {gm:+.3f}, positive in {sum(x > 0 for x, _ in d)} of "
                   f"{len(d)}; **vote specialists** mean {vm:+.3f}, positive in "
                   f"{sum(y > 0 for _, y in d)} of {len(d)}; general ahead in "
                   f"{sum(x > y for x, y in d)} of {len(d)}."]
    # rows for cap5_plots.py --only heldout_det (fig:heldout-det)
    from analysis.plotdata import dump
    mean = lambda xs: float(np.mean(xs)) if xs else None
    dump("heldout_det",
         [dict(dataset=ds, alg=alg, panel="home", gen=mean(c["gen"]), other=mean(c["home"]))
          for (ds, alg), c in sorted(cells.items()) if ds in HOME_GRAPHS and c["gen"]]
         + [dict(dataset=ds, alg=alg, panel="vote", gen=mean(c["gen"]), other=mean(c["vote"]))
            for (ds, alg), c in sorted(both.items())])
    OUT.write_text("\n".join(md) + "\n")
    print("\n".join(md))
    print(f"→ {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
