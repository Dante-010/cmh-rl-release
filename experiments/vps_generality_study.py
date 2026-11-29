"""
How faithful is the in-subgraph "is u hidden yet?" check, per algorithm family? (2026-11-19)

No policy and no training. For each user, two fixed edit sequences that need no agent:
  cut   : remove u's ties into C_i one by one (the trivial)
  add   : add ties to the highest-degree nodes of the community that pulls u most (trivial-add)
After every edit the algorithm runs on the full graph (reference verdict) and on each
construction of the detection subgraph (local verdict). S = C_i + N(u) + the K communities
with the highest quotient score.

Constructions (what the algorithm sees when asked inside S):
  plain : S alone (thesis)
  vps2  : Volume-Preserving Subgraphing, outside communities as weighted 2-node pairs
  vps1  : one node per outside community with a self-loop carrying its internal volume
          (exact lumping of the random walk: same degree and same stationary flow)
  star  : one node per outside community, edge weights only, no internal volume
  halo  : S plus its outside neighbours as real nodes (bigger, algorithm-agnostic)
  halo_vps2 : halo plus vps2 for everything beyond it

Metrics per construction: agreement with the full verdict, false hides (local hidden,
full not), misses, and the end-to-end HE when the sequence stops at the first local
hide (scored with the full verdict at that step) against stopping at the first full hide.
Stochastic algorithms: each verdict is the majority over R runs.

Output: analysis/output/vps_generality/<ds>_<alg>.json
"""
import argparse, json, math, random, sys, time
from collections import defaultdict
from pathlib import Path

import igraph as ig
import networkx as nx
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
STOCH = {"louvain", "infomap", "label_propagation"}
CONS = ["plain", "vps2", "vps1", "star", "halo", "halo_vps2"]


def load(ds):
    g = nx.read_gml(str(ROOT / "dataset" / "data" / f"{ds}.gml"), label="id")
    g = nx.Graph(g); g.remove_edges_from(nx.selfloop_edges(g))
    g = nx.convert_node_labels_to_integers(g)
    return ig.Graph(n=g.number_of_nodes(), edges=list(g.edges()))


def detect(g, alg, w=None):
    if alg == "louvain":
        cl = g.community_multilevel(weights=w)
    elif alg == "greedy":
        cl = g.community_fastgreedy(weights=w).as_clustering()
    elif alg == "walktrap":
        cl = g.community_walktrap(weights=w).as_clustering()
    elif alg == "label_propagation":
        cl = g.community_label_propagation(weights=w)
    elif alg == "infomap":
        cl = g.community_infomap(edge_weights=w)
    return cl.membership


def hidden_of(memb, u, orig_set, nodes_map=None, tau=0.5):
    """Dice between C_i minus u and u's new community (restricted to real nodes) minus u."""
    if nodes_map is None:
        cu = memb[u]
        new = {i for i, c in enumerate(memb) if c == cu} - {u}
    else:  # nodes_map: local index -> global id, only for real nodes
        lu = nodes_map["inv"][u]
        cu = memb[lu]
        new = {nodes_map["fwd"][i] for i in range(len(nodes_map["fwd"])) if memb[i] == cu} - {u}
    orig = orig_set - {u}
    if not orig or not new:
        return 1
    return int(2 * len(orig & new) / (len(orig) + len(new)) <= tau)


def verdict(g, alg, u, orig_set, R, nodes_map=None, w=None):
    runs = R if alg in STOCH else 1
    v = []
    for r in range(runs):
        random.seed(1000 + r); ig.set_random_number_generator(random)
        v.append(hidden_of(detect(g, alg, w), u, orig_set, nodes_map))
    return int(np.mean(v) > 0.5)


class Builder:
    def __init__(self, G, memb):
        self.G = G
        self.memb = memb
        self.comms = defaultdict(list)
        for n, c in enumerate(memb):
            self.comms[c].append(n)
        self.deg0 = G.degree()
        self.vol = defaultdict(float)
        for n, c in enumerate(memb):
            self.vol[c] += self.deg0[n]

    def subgraph_nodes(self, u, K):
        ci = self.memb[u]
        Ci = set(self.comms[ci])
        e_u, e_ci = defaultdict(int), defaultdict(int)
        for v in self.G.neighbors(u):
            if v not in Ci:
                e_u[self.memb[v]] += 1
        for v in list(Ci)[:400]:
            for w in self.G.neighbors(v):
                if w not in Ci:
                    e_ci[self.memb[w]] += 1
        sc = {c: 3 * e_u[c] + e_ci[c] / math.sqrt(len(self.comms[c])) + 0.05 * math.log1p(len(self.comms[c]))
              for c in set(e_u) | set(e_ci)}
        top = sorted(sc, key=sc.get, reverse=True)[:K]
        S = Ci | set(self.G.neighbors(u)) | {u}
        for c in top:
            S |= set(self.comms[c])
        return sorted(S)

    def build(self, G, S, kind):
        """G is the current (edited) full graph. Returns (graph, weights or None, nodes_map)."""
        Sset = set(S)
        real = list(S)
        if kind.startswith("halo"):
            halo = set()
            for v in S:
                halo.update(G.neighbors(v))
            real = sorted(Sset | halo)
        rset = set(real)
        idx = {v: i for i, v in enumerate(real)}
        edges, w = [], []
        for v in real:
            for x in G.neighbors(v):
                if x in rset and idx[v] < idx[x]:
                    edges.append((idx[v], idx[x])); w.append(1.0)
        n = len(real)
        nm = {"fwd": real, "inv": idx}
        if kind in ("plain", "halo"):
            return ig.Graph(n=n, edges=edges), None, nm
        # boundary: edges from real nodes to outside, grouped by community
        bnd = defaultdict(lambda: defaultdict(float))
        deg_in = defaultdict(float)
        for v in real:
            deg_in[self.memb[v]] += G.degree(v)
            for x in G.neighbors(v):
                if x not in rset:
                    bnd[self.memb[x]][idx[v]] += 1.0
        m_full = G.ecount()
        acc = float(len(edges))
        ranked = sorted(bnd, key=lambda c: sum(bnd[c].values()), reverse=True)
        keep, rest = ranked[:25], ranked[25:]
        nxt = n
        for c in keep:
            cut = sum(bnd[c].values())
            w_in = max(1.0, (self.vol[c] - deg_in.get(c, 0.0) - cut) / 2.0)
            if kind in ("vps2", "halo_vps2"):
                a1, a2 = nxt, nxt + 1; nxt += 2
                edges.append((a1, a2)); w.append(w_in); acc += w_in
            elif kind == "vps1":
                a1 = nxt; nxt += 1
                edges.append((a1, a1)); w.append(w_in); acc += w_in
            else:  # star
                a1 = nxt; nxt += 1
            for i, ww in bnd[c].items():
                edges.append((i, a1)); w.append(ww); acc += ww
        if kind != "star":
            bg = defaultdict(float)
            for c in rest:
                for i, ww in bnd[c].items():
                    bg[i] += ww
            remv = max(1.0, m_full - acc - sum(bg.values()))
            if kind == "vps1":
                b1 = nxt; nxt += 1; edges.append((b1, b1)); w.append(remv)
            else:
                b1, b2 = nxt, nxt + 1; nxt += 2; edges.append((b1, b2)); w.append(remv)
            for i, ww in bg.items():
                edges.append((i, b1)); w.append(ww)
        return ig.Graph(n=nxt, edges=edges), w, nm


def sequences(G, B, u, d):
    ci = B.memb[u]
    Ci = set(B.comms[ci])
    intra = [v for v in G.neighbors(u) if v in Ci]
    pull = defaultdict(int)
    for v in G.neighbors(u):
        if v not in Ci:
            pull[B.memb[v]] += 1
    if not pull:
        for v in Ci:
            for x in G.neighbors(v):
                if x not in Ci:
                    pull[B.memb[x]] += 1
    seqs = {"cut": [("rem", v) for v in intra]}
    if pull:
        cb = max(pull, key=pull.get)
        nb = set(G.neighbors(u))
        hubs = sorted([v for v in B.comms[cb] if v not in nb], key=lambda v: -B.deg0[v])
        seqs["add"] = [("add", v) for v in hubs[:d]]
    return seqs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ds", required=True); ap.add_argument("--alg", required=True)
    ap.add_argument("--users", type=int, default=150)
    ap.add_argument("--K", type=int, default=10)
    ap.add_argument("--R", type=int, default=3)
    ap.add_argument("--seed", type=int, default=42)
    a = ap.parse_args()
    G0 = load(a.ds)
    random.seed(0); ig.set_random_number_generator(random)
    memb = detect(G0, a.alg)
    B = Builder(G0, memb)
    elig = [u for u in range(G0.vcount()) if any(memb[v] == memb[u] for v in G0.neighbors(u))
            and len(B.comms[memb[u]]) > 2]
    users = sorted(random.Random(a.seed).sample(elig, min(a.users, len(elig))))
    recs = []
    tcons = defaultdict(float); ncons = defaultdict(int)
    t0 = time.time()
    for u in users:
        orig = set(B.comms[memb[u]])
        S = B.subgraph_nodes(u, a.K)
        d = G0.degree(u)
        for sname, seq in sequences(G0, B, u, d).items():
            G = G0.copy()
            steps = []
            for t, (op, v) in enumerate(seq[:d], start=1):
                if op == "rem":
                    G.delete_edges([(u, v)])
                else:
                    G.add_edge(u, v)
                row = {"t": t, "full": verdict(G, a.alg, u, orig, a.R)}
                Sx = sorted(set(S) | ({v} if op == "add" else set()))
                for k in CONS:
                    try:
                        t1 = time.perf_counter()
                        g, w, nm = B.build(G, Sx, k)
                        row[k] = verdict(g, a.alg, u, orig, a.R, nm, w)
                        tcons[k] += time.perf_counter() - t1; ncons[k] += 1
                        row[k + "_n"] = g.vcount()
                    except Exception as e:  # e.g. an algorithm that rejects self-loops
                        row[k] = None; row[k + "_err"] = type(e).__name__
                steps.append(row)
            recs.append({"u": u, "d": d, "seq": sname, "S": len(S), "steps": steps})
    out = {"ds": a.ds, "alg": a.alg, "K": a.K, "R": a.R, "n_users": len(users), "n": G0.vcount(), "m": G0.ecount(),
           "ms_per_check": {k: 1000 * tcons[k] / max(1, ncons[k]) for k in CONS}, "seconds": time.time() - t0,
           "records": recs}
    d = ROOT / "analysis" / "output" / "vps_generality"; d.mkdir(parents=True, exist_ok=True)
    (d / f"{a.ds}_{a.alg}.json").write_text(json.dumps(out))
    print(a.ds, a.alg, "done", round(time.time() - t0), "s", flush=True)


if __name__ == "__main__":
    main()
