"""Which global graph statistic says how easy a cell is (`sec:pisos`).

"Easy" = the trivial baseline's HE (unbounded budget, τ = 0.5, goal check every
step), the measuring instrument of `ch:floors`: where cutting internal edges
already hides cheaply there is little left for a policy. Per (graph, detector)
cell under outputs/evaluation/gated, mean over every evaluation of that cell.

Candidate statistics, from one partition of the graph by the cell's detector
(Louvain seeded with 0):
    mixing   mean over nodes of deg_ext(u)/deg(u), the fraction of a node's edges
             that leave its community (the graph-level version of the local ratio
             `sec:hardness` finds predictive, and of the LFR generator's μ)
    Q        modularity of that partition
    meandeg  2E/N
    logN     log10 N
Spearman correlation with the trivial's HE, real graphs only (the LFR sweep is
built by varying mixing, so it would inflate the result); the LFR cells are
reported apart. The agent's gain over max(random, trivial), all policies
evaluated on the cell pooled, is reported in the markdown only.

Output: outputs/analysis/mixing.md. Quoted in one paragraph of `sec:pisos`.

Usage
-----
    python analysis/diagnostics/mixing_report.py
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import random
from collections import defaultdict

import igraph as ig
import numpy as np
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parents[2]

from analysis.reports import testing_report  # noqa: E402
from src.environment.base import load_graph  # noqa: E402

DATA = ROOT / "dataset" / "data"
OUT = ROOT / "outputs" / "analysis" / "mixing.md"
DETECT = {
    "louvain": lambda g: g.community_multilevel(),
    "greedy": lambda g: g.community_fastgreedy().as_clustering(),
    "walktrap": lambda g: g.community_walktrap().as_clustering(),
}
STATS = ("mixing", "Q", "meandeg", "logN")


def cell_he(tau=0.5):
    he = defaultdict(lambda: defaultdict(list))
    for r in testing_report.summarize(testing_report.load_cells()):
        if r["beta"] is None and r["tau"] == tau and r["he_exact"]:
            he[(r["dataset"], r["alg"])][r["method"]].append(r["he"])
    return he


def graph_stats(ds, alg):
    g = ig.Graph.from_networkx(load_graph(str(DATA / f"{ds}.gml")))
    random.seed(0)
    ig.set_random_number_generator(random)
    part = DETECT[alg](g)
    mem = np.asarray(part.membership)
    deg = np.asarray(g.degree(), float)
    ext = np.zeros(g.vcount())
    for a, b in g.get_edgelist():
        if mem[a] != mem[b]:
            ext[a] += 1
            ext[b] += 1
    return {"mixing": float(np.mean(ext / np.maximum(deg, 1))), "Q": part.modularity,
            "meandeg": float(deg.mean()), "logN": float(np.log10(g.vcount()))}


def main():
    recs = []
    for (ds, alg), m in sorted(cell_he().items()):
        if alg not in DETECT or not {"Trivial", "Random", "Agent"} <= set(m):
            continue
        if not (DATA / f"{ds}.gml").exists():
            continue
        s = graph_stats(ds, alg)
        triv, rnd, agent = (float(np.mean(m[k])) for k in ("Trivial", "Random", "Agent"))
        recs.append({"cell": f"{ds}/{alg}", "lfr": ds.startswith("lfr"), **s,
                     "trivial": triv, "gain": agent - max(triv, rnd)})
    md = ["# Global statistics vs the trivial's HE", "",
          "τ=0.5, unbounded budget. Spearman ρ (p).", ""]
    for name, sub in (("real graphs", [r for r in recs if not r["lfr"]]),
                      ("LFR", [r for r in recs if r["lfr"]])):
        md += [f"## {name} ({len(sub)} cells)", "", "| statistic | ρ vs trivial HE | ρ vs agent gain |",
               "|---|---|---|"]
        for x in STATS:
            a = [r[x] for r in sub]
            t = spearmanr(a, [r["trivial"] for r in sub])
            gn = spearmanr(a, [r["gain"] for r in sub])
            md.append(f"| {x} | {t[0]:+.2f} ({t[1]:.1e}) | {gn[0]:+.2f} ({gn[1]:.1e}) |")
        md.append("")
    md += ["## Cells", "", "| cell | mixing | Q | trivial HE | gain |", "|---|---|---|---|---|"]
    md += [f"| {r['cell']} | {r['mixing']:.3f} | {r['Q']:.3f} | {r['trivial']:.3f} | "
           f"{r['gain']:+.3f} |" for r in sorted(recs, key=lambda r: r["mixing"])]
    OUT.write_text("\n".join(md) + "\n")
    print("\n".join(md))
    print(f"→ {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
