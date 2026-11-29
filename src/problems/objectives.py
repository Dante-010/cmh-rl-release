"""
ObjectiveProblem — one reward class, several training objectives.

Design rationale
----------------
1. All objectives subclass CrispHidingProblemV3 and inherit its eval_goal
   UNCHANGED. The success criterion (sim ≤ τ) is the task definition and must be
   identical across agents, otherwise SR comparisons are meaningless. Objectives
   only reshape the *reward*, i.e. what the policy is asked to prefer among
   behaviours that all satisfy (or fail) the same goal.

2. Budget frugality ("use fewer steps") is already exactly what a per-step cost
   optimizes. The production baseline uses c(u)=1/H(u), keeping every success
   above every failure; the explicit ``budget`` objective retains a larger
   fixed exchange rate to test aggressive frugality. A terminal "remaining budget bonus"
   b·(B − steps) is the SAME objective up to the constant b·B — there is no
   structurally different way to reward frugality, only a different exchange
   rate c between success probability and steps. Hence "budget" is just a
   larger c, not a new mechanism.

3. Side effects are rewarded through NMI(original, new partition) at episode
   end (1 = partition untouched). NMI is the information-theoretic summary of
   global disruption; the finer-grained metrics (CDF, NCP, EPR, SCL — see
   docs/PROJECT.md §Side-Effect Metrics) are *evaluation* metrics, reported by
   experiments/side_effects.py. Training on them directly would add
   per-step Kuhn–Munkres matchings for no extra signal: for single-node,
   target-incident rewiring they are strongly correlated with NMI (and SCL = 1
   by construction, since only edges incident to u can be touched).

4. "f1" uses the harmonic mean F1(SR, NMI) that the external-baseline
   comparisons already use as their scalar objective (see tune_nabla.py):
   terminal reward = 2·NMI/(1 + NMI) on success, 0 on failure. It is
   parameter-free, which is why it exists alongside the tunable
   "side_effects" variant (terminal = 1 − w·(1 − NMI)).

5. Compute time is NOT a reward: it is a property of the evaluation loop
   (detection algorithm choice + goal-check schedule, see
   GraphEnvironment.goal_check), orthogonal to the policy.

NMI-based objectives assume full-graph detection (GraphEnvironmentV2);
under the localized V3 pipeline the per-step NMI is subgraph-local and
artifact-prone — train those on V2 or interpret with care.

Usage
-----
    from src.problems.objectives import make_problem, OBJECTIVES
    env = GraphEnvironmentV2(..., problem=make_problem("side_effects"), ...)
"""

from typing import Tuple

from src.problems.crisp_hiding_v3 import CrispHidingProblemV3


class ObjectiveProblem(CrispHidingProblemV3):
    """−step_cost per step; on success a terminal reward that encodes the objective.

    terminal:
      "constant"  → 1                       (pure success terminal)
      "f1"        → 2·NMI / (1 + NMI)       (harmonic mean of SR=1 and NMI)
      "nmi"       → 1 − nmi_weight·(1−NMI)  (linear side-effect penalty)
    Failed episodes always end with −step_cost (no terminal bonus: F1 = 0 when SR = 0).
    """

    TERMINALS = ("constant", "f1", "nmi")

    def __init__(self, step_cost: float = None, terminal: str = "constant",
                 nmi_weight: float = 0.0):
        if terminal not in self.TERMINALS:
            raise ValueError(f"terminal must be one of {self.TERMINALS}, got {terminal!r}")
        self.step_cost = step_cost
        self.terminal = terminal
        self.nmi_weight = nmi_weight
        self.reward_scheme = ("horizon_normalized" if step_cost is None
                              else f"fixed_{step_cost:g}")

    def _step_cost(self, env) -> float:
        return (1.0 / max(1, env.max_steps)
                if self.step_cost is None else self.step_cost)

    def _terminal_reward(self, env) -> float:
        if self.terminal == "constant":
            return 1.0
        nmi = env.calculate_nmi() or 0.0
        if self.terminal == "f1":
            return 2.0 * nmi / (1.0 + nmi) if nmi > 0 else 0.0
        return 1.0 - self.nmi_weight * (1.0 - nmi)          # "nmi"

    def step_reward(self, env) -> Tuple[float, bool, bool]:
        goal, _ = self.eval_goal(env)
        if goal:
            return self._terminal_reward(env), True, True
        step_cost = self._step_cost(env)
        at_horizon = env.used_edge_budget + 1 >= env.max_steps
        return -step_cost, False, at_horizon


# Named objectives — the registry both train_objectives.py and any notebook use.
OBJECTIVES = {
    # baseline: identical to CrispHidingProblemV3 (sanity anchor for comparisons)
    "sr":           dict(step_cost=None),
    # 4× exchange rate between steps and success probability → frugal policies
    "budget":       dict(step_cost=0.20),
    # the external baselines' scalar objective, parameter-free
    "f1":           dict(step_cost=None, terminal="f1"),
    # tunable linear NMI penalty (w=0.5: giving up all NMI costs half a success)
    "side_effects": dict(step_cost=None, terminal="nmi", nmi_weight=0.5),
}


def make_problem(objective: str) -> ObjectiveProblem:
    if objective not in OBJECTIVES:
        raise ValueError(f"Unknown objective {objective!r}; choose from {sorted(OBJECTIVES)}")
    return ObjectiveProblem(**OBJECTIVES[objective])
