"""
Dataset inventory + summary statistics.

Loads canonical graphs under ``dataset/data/`` (``.gml`` via igraph's native reader;
TXT inputs are also supported when explicitly supplied in another data directory) and reports per-dataset structural
statistics plus an aggregate summary. Writes both a plain-text and a Markdown
table.

Usage
-----
    python analysis/diagnostics/get_dataset_info.py                       # -> outputs/analysis/dataset_info.{txt,md,csv}
    python analysis/diagnostics/get_dataset_info.py --data-dir dataset/data --out-dir .
    python analysis/diagnostics/get_dataset_info.py --path-metrics 6000   # raise the exact-path cutoff
    python analysis/diagnostics/get_dataset_info.py --comm-cutoff 30000    # raise the multi-algo cutoff

Notes
-----
- ``MeanDeg`` is the true undirected mean degree 2E/N (sum of degrees is 2E).
  The gated stack budgets against this same 2E/N; the original authors' E/N
  (half the mean degree) is available via the env's ``original_budget`` switch.
- ``Budget`` = floor(beta * MeanDeg) edge edits, at beta given by ``--beta`` (default 1).
- Average path length / diameter are exact only up to ``--path-metrics`` nodes
  (BFS over every node is O(N*E)); larger graphs report "-" for those columns.
- Global transitivity (clustering coefficient) is C-level in igraph and stays
  cheap even on amz, so it is always computed.
- Community columns: Louvain always runs (cheap); FastGreedy and Walktrap only up
  to ``--comm-cutoff`` nodes (both are ~O(N^2) and cost minutes on amz/dblp), so
  their columns read "-" above it. Louvain is seeded (``--seed``) for determinism.
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import os
import csv
import glob
import random
import argparse
import statistics

import igraph as ig

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def load_graph(path):
    """Load a graph as a simple, undirected igraph.Graph (multi/self edges dropped).

    Returns (graph, directed) where ``directed`` is the file's DECLARED
    directedness before we collapse to undirected — so the report can classify
    each dataset. GML honours its ``directed 0/1`` flag (absent ⇒ undirected);
    SNAP edge lists here are undirected by construction. This matters for the
    budget: mean degree is 2E/N only when E counts each edge once (undirected /
    single-arc). A directed file storing both arcs would already have E = 2|E|.
    """
    if path.endswith(".gml"):
        g = ig.Graph.Read_GML(path)
        directed = g.is_directed()
    else:  # SNAP-style edge list: '#' comments, whitespace-separated node ids
        edges, seen = [], {}
        with open(path) as fh:
            for line in fh:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                a, b = line.split()[:2]
                for tok in (a, b):
                    if tok not in seen:
                        seen[tok] = len(seen)
                edges.append((seen[a], seen[b]))
        g = ig.Graph(n=len(seen), edges=edges)   # undirected by default
        directed = False
    g.to_undirected(mode="collapse")
    g.simplify(multiple=True, loops=True)
    return g, directed


# key -> (label, partition fn). "lv" (Louvain) always runs; the rest are gated.
COMM_ALGOS = [
    ("lv", "Louvain",    lambda g: g.community_multilevel()),
    ("gr", "FastGreedy", lambda g: g.community_fastgreedy().as_clustering()),
    ("wt", "Walktrap",   lambda g: g.community_walktrap().as_clustering()),
]


def community_stats(g, comm_cutoff, seed):
    """Detected-community statistics: #communities + modularity per algorithm,
    plus size stats for the Louvain (reference) partition."""
    out, ref = {}, None
    for key, _, fn in COMM_ALGOS:
        if key != "lv" and g.vcount() > comm_cutoff:
            out["nC_" + key] = out["Q_" + key] = None   # too costly at this size
            continue
        random.seed(seed)          # Louvain is randomized; make it reproducible
        c = fn(g)
        out["nC_" + key] = len(c)
        out["Q_" + key] = c.modularity
        if key == "lv":
            ref = c

    if ref is not None and g.vcount():
        sizes = ref.sizes()
        out["avgC"] = statistics.mean(sizes)
        out["maxC%"] = 100.0 * max(sizes) / g.vcount()
    else:
        out["avgC"] = out["maxC%"] = None
    return out


def graph_stats(g, name, directed, path_cutoff, beta, comm_cutoff, seed):
    """Structural + community statistics for one graph."""
    n, m = g.vcount(), g.ecount()
    degs = g.degree()
    comps = g.connected_components()
    lcc = max((len(c) for c in comps), default=0)
    mean_deg = (2.0 * m / n) if n else 0.0

    stats = {
        "Dataset": name,
        "Dir": "yes" if directed else "no",
        "Nodes": n,
        "Edges": m,
        "Density": g.density(),
        "MeanDeg": mean_deg,
        "Budget": max(1, int(beta * mean_deg)) if n else 0,
        "MaxDeg": max(degs) if degs else 0,
        "Comps": len(comps),
        "LCC%": (100.0 * lcc / n) if n else 0.0,
        "Transit": g.transitivity_undirected(mode="zero"),
        "AvgPath": None,
        "Diam": None,
    }

    if n <= path_cutoff:
        # exact, on the largest component (avg path is undefined across components)
        sub = comps.giant()
        stats["AvgPath"] = sub.average_path_length()
        stats["Diam"] = sub.diameter()

    stats.update(community_stats(g, comm_cutoff, seed))
    return stats


# Column -> (header, format spec, alignment). None values render as "-".
# LABEL_COLS hold text, not numbers: shown per row, skipped in the ALL(...) summary.
LABEL_COLS = {"Dataset", "Dir"}
COLUMNS = [
    ("Dataset", "{}", "<"),
    ("Dir", "{}", ">"),
    ("Nodes", "{:,}", ">"),
    ("Edges", "{:,}", ">"),
    ("Density", "{:.4f}", ">"),
    ("MeanDeg", "{:.2f}", ">"),
    ("Budget", "{:,}", ">"),
    ("MaxDeg", "{:,}", ">"),
    ("Comps", "{:,}", ">"),
    ("LCC%", "{:.1f}", ">"),
    ("Transit", "{:.3f}", ">"),
    ("AvgPath", "{:.2f}", ">"),
    ("Diam", "{:g}", ">"),
    ("nC_lv", "{:,}", ">"),
    ("Q_lv", "{:.3f}", ">"),
    ("nC_gr", "{:,}", ">"),
    ("Q_gr", "{:.3f}", ">"),
    ("nC_wt", "{:,}", ">"),
    ("Q_wt", "{:.3f}", ">"),
    ("avgC", "{:.1f}", ">"),
    ("maxC%", "{:.1f}", ">"),
]


def fmt(value, spec):
    if value is None:
        return "-"
    try:
        return spec.format(value)
    except (ValueError, TypeError):
        return str(value)


def build_matrix(rows):
    """Return (headers, list-of-formatted-string-rows)."""
    headers = [h for h, _, _ in COLUMNS]
    out = []
    for r in rows:
        out.append([fmt(r[h], spec) for h, spec, _ in COLUMNS])
    return headers, out


AGGS = [("total", sum), ("min", min), ("max", max),
        ("mean", statistics.mean), ("median", statistics.median)]


def summary_rows(rows):
    """Aggregate stats across datasets, formatted like data rows."""
    result = []
    for label, func in AGGS:
        cells = []
        for h, spec, _ in COLUMNS:
            if h == "Dataset":
                cells.append("ALL (%s)" % label)
            elif h in LABEL_COLS:
                cells.append("-")                       # not a number to aggregate
            else:
                vals = [r[h] for r in rows if r[h] is not None]
                s = spec
                # aggregates of integer counts are generally fractional
                if s == "{:,}":
                    s = "{:,.0f}" if label in ("total", "min", "max") else "{:,.1f}"
                # "total" of densities/means/percentages/path metrics is meaningless
                if label == "total" and h not in ("Nodes", "Edges"):
                    cells.append("-")
                else:
                    cells.append(fmt(func(vals), s) if vals else "-")
        result.append(cells)
    return result


def render_txt(headers, data, summary):
    all_rows = [headers] + data + summary
    widths = [max(len(row[i]) for row in all_rows) for i in range(len(headers))]
    aligns = [a for _, _, a in COLUMNS]

    def line(cells):
        return "  ".join(("{:%s%d}" % (aligns[i], widths[i])).format(cells[i])
                          for i in range(len(cells)))

    sep = "  ".join("-" * w for w in widths)
    lines = [line(headers), sep]
    lines += [line(r) for r in data]
    lines.append(sep)
    lines += [line(r) for r in summary]
    return "\n".join(lines) + "\n"


def render_md(headers, data, summary):
    aligns = [a for _, _, a in COLUMNS]
    md_align = {"<": ":---", ">": "---:"}

    def row(cells):
        return "| " + " | ".join(cells) + " |"

    lines = [row(headers), row([md_align[a] for a in aligns])]
    lines += [row(r) for r in data]
    lines += [row(r) for r in summary]  # summary appended inline (MD has no mid-table rule)
    return "\n".join(lines) + "\n"


def summary_raw(rows):
    """Aggregate rows for CSV: raw numbers, no thousands separators or padding."""
    result = []
    for label, func in AGGS:
        cells = []
        for h, _, _ in COLUMNS:
            if h == "Dataset":
                cells.append("ALL (%s)" % label)
            elif h in LABEL_COLS:
                cells.append("")
            else:
                vals = [r[h] for r in rows if r[h] is not None]
                if not vals or (label == "total" and h not in ("Nodes", "Edges")):
                    cells.append("")
                else:
                    cells.append(round(func(vals), 4))
        result.append(cells)
    return result


DEFINITIONS = """\
## Column definitions

*Structure*

- **Dataset** — graph file name.
- **Dir** — declared directedness of the source file (GML `directed` flag; SNAP
  lists are undirected). All datasets here are **undirected**, so the mean degree
  is 2|E|/|V| and |E| counts each edge once (see the budget discussion in docs/PROJECT.md).
- **Nodes** (|V|) — number of vertices.
- **Edges** (|E|) — number of undirected edges (each counted once).
- **Density** — 2|E| / (|V|(|V|-1)): fraction of all possible edges that exist.
- **MeanDeg** — mean degree 2|E|/|V| (the sum of degrees is 2|E|, handshake lemma).
- **Budget** — edit budget floor(beta * MeanDeg) at beta = {beta}: the number of
  edge rewires the hiding agent is allowed per episode.
- **MaxDeg** — largest degree in the graph (the most-connected node).
- **Comps** — number of connected components.
- **LCC%** — percent of nodes in the largest connected component.
- **Transit** — global transitivity / clustering coefficient: fraction of
  connected triples (paths of length 2) that are closed into triangles.
- **AvgPath** — mean shortest-path length over the largest component
  ("-" when |V| > path-metrics cutoff, {path} here).
- **Diam** — diameter: the longest shortest path in the largest component.

*Community structure* (detected communities, not connected components)

- **nC_lv / nC_gr / nC_wt** — number of communities found by Louvain / FastGreedy /
  Walktrap. They differ because each algorithm optimizes a different criterion;
  the spread is a proxy for how detection-sensitive a graph is. FastGreedy and
  Walktrap are "-" above the community cutoff ({comm} nodes).
- **Q_lv / Q_gr / Q_wt** — modularity of that partition, in [-0.5, 1]: how much
  denser edges are inside communities than expected by chance (higher = crisper
  community structure).
- **avgC** — mean community size (nodes) in the Louvain partition.
- **maxC%** — size of the largest Louvain community as a percent of all nodes.

*Aggregate rows* — **ALL (total/min/max/mean/median)** summarize each column across
all datasets; total is shown only where summing is meaningful (Nodes, Edges).
"""


def render_csv(path, rows, summary):
    """Machine-readable raw values (empty cell for missing metrics)."""
    headers = [h for h, _, _ in COLUMNS]
    with open(path, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(headers)
        for r in rows:
            w.writerow(["" if r[h] is None else r[h] for h in headers])
        w.writerows(summary)


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data-dir", default=os.path.join(ROOT, "dataset", "data"))
    ap.add_argument("--out-dir", default=os.path.join(ROOT, "outputs", "analysis"))
    ap.add_argument("--name", default="dataset_info",
                    help="basename for the .txt/.md outputs")
    ap.add_argument("--path-metrics", type=int, default=5000,
                    help="max node count for exact avg-path/diameter (default 5000)")
    ap.add_argument("--beta", type=float, default=1.0,
                    help="budget factor: Budget = floor(beta * MeanDeg) (default 1)")
    ap.add_argument("--comm-cutoff", type=int, default=25000,
                    help="max node count for FastGreedy/Walktrap (default 25000)")
    ap.add_argument("--seed", type=int, default=0,
                    help="RNG seed for (randomized) Louvain (default 0)")
    args = ap.parse_args()

    paths = sorted(glob.glob(os.path.join(args.data_dir, "*.gml")))
    # add .txt datasets only when there is no .gml with the same stem (avoid dupes)
    gml_stems = {os.path.splitext(os.path.basename(p))[0] for p in paths}
    for p in sorted(glob.glob(os.path.join(args.data_dir, "*.txt"))):
        if os.path.splitext(os.path.basename(p))[0] not in gml_stems:
            paths.append(p)
    if not paths:
        sys.exit("no datasets found in %s" % args.data_dir)

    rows = []
    for p in paths:
        name = os.path.basename(p)
        try:
            g, directed = load_graph(p)
        except Exception as exc:  # keep going if one file is malformed
            print("  ! skipping %s: %s" % (name, exc), file=sys.stderr)
            continue
        print("  loaded %-14s N=%-7d E=%-9d directed=%s"
              % (name, g.vcount(), g.ecount(), directed), file=sys.stderr)
        rows.append(graph_stats(g, name, directed, args.path_metrics, args.beta,
                                args.comm_cutoff, args.seed))

    rows.sort(key=lambda r: r["Nodes"], reverse=True)
    headers, data = build_matrix(rows)
    summary = summary_rows(rows)

    txt = render_txt(headers, data, summary)
    md = render_md(headers, data, summary)

    print("\n" + txt)

    os.makedirs(args.out_dir, exist_ok=True)
    txt_path = os.path.join(args.out_dir, args.name + ".txt")
    md_path = os.path.join(args.out_dir, args.name + ".md")
    csv_path = os.path.join(args.out_dir, args.name + ".csv")
    with open(txt_path, "w") as fh:
        fh.write(txt)
    with open(md_path, "w") as fh:
        fh.write("# Dataset information\n\n")
        fh.write(md)
        fh.write("\n")
        fh.write(DEFINITIONS.format(beta=args.beta, path=args.path_metrics,
                                    comm=args.comm_cutoff))
    render_csv(csv_path, rows, summary_raw(rows))
    print("wrote %s\nwrote %s\nwrote %s" % (txt_path, md_path, csv_path),
          file=sys.stderr)


if __name__ == "__main__":
    main()
