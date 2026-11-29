"""
Synthetic dataset generation — an LFR sweep that varies ONE structural axis at a
time, so the evaluation can attribute a difference to that axis.

Why this exists
---------------
The real datasets span size (34 → 335k nodes) and density (mean degree 2.7 → 68)
well, but their MODULARITY clusters high and irregularly (words 0.29, fb-75 0.42,
vote 0.58, pow 0.94) — there is no controlled modularity axis to evaluate along.
LFR gives one: the mixing parameter μ is the fraction of a node's edges that
leave its community, so modularity falls monotonically as μ rises while size and
degree stay fixed. That is the cleanest "does community structure strength
matter?" experiment available without collecting more real graphs.

Three sweeps, each holding everything but one variable fixed:

  mu      μ ∈ {0.1 … 0.7}   — community structure strong → almost absent
  size    n ∈ {100 … 2000}  — does the policy care about graph size?
  degree  ⟨k⟩ ∈ {4 … 24}    — sparse → dense

Output: `dataset/generated_lfr/*.txt` (weighted edge list, the loader's primary
format) plus `dataset/generated_lfr/manifest.json` recording every graph's
parameters and its measured N / E / modularity, which is what the thesis's
dataset table needs.

Note: these are DISJOINT from the pool `train_generalist.py` auto-generates for
its train/val split (different tags), so a graph generated here is never
accidentally a training graph for the generalist.

Usage
-----
    python experiments/generate_datasets.py                 # all three sweeps
    python experiments/generate_datasets.py --sweeps mu     # just the μ sweep
    python experiments/generate_datasets.py --n 500 --seed 7
    python analysis/diagnostics/get_dataset_info.py --data-dir dataset/generated_lfr
    python experiments/generate_datasets.py --export-gml    # → dataset/data/lfr-*.gml

`--export-gml` does not generate anything: it normalises the graphs already in
the manifest (fetch_datasets.normalise: simple, LCC, 0..N-1) and writes them to
`dataset/data/` as `lfr-mu0.1`, `lfr-n1000`, `lfr-k4`, … so `test.py
--datasets` can evaluate on them like on any real graph (it only reads
dataset/data/{name}.gml). Used by the dataset-transfer experiment to separate
destination SIZE (size sweep, μ fixed) from STRUCTURE (μ sweep, size fixed).
"""

import argparse
import json
import sys
from pathlib import Path

import networkx as nx

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

OUT_DIR = ROOT / "dataset" / "generated_lfr"

# (n, mu, avg_deg, max_deg, min_comm, max_comm) held fixed except where swept
BASE = dict(n=500, mu=0.30, avg_deg=8, max_deg=50, min_comm=20, max_comm=100)

SHORT = {"mu": "mu", "n": "n", "avg_deg": "k"}

SWEEPS = {
    "mu":     ("mu",      [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7]),
    "size":   ("n",       [100, 250, 500, 1000, 2000]),
    "degree": ("avg_deg", [4, 8, 12, 16, 24]),
}


def generate(spec: dict, seed: int) -> Path:
    """One LFR graph. Retries with a bumped seed when the generator does not
    converge (LFR rejects many parameter combinations)."""
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    tag = (f"sweep_n{spec['n']}_mu{spec['mu']}_k{spec['avg_deg']}_s{seed}")
    path = OUT_DIR / f"{tag}.txt"
    if path.exists():
        return path

    for attempt in range(12):
        try:
            g = nx.generators.community.LFR_benchmark_graph(
                n=spec["n"], tau1=2.5, tau2=1.5, mu=spec["mu"],
                average_degree=spec["avg_deg"], max_degree=spec["max_deg"],
                min_community=spec["min_comm"], max_community=spec["max_comm"],
                max_iters=5000, seed=seed + attempt)
            break
        except (nx.ExceededMaxIterations, ValueError):
            continue
    else:
        raise RuntimeError(f"LFR generation failed for {tag}")

    g.remove_edges_from(nx.selfloop_edges(g))
    with open(path, "w") as f:
        for u, v in g.edges():
            f.write(f"{u} {v} 1\n")
    return path


def measure(path: Path) -> dict:
    """N, E, mean degree and Louvain modularity — the columns the thesis's
    dataset table needs. Measured, never assumed from the generator's input."""
    import igraph as ig
    edges = [tuple(map(int, line.split()[:2]))
             for line in path.read_text().splitlines() if line.strip()]
    nodes = sorted({v for e in edges for v in e})
    remap = {v: i for i, v in enumerate(nodes)}
    g = ig.Graph(n=len(nodes), edges=[(remap[u], remap[v]) for u, v in edges])
    part = g.community_multilevel()
    return {"nodes": g.vcount(), "edges": g.ecount(),
            "mean_degree": round(2 * g.ecount() / max(1, g.vcount()), 2),
            "n_communities": len(part), "modularity": round(part.modularity, 3)}


def export_gml(sweeps) -> None:
    from experiments.fetch_datasets import normalise, write_gml
    manifest = json.loads((OUT_DIR / "manifest.json").read_text())
    dest = ROOT / "dataset" / "data"
    is_base = lambda info: all(info.get(k) == BASE[k] for k in ("n", "mu", "avg_deg"))
    for stem, info in sorted(manifest.items()):
        if info["sweep"] not in sweeps and not is_base(info):
            continue
        edges = [tuple(map(int, line.split()[:2]))
                 for line in (OUT_DIR / f"{stem}.txt").read_text().splitlines()
                 if line.strip()]
        g = normalise(edges)
        # The base point (n=500, mu=0.3, k=8) belongs to all three sweeps but has
        # one manifest entry, so name it once per sweep that asked for it.
        names = ({f"lfr-{SHORT[info['swept']]}{info['value']}"}
                 if info["sweep"] in sweeps else set())
        for sweep in sweeps:
            key = SWEEPS[sweep][0]
            others = {k: BASE[k] for k in ("n", "mu", "avg_deg") if k != key}
            if all(info.get(k) == v for k, v in others.items()):
                names.add(f"lfr-{SHORT[key]}{info.get(key)}")
        for name in sorted(names):
            write_gml(g, dest / f"{name}.gml")
            print(f"  {stem} → dataset/data/{name}.gml  "
                  f"N={g.number_of_nodes()} E={g.number_of_edges()}")


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--sweeps", nargs="+", default=list(SWEEPS), choices=list(SWEEPS))
    p.add_argument("--export-gml", action="store_true",
                   help="write the existing manifest graphs to dataset/data/lfr-*.gml")
    p.add_argument("--seed", type=int, default=2026)
    for k, v in BASE.items():
        p.add_argument(f"--{k.replace('_', '-')}", type=type(v), default=v,
                       help=f"fixed value for {k} outside its own sweep")
    args = p.parse_args()
    if args.export_gml:
        export_gml(args.sweeps)
        return

    base = {k: getattr(args, k) for k in BASE}
    manifest = {}
    manifest_file = OUT_DIR / "manifest.json"
    if manifest_file.exists():
        manifest = json.loads(manifest_file.read_text())

    for sweep in args.sweeps:
        key, values = SWEEPS[sweep]
        print(f"\n── sweep {sweep} ({key}) ──")
        for val in values:
            spec = dict(base, **{key: val})
            # LFR needs the community-size bounds to fit inside n
            spec["max_comm"] = min(spec["max_comm"], max(spec["min_comm"] + 1,
                                                         spec["n"] // 4))
            spec["max_deg"] = min(spec["max_deg"], spec["n"] - 1)
            try:
                path = generate(spec, args.seed)
            except RuntimeError as exc:
                print(f"  {key}={val}: SKIPPED — {exc}")
                continue
            stats = measure(path)
            manifest[path.stem] = {"sweep": sweep, "swept": key, "value": val,
                                   **spec, **stats}
            print(f"  {key}={val:<6} → {path.name}  "
                  f"N={stats['nodes']} E={stats['edges']} "
                  f"⟨k⟩={stats['mean_degree']} Q={stats['modularity']} "
                  f"({stats['n_communities']} comms)")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    manifest_file.write_text(json.dumps(manifest, indent=2, sort_keys=True))
    print(f"\n{len(manifest)} graph(s) → {OUT_DIR}")
    print(f"manifest → {manifest_file.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
