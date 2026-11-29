"""
GraphEnvironmentV3 — localized episodes for large graphs (amz/dblp scale).

The scaling problem
-------------------
At amz scale (335k nodes / 926k edges) the V2 pipeline is infeasible:
per-step detection (FastGreedy 106 s, Louvain 1.6 s), full-graph GNN forwards
(3.3 s CPU), and O(N) per-step env work. V3 localizes ALL of it:

  - Global detection runs ONCE per graph (cached: original_community_structure).
  - Each episode extracts a SUBGRAPH and runs everything there: features,
    possible actions, GNN, and — crucially — community detection for the reward.
  - The full graph is never copied and never modified during training episodes;
    each episode's subgraph is an independent induced copy, discarded on reset.
  - global_eval() applies the episode's edits to the full graph, runs one global
    detection, checks the true goal, and undoes the edits — used for honest
    validation and for measuring local↔global agreement (heuristic fidelity).

Subgraph construction (the top-k anchor heuristic)
--------------------------------------------------
    sub_nodes = target's community
              ∪ target's current neighbours (border correctness for REMOVE/degree)
              ∪ communities of the K anchor nodes

Anchors are chosen by the CALLER (the trainer scores all outside nodes with the
ADD actor on a full-graph snapshot once per episode and takes the top-K logits —
see LocalGatedPPOTrainer). The env is policy-agnostic.

Approximation caveats (measure, don't assume)
---------------------------------------------
1. Local detection on the subgraph need not reproduce the global partition —
   border nodes have truncated degrees, and the resolution of modularity-based
   methods depends on total graph size. The reference community (community_target)
   always comes from the cached GLOBAL detection, but the *new* community each
   step comes from LOCAL detection.
2. In particular the target may look "already hidden" at step 0 under local
   detection. begin_episode() detects this (`trivially_hidden`) so experiments
   can report how often the subgraph cut alone fakes success.
3. ADD candidates are restricted to the subgraph by construction — the policy
   cannot attach to communities outside the anchors' communities.

Episode protocol (driven by the trainer)
----------------------------------------
    env.change_target_node(...)             # global ids, as usual
    snap = env.full_snapshot()              # features+topology of the FULL graph
    ...score snap with the ADD actor, pick top-K outside nodes...
    env.begin_episode(anchor_nodes=top_k)   # builds subgraph, local reset
    env.step(local_node) ...                # everything in LOCAL index space
    goal_global, sim_global = env.global_eval()   # optional, one global detection

After begin_episode(), the object presents the same interface as
GraphEnvironmentV2 restricted to the subgraph (graph, pyg_data, node_target,
community_target, inside_set, outside_set, possible_actions, step, episode_context)
so GatedPPOTrainer's collection/update code runs on it unchanged.
"""

import math
from typing import List, Tuple

import torch

from src.environment.base import ADD, REMOVE
from src.environment.full import GraphEnvironmentV2


class GraphEnvironmentV3(GraphEnvironmentV2):

    def set_graph(self, graph_path: str):
        """Native igraph loader for .gml — the parent's networkx path costs
        ~2 min and several GB on amz (334k nodes); Read_GML takes ~2 s.
        Node ids follow file order instead of the nx sorted relabeling; all
        downstream structures are derived consistently from this ordering."""
        if not graph_path.endswith(".gml"):
            return super().set_graph(graph_path)
        import igraph as ig
        g = ig.Graph.Read_GML(graph_path).simplify()
        # Same largest-connected-component rule the parent's load_graph enforces
        # (see its docstring: three shipped .gml files did not satisfy it). Doing
        # it here too keeps the two loaders from disagreeing about what "the
        # graph" is for the same file — which would make a --local result and a
        # full-graph result on the same dataset incomparable.
        comps = g.connected_components()
        if len(comps) > 1:
            giant = comps.giant()
            print(f"  [V3 set_graph] {graph_path.split('/')[-1]}: not connected — "
                  f"keeping the largest component ({giant.vcount()} nodes), "
                  f"dropping {g.vcount() - giant.vcount()}")
            g = giant
        self.original_graph = g
        if not self.original_graph.es or "weight" not in self.original_graph.edge_attributes():
            self.original_graph.es["weight"] = 1.0
        self.env_name = graph_path.split("/")[-1].split(".")[0]
        self.graph = self.original_graph.copy()

    def __init__(self, *args, **kwargs):
        # Parent __init__ runs global detection once and does a full-graph reset;
        # on huge graphs that initial reset is the only full-graph feature pass.
        super().__init__(*args, **kwargs)
        self.full_graph = self.original_graph          # pristine, never modified
        self._n_full = self.full_graph.vcount()
        # Budget is always from the full graph; 2E/N (or E/N if original_budget).
        self._mean_deg_full = self.mean_degree(self.full_graph)
        # Global-id episode state
        self.node_target_global = self.node_target
        self.community_target_global = list(self.community_target)
        self.global_map: List[int] = None              # local idx -> global id
        self._local_of: dict = None                    # global id  -> local idx
        self._anchors: List[int] = []
        self._edits: List[Tuple[int, int, int]] = []   # (type, u_global, v_global)
        self.trivially_hidden = False

    # ── budget: always from the FULL graph ───────────────────────────────────

    def set_rewiring_budget(self):
        if self.beta is None:
            # Node-scaled horizon (see base.py header), always from the
            # FULL graph: the subgraph's degree is an artifact of the anchor cut.
            g = getattr(self, "full_graph", None)
            u = getattr(self, "node_target_global", None)
            deg = g.degree(u) if (g is not None and u is not None) else 0
            self.edge_budget = min(self.budget_cap,
                                   max(self.horizon_min,
                                       math.ceil(self.horizon_factor * deg)))
        elif getattr(self, "full_graph", None) is not None:
            self.edge_budget = max(1, int(self._mean_deg_full * self.beta))
        else:
            super().set_rewiring_budget()   # during parent __init__
        self.max_steps = self.edge_budget

    # ── full-graph snapshot for anchor scoring ────────────────────────────────

    def full_snapshot(self):
        """Features + topology of the pristine full graph for the current target.

        Restores full-graph state (graph, node_target, community_target in global
        ids) and recomputes features, then returns pyg_data. Called once per
        episode, before begin_episode(). O(N + E).
        """
        self.graph = self.full_graph
        self.node_target = self.node_target_global
        self.community_target = self.community_target_global
        self.inside_set = set(self.community_target) - {self.node_target}
        self.outside_set = set(range(self._n_full)) - set(self.community_target)
        self.static_features = self.compute_static_features()
        from torch_geometric.data import Data
        self.pyg_data = Data()
        self.pyg_data.x = torch.zeros((self._n_full, self.feature_dim), device=self.device)
        self.update_graph_info()
        return self.pyg_data

    # ── target bookkeeping (global ids) ───────────────────────────────────────

    def change_target_node(self, node: int = None, community: List[int] = None,
                           method: str = "random_node"):
        # Target selection always happens on the FULL graph in global ids
        # (after an episode, self.graph/community_target hold LOCAL ids).
        if getattr(self, "full_graph", None) is not None:
            self.graph = self.full_graph
        super().change_target_node(node=node, community=community, method=method)
        self.node_target_global = self.node_target
        self.community_target_global = list(self.community_target)

    # ── episode subgraph ──────────────────────────────────────────────────────

    def begin_episode(self, anchor_nodes: List[int]):
        """Build the episode subgraph (global ids in, local state out)."""
        self._anchors = list(anchor_nodes)
        target_g = self.node_target_global

        sub_nodes = set(self.community_target_global)
        sub_nodes.update(self.full_graph.neighbors(target_g))
        for a in self._anchors:
            sub_nodes.update(self.node_community.get(a, [a]))
        sub_nodes.add(target_g)

        self.global_map = sorted(sub_nodes)
        self._local_of = {g: i for i, g in enumerate(self.global_map)}

        # Induced subgraph: vertex i of the copy corresponds to global_map[i].
        self.graph = self.full_graph.induced_subgraph(self.global_map)

        # Re-point episode state to LOCAL index space.
        self.node_target = self._local_of[target_g]
        self.community_target = [self._local_of[g] for g in self.community_target_global]
        self._edits = []

        self._local_reset()

        # Fidelity guard: does local detection already split the community with
        # zero edits? If so, any "success" this episode is an artifact of the
        # subgraph cut, not of the agent.
        goal0, _ = self.problem.eval_goal(self)
        self.trivially_hidden = bool(goal0)
        return self.pyg_data

    def _local_reset(self):
        """V2 reset() logic on the local subgraph (no full-graph copy)."""
        self.used_edge_budget = 0
        self.stop_episode = False
        self._next_goal_check = 1

        n_local = self.graph.vcount()
        self.inside_set = set(self.community_target) - {self.node_target}
        self.outside_set = set(range(n_local)) - set(self.community_target)

        # Episode context uses FULL-graph scale so "difficulty" is comparable
        # across graphs and independent of the subgraph size.
        target_deg = len(self.graph.neighbors(self.node_target))
        nbrs = set(self.graph.neighbors(self.node_target))
        outside_frac = len(nbrs - set(self.community_target)) / max(1, target_deg)
        self.episode_context = torch.tensor(
            [len(self.community_target) / max(1, self._n_full),
             target_deg / max(1, self._n_full),
             outside_frac],
            dtype=torch.float32, device=self.device,
        )

        self.static_features = self.compute_static_features()
        from torch_geometric.data import Data
        self.pyg_data = Data()
        self.pyg_data.x = torch.zeros((n_local, self.feature_dim), device=self.device)
        self.update_graph_info()

        # Local baseline partition, so eval_goal/get_target_community are
        # consistent (local ids) even before the first step.
        self.new_community_structure = self.detection.compute_community(self.graph)

    def compute_static_features(self):
        """Same as parent but on self.graph (the subgraph), not original_graph."""
        num_nodes = self.graph.vcount()
        target = self.node_target

        feat_is_target = torch.zeros(num_nodes, device=self.device)
        feat_is_target[target] = 1.0
        feat_in_comm = self.problem.community_feature(self)

        feat_orig_neighbor = torch.zeros(num_nodes, device=self.device)
        neighbors = self.graph.neighbors(target)
        if neighbors:
            feat_orig_neighbor[neighbors] = 1.0
        return feat_is_target, feat_in_comm, feat_orig_neighbor

    def reset(self, graph_reset: bool = True):
        """Rebuild the SAME episode subgraph from the pristine full graph.

        Called by the trainer at episode start (after begin_episode) and by
        test-time code between attempts. Requires begin_episode to have run.
        """
        if getattr(self, "full_graph", None) is None:
            return super().reset(graph_reset)   # during parent __init__ only
        if self.global_map is None:
            raise RuntimeError("GraphEnvironmentV3.reset() before begin_episode(); "
                               "call full_snapshot() + begin_episode(anchors) first")
        self.graph = self.full_graph.induced_subgraph(self.global_map)
        self._edits = []
        self._local_reset()
        return self.pyg_data

    # ── edit tracking for global replay ───────────────────────────────────────

    def apply_action(self, node_idx: int):
        budget_consumed, action_type = super().apply_action(node_idx)
        if budget_consumed:
            self._edits.append((action_type,
                                self.global_map[self.node_target],
                                self.global_map[node_idx]))
        return budget_consumed, action_type

    # ── ground truth: one global detection with edits applied ────────────────

    def global_eval(self) -> Tuple[int, float]:
        """Apply this episode's edits to the full graph, run GLOBAL detection,
        evaluate the true goal, undo the edits. Cost: one global detection."""
        g = self.full_graph
        target = self.node_target_global
        applied = []
        for a_type, u, v in self._edits:
            if a_type == ADD and not g.are_connected(u, v):
                g.add_edge(u, v, weight=1.0)
                applied.append((ADD, u, v))
            elif a_type == REMOVE:
                eid = g.get_eid(u, v, error=False)
                if eid >= 0:
                    g.delete_edges(eid)
                    applied.append((REMOVE, u, v))

        try:
            structure = self.detection.compute_community(g)
            new_comm = next((c for c in structure.communities if target in c), [])
            orig_clean = [n for n in self.community_target_global if n != target]
            new_clean = [n for n in new_comm if n != target]
            if not new_clean or not orig_clean:
                return 1, 0.0
            sim = self.community_similarity(new_clean, orig_clean)
            return (1, sim) if sim <= self.tau else (0, sim)
        finally:
            for a_type, u, v in reversed(applied):
                if a_type == ADD:
                    eid = g.get_eid(u, v, error=False)
                    if eid >= 0:
                        g.delete_edges(eid)
                else:
                    g.add_edge(u, v, weight=1.0)
