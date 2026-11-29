"""
GatedPPOTrainer — clean PPO trainer for the gated dual-actor agent.

This is a standalone trainer (it does not inherit from Agent) implementing the
simplified training recipe:

  Removed vs Agent/PPOAgent                      Why
  ---------------------------------------------  ----------------------------------
  difficulty curriculum                           confounded the SR metric and spiralled
                                                  onto structurally infeasible nodes
  block task sampling (epsilon_prob)              target is resampled UNIFORMLY every
                                                  episode — no 20-episode blocks
  SAC-style adaptive entropy coefficient          empirically inert (α: 0.010→0.007
                                                  over 10k episodes); fixed 0.01
  RunningMeanStd return normalizer                moving target for the critic; rewards
                                                  are already in [−0.65, +1]
  per-episode advantage normalization             forces zero-mean over ~6 samples,
                                                  destroying the whole-episode signal;
                                                  normalization is buffer-level only
  value clipping                                  dubious benefit (Engstrom et al. 2020)
  subgraph heuristic                              train/test mismatch in A2C; full-graph
                                                  forward is fine up to a few 1000 nodes
  checkpoint on EMA train reward                  replaced by a fixed held-out validation
                                                  set evaluated GREEDILY every few updates
  γ < 1                                           short horizon; efficiency comes from the
                                                  step cost, not from discounting

  Kept from PPOAgent (the correct parts)
  ---------------------------------------------
  stored masks so π_new uses the same support as π_old (valid importance ratio)
  GAE(λ) with episode-boundary resets
  clip_frac diagnostic

  Changed
  ---------------------------------------------
  gradient accumulation over the whole buffer    the update is BATCHED: one encoder
  with ONE optimizer step per epoch              forward per minibatch of transitions
                                                 (Batch of disjoint graphs) and one
                                                 optimizer step per shuffled minibatch.
                                                 Same objective, ~T/minibatch_size more
                                                 gradient steps and far fewer forwards.

The policy is factored:  π(mode, node | s) = π_gate(mode|s) · π_mode(node|s).
Log-probs, entropies and PPO ratios are computed on the JOINT distribution.
Exact joint entropy:  H = H(gate) + Σ_m p(m) · H(node | m)  over available modes.

Validation / reporting
----------------------
A fixed set of nodes is held out at construction (never sampled in training).
Every `val_every_updates` updates the policy is evaluated greedily (argmax) on
them; the checkpoint with the best (HIDING EFFICIENCY, −mean similarity) is
kept. Under the default UNBOUNDED training budget, SR saturates — almost any
node can be hidden given enough edits — so it stops discriminating; hiding
efficiency (see `cost_metrics`) is the budget-free, scale-free, selection-bias-
free replacement, and it is what selection uses. Validation SR is still reported
and split by feasibility (intra-community degree ≤ budget), because those two
populations behave differently whenever a budget IS imposed.

NodeHiding compatibility: test(model_path), load_checkpoint(path) and
get_method_labels() implement the interface the existing evaluator expects,
so trained models plug into the evaluation/plot pipeline unchanged.
"""

import json
import math
import os
import random
from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

import numpy as np
import torch
import torch.nn.functional as F
from torch.distributions import Categorical
from torch.nn.utils import clip_grad_norm_
from torch_geometric.data import Batch, Data
from torch_geometric.utils import to_dense_batch
from tqdm import trange

from src.agent.actor_critic.gated_dual_actor_critic import (
    ARCHITECTURES, ENCODERS, GatedDualActorCritic, MODE_ADD, MODE_REMOVE,
)
from src.environment.base import ADD, REMOVE


# ── Rollout buffer ────────────────────────────────────────────────────────────

class _EdgeDelta:
    """A stored step's edge_index as (episode-start edges, positions removed,
    edges appended), instead of a full copy.

    A full copy is 2·E int64 per step: 7 MB on fb-75, and one update holding
    32 episodes of hub targets crossed 12 GB of RAM (OOM-killed, 2026-10-13).
    Every edit is incident to the target and the env applies it to a copy of
    the original graph: REMOVE is igraph `delete_edges`, which keeps the other
    edges in order; ADD appends. So the edge list at step t IS
    `base[keep] ++ added`, with both directions concatenated as in
    `update_graph_info`. `from_current` checks that identity on the actual
    tensor and returns None when it fails, in which case the caller stores
    the full copy, so the buffer content is the same as before by construction.
    """
    __slots__ = ("base", "removed", "added", "_m")

    def __init__(self, base, removed, added):
        self.base, self.removed, self.added = base, removed, added
        self._m = base.shape[1] - removed.numel() + added.shape[1]

    @property
    def shape(self):
        return (2, 2 * self._m)

    @classmethod
    def from_current(cls, base_dev, base_cpu, edge_index):
        """base_dev/base_cpu: [2, M0] one-direction edges at episode start."""
        half = edge_index[:, : edge_index.shape[1] // 2]
        both = torch.cat([base_dev, half], dim=1)
        n = int(both.max().item()) + 1 if both.numel() else 1
        kb, kc = base_dev[0] * n + base_dev[1], half[0] * n + half[1]
        keep = torch.isin(kb, kc)
        added = half[:, ~torch.isin(kc, kb)]
        rebuilt = torch.cat([base_dev[:, keep], added], dim=1)
        if not torch.equal(rebuilt, half):
            return None
        return cls(base_cpu, (~keep).nonzero().view(-1).cpu(), added.cpu())

    def materialize(self) -> torch.Tensor:
        keep = torch.ones(self.base.shape[1], dtype=torch.bool)
        keep[self.removed] = False
        half = torch.cat([self.base[:, keep], self.added], dim=1)
        return torch.cat([half, half[[1, 0]]], dim=1)


@dataclass
class _Step:
    x:            torch.Tensor
    edge_index:   torch.Tensor
    context:      Optional[torch.Tensor]
    target:       int
    mode:         int             # MODE_ADD / MODE_REMOVE (gate index)
    node:         int             # global node index of the chosen action
    mode_mask:    torch.Tensor    # [2] bool, True = mode unavailable
    add_mask:     torch.Tensor    # [N] bool, True = invalid ADD target
    remove_mask:  torch.Tensor    # [N] bool, True = invalid REMOVE target
    log_prob_old: float           # log π_old(mode, node | s)
    value_old:    float
    reward:       float
    done:         bool
    edge_attr:    Optional[torch.Tensor] = None   # [E, edge_dim] (feature envs)


class RolloutBuffer:
    def __init__(self):
        self.steps: List[_Step] = []
        self.advantages: Optional[torch.Tensor] = None
        self.returns:    Optional[torch.Tensor] = None

    def clear(self):
        self.steps.clear()
        self.advantages = None
        self.returns = None

    def add(self, **kwargs):
        self.steps.append(_Step(**kwargs))

    def __len__(self):
        return len(self.steps)

    def compute_gae(self, gamma: float, gae_lambda: float):
        T = len(self.steps)
        values = torch.tensor([s.value_old for s in self.steps])
        advantages = torch.zeros(T)
        gae = 0.0
        for t in reversed(range(T)):
            step = self.steps[t]
            if step.done:
                next_val = 0.0
                gae = 0.0
            else:
                next_val = values[t + 1].item() if t + 1 < T else 0.0
            delta = step.reward + gamma * next_val - step.value_old
            gae = delta + gamma * gae_lambda * gae
            advantages[t] = gae

        self.returns = advantages + values
        if T > 1:
            adv_std = advantages.std().clamp(min=1e-6)
            self.advantages = (advantages - advantages.mean()) / adv_std
        else:
            self.advantages = advantages - advantages.mean()


# ── Trainer ───────────────────────────────────────────────────────────────────

class GatedPPOTrainer:

    def __init__(
        self,
        env,                              # GraphEnvironmentV2
        hidden_size: int = 128,
        num_layers: int = 2,
        heads: int = 4,
        lr: float = 3e-4,
        gamma: float = 1.0,
        gae_lambda: float = 0.95,
        clip_eps: float = 0.2,
        k_epochs: int = 4,
        episodes_per_update: int = 32,
        minibatch_size: int = 32,     # transitions per gradient step (0 = whole buffer)
        max_batch_edges: int = 300_000,   # VRAM guard; shrinks the minibatch on big graphs
        vf_coeff: float = 0.5,
        entropy_coeff: float = 0.01,
        max_grad_norm: float = 1.0,
        val_fraction: float = 0.2,   # held-out share of the eligible task pool
        val_max_nodes: int = 400,    # ABSOLUTE cap on that share — see below
        val_every_updates: int = 8,
        seed: int = 0,
        # `single` — ONE actor, ONE critic, no mode gate — is the shipped
        # architecture and therefore the DEFAULT here too. It used to default to
        # "gated-dual", which is how `ablation_features.py` and
        # `train_objectives.py` (neither passes an arch) silently trained 12 runs
        # on the ablation variant during the 2026-09-08 re-run: two ablations OF
        # the final agent, measured on a different network than the final agent.
        arch: str = "single",         # single | gated-dual | dual-forced (see ARCHITECTURES)
        encoder: str = "gatv2",       # gatv2 | gcn | sage
        mode_order: str = "free",     # "free" (learned gate) | "remove_first" (forced baseline)
        run_tag: str = "",            # appended to the log dir, distinguishes grid variants
        eval_goal_check="log",        # schedule test.py should use for THIS model
        method_label: str = None,     # agent_type label used in NodeHiding result paths
        # "ppo" (the recipe of final-agent) or "a2c": ONE gradient step per
        # buffer, no reuse of the batch, so the importance ratio is exactly 1 and
        # the clipped objective reduces to the plain actor-critic gradient. Only
        # train.py --iterations sets it, to rebuild the single-agent / dual-agent
        # iterations, which trained with A2C (INTERNAL_DOCS §38).
        algo: str = "ppo",
        # "none" (final-agent) or "balanced": single actor only. Adds a FIXED,
        # state-dependent offset log(n_add / n_remove) to every REMOVE
        # candidate's logit, so a policy with uniform logits puts equal mass on
        # the two operations instead of mass proportional to the candidate
        # counts. On a dense graph there are thousands of ADD candidates against
        # a few dozen REMOVE ones, and the untrained policy starts at ~97 % ADD
        # (fb-75, INTERNAL_DOCS §48). No parameter is added; the network can
        # still learn any ratio. Rides in the config so test.py rebuilds it.
        mode_prior: str = "none",
    ):
        if mode_prior not in ("none", "balanced"):
            raise ValueError(f"mode_prior must be 'none' or 'balanced', got {mode_prior!r}")
        if mode_prior != "none" and arch != "single":
            raise ValueError("mode_prior applies to arch='single' only")
        self.mode_prior = mode_prior
        if algo not in ("ppo", "a2c"):
            raise ValueError(f"algo must be 'ppo' or 'a2c', got {algo!r}")
        self.algo = algo
        if mode_order not in ("free", "remove_first"):
            raise ValueError(f"mode_order must be 'free' or 'remove_first', got {mode_order!r}")
        if arch not in ARCHITECTURES:
            raise ValueError(f"arch must be one of {ARCHITECTURES}, got {arch!r}")
        if encoder not in ENCODERS:
            raise ValueError(f"encoder must be one of {ENCODERS}, got {encoder!r}")
        # "dual-forced" IS the gated network under the forced action ordering —
        # one knob, expressed two ways, so the two spellings resolve to one run.
        if arch == "dual-forced":
            mode_order = "remove_first"
        if arch == "single" and mode_order == "remove_first":
            # the single actor has no gate to force — its mask is the union of
            # both candidate sets, so a forced ordering would be silently ignored
            raise ValueError("arch='single' is incompatible with "
                             "mode_order='remove_first' (use arch='dual-forced')")
        self.arch = arch
        self.single = arch == "single"
        self.env = env
        self.device = env.device
        self.seed = seed
        self.mode_order = mode_order
        self.run_tag = run_tag
        self.method_label = method_label or {
            "gated-dual": "GatedDual", "dual-forced": "GatedDual-RemFirst",
            "single": "SingleActor"}[arch]

        # Feature envs (GraphEnvironmentV2Features) expose an intra-community
        # edge flag → give the encoder edge_dim=1 and record it in the config
        # so checkpoints rebuild with the right architecture.
        edge_dim = 1 if getattr(env, "edge_flag", False) else None
        self.policy = GatedDualActorCritic(
            state_dim=env.feature_dim, hidden_size=hidden_size,
            num_layers=num_layers, heads=heads, edge_dim=edge_dim,
            arch=arch, encoder=encoder,
        ).to(self.device)
        self.optimizer = torch.optim.Adam(self.policy.parameters(), lr=lr)
        self._config = {
            "state_dim": env.feature_dim, "hidden_size": hidden_size,
            "num_layers": num_layers, "heads": heads,
            "mode_order": mode_order, "local": False,
            "arch": arch, "encoder": encoder,
            # The goal-check schedule is an EVALUATION device (env.step always
            # detects during training), so it is not a training hyperparameter —
            # it rides along so test.py can honour the --heuristics choice the
            # model was registered under. See docs/methods/README.md section 5.
            "eval_goal_check": eval_goal_check,
            "n_parameters": self.policy.num_parameters(),
            "algo": algo,
            "mode_prior": mode_prior,
            "legacy_features": bool(getattr(env, "legacy_features", False)),
            "drop_features": list(getattr(env, "drop_features", ())),
            "original_budget": getattr(env, "original_budget", False),
            "reward_scheme": getattr(env.problem, "reward_scheme",
                                     env.problem.__class__.__name__),
            "budget_cap": getattr(env, "budget_cap", None),
            "horizon_factor": getattr(env, "horizon_factor", None),
            "horizon_min": getattr(env, "horizon_min", None),
            "patience": getattr(env, "patience", None),
            "edge_dim": edge_dim,
            "extra_node_features": list(getattr(env, "node_features", []) or []),
            # Overlap only: which of the two overlapping goals this policy was
            # trained on ("one" = escape the targeted community C_i, "all" =
            # escape every membership). Read from the problem rather than passed
            # in, so it cannot disagree with the object actually driving the
            # reward. test.py defaults an evaluation to the goal the checkpoint
            # carries, so an unflagged re-run reproduces itself.
            "overlap_goal": ("all"
                             if getattr(env.problem, "escape_all_memberships", False)
                             else "one"),
        }

        self.gamma = gamma
        self.gae_lambda = gae_lambda
        self.clip_eps = clip_eps
        self.k_epochs = k_epochs
        self.episodes_per_update = episodes_per_update
        self.minibatch_size = minibatch_size
        self.max_batch_edges = max_batch_edges
        self.vf_coeff = vf_coeff
        self.entropy_coeff = entropy_coeff
        self.max_grad_norm = max_grad_norm
        self.val_every_updates = val_every_updates

        self.buffer = RolloutBuffer()
        self._loaded_path = None
        self._update_rng = np.random.default_rng(seed)

        # ── Task pools (env.node_community: node → its non-singleton community);
        # hold out a fixed validation set ──
        eligible = sorted(env.node_community)
        rng = random.Random(seed)
        # A FRACTION of the pool does not scale. Validation runs a full episode
        # per node with per-step detection, so its cost is linear in the node
        # count: 0.2 of amz's ~300k eligible nodes is 60,000 episodes at ~1.6 s
        # of Louvain each — a validation PASS would take weeks, and it runs every
        # `val_every_updates`. The cap matters because validation SR/HE are
        # ESTIMATES of a population mean: their precision depends on the sample
        # SIZE, not on what fraction of the graph it covers. 400 nodes pins HE to
        # about ±0.03 whether the graph has 900 nodes or 900,000, so past that
        # the extra episodes buy precision nobody can use.
        n_val = min(len(eligible), max(1, round(val_fraction * len(eligible))))
        if val_max_nodes:
            n_val = min(n_val, val_max_nodes)
        self.val_nodes = sorted(rng.sample(eligible, n_val))
        val_set = set(self.val_nodes)
        self.train_nodes = [n for n in eligible if n not in val_set]

        self._intra_deg = self._intra_degrees(eligible)

    def _intra_degrees(self, nodes) -> dict:
        """Intra-community degree per node — the feasibility covariate.

        Partition case: one O(E) pass over the edge list, using a membership
        array (per-node neighbors() calls are prohibitively slow at amz scale).

        OVERLAP case: that membership array is exactly the silent-overwrite bug
        this environment had elsewhere — a node in several communities keeps
        only the last, so "intra" would be measured against an arbitrary one.
        Intra-degree is only meaningful relative to the community being hidden
        FROM, so under overlap it is computed per node against that node's
        canonical community (env.node_community). O(sum of degrees), which is
        fine: the overlapping detectors are cdlib-based and are not used at the
        scales where the vectorised path is needed.
        """
        env = self.env
        g = env.original_graph
        if getattr(env, "overlapping", False):
            return {n: len(set(g.neighbors(n)) & set(env.node_community[n]))
                    for n in nodes}

        n_total = g.vcount()
        membership = np.full(n_total, -1, dtype=np.int64)
        for i, c in enumerate(env.original_community_structure.communities):
            membership[list(c)] = i
        edges = np.asarray(g.get_edgelist(), dtype=np.int64)
        intra = np.zeros(n_total, dtype=np.int64)
        if edges.size:
            same = membership[edges[:, 0]] == membership[edges[:, 1]]
            np.add.at(intra, edges[same, 0], 1)
            np.add.at(intra, edges[same, 1], 1)
        return {n: int(intra[n]) for n in nodes}

    # ── Factored policy distribution ──────────────────────────────────────────

    def _action_masks(self) -> Tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
        """Masks from the CURRENT env.possible_actions (True = invalid)."""
        env = self.env
        num_nodes = env.graph.vcount()
        add_mask = torch.ones(num_nodes, dtype=torch.bool, device=self.device)
        rem_mask = torch.ones(num_nodes, dtype=torch.bool, device=self.device)

        add_c = [v for (_, v) in env.possible_actions[ADD]]
        rem_c = [v for (_, v) in env.possible_actions[REMOVE]]
        if add_c:
            add_mask[torch.tensor(add_c, dtype=torch.long, device=self.device)] = False
        if rem_c:
            rem_mask[torch.tensor(rem_c, dtype=torch.long, device=self.device)] = False

        # Forced-order baseline: ADD is unavailable while REMOVE candidates remain.
        add_unavailable = len(add_c) == 0 or (self.mode_order == "remove_first"
                                              and len(rem_c) > 0)
        mode_mask = torch.tensor([add_unavailable, len(rem_c) == 0],
                                 dtype=torch.bool, device=self.device)
        return mode_mask, add_mask, rem_mask

    def _dists(self, mode_logits, add_logits, remove_logits,
               mode_mask, add_mask, remove_mask):
        """Masked gate distribution + one node distribution per available mode."""
        mode_dist = Categorical(logits=mode_logits.masked_fill(mode_mask, float("-inf")))
        branches: Dict[int, Categorical] = {}
        if not mode_mask[MODE_ADD]:
            branches[MODE_ADD] = Categorical(
                logits=add_logits.masked_fill(add_mask, float("-inf")))
        if not mode_mask[MODE_REMOVE]:
            branches[MODE_REMOVE] = Categorical(
                logits=remove_logits.masked_fill(remove_mask, float("-inf")))
        return mode_dist, branches

    def _single_dist(self, node_logits, add_mask, remove_mask):
        """Single-actor policy: ONE softmax over the union of candidates.

        The ADD and REMOVE candidate sets are disjoint (outside vs inside C_i)
        and the env infers the operation from the chosen node alone, so a node
        distribution over their union is a complete policy — it just cannot
        separate "which operation" from "which node" the way the gate does.
        A node is valid iff it is valid under EITHER mask.
        """
        valid = ~(add_mask & remove_mask)          # invalid in both ⇒ invalid
        if self.mode_prior == "balanced":
            node_logits = node_logits + self._prior_offset(
                (~add_mask).float().unsqueeze(0), (~remove_mask).float().unsqueeze(0))[0]
        return Categorical(logits=node_logits.masked_fill(~valid, float("-inf")))

    @staticmethod
    def _prior_offset(add_ok, rem_ok):
        """[B, N] offset for mode_prior='balanced' from [B, N] 0/1 candidate
        indicators: log(n_add / n_remove) on REMOVE candidates, 0 elsewhere and
        on rows where either set is empty."""
        n_add, n_rem = add_ok.sum(1, keepdim=True), rem_ok.sum(1, keepdim=True)
        both = (n_add > 0) & (n_rem > 0)
        ratio = torch.where(both, torch.log(n_add.clamp(min=1) / n_rem.clamp(min=1)),
                            torch.zeros_like(n_add))
        return ratio * rem_ok

    def _mode_of(self, node: int, remove_mask) -> int:
        """Which operation a chosen node implies (single-actor bookkeeping —
        recorded for the ADD-fraction diagnostic, never used to act)."""
        return MODE_REMOVE if not bool(remove_mask[node]) else MODE_ADD

    @staticmethod
    def _joint_entropy(mode_dist, branches) -> torch.Tensor:
        """H(mode, node) = H(mode) + Σ_m p(m) · H(node | m)."""
        h = mode_dist.entropy()
        for m, dist in branches.items():
            h = h + mode_dist.probs[m] * dist.entropy()
        return h

    def _select(self, greedy: bool):
        """Forward pass + action selection on the current env state.

        Returns None when no action is available, else a dict with the chosen
        (mode, node) and everything needed to store the transition.
        """
        env = self.env
        mode_mask, add_mask, rem_mask = self._action_masks()
        if bool(mode_mask.all()):
            return None

        data = env.pyg_data
        edge_attr = getattr(data, "edge_attr", None)
        mode_logits, add_logits, rem_logits, value = self.policy(
            data.x, data.edge_index, env.node_target, env.episode_context,
            edge_attr=edge_attr)

        if self.single:
            dist = self._single_dist(add_logits, add_mask, rem_mask)
            if greedy:
                node, log_prob = int(dist.probs.argmax().item()), None
            else:
                node_t = dist.sample()
                node, log_prob = int(node_t.item()), dist.log_prob(node_t).item()
            mode = self._mode_of(node, rem_mask)
        else:
            mode_dist, branches = self._dists(mode_logits, add_logits, rem_logits,
                                              mode_mask, add_mask, rem_mask)
            if greedy:
                mode = int(mode_dist.probs.argmax().item())
                node = int(branches[mode].probs.argmax().item())
                log_prob = None
            else:
                mode_t = mode_dist.sample()
                node_t = branches[int(mode_t.item())].sample()
                mode, node = int(mode_t.item()), int(node_t.item())
                log_prob = (mode_dist.log_prob(mode_t)
                            + branches[mode].log_prob(node_t)).item()

        return {
            "mode": mode, "node": node, "log_prob": log_prob,
            "value": float(value.item()),
            "mode_mask": mode_mask, "add_mask": add_mask, "remove_mask": rem_mask,
            "x": data.x, "edge_index": data.edge_index,
            "context": env.episode_context, "edge_attr": edge_attr,
        }

    # ── Episode rollouts ──────────────────────────────────────────────────────

    def _set_task(self, node: int):
        self.env.change_target_node(node=node)

    def _begin_train_episode(self):
        """Pick the next training task. Single-env: a random train node.
        Overridden by the multi-env trainer to also choose the graph/detector
        and randomize the operating point (τ, β)."""
        self._set_task(random.choice(self.train_nodes))

    def _collect_episode(self) -> Tuple[float, int, bool, float]:
        """Sampled rollout stored into self.buffer. Returns (R, steps, goal, sim)."""
        env = self.env
        env.reset()
        ep_reward, steps, goal = 0.0, 0, False
        ep_start = len(self.buffer)
        ei0 = env.pyg_data.edge_index
        base_dev = ei0[:, : ei0.shape[1] // 2].clone()
        base_cpu = base_dev.cpu()

        while steps < env.max_steps:
            with torch.no_grad():
                sel = self._select(greedy=False)
            if sel is None:
                break
            # Compact edge storage (see _EdgeDelta); edge_attr is per-edge and
            # aligned with the full list, so feature envs keep the full copy.
            ei = None
            if sel["edge_attr"] is None:
                ei = _EdgeDelta.from_current(base_dev, base_cpu, sel["edge_index"])
            if ei is None:
                ei = sel["edge_index"].cpu()
            _, reward, done, goal, _ = env.step(sel["node"])
            self.buffer.add(
                x=sel["x"].cpu(), edge_index=ei,
                context=sel["context"].cpu(), target=env.node_target,
                mode=sel["mode"], node=sel["node"],
                mode_mask=sel["mode_mask"].cpu(), add_mask=sel["add_mask"].cpu(),
                remove_mask=sel["remove_mask"].cpu(),
                log_prob_old=sel["log_prob"], value_old=sel["value"],
                reward=reward, done=done,
                edge_attr=sel["edge_attr"].cpu() if sel["edge_attr"] is not None
                          else None,
            )
            ep_reward += reward
            steps += 1
            if done:
                break

        # The last transition of an episode is terminal for GAE regardless of
        # why the loop exited (success, budget, or no available actions).
        if len(self.buffer) > ep_start:
            self.buffer.steps[-1].done = True

        _, sim = env.problem.eval_goal(env)
        return ep_reward, steps, goal, sim

    def _trivial_all_targets(self, node: int) -> set:
        """REMOVE-support for the `trivial_all` policy: every neighbour that
        shares ANY of `node`'s communities, not only the one the episode
        targets (`env.community_target`, i.e. C_i).

        Motivation: under overlap, `trivial` (below) only cuts edges into
        C_i — exactly like the partition case — while `eval_goal` checks
        similarity against the max over ALL of `node`'s CURRENT communities,
        not only C_i (`src/problems/overlapping_hiding.py`). So a fair reading
        of "the degenerate strategy" under overlap is not obvious: does it
        mean "cut what anchors you to the community this episode is about" (the
        `trivial` we report) or "cut what anchors you to every community you
        are in" (this one)? Not measured yet — WIP, see PROGRESS.md and
        sec:overlapping.

        Does NOT touch `env.community_target`: the goal check still measures
        escape from the ORIGINAL C_i, only the candidate edge set widens. Under
        a partition (or any node with a single non-singleton membership) this
        is identical to `env.community_target`'s own set, so `trivial_all`
        degenerates exactly to `trivial` — it is a strict generalisation, not a
        different policy for the crisp case.
        """
        env = self.env
        memberships = env.node_communities.get(node) or [env.community_target]
        targets = set()
        for c in memberships:
            targets.update(c)
        targets.discard(node)
        return targets

    def _play_episode(self, node: int, policy: str = "greedy") -> Tuple[bool, float, int]:
        """Evaluation rollout (no storage), with PER-STEP detection.

        policy:
          'greedy'      argmax of the learned policy
          'random'      restricted random — uniform over the agent's OWN action
                        space (ADD only outside C_i, REMOVE only inside), i.e. a
                        genuinely informed random, not a uniform one
          'trivial'     the DEGENERATE strategy: cut every edge to the community
                        the episode targets (C_i), in arbitrary order, and
                        nothing else. It essentially always "succeeds" — a node
                        with no intra-community edges left is detected as its
                        own singleton, so the similarity to the old community
                        is 0 by construction — at a cost of exactly
                        deg_intra(u) edits. It is the strategy any sane
                        defender would notice immediately, and it exists here
                        as the reference point that a useful policy must beat
                        on COST: HE(trivial) = E[max(0, 1 − deg_intra(u)/deg(u))],
                        the mean external-edge fraction, which collapses toward
                        0 exactly on the well-embedded nodes that matter.
          'trivial_all' same idea, but under overlapping detection cuts every
                        edge into EVERY community the node belongs to, not only
                        C_i (`_trivial_all_targets` above). Identical to
                        `trivial` outside overlap.
        """
        env = self.env
        self._set_task(node)
        env.reset()
        if policy == "trivial_all":
            env.inside_set = self._trivial_all_targets(node)
            env.possible_actions = env.get_possible_actions()
        # Evaluation must not be truncated by a training-efficiency heuristic:
        # the cost and coverage measured here ARE the result.
        was_stagnation, env.use_stagnation_stop = env.use_stagnation_stop, False
        steps, goal = 0, False

        while steps < env.max_steps:
            if policy == "random":
                acts = list(env.possible_actions[ADD] | env.possible_actions[REMOVE])
                if not acts:
                    break
                action = random.choice(acts)[1]
            elif policy in ("trivial", "trivial_all"):
                # NOTE: `list(set)` over a set of (u, v) INT tuples, so the
                # order is the hash order of those tuples: arbitrary with
                # respect to every graph property, but REPRODUCIBLE across
                # processes and machines (PYTHONHASHSEED randomises str/bytes
                # hashing, not ints). That is the property the thesis leans on
                # in sec:pisos: this baseline does not CHOOSE which intra edge
                # to cut, which is exactly what separates it from the
                # remove-only policy, which picks with the trained network.
                # Deliberately NOT `sorted` even though
                # `_action_sequence` below is. The trivial strategy's TOTAL cost
                # is deg_int(u) (or the widened count, for `trivial_all`)
                # whatever the order, but WHICH prefix first trips the goal is
                # order-dependent, so switching this to `sorted` would move
                # every trivial-floor number already reported. The two paths
                # are documented as "arbitrary order" and neither is more
                # correct; align them only alongside a full re-measurement of
                # the floors.
                acts = list(env.possible_actions[REMOVE])
                if not acts:
                    break
                action = acts[0][1]
            else:
                with torch.no_grad():
                    sel = self._select(greedy=True)
                if sel is None:
                    break
                action = sel["node"]
            _, _, done, goal, _ = env.step(action)
            steps += 1
            if done:
                break

        env.use_stagnation_stop = was_stagnation
        _, sim = env.problem.eval_goal(env)
        return goal, sim, steps

    # ── Cost measurement without paying one detection per step ────────────────
    #
    # Measuring c(u) exactly costs one community detection per step, and
    # detection is the bottleneck at scale (FastGreedy on amz: 106 s per CALL).
    # It does not have to be. NO node feature reads the detected partition —
    # features come from the graph and from `community_target`, the ORIGINAL
    # community, which is fixed for the episode (see compute_static_features /
    # update_features_inplace, and Problem.community_feature). Detection enters
    # only through the reward and the goal check.
    #
    # So the greedy action sequence is a function of the edit history alone: it
    # is identical whether we detect every step, once, or never. That lets us
    # roll the whole episode out with ZERO detections, then search the prefix
    # length at which the goal first fires — O(log H) detections instead of
    # O(H), for the same answer.

    def _action_sequence(self, node: int, policy: str = "greedy",
                         max_steps: int = None) -> list:
        """The full action sequence, rolled out with NO community detection.

        Runs to the horizon (or until no action remains) — there is no goal
        check to stop it, which is the point: we want the whole sequence so a
        prefix search can locate the first success.
        """
        env = self.env
        self._set_task(node)
        env.reset()
        if policy == "trivial_all":
            env.inside_set = self._trivial_all_targets(node)
            env.possible_actions = env.get_possible_actions()
        limit = max_steps if max_steps is not None else env.max_steps
        actions = []
        for _ in range(limit):
            if policy == "random":
                acts = list(env.possible_actions[ADD] | env.possible_actions[REMOVE])
                if not acts:
                    break
                action = random.choice(acts)[1]
            elif policy in ("trivial", "trivial_all"):
                acts = sorted(env.possible_actions[REMOVE])
                if not acts:
                    break
                action = acts[0][1]
            else:
                with torch.no_grad():
                    sel = self._select(greedy=True)
                if sel is None:
                    break
                action = sel["node"]
            consumed, a_type = env.apply_action(action)
            if consumed == 0:
                break
            env.update_graph_info()          # keeps features/candidates in sync
            actions.append((a_type, action))
        return actions

    def _hidden_after(self, actions: list, k: int) -> bool:
        """Is the target hidden after the first k actions? ONE detection call.

        Deliberately does NOT go through reset()/update_graph_info(): replaying
        a prefix needs the GRAPH and the detector, not the observation. Features
        and the PyG tensors are O(E) to rebuild and nothing here reads them —
        `eval_goal` uses only node_target, community_target, tau and the fresh
        partition. Skipping them is what makes a probe cost one detection rather
        than one detection plus a full observation rebuild.
        """
        env = self.env
        g = (getattr(env, "full_graph", None) or env.original_graph).copy()
        u = env.node_target
        for a_type, v in actions[:k]:
            if a_type == REMOVE:
                eid = g.get_eid(u, v, error=False)
                if eid >= 0:
                    g.delete_edges(eid)
            elif not g.are_connected(u, v):
                g.add_edge(u, v, weight=1.0)
        env.new_community_structure = env.detection.compute_community(g)
        goal, _ = env.problem.eval_goal(env)
        return bool(goal)

    def cost_of(self, node: int, policy: str = "greedy", schedule: str = "exact"):
        """c(u): edits until the goal first fires, or None if it never does.

        schedule:
          "exact"   one detection per step — the definition, O(H) detections.
          "bisect"  roll out detection-free, probe prefixes 1, 2, 4, 8, … to
                    bracket the first success, then binary-search the bracket:
                    O(log H) detections. EXACT when the goal predicate is
                    monotone in the prefix length (once hidden, stays hidden);
                    an UPPER bound on c(u) when it is not, since a success that
                    appears and disappears between two probes is missed.
                    Monotonicity is not guaranteed — detection is unstable under
                    single edits — so this is a heuristic and
                    `analysis/diagnostics/cost_schedule_impact.py` measures its agreement
                    with "exact". Use it where exact is unaffordable.

        Returns (cost or None, steps_rolled_out, n_detections).
        """
        if schedule == "exact":
            goal, _, steps = self._play_episode(node, policy=policy)
            return (steps if goal else None), steps, steps

        actions = self._action_sequence(node, policy=policy)
        t = len(actions)
        if t == 0:
            return None, 0, 0

        calls = 0
        lo, hi = 0, None                    # hidden at hi, not hidden at lo
        k = 1
        while k <= t:
            calls += 1
            if self._hidden_after(actions, k):
                hi = k
                break
            lo = k
            k *= 2
        if hi is None:                      # never fired within the horizon
            if lo < t:                      # the doubling overshot; check the end
                calls += 1
                if self._hidden_after(actions, t):
                    hi = t
            if hi is None:
                return None, t, calls

        while hi - lo > 1:                  # first k in (lo, hi] that fires
            mid = (lo + hi) // 2
            calls += 1
            if self._hidden_after(actions, mid):
                hi = mid
            else:
                lo = mid
        return hi, t, calls

    # ── Cost metrics (the budget-free replacement for SR) ─────────────────────

    @staticmethod
    def cost_metrics(goals, steps, degrees) -> dict:
        """Summarise a set of episodes when there is NO budget.

        Success rate is the right metric only when a budget makes failure
        possible. Without one it saturates — almost any node can be hidden given
        enough edits — so it stops separating policies. What separates them is
        the COST: how large an intervention the node needed.

        Let c(u) be the number of edits used on a SUCCESSFUL episode (and treat a
        failure as c = ∞), and normalise it by the node's own degree,
        ĉ(u) = c(u)/deg(u), so the number means the same thing on a graph of mean
        degree 2.7 and one of mean degree 68. Define the HIDING CURVE

            H(b) = P[ ĉ(u) ≤ b ],   b ∈ [0, 1]

        — the fraction of nodes hidden by an intervention no larger than a
        b-fraction of their own connectivity. H is exactly the success rate under
        the per-node budget rule β = b·deg(u), so it is the whole SR-vs-budget
        curve for that budget family, not one arbitrary point on it.

        HIDING EFFICIENCY is its area:

            HE = ∫₀¹ H(b) db = E[ max(0, 1 − ĉ(u)) ]        (0 for failures)

        Properties that make it the headline number:
          * budget-free — no arbitrary constant enters;
          * scale-free — comparable across graphs of any size or density;
          * no selection bias — failures score 0 rather than being dropped, so a
            policy cannot look good by only succeeding on easy nodes (which is
            exactly what a success-conditioned mean cost rewards);
          * dominance — a policy better at every budget has strictly higher HE;
          * in [0, 1], higher is better, so it reads like SR.

        A node needing one edit out of degree ten scores 0.9; one needing ten out
        of ten scores 0; one never hidden scores 0. Coverage and the raw cost
        quantiles are returned alongside as diagnostics, because HE deliberately
        mixes "how many" with "how cheaply".
        """
        goals = np.asarray(goals, dtype=float)
        steps = np.asarray(steps, dtype=float)
        degrees = np.asarray(degrees, dtype=float).clip(min=1.0)
        if goals.size == 0:
            nan = float("nan")
            return {"hiding_efficiency": nan, "coverage": nan, "mean_cost": nan,
                    "median_cost": nan, "mean_rel_cost": nan}

        won = goals > 0
        rel = steps / degrees
        per_node = np.where(won, np.clip(1.0 - rel, 0.0, 1.0), 0.0)
        return {
            "hiding_efficiency": float(per_node.mean()),
            "coverage": float(won.mean()),
            # cost diagnostics, over successes only — biased by construction,
            # which is why they are NOT the selection metric.
            "mean_cost": float(steps[won].mean()) if won.any() else float("nan"),
            "median_cost": float(np.median(steps[won])) if won.any() else float("nan"),
            "mean_rel_cost": float(rel[won].mean()) if won.any() else float("nan"),
        }

    def _degrees_of(self, nodes) -> list:
        g = getattr(self.env, "full_graph", None) or self.env.original_graph
        return [g.degree(n) for n in nodes]

    # ── Validation ────────────────────────────────────────────────────────────

    def validate(self, policy: str = "greedy") -> dict:
        """Greedy pass over the held-out nodes.

        Reports SR *and* the edit cost. Under the default UNBOUNDED training
        budget SR saturates (almost any node can be hidden given enough edits),
        so `mean_cost` — the number of edits used on episodes that SUCCEEDED —
        is the metric that actually discriminates policies, and it is what
        checkpoint selection breaks ties on.
        """
        self.policy.eval()
        goals, sims, feas, steps, reasons, budgets = [], [], [], [], [], []
        for node in self.val_nodes:
            goal, sim, n_steps = self._play_episode(node, policy=policy)
            goals.append(float(goal))
            sims.append(sim)
            steps.append(n_steps)
            reasons.append(self.env.stop_reason)
            # The horizon is node-scaled under an unbounded budget, so
            # feasibility must be read against THIS episode's budget.
            budgets.append(self.env.edge_budget)
            feas.append(self._intra_deg[node] <= self.env.edge_budget)
        self.policy.train()

        goals, feas, steps = np.array(goals), np.array(feas), np.array(steps)
        def _sr(mask):
            return float(goals[mask].mean()) if mask.any() else float("nan")
        return {
            "sr": float(goals.mean()),
            "sr_feasible": _sr(feas),
            "sr_infeasible": _sr(~feas),
            "mean_sim": float(np.mean(sims)),
            "mean_steps": float(steps.mean()),
            "mean_horizon": float(np.mean(budgets)),
            # why episodes ended — "no_progress" spiking means the stagnation
            # patience is too tight, "horizon" means it is not biting at all
            "stop_reasons": {r: reasons.count(r) / max(1, len(reasons))
                             for r in set(reasons)},
            "n_feasible": int(feas.sum()),
            "n": len(goals),
            **self.cost_metrics(goals, steps, self._degrees_of(self.val_nodes)),
        }

    # ── PPO update ────────────────────────────────────────────────────────────

    def _collate(self, idx):
        """Collate the transitions at `idx` into one PyG Batch plus the stacked
        per-transition tensors the loss needs.

        Every stored transition is a DIFFERENT graph (the edits change the edge
        set), so the batch is a disjoint union of B graphs; the encoder is
        per-graph, so one forward over the union is exactly B independent
        forwards, only vectorised. Node-level quantities (logits, masks) stay
        flat in `sum_N` order — the same order Batch concatenates in — and are
        densified to [B, N_max] only where a per-graph distribution is needed.
        """
        dev = self.device
        steps = [self.buffer.steps[i] for i in idx]

        data_list = []
        for st in steps:
            ei = (st.edge_index.materialize() if isinstance(st.edge_index, _EdgeDelta)
                  else st.edge_index)
            d = Data(x=st.x, edge_index=ei)
            if st.edge_attr is not None:
                d.edge_attr = st.edge_attr
            data_list.append(d)
        batch = Batch.from_data_list(data_list).to(dev)

        targets = torch.tensor([st.target for st in steps], dtype=torch.long, device=dev)
        return {
            "batch": batch,
            # global (batch-space) index of each graph's target node
            "target_index": batch.ptr[:-1] + targets,
            "context": torch.stack([st.context for st in steps]).to(dev),
            "mode_mask": torch.stack([st.mode_mask for st in steps]).to(dev),   # [B,2]
            "add_mask": torch.cat([st.add_mask for st in steps]).to(dev),       # [sum_N]
            "remove_mask": torch.cat([st.remove_mask for st in steps]).to(dev),
            "mode": torch.tensor([st.mode for st in steps], dtype=torch.long, device=dev),
            "node": torch.tensor([st.node for st in steps], dtype=torch.long, device=dev),
            "log_prob_old": torch.tensor([st.log_prob_old for st in steps],
                                         dtype=torch.float32, device=dev),
        }

    def _batched_dists(self, mb):
        """Forward the minibatch and rebuild the factored distribution.

        Returns (mode_dist, add_dist, remove_dist, value). The node
        distributions are [B, N_max] Categoricals; rows whose mode is
        UNAVAILABLE are replaced by a dummy uniform BEFORE normalisation, so no
        all-(-inf) row ever reaches a log-softmax. Those rows carry gate
        probability exactly 0, so they contribute nothing to the entropy and are
        never the chosen branch — the dummy is invisible to the loss.
        """
        batch = mb["batch"]
        b = batch.num_graphs
        neg_inf = float("-inf")

        mode_logits, add_logits, rem_logits, value = self.policy.forward_batch(
            batch.x, batch.edge_index, batch.batch, mb["target_index"],
            mb["context"], edge_attr=getattr(batch, "edge_attr", None),
            num_graphs=b)

        def dense(flat_logits, flat_mask):
            # padded slots (graphs smaller than N_max) get -inf from both sides
            ld, _ = to_dense_batch(flat_logits, batch.batch,
                                   fill_value=neg_inf, batch_size=b)
            md, _ = to_dense_batch(flat_mask.float(), batch.batch,
                                   fill_value=1.0, batch_size=b)
            return ld.masked_fill(md > 0.5, neg_inf)

        add_ld = dense(add_logits, mb["add_mask"])
        rem_ld = dense(rem_logits, mb["remove_mask"])

        if self.policy.single:
            # one softmax over the union — see _single_dist
            valid = ~(mb["add_mask"] & mb["remove_mask"])
            ld, _ = to_dense_batch(add_logits, batch.batch,
                                   fill_value=neg_inf, batch_size=b)
            vd, _ = to_dense_batch(valid.float(), batch.batch,
                                   fill_value=0.0, batch_size=b)
            if self.mode_prior == "balanced":
                ad, _ = to_dense_batch((~mb["add_mask"]).float(), batch.batch,
                                       fill_value=0.0, batch_size=b)
                rd, _ = to_dense_batch((~mb["remove_mask"]).float(), batch.batch,
                                       fill_value=0.0, batch_size=b)
                ld = ld + self._prior_offset(ad, rd)
            return None, Categorical(logits=ld.masked_fill(vd < 0.5, neg_inf)), \
                None, value

        avail = ~mb["mode_mask"]                                   # [B,2]
        add_ld = torch.where(avail[:, MODE_ADD].unsqueeze(1), add_ld,
                             torch.zeros_like(add_ld))
        rem_ld = torch.where(avail[:, MODE_REMOVE].unsqueeze(1), rem_ld,
                             torch.zeros_like(rem_ld))

        mode_dist = Categorical(logits=mode_logits.masked_fill(mb["mode_mask"], neg_inf))
        return mode_dist, Categorical(logits=add_ld), Categorical(logits=rem_ld), value

    def _minibatch_loss(self, mb, advantages, returns):
        mode_dist, add_dist, rem_dist, value = self._batched_dists(mb)

        if mode_dist is None:                      # single actor: no gate factor
            new_lp = add_dist.log_prob(mb["node"])
            entropy = add_dist.entropy()
        else:
            is_add = mb["mode"] == MODE_ADD
            node_lp = torch.where(is_add, add_dist.log_prob(mb["node"]),
                                  rem_dist.log_prob(mb["node"]))
            new_lp = mode_dist.log_prob(mb["mode"]) + node_lp

            # H(mode, node) = H(mode) + Σ_m p(m)·H(node|m) — same identity as
            # _joint_entropy; unavailable modes have p(m) = 0.
            probs = mode_dist.probs
            entropy = (mode_dist.entropy()
                       + probs[:, MODE_ADD] * add_dist.entropy()
                       + probs[:, MODE_REMOVE] * rem_dist.entropy())

        ratio = torch.exp(new_lp - mb["log_prob_old"])
        surr1 = ratio * advantages
        surr2 = torch.clamp(ratio, 1 - self.clip_eps, 1 + self.clip_eps) * advantages
        policy_loss = -torch.min(surr1, surr2).mean()
        value_loss = F.mse_loss(value, returns)
        entropy_mean = entropy.mean()

        loss = policy_loss + self.vf_coeff * value_loss - self.entropy_coeff * entropy_mean
        stats = {
            "policy_loss": policy_loss.item(),
            "value_loss": value_loss.item(),
            "entropy": entropy_mean.item(),
            "clip_frac": float(((ratio - 1.0).abs() > self.clip_eps).float().mean().item()),
        }
        return loss, stats

    def _effective_minibatch(self, T: int) -> int:
        """Transitions per gradient step, capped so the batched graph union
        stays inside `max_batch_edges`.

        Sized by the LARGEST graph in the buffer, not the average. The
        generalist trains on a POOL spanning words (425 edges) to erdos
        (11.9k), and the buffer is shuffled — an average-sized cap is fine until
        the shuffle happens to draw a minibatch of nothing but the big graph,
        which is precisely when it runs out of memory. Worst case is the only
        case that matters for a cap."""
        mb = self.minibatch_size or T
        max_edges = max(1.0, float(max(
            self.buffer.steps[i].edge_index.shape[1] for i in range(T))))
        cap = max(1, int(self.max_batch_edges / max_edges))
        return max(1, min(mb, cap, T))

    def _update(self) -> dict:
        """PPO update, with the minibatch shrinking rather than the run dying.

        `max_batch_edges` is a static guess at what fits; the GPU is shared with
        whatever else is running (several training runs in parallel is the point
        of the grid), so the guess WILL be wrong sometimes. An unattended
        overnight grid must not lose a run to a transient allocation failure, so
        an OOM halves the minibatch and retries, and the smaller size sticks for
        the rest of the run."""
        for _ in range(8):
            try:
                return self._update_once()
            except torch.OutOfMemoryError:
                if torch.cuda.is_available():
                    torch.cuda.empty_cache()
                current = self.minibatch_size or len(self.buffer)
                if current <= 1:
                    raise
                self.minibatch_size = max(1, current // 2)
                self._oom_retries = getattr(self, "_oom_retries", 0) + 1
        raise RuntimeError("PPO update kept running out of memory at minibatch 1")

    def _update_a2c(self) -> dict:
        """A2C: one optimizer step on the WHOLE buffer. The buffer is processed
        in chunks that fit `max_batch_edges`, with the gradients accumulated
        (each chunk weighted by its share of the buffer) so the step is the same
        as one forward over everything. Parameters do not move between chunks,
        so log π_new = log π_old, the ratio is 1 and clipping never binds."""
        buf = self.buffer
        T = len(buf)
        dev = self.device
        advantages = buf.advantages.to(dev)
        returns = buf.returns.to(dev)
        # Chunk size ignores minibatch_size (A2C has no minibatches) and is set
        # by the VRAM guard alone; an OOM still halves it through _update().
        max_edges = max(1.0, float(max(s.edge_index.shape[1] for s in buf.steps)))
        chunk = max(1, min(T, int(self.max_batch_edges / max_edges),
                           self.minibatch_size if getattr(self, "_oom_retries", 0) else T))
        acc = {"policy_loss": 0.0, "value_loss": 0.0, "entropy": 0.0, "clip_frac": 0.0}
        self.optimizer.zero_grad()
        for start in range(0, T, chunk):
            idx = np.arange(start, min(T, start + chunk))
            mb = self._collate(idx)
            idx_t = torch.as_tensor(idx, dtype=torch.long, device=dev)
            loss, stats = self._minibatch_loss(mb, advantages[idx_t], returns[idx_t])
            (loss * (len(idx) / T)).backward()
            for k in acc:
                acc[k] += stats[k] * len(idx) / T
        grad_sq = sum(p.grad.data.norm(2).item() ** 2
                      for p in self.policy.parameters() if p.grad is not None)
        clip_grad_norm_(self.policy.parameters(), self.max_grad_norm)
        self.optimizer.step()
        acc["grad_norm"] = grad_sq ** 0.5
        acc["minibatch_size"] = chunk
        acc["oom_retries"] = getattr(self, "_oom_retries", 0)
        return acc

    def _update_once(self) -> dict:
        if self.algo == "a2c":
            return self._update_a2c()
        """`k_epochs` passes over the buffer, one optimizer step per shuffled
        minibatch (previously: one forward per transition and a single step per
        epoch, i.e. ~4 gradient steps per 32 episodes)."""
        buf = self.buffer
        T = len(buf)
        dev = self.device
        advantages = buf.advantages.to(dev)
        returns = buf.returns.to(dev)

        mb_size = self._effective_minibatch(T)
        acc = {"policy_loss": 0.0, "value_loss": 0.0, "entropy": 0.0, "clip_frac": 0.0}
        weight = 0
        last_grad_norm = 0.0

        for _ in range(self.k_epochs):
            perm = self._update_rng.permutation(T)
            for start in range(0, T, mb_size):
                idx = perm[start:start + mb_size]
                mb = self._collate(idx)
                idx_t = torch.as_tensor(idx, dtype=torch.long, device=dev)

                loss, stats = self._minibatch_loss(mb, advantages[idx_t], returns[idx_t])

                self.optimizer.zero_grad()
                loss.backward()
                grad_sq = sum(p.grad.data.norm(2).item() ** 2
                              for p in self.policy.parameters() if p.grad is not None)
                last_grad_norm = grad_sq ** 0.5
                clip_grad_norm_(self.policy.parameters(), self.max_grad_norm)
                self.optimizer.step()

                n = len(idx)
                for k in acc:
                    acc[k] += stats[k] * n
                weight += n

        out = {k: v / max(1, weight) for k, v in acc.items()}
        out["grad_norm"] = last_grad_norm
        out["minibatch_size"] = mb_size
        out["oom_retries"] = getattr(self, "_oom_retries", 0)
        return out

    # ── Training loop ─────────────────────────────────────────────────────────

    def train(self, total_episodes: int) -> dict:
        log = {
            "episodes": [], "train_sr": [], "mean_reward": [], "mean_steps": [],
            "final_similarity": [], "add_ratio": [],
            "policy_loss": [], "value_loss": [], "entropy": [],
            "clip_frac": [], "grad_norm": [],
            "val": [],   # dicts: {episode, sr, sr_feasible, sr_infeasible, mean_sim}
            "config": {
                "total_episodes": total_episodes,
                "episodes_per_update": self.episodes_per_update,
                "gamma": self.gamma, "gae_lambda": self.gae_lambda,
                "clip_eps": self.clip_eps, "k_epochs": self.k_epochs,
                "minibatch_size": self.minibatch_size,
                "max_batch_edges": self.max_batch_edges,
                "entropy_coeff": self.entropy_coeff, "seed": self.seed,
                "mode_order": self.mode_order, "run_tag": self.run_tag,
                "n_val_nodes": len(self.val_nodes),
                "edge_budget": self.env.edge_budget, "tau": self.env.tau,
                **self._config,
            },
        }

        n_updates = math.ceil(total_episodes / self.episodes_per_update)
        best_score = (-1.0, -float("inf"))
        episode = 0
        pbar = trange(n_updates, desc="GatedPPO")

        for update in pbar:
            self.buffer.clear()
            self.policy.eval()   # collection: no dropout, deterministic norms

            rewards, steps_l, goals, sims, add_frac = [], [], [], [], []
            for _ in range(self.episodes_per_update):
                if episode >= total_episodes:
                    break
                self._begin_train_episode()
                ep_start = len(self.buffer)
                ep_r, ep_steps, goal, sim = self._collect_episode()
                ep_modes = [s.mode for s in self.buffer.steps[ep_start:]]
                add_frac.append(np.mean([m == MODE_ADD for m in ep_modes])
                                if ep_modes else 0.0)
                rewards.append(ep_r)
                steps_l.append(ep_steps)
                goals.append(float(goal))
                sims.append(sim)
                episode += 1

            if len(self.buffer) == 0:
                break

            self.buffer.compute_gae(self.gamma, self.gae_lambda)
            self.policy.train()
            stats = self._update()

            log["episodes"].append(episode)
            log["train_sr"].append(float(np.mean(goals)))
            log["mean_reward"].append(float(np.mean(rewards)))
            log["mean_steps"].append(float(np.mean(steps_l)))
            log["final_similarity"].append(float(np.mean(sims)))
            log["add_ratio"].append(float(np.mean(add_frac)))
            for k in ("policy_loss", "value_loss", "entropy", "clip_frac", "grad_norm"):
                log[k].append(stats[k])

            is_last = (update == n_updates - 1) or (episode >= total_episodes)
            if (update + 1) % self.val_every_updates == 0 or is_last:
                val = self.validate()
                val["episode"] = episode
                log["val"].append(val)
                # Selection is on HIDING EFFICIENCY, not SR: under the default
                # unbounded budget SR saturates, and a success-conditioned mean
                # cost is biased (a policy that fails on the hard nodes averages
                # only the easy ones and looks better). HE folds coverage and
                # cost into one number with failures scored 0. See cost_metrics.
                he = val.get("hiding_efficiency")
                he = -1.0 if he is None or he != he else he            # NaN-safe
                score = (he, -val["mean_sim"])
                if score > best_score:
                    best_score = score
                    self.save_checkpoint("best", val_stats=val, episode=episode)

            last_val = log["val"][-1]["sr"] if log["val"] else float("nan")
            last_cost = log["val"][-1].get("mean_cost", float("nan")) if log["val"] else float("nan")
            last_he = log["val"][-1].get("hiding_efficiency", float("nan")) if log["val"] else float("nan")
            pbar.set_description(
                f"GatedPPO ep {episode} "
                f"| SR: {np.mean(goals):.2f} "
                f"| valSR: {last_val:.2f} "
                f"| HE: {last_he:.3f} "
                f"| cost: {last_cost:.1f} "
                f"| R: {np.mean(rewards):.2f} "
                f"| add%: {np.mean(add_frac):.2f} "
                f"| clip: {stats['clip_frac']:.2f} "
                f"| vL: {stats['value_loss']:.2f} "
                f"| H: {stats['entropy']:.2f} "
                f"| G: {stats['grad_norm']:.1f}"
            )

        self.save_checkpoint("last", episode=episode)
        self._save_log(log)
        return log

    # ── Persistence ───────────────────────────────────────────────────────────

    def get_log_dir(self) -> str:
        tag = f"_{self.run_tag}" if self.run_tag else ""
        return (f"outputs/training/gated_ppo/{self.env.env_name}/{self.env.detection_alg}/"
                + f"seed_{self.seed}{tag}")

    def save_checkpoint(self, tag: str, val_stats: dict = None, episode: int = None):
        log_dir = self.get_log_dir()
        os.makedirs(log_dir, exist_ok=True)
        torch.save({
            "model": self.policy.state_dict(),
            "config": self._config,
            "val_stats": val_stats,
            "episode": episode,
        }, f"{log_dir}/{tag}.pth")

    def load_checkpoint(self, path: str = None):
        path = path or f"{self.get_log_dir()}/best.pth"
        ckpt = torch.load(path, map_location=self.device)
        self.policy.load_state_dict(ckpt["model"])
        self._loaded_path = path

    def _save_log(self, log: dict):
        log_dir = self.get_log_dir()
        os.makedirs(log_dir, exist_ok=True)
        with open(f"{log_dir}/training_results.json", "w", encoding="utf-8") as f:
            json.dump(log, f, indent=2)

    # ── NodeHiding evaluator compatibility ────────────────────────────────────

    def get_method_labels(self) -> dict:
        return {"nn_type": "PPO", "agent_type": self.method_label}

    def test(self, model_path: str, full_budget: bool = False):
        """One greedy evaluation episode on the env's current target.

        Matches Agent.test(): resets the env, acts until done/budget, returns
        the modified graph. Uses env.act() (logarithmic goal-check schedule).

        full_budget: ignore the goal-check stop and keep editing until the
        budget is exhausted (or no valid action remains). Makes the agent
        comparable to the random baseline, which always spends the full budget
        before a single end-of-episode goal check.
        """
        if self._loaded_path != model_path:
            self.load_checkpoint(model_path)
        self.policy.eval()

        env = self.env
        env.reset()
        done, steps = False, 0
        while (full_budget or not done) and steps < env.max_steps:
            with torch.no_grad():
                sel = self._select(greedy=True)
            if sel is None:
                break
            _, done = env.act(sel["node"])
            steps += 1
        return env.graph
