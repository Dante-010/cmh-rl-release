"""
CrispHidingProblemV3 — success-first reward for non-overlapping hiding.

Changes vs V2 (CrispHidingProblemV2)
------------------------------------
1. No shaping. V2's "potential-based" shaping was a constant per action mode
   (+0.3/inside_orig for every REMOVE, +0.15/outside_total for every ADD), so it
   could not help the policy discriminate between candidate nodes — the only
   decision it makes. It was a constant offset to the step cost, i.e. dead
   complexity. Removed.

2. Single source of truth for success: step_reward delegates to eval_goal, so
   the training signal and the evaluation criterion can never diverge again
   (V1 diverged via `sim < 1 - tau`; the env's act() diverged via a missing
   target-node exclusion).

3. Reward is horizon-normalized: +1 on success and −1/H(u) on every
   unsuccessful step. A full-horizon failure returns −1, while a success in k
   edits returns 1 − (k−1)/H(u) > 0. Success is therefore primary and shorter
   successful trajectories are still preferred. The legacy fixed −0.05 reward
   remains available as FixedStepCrispHidingProblemV3 for controlled comparison.

Usage
-----
    from src.problems.crisp_hiding_v3 import CrispHidingProblemV3
    env = GraphEnvironmentV2(problem=CrispHidingProblemV3())
"""

from src.problems.base import Problem
from typing import Tuple


class CrispHidingProblemV3(Problem):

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

    def eval_goal(self, env) -> Tuple[int, float]:
        target   = env.node_target
        new_comm = env.get_target_community()

        if len(new_comm) <= 1:
            return 1, 0.0

        orig_clean = [n for n in env.community_target if n != target]
        new_clean  = [n for n in new_comm             if n != target]

        if not new_clean or not orig_clean:
            return 1, 0.0

        similarity = env.community_similarity(new_clean, orig_clean)
        return (1, similarity) if similarity <= env.tau else (0, similarity)


class FixedStepCrispHidingProblemV3(CrispHidingProblemV3):
    """Legacy V3 reward retained for the fixed-vs-normalized comparison."""

    STEP_COST = -0.05
    reward_scheme = "fixed_0.05"

    def step_reward(self, env) -> Tuple[float, bool, bool]:
        goal, _ = self.eval_goal(env)
        if goal:
            return self.R_SUCCESS, True, True

        at_horizon = env.used_edge_budget + 1 >= env.max_steps
        return self.STEP_COST, False, at_horizon
