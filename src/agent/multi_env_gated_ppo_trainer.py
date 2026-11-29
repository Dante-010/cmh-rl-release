"""
MultiEnvGatedPPOTrainer — trains ONE gated dual-actor policy over a POOL of
environments (graph × detector) so it generalises across datasets AND detection
algorithms instead of overfitting a single training graph.

Why this exists
---------------
A policy trained on a single graph (e.g. vote) collapses when transferred to a
different structural regime (e.g. fb-75: mean degree 68, communities of 1000+).
The fix is distributional: sample a fresh (graph, detector) every episode. The
GATv2 policy is inductive — it consumes whatever pyg_data the current env emits —
so nothing but the sampling loop changes; the network, optimizer and rollout
buffer stay single and shared.

Design
------
* Pool = many GraphEnvironmentV2 instances (small real graphs + LFR synthetics),
  each × each cheap crisp detector. All share feature_dim (8-dim V2 features,
  now scale-invariant — see graph_env.update_features_inplace).
* TRAIN envs get τ randomized per episode (env.randomize_constraints): a free
  difficulty curriculum. β stays unbounded by default. Detector randomization
  falls out for free because the detector lives in each env's reward, not the
  policy.
* VAL envs are HELD OUT graphs (never trained on) with FIXED τ/β — this is the
  leave-one-graph-out transfer signal the checkpoint is selected on.
* Episodes run under an UNBOUNDED budget with the success-first V3 reward
  (+1 on success, −1/H(u) on unsuccessful steps): minimise edits, and let
  evaluation impose the budget. Selection is on
  mean per-graph held-out SR (equal weight per graph so a trivially-easy val
  graph can't dominate); the random floor is measured once and reported as lift.

Everything else (PPO update, GAE, checkpoint/lo­ad, NodeHiding compatibility) is
inherited from GatedPPOTrainer unchanged.
"""

import random
import time
from statistics import mean

import numpy as np

from src.agent.gated_ppo_trainer import GatedPPOTrainer


class MultiEnvGatedPPOTrainer(GatedPPOTrainer):

    def __init__(
        self,
        train_envs: list,             # GraphEnvironmentV2 pool (graph × detector)
        val_envs: list,               # HELD-OUT graphs (× detector); fixed τ/β
        tau_range=(0.3, 0.8),         # per-episode τ ~ U(lo, hi) on train envs
        beta_range=None,              # None ⇒ unbounded budget (the default)
        val_pool_size: int = 60,      # nodes sampled per val env each validation
        seed: int = 0,
        run_tag: str = "",
        method_label: str = "GatedDual-Generalist",
        **kw,                         # forwarded to GatedPPOTrainer (hidden_size, …)
    ):
        if not train_envs:
            raise ValueError("train_envs must be non-empty")
        # Build the policy/optimizer/hyperparams off the first env; every env in
        # the pool must expose the same feature/edge dimensionality.
        fdim = train_envs[0].feature_dim
        for e in train_envs + val_envs:
            if e.feature_dim != fdim:
                raise ValueError(
                    f"feature_dim mismatch: {e.env_name} has {e.feature_dim}, "
                    f"expected {fdim} — the whole pool must share features")
        super().__init__(train_envs[0], seed=seed, run_tag=run_tag,
                         method_label=method_label, **kw)

        self._rng = random.Random(seed)
        self.train_envs = train_envs
        self.val_envs = val_envs
        self.tau_range = tuple(tau_range)
        self.beta_range = tuple(beta_range) if beta_range else None

        # Per-env task pools (node → non-singleton community, precomputed by
        # env.set_communities). Train envs use every eligible node; val envs a
        # fixed random subset so validation stays cheap on big held-out graphs.
        self._train_nodes = {id(e): sorted(e.node_community) for e in train_envs}
        vrng = random.Random(seed + 1)
        self._val_nodes = {}
        for e in val_envs:
            elig = sorted(e.node_community)
            k = min(val_pool_size, len(elig))
            self._val_nodes[id(e)] = sorted(vrng.sample(elig, k)) if k else []

        # Random floor per val env (measured once), under the same stopping
        # rule as the agent; used only for the reported lift.
        self._floor = self._measure_floors()

        self._config.update({
            "generalist": True,
            "local": False,
            "tau_range": list(self.tau_range),
            "beta_range": list(self.beta_range) if self.beta_range else None,
            "train_pool": [f"{e.env_name}:{e.detection_alg}" for e in train_envs],
            "val_pool": [f"{e.env_name}:{e.detection_alg}" for e in val_envs],
        })

    # ── Per-episode task = (graph, detector, τ, β, node) ──────────────────────
    def _begin_train_episode(self):
        env = self._rng.choice(self.train_envs)
        self.env = env
        env.randomize_constraints(self.tau_range, self.beta_range, self._rng)
        env.change_target_node(node=self._rng.choice(self._train_nodes[id(env)]))

    # ── Held-out validation (leave-one-graph-out transfer) ────────────────────
    def _measure_floors(self) -> dict:
        # Timed: this plays exactly one validation pass' worth of episodes, so
        # its wall-clock is the per-pass validation cost. train_generalist.py
        # prints the projection from it -- the first run of this trainer spent
        # 80 % of its wall-clock validating and nothing said so.
        t0 = time.time()
        floor, floor_he = {}, {}
        for env in self.val_envs:
            self.env = env
            nodes = self._val_nodes[id(env)]
            out = [self._play_episode(n, policy="random") for n in nodes]
            goals = [float(o[0]) for o in out]
            floor[id(env)] = float(np.mean(goals)) if goals else float("nan")
            floor_he[id(env)] = self.cost_metrics(
                goals, [o[2] for o in out],
                [env.original_graph.degree(n) for n in nodes])["hiding_efficiency"]
        self._floor_he = floor_he
        self._floor_seconds = time.time() - t0
        return floor

    def validate(self, policy: str = "greedy") -> dict:
        self.policy.eval()
        per_env = []
        for env in self.val_envs:
            self.env = env
            nodes = self._val_nodes[id(env)]
            goals, sims, steps = [], [], []
            for n in nodes:
                goal, sim, n_steps = self._play_episode(n, policy=policy)
                goals.append(float(goal))
                sims.append(sim)
                steps.append(n_steps)
            sr = float(np.mean(goals)) if goals else float("nan")
            per_env.append({
                "graph": env.env_name, "alg": env.detection_alg,
                "sr": sr, "floor": self._floor[id(env)],
                "lift": sr - self._floor[id(env)],
                "floor_he": self._floor_he[id(env)],
                "mean_sim": float(np.mean(sims)) if sims else float("nan"),
                "n": len(goals),
                **self.cost_metrics(goals, steps,
                                    [env.original_graph.degree(n) for n in nodes]),
            })
        self.policy.train()

        mean_sr = mean(e["sr"] for e in per_env)
        mean_floor = mean(e["floor"] for e in per_env)
        # Equal weight per graph so a trivially easy held-out graph cannot
        # dominate; hiding_efficiency drives checkpoint selection (base class).
        # mean_cost is conditioned on SUCCESS, so an env where nothing succeeded
        # contributes NaN; average over the envs that actually have a value or
        # the whole aggregate goes NaN because of one hard graph. (It also has
        # to be present at all: the base trainer's progress bar and log read
        # `mean_cost` from here, and it printed `cost: nan` for the entire
        # generalist run until this was added.)
        costs = [e["mean_cost"] for e in per_env if e["mean_cost"] == e["mean_cost"]]
        rels = [e["mean_rel_cost"] for e in per_env
                if e.get("mean_rel_cost") == e.get("mean_rel_cost")]
        return {
            "sr": mean_sr,
            "lift": mean_sr - mean_floor,        # honest generalization signal
            "floor": mean_floor,
            "floor_he": mean(e["floor_he"] for e in per_env),
            "he_lift": (mean(e["hiding_efficiency"] for e in per_env)
                        - mean(e["floor_he"] for e in per_env)),
            "mean_sim": mean(e["mean_sim"] for e in per_env),
            "hiding_efficiency": mean(e["hiding_efficiency"] for e in per_env),
            "coverage": mean(e["coverage"] for e in per_env),
            "mean_cost": mean(costs) if costs else float("nan"),
            "mean_rel_cost": mean(rels) if rels else float("nan"),
            "per_env": per_env,
            "n": sum(e["n"] for e in per_env),
        }

    # ── Persistence ───────────────────────────────────────────────────────────
    def get_log_dir(self) -> str:
        tag = f"_{self.run_tag}" if self.run_tag else ""
        return f"outputs/training/gated_ppo/generalist/seed_{self.seed}{tag}"
