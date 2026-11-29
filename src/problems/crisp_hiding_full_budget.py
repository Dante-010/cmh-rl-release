"""
CrispHidingProblemFullBudget — reward for the "sacrifice budget, stay hidden,
be fast in wall-clock" agent.

Motivation
----------
CrispHidingProblemV3 makes success TERMINAL and charges −1/H(u) on each
unsuccessful step, i.e. it optimises for *few edits* while keeping success
primary. That agent stops the instant it first hides the node,
which (a) leaves budget on the table and (b) at eval time — where the agent may
be run to the full budget and scored with a single detection check — risks
OVERSHOOTING a transient success and un-hiding itself.

This problem inverts the trade-off:
  * budget is FREE — no per-step penalty; the episode always runs to the cap;
  * the reward is +1 for every step the node is hidden, 0 otherwise.

Maximising the return therefore means "reach the hidden state early AND stay
hidden through the end of the budget". That is exactly the behaviour a single
end-of-episode detection check rewards, and it makes the full-budget eval loop
safe (the agent is trained not to un-hide). Speed comes from the eval loop doing
ONE detection call instead of one per step — not from minimising edits.

eval_goal is inherited from V3 unchanged, so the success criterion is identical
across problems and SR columns stay directly comparable.
"""

from typing import Tuple

from src.problems.crisp_hiding_v3 import CrispHidingProblemV3


class CrispHidingProblemFullBudget(CrispHidingProblemV3):

    # Never end the episode early on success — run the full budget.
    terminate_on_success = False

    def step_reward(self, env) -> Tuple[float, bool, bool]:
        goal, _ = self.eval_goal(env)
        # +1/max_steps per hidden step ⇒ the undiscounted return is the FRACTION
        # of the budget spent hidden ∈ [0, 1]. This is (a) budget-invariant —
        # essential because β (hence max_steps) is randomized across episodes, so
        # a raw +1/step would make the critic's target scale with the budget —
        # and (b) keeps returns in [0, 1] so the no-normalization critic stays
        # well-scaled. Maximised by hiding EARLY and STAYING hidden to the cap.
        reward = (1.0 / max(1, env.max_steps)) if goal else 0.0
        # Only the budget ends the episode; `goal` is still returned so the
        # trainer/evaluator can log the current hidden state.
        at_budget = env.used_edge_budget + 1 >= env.max_steps
        return reward, bool(goal), at_budget
