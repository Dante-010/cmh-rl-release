"""
GraphEnvironmentV2 — corrected environment for the gated dual-actor agent.

Changes vs GraphEnvironment
---------------------------
1. Budget formula fixed (now in the BASE env, shared by V2/V3): budget =
   floor(β · mean_degree) with the TRUE undirected mean_degree = 2E/N (sum of
   degrees is 2E). The original authors computed E/N — half the mean degree —
   which silently halved the budget vs the spec and vs external baselines
   (vote: 3 instead of 6). original_budget=True reverts to their convention.
   beta=None means UNBOUNDED (training default); see base.py.

2. No forced action ordering: get_possible_actions() exposes BOTH the REMOVE
   candidates (current neighbours inside the original community) and the ADD
   candidates (non-neighbours outside it) every step. The parent forced
   REMOVE-until-exhausted, which (a) hard-coded a Roam-style heuristic into the
   action space and (b) made every node with intra-degree > budget structurally
   unable to reach the ADD phase (44% of vote's nodes at the old budget).
   Choosing the mode is now the policy's job (see GatedDualActorCritic).

3. Consistent test-time goal check: act() delegates to problem.eval_goal(),
   which excludes the target node and tests sim ≤ τ. The parent tested
   sim ≤ 1−τ without excluding the target — correct only at τ = 0.5, and even
   then not identical to the training-time criterion.

The logarithmic goal-check schedule (_should_check_goal) is inherited unchanged:
during act() (evaluation path) community detection runs at steps 1, 2, 4, 8, …
and on the final step.
"""

from src.environment.base import ADD, REMOVE, GraphEnvironment


class GraphEnvironmentV2(GraphEnvironment):

    def get_possible_actions(self):
        u = self.node_target
        current_neighbors = set(self.graph.neighbors(u))

        possible_remove = current_neighbors & self.inside_set
        possible_add    = self.outside_set - current_neighbors

        return {
            ADD:    {(u, v) for v in possible_add},
            REMOVE: {(u, v) for v in possible_remove},
        }

    def act(self, action: int):
        budget_consumed, _ = self.apply_action(action)

        if budget_consumed == 0:
            self.stop_episode = True
            return self.pyg_data, self.stop_episode

        self.update_graph_info()

        if self._should_check_goal():
            self.new_community_structure = self.detection.compute_community(self.graph)
            goal, _ = self.problem.eval_goal(self)
            if goal:
                self.stop_episode = True

        self.used_edge_budget += budget_consumed
        if self.used_edge_budget >= self.max_steps:
            self.stop_episode = True

        return self.pyg_data, self.stop_episode
