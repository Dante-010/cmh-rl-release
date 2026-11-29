"""
Side-effect metrics — single source of truth for the definitions in
docs/side_effects_explanation.md (ported from experiments/legacy/side_effects_study.py).

All functions take explicit partitions / edge sets so they work with both the
full-graph pipeline (V2: env.graph after the episode) and the localized one
(V3: the edited full-graph copy returned by trainer.test()).

| Metric | Range  | Direction | Captures                                       |
|--------|--------|-----------|------------------------------------------------|
| CDF    | [0, 1] | ↓         | fraction of non-target nodes relabelled         |
| NCP    | [0, 1] | ↓         | 1 − NMI restricted to non-target nodes          |
| EPR    | [0, 1] | ↓         | fraction of original edges perturbed            |
| SCL    | [0, 1] | ↑         | fraction of perturbed edges incident to u       |

Label alignment (important)
---------------------------
Community *indices* produced by two independent detection runs are arbitrary:
Louvain on G and on G' can return the same partition with the communities in a
different order. Comparing raw indices therefore reports near-total disruption
for a graph that barely moved. CDF here first ALIGNS the new partition to the
original one by maximum overlap (Hungarian assignment on the confusion matrix,
greedy fallback above `_HUNGARIAN_MAX` communities) and only then counts
relabelled nodes. NCP is built on NMI and is label-invariant by construction.
"""

from typing import Dict, List

import numpy as np
from sklearn.metrics import normalized_mutual_info_score

# Above this many communities on either side, fall back to greedy matching
# (Hungarian is O(k^3); walktrap on astr yields ~2.6k communities).
_HUNGARIAN_MAX = 1500


def _labels(partition: List[List[int]]) -> Dict[int, int]:
    return {v: i for i, c in enumerate(partition) for v in c}


def align_partitions(orig_partition: List[List[int]],
                     new_partition: List[List[int]]) -> Dict[int, int]:
    """Map each new-community index → the original index it best corresponds to.

    Maximises total node overlap. Unmatched new communities keep a fresh
    negative id so they always count as "changed"."""
    orig_map = _labels(orig_partition)
    k_new, k_orig = len(new_partition), len(orig_partition)
    if k_new == 0 or k_orig == 0:
        return {}

    # Sparse confusion counts: only pairs that actually co-occur.
    counts: Dict[tuple, int] = {}
    for j, comm in enumerate(new_partition):
        for v in comm:
            i = orig_map.get(v)
            if i is not None:
                counts[(j, i)] = counts.get((j, i), 0) + 1

    if max(k_new, k_orig) <= _HUNGARIAN_MAX:
        from scipy.optimize import linear_sum_assignment
        cost = np.zeros((k_new, k_orig), dtype=np.float64)
        for (j, i), c in counts.items():
            cost[j, i] = -c
        rows, cols = linear_sum_assignment(cost)
        mapping = {int(j): int(i) for j, i in zip(rows, cols) if cost[j, i] < 0}
    else:
        # Greedy: strongest overlaps first, one-to-one.
        mapping, used = {}, set()
        for (j, i), _ in sorted(counts.items(), key=lambda kv: -kv[1]):
            if j in mapping or i in used:
                continue
            mapping[j], _ = i, used.add(i)

    for j in range(k_new):
        mapping.setdefault(j, -(j + 1))
    return mapping


def community_disruption_fraction(orig_partition: List[List[int]],
                                  new_partition: List[List[int]],
                                  target_node: int,
                                  n_nodes: int) -> float:
    """Fraction of non-target nodes whose community changed, after aligning the
    two partitions by maximum overlap (see `align_partitions`)."""
    orig_map = _labels(orig_partition)
    new_map = _labels(new_partition)
    alignment = align_partitions(orig_partition, new_partition)
    changed = 0
    for v in range(n_nodes):
        if v == target_node:
            continue
        o = orig_map.get(v, -1)
        n = new_map.get(v)
        n = alignment.get(n, -2) if n is not None else -2
        changed += (o != n)
    return changed / max(1, n_nodes - 1)


def normalised_community_perturbation(orig_partition: List[List[int]],
                                      new_partition: List[List[int]],
                                      target_node: int) -> float:
    """NCP = 1 − NMI(orig \\ {u}, new \\ {u})."""
    orig_map = {v: i for i, c in enumerate(orig_partition) for v in c
                if v != target_node}
    new_map = {v: i for i, c in enumerate(new_partition) for v in c
               if v != target_node}
    nodes = sorted(orig_map.keys() & new_map.keys())
    if len(nodes) < 2:
        return 0.0
    nmi = normalized_mutual_info_score([orig_map[v] for v in nodes],
                                       [new_map[v] for v in nodes])
    return 1.0 - float(nmi)


def edge_perturbation_ratio(orig_edges: set, new_edges: set) -> float:
    delta = orig_edges.symmetric_difference(new_edges)
    return len(delta) / max(1, len(orig_edges))


def structural_change_localisation(orig_edges: set, new_edges: set,
                                   target_node: int) -> float:
    """Fraction of changed edges incident to the target node (1.0 if none changed)."""
    delta = orig_edges.symmetric_difference(new_edges)
    if not delta:
        return 1.0
    incident = sum(1 for e in delta if target_node in e)
    return incident / len(delta)


def compute_side_effects(orig_graph, new_graph,
                         orig_partition: List[List[int]],
                         new_partition: List[List[int]],
                         target_node: int) -> dict:
    """All four metrics for one episode. orig_graph/new_graph are igraph Graphs;
    the graphs are only used for their edge sets and vertex count."""
    orig_edges = set(map(frozenset, orig_graph.get_edgelist()))
    new_edges = set(map(frozenset, new_graph.get_edgelist()))
    return {
        "cdf": community_disruption_fraction(
            orig_partition, new_partition, target_node, orig_graph.vcount()),
        "ncp": normalised_community_perturbation(
            orig_partition, new_partition, target_node),
        "epr": edge_perturbation_ratio(orig_edges, new_edges),
        "scl": structural_change_localisation(orig_edges, new_edges, target_node),
    }
