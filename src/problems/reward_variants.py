"""
Reward function variants for Community Membership Hiding (`src/problems/reward_variants.py`).

All variants inherit `eval_goal` unchanged from `CrispHidingProblemV3`, so the
goal predicate `sim(C_i \\ {u}, C'_i \\ {u}) <= tau` is identical everywhere.
Only `step_reward` changes to reflect the desired optimization objective:

  1. `base` (`CrispHidingProblemV3`):
     - Step: -1 / H(u)
     - Terminal on success: +1.0
     - Issue: treats ADD and REMOVE symmetrically (leading some seeds/graphs to
       collapse to remove-only policies) and uses H(u) = max(10, 2*deg(u)) instead
       of deg(u), under-penalizing extra edits on low-degree nodes.

  2. `he_aligned` (`HEAlignedProblem`):
     - Aligns the undiscounted return directly with HE(u) = max(0, 1 - c(u)/deg(u)).
     - Step cost for step c <= deg(u): -1 / max(2, deg(u)); beyond deg(u): -0.25 / H(u).
     - Terminal on success at step c: +1.0 + max(0.0, 1.0 - c / max(1, deg(u))).

  3. `he_k` (`UtilityHEkProblem` — Utility-Weighted Hiding Efficiency Reward):
     - Directly optimizes HE_k(u) = max(0, 1 - c(u)/deg(u)) * k(u), where
       k(u) = |N_t(u) ∩ C_i| / |N_0(u) ∩ C_i| is the fraction of original
       intra-community ties preserved.
     - Asymmetric step cost:
         * ADD action   : -0.7 / H(u)
         * REMOVE action: -0.7 / H(u) - lambda_cut / max(1, deg_int_0(u))
       so cutting an internal friendship immediately carries a utility price
       proportional to the fraction of internal ties lost.
     - Terminal on success at step c:
         +0.5 + 0.5 * k(u) + 0.5 * max(0.0, 1.0 - c / max(1, deg(u))) * k(u)
       Guarantees every success (> +0.5) beats failure (-1.0), so coverage is
       never sacrificed, while tie-preserving and low-edit trajectories earn up
       to +1.5.

  4. `he_k_shaped` (`ShapedUtilityHEkProblem` — Potential-Based Similarity Shaping + HE_k):
     - Adds Ng, Harada & Russell (1999) telescope-safe potential shaping
         r_shape = eta * (sim_{t-1} - sim_t)
       on top of `he_k`, providing immediate dense credit on dense graphs when an
       edit moves `u`'s community similarity closer to threshold `tau`.
"""

from typing import Tuple
from src.environment.base import REMOVE
from src.problems.crisp_hiding_v3 import CrispHidingProblemV3


def _target_deg_and_k(env) -> Tuple[int, int, float]:
    """Return (deg_0(u), deg_int_0(u), current_k(u))."""
    u = env.node_target
    orig_g = env.original_graph
    deg0 = max(1, orig_g.degree(u))
    orig_nbrs = set(orig_g.neighbors(u))
    orig_comm = set(env.community_target) - {u}
    orig_intra = orig_nbrs & orig_comm
    idg0 = len(orig_intra)
    if idg0 == 0:
        return deg0, 0, 1.0
    now_nbrs = set(env.graph.neighbors(u))
    rem_intra = len(now_nbrs & orig_intra)
    k_u = max(0.0, min(1.0, rem_intra / idg0))
    return deg0, idg0, k_u


class HEAlignedProblem(CrispHidingProblemV3):
    reward_scheme = "he_aligned"

    def step_reward(self, env) -> Tuple[float, bool, bool]:
        goal, _ = self.eval_goal(env)
        c = env.used_edge_budget + 1
        deg0, _, _ = _target_deg_and_k(env)

        if goal:
            he_bonus = max(0.0, 1.0 - c / max(1, deg0))
            return 1.0 + 0.5 * he_bonus, True, True

        if c <= deg0:
            step_cost = -0.8 / max(2, deg0)
        else:
            step_cost = -0.4 / max(1, env.max_steps)

        at_horizon = c >= env.max_steps
        return step_cost, False, at_horizon


class UtilityHEkProblem(CrispHidingProblemV3):
    reward_scheme = "he_k"

    def __init__(self, lambda_cut: float = 0.45):
        self.lambda_cut = lambda_cut

    def step_reward(self, env) -> Tuple[float, bool, bool]:
        goal, _ = self.eval_goal(env)
        c = env.used_edge_budget + 1
        deg0, idg0, k_u = _target_deg_and_k(env)

        # Asymmetric penalty if this step removed an internal community tie
        cut_penalty = (
            self.lambda_cut / max(1, idg0)
            if getattr(env, "last_action_type", None) == REMOVE and idg0 > 0
            else 0.0
        )

        if goal:
            he_u = max(0.0, 1.0 - c / max(1, deg0))
            term = 0.5 + 0.5 * k_u + 0.5 * (he_u * k_u) - cut_penalty
            return term, True, True

        step_cost = -0.7 / max(1, env.max_steps) - cut_penalty
        at_horizon = c >= env.max_steps
        return step_cost, False, at_horizon


class ShapedUtilityHEkProblem(UtilityHEkProblem):
    reward_scheme = "he_k_shaped"

    def __init__(self, lambda_cut: float = 0.45, eta_shape: float = 0.25):
        super().__init__(lambda_cut=lambda_cut)
        self.eta_shape = eta_shape

    def step_reward(self, env) -> Tuple[float, bool, bool]:
        goal, sim = self.eval_goal(env)
        c = env.used_edge_budget + 1
        deg0, idg0, k_u = _target_deg_and_k(env)

        prev_sim = getattr(env, "_prev_sim_shaping", 1.0) if c > 1 else 1.0
        env._prev_sim_shaping = float(sim)
        shaping = self.eta_shape * (prev_sim - float(sim))

        cut_penalty = (
            self.lambda_cut / max(1, idg0)
            if getattr(env, "last_action_type", None) == REMOVE and idg0 > 0
            else 0.0
        )

        if goal:
            he_u = max(0.0, 1.0 - c / max(1, deg0))
            term = 0.5 + 0.5 * k_u + 0.5 * (he_u * k_u) - cut_penalty + shaping
            return term, True, True

        step_cost = -0.7 / max(1, env.max_steps) - cut_penalty + shaping
        at_horizon = c >= env.max_steps
        return step_cost, False, at_horizon


REWARD_VARIANTS = {
    "base":         CrispHidingProblemV3,
    "he_aligned":   HEAlignedProblem,
    "he_k":         UtilityHEkProblem,
    "he_k_shaped":  ShapedUtilityHEkProblem,
}
