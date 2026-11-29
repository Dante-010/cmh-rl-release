"""
Node-hiding problem for overlapping community detection.

A target node u can belong to multiple communities simultaneously.
The goal: among all new communities that contain u, none should be
highly similar to the original community C_i.

Formally: max_{C' containing u} sim(C_i \\ {u}, C' \\ {u}) <= tau

Detection algorithms that return overlapping communities:
  DetectionAlgorithmsNames.BIGCLAM
  DetectionAlgorithmsNames.SLPA
  DetectionAlgorithmsNames.DEMON

Usage
-----
    from src.problems.overlapping_hiding import OverlappingHidingProblem
    env = GraphEnvironment(problem=OverlappingHidingProblem())
    env.set_communities(DetectionAlgorithmsNames.SLPA.value)
"""

from src.problems.base import Problem
from src.environment.base import ADD
from typing import Tuple


class OverlappingHidingProblem(Problem):

    def step_reward(self, env) -> Tuple[float, bool, bool]:
        R_SUCCESS   =  50.0
        R_FAIL      = -50.0
        COST_ADD    =  -2.0
        COST_REMOVE =  -0.5

        orig_clean = [n for n in env.community_target if n != env.node_target]
        max_sim    = self._max_similarity(env, orig_clean)

        if max_sim <= env.tau:
            return R_SUCCESS, True, True

        if env.used_edge_budget >= env.max_steps:
            return R_FAIL, False, True

        cost = COST_ADD if env.last_action_type == ADD else COST_REMOVE
        return cost, False, False

    def eval_goal(self, env) -> Tuple[int, float]:
        orig_clean = [n for n in env.community_target if n != env.node_target]
        max_sim    = self._max_similarity(env, orig_clean)
        return (1, max_sim) if max_sim <= env.tau else (0, max_sim)

    # ── helpers ──────────────────────────────────────────────────────────────

    def _max_similarity(self, env, orig_clean: list) -> float:
        """
        Highest similarity between the original community and any new community
        that still contains the target node.
        """
        new_communities = env.get_all_target_communities()

        if not new_communities:
            return 0.0

        max_sim = 0.0
        for comm in new_communities:
            new_clean = [n for n in comm if n != env.node_target]
            if new_clean:
                sim = env.community_similarity(new_clean, orig_clean)
                if sim > max_sim:
                    max_sim = sim

        return max_sim

    def community_feature(self, env):
        """
        Mark all nodes that share ANY community with the target node.
        Gives the GNN richer context in the overlapping case.
        """
        import torch
        num_nodes = env.graph.vcount()
        feat      = torch.zeros(num_nodes, device=env.device)

        target = env.node_target
        for comm in env.original_community_structure.communities:
            if target in comm:
                feat[list(comm)] = 1.0   # mark every co-member across all communities

        return feat


class OverlappingHidingProblemV3(OverlappingHidingProblem):
    """Overlapping hiding under the V3 reward — the one everything else uses.

    Why this exists
    ---------------
    `OverlappingHidingProblem` above keeps the legacy ±50 reward scale with
    per-action costs. That is not comparable to anything else in the thesis:
    every crisp agent is trained on `CrispHidingProblemV3` (+1 on success,
    −1/H(u) on unsuccessful steps, γ=1), so every successful return is
    positive and its numbers sit on the same axis as the
    hiding-efficiency tables. An overlapping agent trained on ±50 would produce
    a column that cannot be read next to the others.

    So this subclass changes ONLY the reward. The goal predicate is inherited
    unchanged —

        max_{C' ∋ u} sim(C_i \\ {u}, C' \\ {u}) ≤ τ

    — which is the point: success is measured by the same predicate in both
    variants, so the reward ablation is isolated, exactly as
    CrispHidingProblemFullBudget relates to CrispHidingProblemV3.

    Note the goal is STRICTLY HARDER than the crisp one. The crisp predicate
    asks about a single surviving community; this one takes a maximum over
    every community that still contains the target, so hiding from one while
    remaining embedded in another is correctly scored as a failure. Expect
    lower success rates than the crisp table at the same τ, and do not read
    that as the agent being worse.
    """

    R_SUCCESS = 1.0
    TOTAL_FAILURE_COST = 1.0
    reward_scheme = "horizon_normalized"

    def step_reward(self, env) -> Tuple[float, bool, bool]:
        goal, _ = self.eval_goal(env)
        if goal:
            return self.R_SUCCESS, True, True

        step_cost = -self.TOTAL_FAILURE_COST / max(1, env.max_steps)
        at_horizon = env.used_edge_budget + 1 >= env.max_steps
        return step_cost, False, at_horizon


class TotalOverlappingHidingProblemV3(OverlappingHidingProblemV3):
    r"""Hide the target from EVERY community it belongs to, not just from one.

    The two problems under overlap
    ------------------------------
    Let :math:`\mathcal{M}(u)` be the communities the ORIGINAL cover assigns to
    `u`, and :math:`\mathcal{M}'(u)` those a fresh detection assigns to it after
    the edits. There are two different tasks here, and the thesis states both:

    **One membership** (`OverlappingHidingProblemV3`, the default). The episode
    targets one chosen community :math:`C_i \in \mathcal{M}(u)` and asks that
    nothing `u` now belongs to still looks like it:

    .. math::
        \max_{C' \in \mathcal{M}'(u)} \mathrm{sim}(C_i\setminus\{u\},\,
                                                   C'\setminus\{u\}) \le \tau .

    **Total** (this class). Nothing `u` now belongs to may look like ANY of the
    communities it used to belong to:

    .. math::
        \max_{C \in \mathcal{M}(u)}\ \max_{C' \in \mathcal{M}'(u)}
            \mathrm{sim}(C\setminus\{u\},\, C'\setminus\{u\}) \le \tau .

    The total goal implies the one-membership goal for every
    :math:`C_i \in \mathcal{M}(u)`, so it is weakly harder, with equality
    exactly on the nodes of a single non-trivial community — where
    :math:`\mathcal{M}(u) = \{C_i\}` and the two maxima coincide term by term.
    Under a PARTITION every node is such a node, so this class degenerates to
    the crisp problem and buys nothing: it is an overlap-only distinction.

    Both are satisfiable: cutting every edge from `u` into
    :math:`\bigcup \mathcal{M}(u)` leaves it with no detected co-members, so
    each similarity is 0. That degenerate strategy is `trivial_all`, and it is
    the baseline this problem must be scored against — plain `trivial` cuts
    into :math:`C_i` alone and does not even attempt the other memberships.

    Why the action supports change too
    ----------------------------------
    `escape_all_memberships` widens the REMOVE support (`env.build_action_sets`)
    from :math:`C_i` to :math:`\bigcup \mathcal{M}(u)`. Without it a policy is
    forbidden from cutting the very edges that hold `u` in its other
    communities, i.e. structurally unable to solve its own task. The ADD
    support is unchanged: it already excludes every node sharing ANY community
    with `u`. `community_feature` is inherited and already marks co-members
    across all memberships, so the policy input needs no change.
    """

    # Read by GraphEnvironment.build_action_sets.
    escape_all_memberships = True

    def eval_goal(self, env):
        target = env.node_target
        originals = env.node_communities.get(target) or [env.community_target]
        worst = 0.0
        for comm in originals:
            clean = [n for n in comm if n != target]
            if not clean:
                continue
            sim = self._max_similarity(env, clean)
            if sim > worst:
                worst = sim
        return (1, worst) if worst <= env.tau else (0, worst)
