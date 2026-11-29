"""
Download real-world graphs and normalise them into the repository's canonical
format.

Why these graphs
----------------
The pool already spans size (34 → 335k) but its other axes are lumpy: modularity
clusters high, and there is no pair of graphs that differ in density while
matching in size. Each addition below fills a specific hole, and several are
chosen to sit *next to* a graph already present so the comparison isolates one
variable:

| Graph            |    N |     E | why it is here                                        |
|------------------|-----:|------:|-------------------------------------------------------|
| `football`       |  115 |   613 | same size as `words` (112) but Q≈0.60 vs 0.29 — a clean modularity contrast at fixed size |
| `polblogs`       | 1224 | 16715 | two strong, well-documented communities; classic CMH-adjacent benchmark |
| `email`          | 1005 | 16k   | same size as `vote` (889) but ~5× denser — density contrast at fixed size |
| `celegans`       |  297 |  2148 | biological, not social — different generative process entirely |
| `ca-grqc`        | 5242 | 14496 | sparse collaboration, very high modularity; sits beside `pow` (4941) |
| `fb-ego`         | 4039 | 88234 | dense social ego-network, same size as `ca-grqc` — another matched-size density pair |
| `p2p`            | 6301 | 20777 | peer-to-peer: medium size, LOW modularity — the regime the pool lacks most |
| `ca-hepth`       | 9877 | 25998 | fills the 10k gap between `erdos` (6.9k) and `astr` (18.8k) |

Normalisation (identical for every source, so nothing downstream has to know
where a graph came from):

1. parse to an undirected simple graph — drop self-loops, drop edge directions,
   collapse multi-edges;
2. keep the **largest connected component** — the hiding task is undefined for a
   target whose community is a disconnected fragment, and this matches the
   convention the existing datasets were built with;
3. relabel nodes `0 … N-1` and write `.gml` with matching `id` attributes.

Step 3 matters more than it looks: `.gml` with contiguous integer ids is the one
format BOTH stacks read identically (ours via `networkx.read_gml(label="id")` +
`convert_node_labels_to_integers(ordering="sorted")`, the vendored external code
via the patched `extsrc` loader). Any other labelling makes "node 42" mean two
different nodes in a paired comparison — see `experiments/external.py`.

Usage
-----
    python experiments/fetch_datasets.py                  # all of the above
    python experiments/fetch_datasets.py --only football email
    python experiments/fetch_datasets.py --list
    python analysis/diagnostics/get_dataset_info.py                   # refresh the stats table
"""

import argparse
import gzip
import io
import sys
import urllib.request
import zipfile
from pathlib import Path

import networkx as nx

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

OUT_DIR = ROOT / "dataset" / "data"
UA = {"User-Agent": "Mozilla/5.0 (thesis dataset fetcher)"}

# name → (url, kind, note)
SOURCES = {
    "football":  ("https://networks.skewed.de/net/football/files/football.csv.zip",
                  "netzschleuder", "NCAA football schedule 2000; 12 conferences"),
    "polblogs":  ("https://networks.skewed.de/net/polblogs/files/polblogs.csv.zip",
                  "netzschleuder", "US political blogs 2004; two strong communities"),
    "celegans":  ("https://networks.skewed.de/net/celegansneural/files/celegansneural.csv.zip",
                  "netzschleuder", "C. elegans neural network"),
    "email":     ("https://snap.stanford.edu/data/email-Eu-core.txt.gz",
                  "snap", "EU research institution email; ground-truth departments"),
    "ca-grqc":   ("https://snap.stanford.edu/data/ca-GrQc.txt.gz",
                  "snap", "arXiv General Relativity collaboration"),
    "ca-hepth":  ("https://snap.stanford.edu/data/ca-HepTh.txt.gz",
                  "snap", "arXiv High Energy Physics Theory collaboration"),
    "fb-ego":    ("https://snap.stanford.edu/data/facebook_combined.txt.gz",
                  "snap", "Facebook ego-networks, combined"),
    "p2p":       ("https://snap.stanford.edu/data/p2p-Gnutella08.txt.gz",
                  "snap", "Gnutella peer-to-peer, 8 Aug 2002"),
}


def _download(url: str) -> bytes:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def _edges_snap(raw: bytes):
    """SNAP: gzipped edge list, '#' comments, whitespace separated."""
    text = gzip.decompress(raw).decode("utf-8", "replace")
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split()
        if len(parts) >= 2:
            yield parts[0], parts[1]


def _edges_netzschleuder(raw: bytes):
    """netzschleuder: zip containing edges.csv (header '# source,target')."""
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        name = next(n for n in z.namelist() if n.endswith("edges.csv"))
        text = z.read(name).decode("utf-8", "replace")
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = [p.strip() for p in line.replace(",", " ").split()]
        if len(parts) >= 2 and parts[0] != "source":
            yield parts[0], parts[1]


PARSERS = {"snap": _edges_snap, "netzschleuder": _edges_netzschleuder}


def normalise(edges) -> nx.Graph:
    """Undirected, simple, largest connected component, relabelled 0…N-1."""
    g = nx.Graph()
    for u, v in edges:
        if u != v:                       # drop self-loops
            g.add_edge(u, v)             # nx.Graph collapses direction + multiplicity
    if g.number_of_nodes() == 0:
        raise ValueError("no edges parsed")
    lcc = max(nx.connected_components(g), key=len)
    g = g.subgraph(lcc).copy()
    # sort by original label so the relabelling is deterministic and reproducible
    order = sorted(g.nodes(), key=lambda x: (len(str(x)), str(x)))
    return nx.relabel_nodes(g, {old: i for i, old in enumerate(order)}, copy=True)


def write_gml(g: nx.Graph, path: Path) -> None:
    """GML with contiguous integer ids — the format both stacks read identically."""
    lines = ["graph", "[", "  directed 0"]
    for n in range(g.number_of_nodes()):
        lines += ["  node", "  [", f"    id {n}", f"    name {n}", "  ]"]
    for u, v in g.edges():
        lines += ["  edge", "  [", f"    source {u}", f"    target {v}",
                  "    weight 1.0", "  ]"]
    lines.append("]")
    path.write_text("\n".join(lines) + "\n")


def verify(path: Path, expect_n: int, expect_e: int) -> None:
    """Read back through BOTH loaders and assert they agree — this is the
    invariant that makes a paired external comparison meaningful."""
    import igraph as ig
    g = nx.read_gml(str(path), label="id")
    g = nx.convert_node_labels_to_integers(g, first_label=0, ordering="sorted")
    ours = ig.Graph.from_networkx(g)
    if ours.vcount() != expect_n or ours.ecount() != expect_e:
        raise AssertionError(f"{path.name}: round-trip changed the graph "
                             f"({ours.vcount()}/{ours.ecount()} vs {expect_n}/{expect_e})")
    sys.path.insert(0, str(ROOT / "external_agents"))
    try:
        from extsrc.utils.utils import Utils
        theirs = Utils.import_graph(str(path))
        a = set(map(frozenset, ours.get_edgelist()))
        b = set(map(frozenset, theirs.get_edgelist()))
        if a != b:
            raise AssertionError(f"{path.name}: the two loaders disagree on node ids")
    except ImportError:
        print("    (external loader not importable — cross-check skipped)")


def stats(g: nx.Graph) -> dict:
    import igraph as ig
    ig_g = ig.Graph(n=g.number_of_nodes(), edges=list(g.edges()))
    part = ig_g.community_multilevel()
    return {"n": g.number_of_nodes(), "e": g.number_of_edges(),
            "mean_deg": round(2 * g.number_of_edges() / g.number_of_nodes(), 2),
            "q": round(part.modularity, 3), "n_comm": len(part)}


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--only", nargs="+", choices=sorted(SOURCES), default=None)
    p.add_argument("--list", action="store_true", help="print the catalogue and exit")
    p.add_argument("--force", action="store_true", help="re-download existing files")
    args = p.parse_args()

    if args.list:
        for name, (url, kind, note) in SOURCES.items():
            print(f"{name:<10} {kind:<14} {note}\n{'':<10} {url}")
        return

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    ok, failed = [], []
    for name in (args.only or list(SOURCES)):
        url, kind, note = SOURCES[name]
        path = OUT_DIR / f"{name}.gml"
        if path.exists() and not args.force:
            print(f"[skip] {name} — {path.relative_to(ROOT)} exists")
            continue
        print(f"[get ] {name:<10} {url}")
        try:
            g = normalise(PARSERS[kind](_download(url)))
            write_gml(g, path)
            verify(path, g.number_of_nodes(), g.number_of_edges())
            s = stats(g)
            print(f"       N={s['n']} E={s['e']} ⟨k⟩={s['mean_deg']} "
                  f"Q={s['q']} ({s['n_comm']} comms) → {path.relative_to(ROOT)}")
            ok.append(name)
        except Exception as exc:
            print(f"       FAILED — {type(exc).__name__}: {exc}")
            path.unlink(missing_ok=True)
            failed.append(name)

    print(f"\nfetched {len(ok)}: {', '.join(ok) or '—'}")
    if failed:
        print(f"failed  {len(failed)}: {', '.join(failed)}")
    print("Refresh the stats table with: python analysis/diagnostics/get_dataset_info.py")


if __name__ == "__main__":
    main()
