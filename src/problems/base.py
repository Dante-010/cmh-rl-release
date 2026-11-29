"""
Abstract base class for pluggable problem definitions.

A Problem encapsulates three things that vary across different hiding tasks:
  1. step_reward  — scalar signal given to the agent every env.step()
  2. eval_goal    — post-episode success check used by NodeHiding evaluation
  3. community_feature — how "membership in target community" is encoded as a node feature

To add a new problem:
  1. Create a new file in src/problems/
  2. Subclass Problem and implement the three methods
  3. Pass an instance to GraphEnvironment(problem=MyProblem())
"""

from abc import ABC, abstractmethod
from typing import Tuple
import torch


class Problem(ABC):

    # When True (default) env.step() ends the episode as soon as the goal is
    # met. Full-budget problems set this False so the agent keeps editing to the
    # budget cap and is rewarded for STAYING hidden (matches a single end-of-
    # episode detection check at eval time — the fast-in-wall-clock protocol).
    terminate_on_success = True

    @abstractmethod
    def step_reward(self, env) -> Tuple[float, bool, bool]:
        """
        Called by env.step() after every action.

        Parameters
        ----------
        env : GraphEnvironment
            The live environment (graph, community structures, budget all accessible).

        Returns
        -------
        reward : float
        success : bool  — True if the goal is achieved this step
        done    : bool  — True if the episode should end (success OR failure)
        """
        ...

    @abstractmethod
    def eval_goal(self, env) -> Tuple[int, float]:
        """
        Post-episode success check used by the NodeHiding evaluator.

        Parameters
        ----------
        env : GraphEnvironment
            Must have env.new_community_structure already set.

        Returns
        -------
        goal      : int   — 1 if target is hidden, 0 otherwise
        similarity: float — similarity score (lower = more hidden)
        """
        ...

    def community_feature(self, env) -> torch.Tensor:
        """
        Returns a [num_nodes] float tensor where 1.0 marks nodes that belong
        to the target community.  Default: mark all nodes in env.community_target.
        Override if your problem needs a richer encoding.
        """
        num_nodes = env.graph.vcount()
        feat = torch.zeros(num_nodes, device=env.device)
        if env.community_target:
            feat[list(env.community_target)] = 1.0
        return feat
