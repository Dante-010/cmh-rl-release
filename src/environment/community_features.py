"""
GraphEnvironmentV2Features — V2 env with permutation-invariant community features.

Community LABELS are arbitrary (permutation-variant, dataset/detector dependent),
so no categorical ID is ever encoded. Everything below encodes community
RELATIONS — "same/different community", "how embedded" — which mean the same
thing on any graph under any detection algorithm. All features derive from the
ORIGINAL detected partition (the one that defines the hiding task); membership
is static, but the edge-dependent quantities are recomputed each step because
the target's rewiring changes them.

Extra NODE features (appended after the 8 base features, in this order):
    embeddedness    intra-community degree / degree of v (in v's OWN community)
    comm_size       |C(v)| / N
    nbr_diversity   distinct communities among v's neighbours / degree(v)
    comm_adjacency  1 if C(v) == C_i or C(v) shares ≥1 edge with the target
                    community C_i (recomputed per step; the target's ADDs
                    create new community adjacencies)

Extra EDGE feature (pyg_data.edge_attr, [2E, 1], aligned with edge_index):
    intra-community flag — 1.0 iff both endpoints share a community. Consumed
    by GATv2 as edge_dim=1: attention can distinguish messages arriving along
    intra vs inter edges, propagating membership structure without any ID.

Usage
-----
    env = GraphEnvironmentV2Features(
        graph_path=..., community_detection_algorithm=..., beta=..., tau=...,
        problem=CrispHidingProblemV3(), original_budget=False,
        node_features=NODE_FEATURES,      # any subset, [] for none
        edge_flag=True)                   # False → no edge_attr

GatedPPOTrainer detects `env.edge_flag` / `env.node_features` automatically
(builds the policy with edge_dim=1 and records both in the checkpoint config).
Ablate with experiments/ablation_features.py.
"""

import numpy as np
import torch

from src.environment.base import FEATURE_DIM
from src.environment.full import GraphEnvironmentV2

NODE_FEATURES = ["embeddedness", "comm_size", "nbr_diversity", "comm_adjacency"]


class GraphEnvironmentV2Features(GraphEnvironmentV2):

    def __init__(self, *, node_features=None, edge_flag=True, **kwargs):
        unknown = set(node_features or []) - set(NODE_FEATURES)
        if unknown:
            raise ValueError(f"unknown node features {unknown}; pick from {NODE_FEATURES}")
        # Keep NODE_FEATURES order regardless of input order → stable columns.
        self.node_features = [f for f in NODE_FEATURES if f in set(node_features or [])]
        self.edge_flag = bool(edge_flag)
        self._membership = None            # np [N] community id (original partition)
        self._comm_size_norm = None        # np [N] |C(v)| / N, aligned per node
        super().__init__(**kwargs)         # triggers reset() → feature build below

    # reset() is called by the base __init__ (after detection) and per episode:
    # the earliest safe point to size the feature matrix and cache membership.
    def reset(self, graph_reset=True):
        self.feature_dim = FEATURE_DIM + len(self.node_features)
        if self._membership is None:
            n = self.original_graph.vcount()
            memb = np.full(n, -1, dtype=np.int64)
            for i, c in enumerate(self.original_community_structure.communities):
                memb[list(c)] = i
            size = np.zeros(memb.max() + 2, dtype=np.float64)   # +1 slot for -1
            for i, c in enumerate(self.original_community_structure.communities):
                size[i] = len(c)
            self._membership = memb
            self._comm_size_norm = size[memb] / n
        return super().reset(graph_reset)

    def update_features_inplace(self):
        super().update_features_inplace()   # builds the 8 base columns

        memb = self._membership
        n = self.graph.vcount()
        edge_index = self.pyg_data.edge_index
        if edge_index.numel():
            src = edge_index[0].cpu().numpy()
            dst = edge_index[1].cpu().numpy()
        else:
            src = dst = np.empty(0, dtype=np.int64)
        same = (memb[src] == memb[dst]) & (memb[src] >= 0)      # [2E]

        if self.edge_flag:
            self.pyg_data.edge_attr = torch.tensor(
                same, dtype=torch.float32, device=self.device).unsqueeze(1)

        if not self.node_features:
            return
        deg = np.zeros(n, dtype=np.float64)
        np.add.at(deg, src, 1.0)            # both directions stored → true degree
        safe_deg = np.maximum(deg, 1.0)
        cols = {}

        if "embeddedness" in self.node_features:
            intra = np.zeros(n, dtype=np.float64)
            np.add.at(intra, src, same.astype(np.float64))
            cols["embeddedness"] = intra / safe_deg

        if "comm_size" in self.node_features:
            cols["comm_size"] = self._comm_size_norm

        if "nbr_diversity" in self.node_features:
            distinct = np.zeros(n, dtype=np.float64)
            if src.size:
                pairs = np.unique(np.stack([src, memb[dst]], axis=1), axis=0)
                np.add.at(distinct, pairs[:, 0], 1.0)
            cols["nbr_diversity"] = distinct / safe_deg

        if "comm_adjacency" in self.node_features:
            ci = memb[self.node_target]
            adjacent = np.zeros(memb.max() + 2, dtype=bool)
            touching = memb[dst[memb[src] == ci]]               # comms seen from C_i
            adjacent[touching[touching >= 0]] = True
            adjacent[ci] = True                                 # C_i counts as its own
            cols["comm_adjacency"] = adjacent[memb].astype(np.float64)

        extra = np.stack([cols[f] for f in self.node_features], axis=1)
        self.pyg_data.x = torch.cat([
            self.pyg_data.x,
            torch.tensor(extra, dtype=torch.float32, device=self.device),
        ], dim=1)
