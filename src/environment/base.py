import igraph as ig
import itertools
import math
import os
import networkx as nx  # Only for initial loading conversion
import numpy as np
import random
import scipy.io
import torch
from typing import List, Tuple

from torch_geometric.data import Data
from src.community_algs.detection_algs import CommunityDetectionAlgorithm
from src.community_algs.metrics.similarity import CommunitySimilarity, GraphSimilarity


# ── Action types ───────────────────────────────────────────────────────────────
NO_ACTION = 0
ADD       = 1
REMOVE    = 2

# Node feature vector size — fixed by the feature stack in update_features_inplace().
FEATURE_DIM = 8

# act() goal-check schedule: run detection at steps 1, 2, 4, 8, … and on the
# final step (see _should_check_goal).
GOAL_CHECK_FACTOR = 2

# ── Episode horizon when beta is None (the "unbounded budget" training default)
#
# The budget stops being a constraint the agent must respect and becomes only a
# stopping condition that keeps episodes finite; the step cost is what makes the
# agent frugal. A single global constant (this used to be 50) is the same
# mistake as a mean-degree budget, one level up: it is a graph-independent
# number applied to nodes whose degrees span three orders of magnitude, and it
# silently truncates every node that needs more edits than the constant allows.
#
# The horizon is therefore scaled to the NODE:
#
#     horizon(u) = min(budget_cap, max(HORIZON_MIN, ceil(HORIZON_FACTOR·deg(u))))
#
# with HORIZON_FACTOR = 2. Hiding efficiency scores 0 for any c(u) > deg(u)
# (see GatedPPOTrainer.cost_metrics), so a horizon at twice the degree is well
# past the range that can change the metric, while still letting a high-degree
# node use the edits it actually needs. budget_cap remains as an absolute
# safety ceiling for pathological hubs, not as the operating horizon.
UNBOUNDED_HORIZON_FACTOR = 2.0
UNBOUNDED_HORIZON_MIN = 10
UNBOUNDED_BUDGET_CAP = 400

# ── Stagnation stop
#
# A horizon alone cannot tell "still working" from "stuck": an agent that has
# stopped making progress keeps paying detection calls until the horizon runs
# out. The progress variable is the objective itself — the similarity
# sim(C_i\{u}, C'_i\{u}) the episode is trying to drive below τ. If the best
# similarity seen so far has not improved by more than STAGNATION_MIN_DELTA for
# `patience` consecutive steps, the episode ends with stop_reason="no_progress".
#
# Patience is node-scaled: similarity is a STEP function of the edits, not a
# smooth one. Cutting a node's intra-community edges leaves the partition — and
# therefore the similarity — untouched until ENOUGH of them are gone, at which
# point it collapses. A strategy is legitimately flat for a long stretch, so a
# tight patience truncates strategies that were about to work: measured at
# factor 0.5 the rule ended 37% of the trivial baseline's episodes early on
# polblogs, taking its coverage from 0.80 to 0.63.
#
# THE RULE IS THEREFORE A TRAINING DEVICE ONLY (env.use_stagnation_stop, set
# False by the evaluation rollouts). During training a dead episode costs one
# detection call per wasted step and contributes a failure return either way, so
# ending it early is free compute; during EVALUATION the same truncation would
# corrupt the reported cost and coverage, which are the results themselves.
# Same discipline as the goal-check schedule, in the opposite direction: that
# one saves detections at evaluation and is never used in training.
STAGNATION_PATIENCE_FACTOR = 1.0
STAGNATION_PATIENCE_MIN = 15
STAGNATION_MIN_DELTA = 1e-3

# Similarity functions are part of the problem formulation, not configuration:
# community similarity is Sorensen-Dice (see docs/PROJECT.md); graph similarity is
# only read by the legacy reward (CrispHidingProblem penalty term).
COMMUNITY_SIMILARITY = "sorensen"
GRAPH_SIMILARITY = "jaccard_1"


def load_graph(file_path: str) -> nx.Graph:
    """Load graph from .txt (weighted edgelist), .mtx, or .gml.

    Always returns the LARGEST CONNECTED COMPONENT, relabelled 0..N-1 in sorted
    order — the invariant `experiments/fetch_datasets.py` documents and that the
    upstream stack's own `pre_process_graph` applies.

    This used to be trusted rather than enforced, and three shipped `.gml` files
    did not satisfy it (found 2026-09-08 by `published_replay.py`'s isomorphism
    guard, which is the only thing that ever compared our graphs against
    anyone else's):

        nets    N 1461 -> 379    Q 0.959 -> 0.847   268 components
        astr    N 18772 -> 17903 Q 0.626 -> 0.624   290 components
        fb-75   N 6386 -> 6370   Q 0.417 -> 0.427     9 components

    `nets` is the one that mattered: 74 % of its nodes sat in fragments, and it
    is in the GENERALIST'S TRAINING POOL. A node in a 3-node component has a
    trivial community and is hidden for free, so those episodes taught the
    policy nothing and its Q = 0.96 -- reported in the dataset table as a
    high-modularity graph -- was substantially an artifact of the shattering.

    For the 18 datasets that were already a single connected component this is
    an identity: the LCC is the graph and the relabelling is the identity, so no
    existing number moves because of it.
    """
    if file_path.endswith(".txt"):
        graph = nx.read_weighted_edgelist(file_path, nodetype=int)
    elif file_path.endswith(".mtx"):
        graph = nx.Graph(scipy.io.mmread(file_path))
    elif file_path.endswith(".gml"):
        graph = nx.read_gml(file_path, label="id")
    else:
        raise ValueError(f"Unsupported file format: {file_path}")

    if graph.number_of_nodes() and not nx.is_connected(graph):
        keep = max(nx.connected_components(graph), key=len)
        dropped = graph.number_of_nodes() - len(keep)
        print(f"  [load_graph] {os.path.basename(file_path)}: not connected — keeping "
              f"the largest component ({len(keep)} nodes), dropping {dropped}")
        graph = graph.subgraph(keep).copy()
    # Relabel unconditionally: a subgraph keeps its original (now non-contiguous)
    # labels, and every feature tensor in this codebase is indexed by node id.
    return nx.convert_node_labels_to_integers(graph, first_label=0,
                                              ordering="sorted")


class GraphEnvironment(object):
    """Environment where the agent will act, it will be a graph with a community"""

    # Evaluation-time goal-check schedule (act() only; training always detects
    # every step for the reward). "log" = steps 1, 2, 4, 8, …; "final" = only
    # once the budget is exhausted; an int k = every k steps. All schedules
    # additionally check on the final step. Set env.goal_check to override —
    # it trades detection calls (compute time) against stopping precision
    # (steps used, hence side effects).
    goal_check = "log"

    def __init__(
        self,
        graph_path: str,
        community_detection_algorithm: str,
        beta: float,
        tau: float,
        problem,
        original_budget: bool,
        budget_cap: int = UNBOUNDED_BUDGET_CAP,
        horizon_factor: float = UNBOUNDED_HORIZON_FACTOR,
        horizon_min: int = UNBOUNDED_HORIZON_MIN,
        patience: int = None,
    ):
        """beta=None means UNBOUNDED budget: the episode horizon becomes
        `budget_cap` and the only pressure toward few edits is the reward's step
        cost. This is the TRAINING default (see docs/PROJECT.md); a numeric beta
        reinstates the ⌊β·mean_degree⌋ constraint and is used at EVALUATION time,
        for the comparison experiments against the external baselines."""
        self.device = torch.device("cuda:0" if torch.cuda.is_available() else "cpu")
        self.feature_dim = FEATURE_DIM
        # Base-feature ablation (0-based columns). Zeroed on the way to the policy
        # only: nothing in the env's mechanics reads pyg_data.x, so the action
        # space and the reward are untouched. Set by experiments/train.py
        # --drop-features and restored from the checkpoint by test.py.
        self.drop_features = ()

        # ° ---- PROBLEM DEFINITION ---- ° #
        self.problem = problem
        self.last_action_type = NO_ACTION

        # ° ---- GRAPH (IGRAPH NATIVE) ---- ° #
        self.env_name = None
        self.graph: ig.Graph = None
        self.original_graph: ig.Graph = None
        self.set_graph(graph_path)

        # ---- CACHING ---- #
        self.pyg_data = None 
        self.inside_set = None
        self.outside_set = None
        self.static_features = None 

        # ° ---- HYPERPARAMETERS ---- ° #
        self.beta = beta          # None ⇒ unbounded (horizon = budget_cap)
        self.budget_cap = budget_cap
        # Unbounded-horizon shape (see the module header). patience=None means
        # "node-scaled"; 0 disables the stagnation stop entirely.
        self.horizon_factor = horizon_factor
        self.horizon_min = horizon_min
        self.patience = patience
        # Training-only (see the module header); evaluation rollouts turn it off.
        self.use_stagnation_stop = True
        self.tau = tau
        # Budget uses the true undirected mean degree 2E/N (handshake lemma).
        # original_budget=True reverts to the original authors' E/N convention
        # (half the mean degree) to reproduce/compare against their published runs.
        self.original_budget = original_budget
        # Legacy reward weights, read only by CrispHidingProblem/V2 penalties;
        # Agent.reset_hyperparams overwrites them during legacy grid training.
        self.lambda_metric = 1
        self.alpha_metric = 1

        # ° ---- SIMILARITY FUNCTIONS ---- ° #
        self.community_similarity = CommunitySimilarity(
            COMMUNITY_SIMILARITY).select_similarity_function()
        self.graph_similarity = GraphSimilarity(
            GRAPH_SIMILARITY).select_similarity_function()

        # ° ---- EPISODE CONTEXT (critic conditioning) ---- ° #
        # 3-dim vector [comm_size/N, target_deg/N, outside_neighbor_frac]
        # Set once per episode in reset(); None before first reset.
        self.episode_context = None

        # ° ---- COMMUNITY DETECTION ---- ° #
        self.detection_alg = None
        self.detection = None
        self.original_community_structure = None
        self.new_community_structure = None
        self.node_community = None
        self.set_communities(community_detection_algorithm)

        # ° ---- COMMUNITY DECEPTION ---- ° #
        self.community_target = None
        self.node_target = None
        self.original_target_neighbors = None
        self.change_target_node()

        # ° ---- REWIRING STEP ---- ° #
        self.edge_budget = 0
        self.used_edge_budget = 0
        self.max_steps = 0
        self.stop_episode = False
        self.possible_actions = None
        self._next_goal_check = 1   # logarithmic schedule: check at step 1, 2, 4, 8, ...
        self.set_rewiring_budget()

        # Initial reset
        self.reset(graph_reset=True)

    def reset(self, graph_reset=True):
        self.used_edge_budget = 0
        self.stop_episode = False
        self._next_goal_check = 1
        # Stagnation bookkeeping: best (lowest) similarity seen this episode and
        # how many steps ago it was set. stop_reason records WHY the episode
        # ended, so validation can report the mix instead of guessing.
        self._best_sim = float("inf")
        self._steps_since_improve = 0
        self.stop_reason = None

        if graph_reset:
            self.graph = self.original_graph.copy()
            # At episode start the graph is unmodified, so current == original.
            self.new_community_structure = self.original_community_structure

        self.inside_set, self.outside_set = self.build_action_sets()

        # Episode difficulty context: fixed scalars that characterise how hard this
        # particular hiding task is, passed to the critic so it can learn separate
        # value baselines for easy vs. hard episodes.
        n          = self.graph.vcount()
        comm_size  = len(self.community_target)
        target_deg = len(self.graph.neighbors(self.node_target))
        nbrs       = set(self.graph.neighbors(self.node_target))
        outside_frac = len(nbrs - set(self.community_target)) / max(1, target_deg)
        self.episode_context = torch.tensor(
            [comm_size / max(1, n), target_deg / max(1, n), outside_frac],
            dtype=torch.float32, device=self.device,
        )
        
        self.static_features = self.compute_static_features()

        # Initialize PyG Data manually to avoid from_networkx overhead
        self.pyg_data = Data()
        num_nodes = self.graph.vcount()
        self.pyg_data.x = torch.zeros((num_nodes, self.feature_dim), device=self.device)
        
        self.update_graph_info() 
        return self.pyg_data

    def build_action_sets(self):
        """The REMOVE and ADD candidate supports for the current target.

        REMOVE: members of the target community C_i (minus u itself). To leave a
        community you cut the edges that hold you in it — unchanged under
        overlap, because the goal is stated about C_i specifically.

        EXCEPT under the TOTAL overlapping goal (a problem whose
        `escape_all_memberships` is True), where the target must escape EVERY
        community it belongs to, not one. There the REMOVE support is the union
        of u's memberships: restricting it to C_i would forbid the policy from
        cutting the edges that hold u in its other communities, which is its
        own task. Under a partition the union IS C_i, so nothing changes.

        ADD: under a PARTITION, everything outside C_i. Under OVERLAP that is
        wrong in a way that matters: a node outside C_i may still share ANOTHER
        community with u, and attaching to it reinforces a membership rather
        than diluting one. So under overlap the ADD support excludes every node
        that shares ANY community with u — the agent may only attach to nodes it
        has no detected affiliation with. Conservative on purpose: it cannot
        accidentally "hide" a node by deepening a second membership that the
        max-over-communities goal then has to account for.
        """
        target = self.node_target
        inside = set(self.community_target) - {target}
        blocked = set(self.community_target)
        if getattr(self, "overlapping", False):
            for c in self.node_communities.get(target, ()):
                blocked.update(c)
            if getattr(self.problem, "escape_all_memberships", False):
                inside = blocked - {target}
        all_nodes = set(range(self.graph.vcount()))
        outside = all_nodes - blocked
        # Safeguard: with a badly-tuned overlapping detector a node's memberships
        # can cover most of the graph (celegans + demon at epsilon 0.25 produced
        # two communities of ~275 out of 297), which would leave NO legal ADD and
        # a policy with only half its action space. Fall back to the partition
        # rule rather than hand the agent an empty support, and flag it so the
        # relaxation is visible in the logs instead of silent.
        self.add_scope_relaxed = False
        if not outside:
            outside = all_nodes - set(self.community_target) - {target}
            self.add_scope_relaxed = True
        return inside, outside

    def change_target_node(self, node: int = None, community: List[int] = None,
                           method: str = "random_node"):
        """Set the episode task: the target node and its original community.

        Explicit `node` / `community` override sampling (the community defaults
        to the node's detected community). Otherwise sample by `method`:

          random_node       uniform over nodes of non-singleton communities.
                            Equivalent to sampling communities proportionally to
                            their size, then a uniform member. This is the
                            training/evaluation protocol of the gated stack.
          random_community  uniform over communities, then a uniform member —
                            over-represents nodes of small communities.
          random_membership uniform over nodes, then uniform over THAT node's
                            communities. Only differs from random_node under
                            OVERLAP, where a node has several and "which
                            membership are we hiding?" is a real choice — the
                            task is a (node, community) pair, not a node.

        Singleton communities are never sampled: a lone node has nothing to hide.
        """
        if community is not None:
            self.community_target = list(community)
            self.node_target = node if node is not None else random.choice(self.community_target)
            if self.node_target not in self.community_target:
                raise ValueError(
                    f"target {self.node_target} is not a member of the given "
                    "community — the task is a (node, community) PAIR")
        elif node is not None:
            self.node_target = node
            self.community_target = list(self.node_community[node])
        elif method == "random_node":
            self.node_target = random.choice(list(self.node_community))
            self.community_target = list(self.node_community[self.node_target])
        elif method == "random_membership":
            self.node_target = random.choice(list(self.node_communities))
            self.community_target = list(
                random.choice(self.node_communities[self.node_target]))
        elif method == "random_community":
            comms = [c for c in self.original_community_structure.communities if len(c) > 1]
            self.community_target = list(random.choice(comms))
            self.node_target = random.choice(self.community_target)
        else:
            raise ValueError(f"Unknown target sampling method: {method!r}")

        self.original_target_neighbors = len(self.original_graph.neighbors(self.node_target))
        # The unbounded horizon is node-scaled, so it must be recomputed
        # whenever the target changes (a no-op under a numeric beta, where the
        # budget is a graph-level constant).
        if getattr(self, "edge_budget", None) is not None:
            self.set_rewiring_budget()

    def update_graph_info(self):
        """Fast sync between iGraph and PyG."""
        # IGRAPH: get_edgelist returns list of tuples [(u,v), ...]
        edges = self.graph.get_edgelist()
        if edges:
            # np.fromiter over the flattened tuples, not torch.tensor(list of
            # tuples): same int64 tensor, ~3x faster on fb-75 (86 → 33 ms/step).
            n = len(edges)
            flat = np.fromiter(itertools.chain.from_iterable(edges), dtype=np.int64, count=2 * n)
            edge_tensor = torch.from_numpy(flat.reshape(n, 2)).to(self.device).t()
            # PyG undirected requires both directions
            self.pyg_data.edge_index = torch.cat([edge_tensor, edge_tensor[[1, 0]]], dim=1)
        else:
            self.pyg_data.edge_index = torch.empty((2, 0), dtype=torch.long, device=self.device)

        self.pyg_data.edge_weight = torch.ones(self.pyg_data.edge_index.size(1), device=self.device)
        self.possible_actions = self.get_possible_actions()
        self.update_features_inplace()

    def _should_check_goal(self) -> bool:
        """
        Goal/stop-check schedule during evaluation (act()) — see the
        `goal_check` class attribute for the available schedules.
        Note: called BEFORE incrementing used_edge_budget, so +1 gives the
        count including the current step.
        """
        steps_after = self.used_edge_budget + 1
        if steps_after >= self.max_steps:
            return True
        if self.goal_check == "final":
            return False
        if isinstance(self.goal_check, int):
            return steps_after % self.goal_check == 0
        if steps_after >= self._next_goal_check:   # "log"
            self._next_goal_check *= GOAL_CHECK_FACTOR
            return True
        return False

    def step(self, node_idx: int):
        """Training step: ALWAYS runs community detection.

        This is deliberate and is not the place for the goal-check schedule:
        during training the reward must reflect the state after every single
        edit, or the credit assigned to an action is stale. The schedule
        (`goal_check`) exists only to save detection calls at EVALUATION time,
        where nothing is being learned — see act()."""
        budget_consumed, action_type = self.apply_action(node_idx)

        if budget_consumed == 0:
            self.stop_episode = True
            self.stop_reason = "no_actions"
            return self.pyg_data, -0.1, self.stop_episode, False, NO_ACTION

        self.update_graph_info()

        # Always detect during training so the reward signal is never stale.
        self.new_community_structure = self.detection.compute_community(self.graph)
        reward, success, immediate_stop = self.get_reward(action_type)

        if (success and self.problem.terminate_on_success) or immediate_stop:
            self.stop_episode = True
            # `immediate_stop` is also raised by the problem when the budget is
            # about to run out (see CrispHidingProblemV3.step_reward), so it does
            # NOT imply success — label by `success` or the stop_reasons
            # diagnostic reports budget exhaustion as a goal.
            self.stop_reason = "goal" if success else "horizon"

        self.used_edge_budget += budget_consumed

        # Progress check: has the objective moved at all recently?
        patience = self.effective_patience() if self.use_stagnation_stop else 0
        if patience and not self.stop_episode:
            _, sim = self.problem.eval_goal(self)
            if sim < self._best_sim - STAGNATION_MIN_DELTA:
                self._best_sim = sim
                self._steps_since_improve = 0
            else:
                self._steps_since_improve += 1
                if self._steps_since_improve >= patience:
                    self.stop_episode = True
                    self.stop_reason = "no_progress"

        if self.used_edge_budget >= self.max_steps:
            self.stop_episode = True
            if self.stop_reason is None:
                self.stop_reason = "horizon"

        return self.pyg_data, reward, self.stop_episode, success, action_type

    def act(self, action: int):
        """Evaluation step: detection only on the goal-check schedule.

        The stop test delegates to `problem.eval_goal` — the SAME function the
        reward calls (see CrispHidingProblemV3) — so the training criterion and
        the evaluation criterion cannot diverge. This class used to test
        `sim <= 1 - tau` on the un-excluded community, which agrees with
        `eval_goal` only at tau = 0.5 and not even there once the target node is
        counted. That divergence is exactly the bug `GraphEnvironmentV2` was
        written to fix; it is fixed here too so no future subclass can inherit
        it by forgetting to override.
        """
        budget_consumed, _ = self.apply_action(action)

        if budget_consumed == 0:
            self.stop_episode = True
            self.stop_reason = "no_actions"
            return self.pyg_data, self.stop_episode

        self.update_graph_info()

        if self._should_check_goal():
            self.new_community_structure = self.detection.compute_community(self.graph)
            goal, _ = self.problem.eval_goal(self)
            if goal:
                self.stop_episode = True
                self.stop_reason = "goal"

        self.used_edge_budget += budget_consumed
        if self.used_edge_budget >= self.max_steps:
            self.stop_episode = True
            if self.stop_reason is None:
                self.stop_reason = "horizon"

        return self.pyg_data, self.stop_episode

    def apply_action(self, node_idx: int):
        target = self.node_target

        if node_idx in self.outside_set:
            if not self.graph.are_connected(target, node_idx):
                self.graph.add_edge(target, node_idx)
                self.outside_set.remove(node_idx)
                self.last_action_type = ADD
                return 1, ADD

        elif node_idx in self.inside_set:
            try:
                eid = self.graph.get_eid(target, node_idx)
                self.graph.delete_edges(eid)
                self.inside_set.remove(node_idx)
                self.last_action_type = REMOVE
                return 1, REMOVE
            except:
                pass

        self.last_action_type = NO_ACTION
        return 0, NO_ACTION

    def set_graph(self, graph_path: str):
        """Loads graph and converts to iGraph immediately."""
        nx_graph = load_graph(graph_path)

        # Convert to iGraph ONCE; ensure mapping is 0..N-1
        nx_graph = nx.convert_node_labels_to_integers(nx_graph, first_label=0, ordering="sorted")
        self.original_graph = ig.Graph.from_networkx(nx_graph)

        # Ensure weights exist
        if not self.original_graph.es or 'weight' not in self.original_graph.edge_attributes():
            self.original_graph.es['weight'] = 1.0

        self.env_name = graph_path.split("/")[-1].split(".")[0]

        # Set active graph
        self.graph = self.original_graph.copy()

    def compute_static_features(self):
        """Computes features based on ORIGINAL graph (iGraph)."""
        num_nodes = self.original_graph.vcount()
        target = self.node_target

        feat_is_target = torch.zeros(num_nodes, device=self.device)
        feat_is_target[target] = 1.0

        # Delegated to the problem so overlapping/crisp can encode differently.
        feat_in_comm = self.problem.community_feature(self)

        feat_orig_neighbor = torch.zeros(num_nodes, device=self.device)
        orig_neighbors = self.original_graph.neighbors(target)
        if orig_neighbors:
            feat_orig_neighbor[orig_neighbors] = 1.0

        return feat_is_target, feat_in_comm, feat_orig_neighbor

    def update_features_inplace(self):
        """Vectorized feature computation using iGraph C core."""
        target = self.node_target
        num_nodes = self.graph.vcount()

        # 1. Degree, encoded as a SCALE-INVARIANT percentile rank in [0, 1].
        # degree/max_deg is not comparable across graphs (max_deg is 102 on vote,
        # 930 on fb-75), so a degree-100 node maps to wildly different values.
        # The percentile rank ("what fraction of nodes have a smaller degree") is
        # ~uniform on [0, 1] regardless of graph size or density → transfers.
        #
        # KNOWN WART, deliberately not changed: argsort-of-argsort breaks TIES BY
        # NODE INDEX, so two degree-1 nodes get different feature values
        # depending on their labels. It is therefore not strictly permutation
        # invariant. An average-rank tie-break would be cleaner, but it changes
        # the input distribution of every trained checkpoint on disk (the same
        # reason the max_deg → percentile change required a retrain), and the
        # defect is bounded: it only reorders nodes that are already tied, and
        # the ~uniform-on-[0,1] property the transfer argument rests on is
        # unaffected. Fix it together with the next retraining, not before.
        degrees = torch.tensor(self.graph.degree(), device=self.device, dtype=torch.float32)
        # `legacy_features` reproduces the PRE-final-agent encoding of features
        # 1 and 6 (degree/max_deg and common/max_deg), which is NOT comparable
        # across graphs. It exists only so train.py --iterations can rebuild the
        # single-agent / dual-agent iterations the thesis narrates (INTERNAL_DOCS
        # §38); nothing else should turn it on.
        legacy = getattr(self, "legacy_features", False)
        max_deg = max(1.0, float(degrees.max().item())) if num_nodes else 1.0
        if legacy:
            feat_degree = degrees / max_deg
        elif num_nodes > 1:
            order = torch.argsort(torch.argsort(degrees))          # rank 0..N-1
            feat_degree = order.to(torch.float32) / (num_nodes - 1)
        else:
            feat_degree = torch.zeros(num_nodes, device=self.device)

        # 2. Neighbor check
        target_neighbors = self.graph.neighbors(target)
        feat_is_neighbor = torch.zeros(num_nodes, device=self.device)
        feat_is_neighbor[target_neighbors] = 1.0

        # 3. Jaccard & Common Neighbors (Vectorized C Calls)
        # Prepare pairs [(target, 0), (target, 1), ...]
        pairs = [(target, i) for i in range(num_nodes)]
        
        # IGRAPH similarity_jaccard
        jaccard_list = self.graph.similarity_jaccard(pairs=pairs)
        # Ensure it is 1D
        jaccard = torch.tensor(jaccard_list, device=self.device).view(-1)
        
        # IGRAPH cocitation
        common_list = self.graph.cocitation(target)
        # FIX: Force to be 1D using .view(-1) to handle cases where it returns [[...]]
        common = torch.tensor(common_list, device=self.device, dtype=torch.float32).view(-1)
        # Scale-invariant: fraction of the TARGET's neighbourhood shared with v
        # (bounded [0, 1], independent of graph size) instead of common/max_deg.
        target_deg = max(1.0, float(len(target_neighbors)))
        feat_common = (common / max_deg if legacy
                       else (common / target_deg).clamp(max=1.0))

        # Combine with Static
        feat_is_target, feat_in_comm, feat_orig_neighbor = self.static_features

        # 4. External-community density (feature 8)
        # For each node v: fraction of v's neighbours that are NOT in the target community.
        # High value → node is deeply embedded in some external community (good ADD target).
        # Low value  → node's neighbours are mostly target-community members (bridge/insider).
        # Computed from the already-updated edge_index in O(E) without community detection.
        if self.pyg_data.edge_index.numel() > 0:
            src, dst = self.pyg_data.edge_index          # [2, E] (both directions stored)
            in_comm_dst = feat_in_comm[dst]              # [E] 1.0 if dst is in target community
            in_comm_count = torch.zeros(num_nodes, device=self.device)
            in_comm_count.scatter_add_(0, src, in_comm_dst)
            feat_ext_density = 1.0 - in_comm_count / degrees.clamp(min=1)
        else:
            feat_ext_density = torch.ones(num_nodes, device=self.device)

        self.pyg_data.x = torch.stack([
            feat_degree,        # [N] dynamic
            feat_is_target,     # [N] static
            feat_is_neighbor,   # [N] dynamic
            feat_orig_neighbor, # [N] static
            feat_in_comm,       # [N] static
            feat_common,        # [N] dynamic
            jaccard,            # [N] dynamic
            feat_ext_density,   # [N] dynamic — external-community density
        ], dim=1)
        if self.drop_features:
            self.pyg_data.x[:, list(self.drop_features)] = 0.0

    def set_communities(self, alg):
        """Detect communities and build the node → community index.

        Overlapping detectors (bigclam / slpa / demon) put a node in SEVERAL
        communities, so two indices are kept:

          node_communities  node -> ALL non-singleton communities containing it
          node_community    node -> the CANONICAL one (the largest; ties broken
                            by detection order). This is what the crisp code
                            path and every task-pool consumer reads, so it must
                            stay a single list — under a partition the two agree
                            and nothing downstream changes.

        `self.overlapping` records whether any node has more than one, which is
        what the action sets and the intra-degree computation branch on.

        Lists are SHARED between the nodes of a community, never copied per node
        (per-node copies are Σ|c|² memory — 11 GB on amz); copy at mutation
        sites. Singleton communities are excluded — a lone node has nothing to
        hide.
        """
        self.detection_alg = alg
        self.detection = CommunityDetectionAlgorithm(alg)
        self.original_community_structure = self.detection.compute_community(self.graph)

        self.node_communities = {}
        for c in self.original_community_structure.communities:
            if len(c) > 1:
                members = list(c)
                for n in members:
                    self.node_communities.setdefault(n, []).append(members)

        # Canonical membership: the largest community the node belongs to.
        # Deterministic, and it picks the membership that says the most about
        # the node — which is the one worth hiding.
        self.node_community = {n: max(cs, key=len)
                               for n, cs in self.node_communities.items()}
        self.overlapping = any(len(cs) > 1 for cs in self.node_communities.values())

    def mean_degree(self, graph=None):
        """True undirected mean degree = 2E/N (sum of degrees is 2E, handshake
        lemma). With original_budget=True, returns the original authors' E/N —
        half the mean degree — so budgets match their published experiments."""
        g = self.graph if graph is None else graph
        n = g.vcount()
        if n == 0:
            return 0.0
        factor = 1.0 if self.original_budget else 2.0
        return factor * g.ecount() / n

    def set_rewiring_budget(self):
        """Recompute the episode horizon/budget for the CURRENT target.

        Unbounded (beta=None): a node-scaled horizon, not a global constant —
        see the module header. Bounded: the ⌊β·mean_degree⌋ constraint, which is
        graph-level by definition and stays that way (it is the thing being
        evaluated, not a choice we make)."""
        if self.beta is None:
            deg = self.graph.degree(self.node_target) \
                if self.node_target is not None else 0
            horizon = max(self.horizon_min,
                          math.ceil(self.horizon_factor * deg))
            self.edge_budget = min(horizon, self.budget_cap)
        else:
            self.edge_budget = max(1, int(self.mean_degree() * self.beta))
        self.max_steps = self.edge_budget

    def effective_patience(self) -> int:
        """Steps without similarity improvement before a TRAINING episode is
        called stuck. None ⇒ node-scaled; 0 ⇒ disabled. Ignored entirely when
        `use_stagnation_stop` is False (every evaluation rollout)."""
        if self.patience is not None:
            return int(self.patience)
        deg = self.graph.degree(self.node_target) \
            if self.node_target is not None else 0
        return max(STAGNATION_PATIENCE_MIN,
                   math.ceil(STAGNATION_PATIENCE_FACTOR * deg))

    def get_edge_budget(self):
        return self.edge_budget

    def randomize_constraints(self, tau_range, beta_range, rng):
        """Domain randomization for the operating point. Sample τ and β per
        episode and recompute the budget. Call BEFORE reset().

        The optimal "drive similarity as low as possible with the given budget"
        policy is τ- and β-agnostic, so the agent need NOT observe them; the
        varied mix instead (a) provides gradient near the decision boundary at
        every difficulty and (b) makes the policy robust to the budget it is
        given at deploy time. tau_range / beta_range are (lo, hi) tuples; pass
        lo == hi to pin a value."""
        self.tau = rng.uniform(*tau_range)
        self.beta = None if beta_range is None else rng.uniform(*beta_range)
        self.set_rewiring_budget()

    def get_reward(self, action_type) -> Tuple[float, bool, bool]:
        return self.problem.step_reward(self)

    def get_target_community(self):
        """The community containing the target that best matches C_i.

        Under a partition there is exactly one, so this is "the community
        containing u" and nothing changes. Under OVERLAP the target sits in
        several, and returning the FIRST one (detection order — arbitrary) made
        the crisp goal check depend on how the detector happened to enumerate
        its output. Returning the one with the largest overlap with
        `community_target` makes the answer well-defined and is the conservative
        reading: it is the surviving community most similar to the one we are
        trying to leave, i.e. the hardest evidence against a claimed success.
        See OverlappingHidingProblem for the goal that uses ALL of them.
        """
        structure = self.new_community_structure or self.original_community_structure
        containing = [c for c in structure.communities if self.node_target in c]
        if not containing:
            return []
        if len(containing) == 1:
            return containing[0]
        ref = set(self.community_target)
        return max(containing, key=lambda c: len(ref.intersection(c)))

    def get_all_target_communities(self):
        """Returns ALL communities containing the target node (for overlapping detection)."""
        structure = self.new_community_structure or self.original_community_structure
        return [
            comm for comm in structure.communities
            if self.node_target in comm
        ]

    def calculate_nmi(self):
        """NMI between the current and the original partition.

        cdlib's `normalized_mutual_information` RAISES on overlapping covers
        ("Not defined for overlapping partitions"), which made every overlapping
        cell in `experiments/test.py` die on the first episode. When the detector
        is an overlapping one we fall back to the LFK variant
        (Lancichinetti-Fortunato-Kertesz), which is the standard generalisation
        and coincides with the crisp definition on partitions. The two are NOT on
        the same scale in general, so an overlapping NMI must never be pooled
        into a table with crisp ones.
        """
        if not self.new_community_structure:
            return None
        if getattr(self, "overlapping", False):
            return self.new_community_structure \
                .overlapping_normalized_mutual_information_LFK(
                    self.original_community_structure
                ).score
        return self.new_community_structure.normalized_mutual_information(
            self.original_community_structure
        ).score

    def get_possible_actions(self):
        """Both action supports, every step — no ordering imposed.

        REMOVE: current neighbours inside the original community.
        ADD:    non-neighbours in `outside_set`.

        This used to gate ADD behind "REMOVE exhausted", hard-coding a
        Roam-style heuristic into the ACTION SPACE rather than leaving it to the
        policy. That restriction is a measured −0.068 HE (sec:abl-gate), so it
        belongs where it can be switched on deliberately — the trainer's
        `mode_order="remove_first"` masks, which is how the ablation baseline is
        built — and not in the environment where every agent inherits it
        silently.
        """
        u = self.node_target
        current_neighbors = set(self.graph.neighbors(u))
        return {
            ADD:    {(u, v) for v in self.outside_set - current_neighbors},
            REMOVE: {(u, v) for v in current_neighbors & self.inside_set},
        }

    def get_invalid_action_mask(self):
        num_nodes = self.graph.vcount()
        mask = torch.ones(num_nodes, dtype=torch.bool, device=self.device)
        
        possible_actions_dict = self.get_possible_actions()
        valid_indices = []
        
        for action_type, edge_set in possible_actions_dict.items():
            for (u, v) in edge_set:
                valid_indices.append(v)
        
        if valid_indices:
            valid_tensor = torch.tensor(valid_indices, device=self.device, dtype=torch.long)
            mask[valid_tensor] = False
            
        mask[self.node_target] = True
        return mask

    def print_env_info(self):
        print("* Community Detection Algorithm:", self.detection_alg)
        print("* Number of communities found:", len(self.original_community_structure.communities))
        if self.beta is None:
            print(f"* BUDGET: unbounded (episode horizon {self.edge_budget})")
        else:
            factor = 1 if self.original_budget else 2
            print(
                f"* BETA - Rewiring Budget: ({factor}*n_edges/n_nodes) * BETA =",
                f"({factor} * {self.graph.ecount()} / {self.graph.vcount()})",
                "*", self.beta, "=", self.edge_budget,
            )
        print("* TAU - Weight of the Deception Constraint:", self.tau)
        print("*", "-" * 58, "\n")
