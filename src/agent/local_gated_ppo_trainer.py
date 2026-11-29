"""
LocalGatedPPOTrainer — GatedPPOTrainer on localized episodes (GraphEnvironmentV3).

Adds the top-K anchor heuristic on top of the base trainer:

  1. Once per episode, run the policy's ADD actor on a full-graph snapshot
     (the only full-graph forward of the episode).
  2. Take the top-K outside nodes by ADD logit — the "anchors".
  3. env.begin_episode(anchors) builds the episode subgraph (target community
     + target neighbours + anchors' communities); collection, rewards (LOCAL
     detection) and the PPO update then run entirely in subgraph space, so the
     base class code is reused unchanged.

Fidelity accounting
-------------------
Local detection is an approximation of the true objective. validate() therefore
reports, per validation pass:
  - sr_local        success under subgraph-local detection (what the reward sees)
  - sr_global       success under full-graph detection with the same edits
                    (the true goal; one global detection per episode)
  - agreement       fraction of episodes where local and global verdicts match
  - trivially_hidden fraction where the subgraph cut ALONE already "hides" the
                    target at step 0 (upper bound on artifact successes)

Checkpoint selection uses sr_global (the honest metric). Set
global_check=False to skip global detections when they are too slow
(e.g. FastGreedy on amz: 106 s/call — switch to Louvain instead).
"""

from typing import List

import numpy as np
import torch

from src.agent.gated_ppo_trainer import GatedPPOTrainer
from src.environment.base import ADD, REMOVE
from src.environment.local import GraphEnvironmentV3


class LocalGatedPPOTrainer(GatedPPOTrainer):

    # top_k=20, not 5. Measured on vote/louvain (analysis/diagnostics/topk_impact.py), the
    # anchor count controls the FIDELITY of the local reward, and 5 is far too
    # few:
    #   K    sr_global  agreement  trivially_hidden  s/node
    #   1      0.410      0.410        0.972          0.016
    #   5      0.506      0.500        0.399          0.021
    #   20     0.646      0.792        0.157          0.032
    #   40     0.629      0.798        0.169          0.035
    # At K=5 the local verdict agrees with the truth only HALF the time and 40%
    # of episodes are already "hidden" before any edit. Fidelity saturates near
    # K=20 for 1.5x the cost of K=5, and sr_global rises with it — a more
    # faithful subgraph makes the policy genuinely better, not just better
    # measured.
    def __init__(self, env: GraphEnvironmentV3, *args,
                 top_k: int = 20, global_check: bool = True,
                 skip_trivial: bool = True, max_task_retries: int = 10, **kwargs):
        if not isinstance(env, GraphEnvironmentV3):
            raise TypeError("LocalGatedPPOTrainer requires GraphEnvironmentV3")
        super().__init__(env, *args, **kwargs)
        self.top_k = top_k
        self.global_check = global_check
        self.skip_trivial = skip_trivial
        self.max_task_retries = max_task_retries
        self.trivial_skips = 0
        self._config.update({"local": True, "top_k": top_k,
                             "skip_trivial": skip_trivial})
        if self.method_label == "GatedDual":
            self.method_label = "GatedDual-Local"

    # ── anchor selection (the top-K heuristic) ────────────────────────────────

    def _pick_anchors(self) -> List[int]:
        """Score all outside nodes with the ADD actor on the full graph;
        return the top-K global ids. One full-graph forward per episode."""
        env = self.env
        data = env.full_snapshot()
        with torch.no_grad():
            _, add_logits, _, _ = self.policy(
                data.x, data.edge_index, env.node_target, env.episode_context)

        outside = torch.tensor(sorted(env.outside_set), dtype=torch.long,
                               device=add_logits.device)
        if outside.numel() == 0:
            return []
        k = min(self.top_k, outside.numel())
        top = torch.topk(add_logits[outside], k).indices
        return [int(outside[i].item()) for i in top]

    def _set_task(self, node: int):
        """Target selection + subgraph construction (episode setup)."""
        super()._set_task(node)                       # global target/community
        # full_snapshot() inside _pick_anchors leaves env in full-graph state;
        # begin_episode() flips it to local space. env.reset() afterwards (called
        # by the base collection loop) rebuilds the same subgraph.
        env = self.env
        env.episode_context = None                    # rebuilt by snapshot/reset
        anchors = self._pick_anchors()
        env.begin_episode(anchors)

    # ── training episodes: refuse the degenerate ones ─────────────────────────

    def _begin_train_episode(self):
        """Sample a training target, resampling past trivially-hidden ones.

        If the subgraph cut alone already splits the target's community, the
        episode is decided before the agent acts: the local goal fires at step 0,
        so the reward pays +1 for whatever the first action happens to be. That
        is not a hard task or an easy one — it is NO task, and training on it
        injects pure noise into the gradient.

        Resampling biases the training pool toward nodes whose community
        survives the cut. That is the intended direction: those are exactly the
        nodes on which the local reward means anything. The skip rate is
        recorded (`trivial_skips`) so the induced shift is visible rather than
        silent. Validation is NOT filtered — it must estimate the honest
        population, artifacts included.
        """
        if not self.skip_trivial:
            return super()._begin_train_episode()
        for _ in range(self.max_task_retries):
            super()._begin_train_episode()
            if not self.env.trivially_hidden:
                return
            self.trivial_skips += 1
        # Give up rather than loop forever: at this point almost every node is
        # degenerate under the current anchor count, which is a signal that
        # top_k is too small (see the table above), not a reason to stall.

    # ── validation with fidelity accounting ───────────────────────────────────

    def validate(self, policy: str = "greedy") -> dict:
        self.policy.eval()
        loc, glob, agree, trivial, sims, feas = [], [], [], [], [], []

        steps_l = []
        for node in self.val_nodes:
            goal_l, sim_l, n_steps = self._play_episode(node, policy=policy)
            steps_l.append(n_steps)
            loc.append(float(goal_l))
            trivial.append(float(self.env.trivially_hidden))
            # node-scaled horizon ⇒ read feasibility against THIS episode's budget
            feas.append(self._intra_deg[node] <= self.env.edge_budget)
            if self.global_check:
                goal_g, sim_g = self.env.global_eval()
                glob.append(float(goal_g))
                agree.append(float(goal_g == goal_l))
                sims.append(sim_g)
            else:
                sims.append(sim_l)

        self.policy.train()
        loc, feas = np.array(loc), np.array(feas)
        goals = np.array(glob) if self.global_check else loc

        def _sr(mask):
            return float(goals[mask].mean()) if mask.any() else float("nan")

        out = {
            "sr": float(goals.mean()),                # drives checkpointing
            "sr_local": float(loc.mean()),
            "sr_feasible": _sr(feas),
            "sr_infeasible": _sr(~feas),
            "mean_sim": float(np.mean(sims)),
            "trivially_hidden": float(np.mean(trivial)),
            "n_feasible": int(feas.sum()),
            "n": len(loc),
            # Cost metrics on the HONEST (global) verdict — see
            # GatedPPOTrainer.cost_metrics.
            **self.cost_metrics(goals, steps_l, self._degrees_of(self.val_nodes)),
        }
        out["trivial_skips"] = int(self.trivial_skips)
        if self.global_check:
            out["sr_global"] = float(np.mean(glob))
            out["agreement"] = float(np.mean(agree))
        return out

    # ── NodeHiding-compatible test ────────────────────────────────────────────

    def test(self, model_path: str, full_budget: bool = False):
        """Greedy episode with the localized pipeline; returns the FULL graph
        with the episode's edits applied (caller runs global detection on it,
        matching NodeHiding.run_agent). The edits are undone on the next call
        via env.reset()/global replay bookkeeping.

        full_budget: ignore the per-step LOCAL goal check (an approximation on
        V3; see graph_env_v3) and keep editing until the budget is exhausted or
        no valid action remains. Makes the agent apples-to-apples with the
        random baseline, which sprays the full budget then does one GLOBAL
        check."""
        if self._loaded_path != model_path:
            self.load_checkpoint(model_path)
        self.policy.eval()

        env = self.env
        anchors = self._pick_anchors()
        env.begin_episode(anchors)

        done, steps = False, 0
        while (full_budget or not done) and steps < env.max_steps:
            with torch.no_grad():
                sel = self._select(greedy=True)
            if sel is None:
                break
            _, _, done, _, _ = env.step(sel["node"])
            steps += 1

        # Materialize the edits on a copy of the full graph for the evaluator.
        g = env.full_graph.copy()
        for a_type, u, v in env._edits:
            if a_type == ADD and not g.are_connected(u, v):
                g.add_edge(u, v, weight=1.0)
            elif a_type == REMOVE:
                eid = g.get_eid(u, v, error=False)
                if eid >= 0:
                    g.delete_edges(eid)
        env.used_edge_budget = len(env._edits)
        # Restore global-id target state: NodeHiding evaluates goals against
        # env.community_target / env.node_target after this call.
        env.node_target = env.node_target_global
        env.community_target = list(env.community_target_global)
        return g
