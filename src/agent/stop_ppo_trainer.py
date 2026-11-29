"""
PPO with a STOP action and one detection per episode (2026-11-19).

The policy chooses, at every step, among the usual candidate nodes (ADD outside C_i,
REMOVE inside C_i) and one extra action, STOP. The detector is never queried during the
episode. When the agent stops (or reaches the last useful step, d(u) - 1), the detector
runs ONCE on the edited graph and the episode is paid

    he   : goal * (1 - t/d)^+
    he_k : goal * (1 - t/d)^+ * (0.5 + 0.5 k(u))

with every earlier step paid 0. Beyond d(u) edits HE is 0, so the episode is capped there.

The network is GatedDualActorCritic (single arch) plus
  * a stop head on [state embedding, progress], progress = (t/d, cuts/d, adds/d, 1/d);
  * a value correction head on the same input, added to the critic (last layer zero-init,
    so a warm-started critic is unchanged at the start).
2026-11-19 (v2): optional local-move features (lm_feats) appended to progress, a
seed-averaged terminal reward (terminal_R detector runs) and a per-step evaluation trace
(trace) from which every stopping rule is scored on the same greedy trajectory.

Progress travels in the stored context (base context 3 + progress 4), so the PPO update
sees exactly what the rollout saw. STOP is stored as node = -1 and mapped to the extra
column in the batched distribution. STOP is unavailable at t = 0.
"""

from collections import defaultdict
from typing import Tuple

import numpy as np
import torch
import torch.nn as nn
from torch.distributions import Categorical
from torch_geometric.nn import global_mean_pool
from torch_geometric.utils import to_dense_batch

from src.agent.actor_critic.gated_dual_actor_critic import GatedDualActorCritic
from src.agent.gated_ppo_trainer import GatedPPOTrainer, _EdgeDelta, MODE_ADD
from src.environment.base import ADD, REMOVE

PROG_DIM = 4
LM_DIM = 5
BASE_CTX = 3
STOCH = {"louvain", "infomap", "label_propagation"}


class StopActorCritic(GatedDualActorCritic):
    def __init__(self, *args, prog_dim: int = PROG_DIM, **kwargs):
        super().__init__(*args, **kwargs)
        hidden = self.critic[0].out_features
        gate_in = self.critic[0].in_features
        self.stop_head = nn.Sequential(nn.Linear(gate_in + prog_dim, hidden // 2), nn.ELU(),
                                       nn.Linear(hidden // 2, 1))
        nn.init.constant_(self.stop_head[-1].bias, -2.0)
        self.value_prog = nn.Sequential(nn.Linear(gate_in + prog_dim, hidden // 2), nn.ELU(),
                                        nn.Linear(hidden // 2, 1))
        nn.init.zeros_(self.value_prog[-1].weight)
        nn.init.zeros_(self.value_prog[-1].bias)

    def forward(self, x, edge_index, target_node: int, context=None, edge_attr=None):
        ctx, prog = context[:BASE_CTX], context[BASE_CTX:]
        h = self.encoder(x, edge_index, edge_attr)
        state = torch.cat([h[target_node], h.mean(dim=0), ctx.to(h.device)], dim=0)
        sp = torch.cat([state, prog.to(h.device)], dim=0)
        add_logits = self.actor_add(h, target_node)
        value = (self.critic(state) + self.value_prog(sp)).squeeze()
        stop_logit = self.stop_head(sp).squeeze()
        return stop_logit, add_logits, add_logits, value

    def forward_batch(self, x, edge_index, batch, target_index, context, edge_attr=None,
                      num_graphs: int = None):
        h = self.encoder(x, edge_index, edge_attr)
        b = num_graphs if num_graphs is not None else int(batch.max()) + 1
        ctx, prog = context[:, :BASE_CTX].to(h.device), context[:, BASE_CTX:].to(h.device)
        state = torch.cat([h[target_index], global_mean_pool(h, batch, size=b), ctx], dim=1)
        sp = torch.cat([state, prog], dim=1)
        add_logits = self.actor_add.forward_batch(h, target_index, batch)
        value = (self.critic(state) + self.value_prog(sp)).squeeze(-1)
        stop_logit = self.stop_head(sp).squeeze(-1)
        return stop_logit, add_logits, add_logits, value


class StopPPOTrainer(GatedPPOTrainer):
    def __init__(self, env, terminal: str = "he_k", init_ckpt: str = None, lr: float = 3e-4,
                 freeze_actor: bool = False, lm_feats: bool = False, terminal_R: int = 1, **kw):
        kw.setdefault("arch", "single")
        super().__init__(env, lr=lr, **kw)
        assert self.single, "STOP trainer is written for the single-actor policy"
        cfg = self._config
        self.policy = StopActorCritic(
            state_dim=cfg["state_dim"], hidden_size=cfg["hidden_size"], num_layers=cfg["num_layers"],
            heads=cfg["heads"], arch="single", encoder=cfg["encoder"],
            prog_dim=PROG_DIM + (LM_DIM if lm_feats else 0)).to(self.device)
        if init_ckpt:
            sd = torch.load(init_ckpt, map_location=self.device)["model"]
            missing, unexpected = self.policy.load_state_dict(sd, strict=False)
            assert not unexpected, unexpected
        self.freeze_actor = freeze_actor
        if freeze_actor:
            # the warm-started policy chooses the edits greedily, as at test time; only the
            # STOP decision is learned (stop head, value heads)
            for name, p in self.policy.named_parameters():
                p.requires_grad = name.startswith(("stop_head", "value_prog", "critic"))
        self.optimizer = torch.optim.Adam([p for p in self.policy.parameters() if p.requires_grad], lr=lr)
        self.terminal = terminal
        self.lm_feats = lm_feats
        self.terminal_R = terminal_R if env.detection_alg in STOCH else 1
        self.stop_tau = 0.5
        self._lm_setup()
        self._config.update({"stop_action": True, "terminal": terminal, "init_ckpt": init_ckpt,
                             "freeze_actor": freeze_actor, "lm_feats": lm_feats, "terminal_R": self.terminal_R})

    # ── local-move features (reference partition known, no detector run) ───

    def _lm_setup(self):
        g = self.env.original_graph
        self._cid = {}
        for i, c in enumerate(self.env.original_community_structure.communities):
            if len(c) > 1:
                for n in c:
                    self._cid.setdefault(n, i)
        self._deg0 = {n: len(list(g.neighbors(n))) for n in self._cid}
        self._vol0 = defaultdict(float)
        for n, c in self._cid.items():
            self._vol0[c] += self._deg0[n]
        nodes = range(g.vcount()) if hasattr(g, "vcount") else list(g.nodes())
        self._m0 = sum(len(list(g.neighbors(n))) for n in nodes) / 2

    def _local_move(self):
        """Louvain local-move test for the target with full-graph totals, every other node in
        its reference community. Returns (features, hidden) where features are
        [gain of C_i, best gain elsewhere (0 = alone), margin, share of neighbours in C_i, hidden],
        gains divided by the current degree."""
        env = self.env
        u = env.node_target
        ci = self._cid.get(u, -1)
        now = set(env.graph.neighbors(u))
        added, removed = now - self._orig, self._orig - now
        dvol = defaultdict(float)
        for v in added:
            dvol[self._cid.get(v, -1)] += 1
        for v in removed:
            dvol[self._cid.get(v, -1)] -= 1
        m = self._m0 + len(added) - len(removed)
        ku = len(now)
        if ku == 0:
            return [0.0, 0.0, 0.0, 0.0, 1.0], True
        k_in = defaultdict(int)
        for v in now:
            k_in[self._cid.get(v, -1)] += 1
        k_in.pop(-1, None)
        gains = {}
        for c, kc in k_in.items():
            tot = self._vol0[c] + dvol[c] - (self._deg0.get(u, 0) if c == ci else 0)
            gains[c] = (kc - tot * ku / (2.0 * m)) / ku
        g_ci = gains.get(ci, 0.0)
        g_out = max([0.0] + [g for c, g in gains.items() if c != ci])
        hidden = g_out > g_ci
        return [g_ci, g_out, g_out - g_ci, k_in.get(ci, 0) / ku, float(hidden)], hidden

    # ── per-episode bookkeeping ──────────────────────────────────────────────

    def _episode_start(self):
        env = self.env
        u = env.node_target
        self._orig = set(env.original_graph.neighbors(u))
        self._intra = self._orig & (set(env.community_target) - {u})
        self._d = max(1, len(self._orig))
        self._cap = min(env.max_steps, self._d - 1)

    def _progress(self, t):
        now = set(self.env.graph.neighbors(self.env.node_target))
        d = self._d
        f = [t / d, len(self._orig - now) / d, len(now - self._orig) / d, 1.0 / d]
        if self.lm_feats:
            f += self._local_move()[0]
        return torch.tensor(f, dtype=torch.float32, device=self.device)

    def _context(self, t):
        return torch.cat([self.env.episode_context.to(self.device), self._progress(t)])

    def _detect(self, R: int):
        env = self.env
        goals = []
        for _ in range(R):
            env.new_community_structure = env.detection.compute_community(env.graph)
            goals.append(int(env.problem.eval_goal(env)[0]))
        return goals

    def _terminal_reward(self, t) -> Tuple[float, int]:
        env = self.env
        goals = self._detect(self.terminal_R)
        goal = goals[0]
        he = float(np.mean(goals)) * max(0.0, 1.0 - t / self._d)
        if self.terminal == "he_k":
            now = set(env.graph.neighbors(env.node_target))
            k = 1.0 - len(self._intra - now) / len(self._intra) if self._intra else 1.0
            return he * (0.5 + 0.5 * k), int(goal)
        return he, int(goal)

    # ── action selection ────────────────────────────────────────────────────

    def _select_stop(self, greedy: bool, t: int):
        env = self.env
        mode_mask, add_mask, rem_mask = self._action_masks()
        no_edit = bool(mode_mask.all())
        data = env.pyg_data
        ctx = self._context(t)
        stop_logit, add_logits, _, value = self.policy(data.x, data.edge_index, env.node_target, ctx)
        valid = ~(add_mask & rem_mask)
        node_logits = add_logits.masked_fill(~valid, float("-inf"))
        if no_edit:
            node_logits = torch.full_like(node_logits, float("-inf"))
        if t == 0 and no_edit:
            return None
        logits = self._flat_logits(node_logits.unsqueeze(0), stop_logit.reshape(1),
                                   torch.tensor([t == 0], device=self.device),
                                   torch.tensor([no_edit], device=self.device))[0]
        dist = Categorical(logits=logits)
        n = node_logits.shape[0]
        p_stop = float(dist.probs[n].item())
        if greedy:
            a = n if p_stop > self.stop_tau else int(dist.probs[:n].argmax().item())
        elif self.freeze_actor:
            a = n if (t > 0 and (no_edit or np.random.rand() < p_stop)) else int(dist.probs[:n].argmax().item())
        else:
            a = int(dist.sample().item())
        if self.freeze_actor:
            ps = min(max(p_stop, 1e-8), 1 - 1e-8)
            lp = float(np.log(ps) if a == n else np.log(1 - ps))
            return {"node": -1 if a == n else a, "a": a, "log_prob": lp, "value": float(value.item()),
                    "mode_mask": mode_mask, "add_mask": add_mask, "remove_mask": rem_mask, "x": data.x,
                    "edge_index": data.edge_index, "context": ctx, "edge_attr": None}
        node = -1 if a == n else a
        return {"node": node, "a": a, "log_prob": float(dist.log_prob(torch.tensor(a, device=self.device)).item()),
                "value": float(value.item()), "mode_mask": mode_mask, "add_mask": add_mask,
                "remove_mask": rem_mask, "x": data.x, "edge_index": data.edge_index, "context": ctx,
                "edge_attr": None}

    def _select(self, greedy: bool):
        # used by inherited helpers; the stop trainer always goes through _select_stop
        return self._select_stop(greedy, getattr(self, "_t", 0))

    @staticmethod
    def _flat_logits(node_logits, stop_logit, t_is_zero, no_edit):
        """Two-level policy written as one flat distribution over [nodes..., STOP]:
        P(STOP) = sigmoid(s), P(node) = (1 - sigmoid(s)) * softmax(node logits).
        A single softmax over nodes and STOP would make STOP compete with hundreds of nodes.
        STOP is forced off at t = 0 and forced on when no edit is available."""
        neg_inf = float("-inf")
        s = stop_logit.reshape(-1)
        log_p_stop = torch.nn.functional.logsigmoid(s)
        log_p_cont = torch.nn.functional.logsigmoid(-s)
        log_p_stop = torch.where(t_is_zero, torch.full_like(s, neg_inf), log_p_stop)
        log_p_cont = torch.where(t_is_zero, torch.zeros_like(s), log_p_cont)
        log_p_stop = torch.where(no_edit, torch.zeros_like(s), log_p_stop)
        safe = torch.where(no_edit.unsqueeze(1), torch.zeros_like(node_logits), node_logits)
        node_lp = torch.log_softmax(safe, dim=1) + log_p_cont.unsqueeze(1)
        node_lp = torch.where(no_edit.unsqueeze(1), torch.full_like(node_lp, neg_inf), node_lp)
        return torch.cat([node_lp, log_p_stop.unsqueeze(1)], dim=1)

    # ── rollouts ────────────────────────────────────────────────────────────

    def _collect_episode(self):
        env = self.env
        env.reset()
        self._episode_start()
        ei0 = env.pyg_data.edge_index
        base_dev = ei0[:, : ei0.shape[1] // 2].clone()
        base_cpu = base_dev.cpu()
        if self._cap < 1:
            return 0.0, 0, False, 1.0
        t, R, goal, ep_start = 0, 0.0, 0, len(self.buffer)
        while True:
            with torch.no_grad():
                sel = self._select_stop(greedy=False, t=t)
            if sel is None:
                break
            ei = _EdgeDelta.from_current(base_dev, base_cpu, sel["edge_index"]) or sel["edge_index"].cpu()
            stop = sel["node"] < 0
            if not stop:
                consumed, _ = env.apply_action(sel["node"])
                if consumed == 0:
                    stop = True
                else:
                    env.used_edge_budget += 1
                    env.update_graph_info()
                    t += 1
            done = stop or t >= self._cap
            reward = 0.0
            if done:
                reward, goal = self._terminal_reward(t)
                R = reward
            self.buffer.add(
                x=sel["x"].detach().clone().cpu(), edge_index=ei, context=sel["context"].cpu(), target=env.node_target,
                mode=MODE_ADD, node=sel["node"], mode_mask=sel["mode_mask"].cpu(),
                add_mask=sel["add_mask"].cpu(), remove_mask=sel["remove_mask"].cpu(),
                log_prob_old=sel["log_prob"], value_old=sel["value"], reward=reward, done=done,
                edge_attr=None)
            if done:
                break
        if len(self.buffer) > ep_start:
            self.buffer.steps[-1].done = True
        return R, t, bool(goal), 0.0

    def play(self, node: int):
        """Greedy episode, one detection at the end. Returns dict with t, goal, he, k."""
        self._set_task(node)
        env = self.env
        env.reset()
        self._episode_start()
        t = 0
        if self._cap >= 1:
            while True:
                with torch.no_grad():
                    sel = self._select_stop(greedy=True, t=t)
                if sel is None or sel["node"] < 0:
                    break
                consumed, _ = env.apply_action(sel["node"])
                if consumed == 0:
                    break
                env.used_edge_budget += 1
                env.update_graph_info()
                t += 1
                if t >= self._cap:
                    break
        env.new_community_structure = env.detection.compute_community(env.graph)
        goal, _ = env.problem.eval_goal(env)
        now = set(env.graph.neighbors(env.node_target))
        k = 1.0 - len(self._intra - now) / len(self._intra) if self._intra else 1.0
        he = float(goal) * max(0.0, 1.0 - t / self._d) if t >= 1 else 0.0
        return {"t": t, "goal": int(goal) if t >= 1 else 0, "he": he, "k": k, "d": self._d}

    def trace(self, node: int, R: int = 1) -> dict:
        """Greedy trajectory to the cap, ignoring STOP, with the detector run R times after
        every edit. Records P(stop), the local-move verdict and k at each step, so any stopping
        rule can be scored on the same edits."""
        self._set_task(node)
        env = self.env
        env.reset()
        self._episode_start()
        steps, t = [], 0
        while self._cap >= 1:
            env_ctx = self._context(t)
            mode_mask, add_mask, rem_mask = self._action_masks()
            with torch.no_grad():
                stop_logit, add_logits, _, _ = self.policy(env.pyg_data.x, env.pyg_data.edge_index, env.node_target, env_ctx)
            valid = ~(add_mask & rem_mask)
            no_edit = bool(mode_mask.all()) or not bool(valid.any())
            if t >= 1:
                now = set(env.graph.neighbors(env.node_target))
                k = 1.0 - len(self._intra - now) / len(self._intra) if self._intra else 1.0
                steps.append({"t": t, "p": float(torch.sigmoid(stop_logit).item()), "lm": int(self._local_move()[1]),
                              "goals": self._detect(R), "k": k})
            if t >= self._cap or no_edit:
                break
            a = int(add_logits.masked_fill(~valid, float("-inf")).argmax().item())
            consumed, _ = env.apply_action(a)
            if consumed == 0:
                break
            env.used_edge_budget += 1
            env.update_graph_info()
            t += 1
        return {"u": int(node), "d": self._d, "steps": steps}

    def validate(self, policy: str = "greedy") -> dict:
        self.policy.eval()
        res = [self.play(n) for n in self.val_nodes]
        self.policy.train()
        he = float(np.mean([r["he"] for r in res]))
        return {"sr": float(np.mean([r["goal"] for r in res])), "hiding_efficiency": he,
                "mean_sim": 0.0, "mean_steps": float(np.mean([r["t"] for r in res])),
                "mean_cost": float(np.mean([r["t"] / r["d"] for r in res])),
                "k": float(np.mean([r["k"] for r in res])), "n": len(res)}

    # ── PPO update ──────────────────────────────────────────────────────────

    def _batched_dists(self, mb):
        batch = mb["batch"]
        b = batch.num_graphs
        neg_inf = float("-inf")
        stop_logit, add_logits, _, value = self.policy.forward_batch(
            batch.x, batch.edge_index, batch.batch, mb["target_index"], mb["context"], num_graphs=b)
        valid = ~(mb["add_mask"] & mb["remove_mask"])
        ld, _ = to_dense_batch(add_logits, batch.batch, fill_value=neg_inf, batch_size=b)
        vd, _ = to_dense_batch(valid.float(), batch.batch, fill_value=0.0, batch_size=b)
        ld = ld.masked_fill(vd < 0.5, neg_inf)
        t_is_zero = mb["context"][:, BASE_CTX] <= 0
        no_edit = ~(vd > 0.5).any(dim=1)
        if self.freeze_actor:
            # binary decision only: [continue, stop]
            sl = stop_logit.reshape(-1)
            lp = torch.stack([torch.nn.functional.logsigmoid(-sl), torch.nn.functional.logsigmoid(sl)], dim=1)
            lp = torch.where(t_is_zero.unsqueeze(1), torch.tensor([0.0, neg_inf], device=lp.device), lp)
            lp = torch.where(no_edit.unsqueeze(1), torch.tensor([neg_inf, 0.0], device=lp.device), lp)
            mb["node"] = (mb["node"] < 0).long()
            return None, Categorical(logits=lp), None, value
        full = self._flat_logits(ld, stop_logit, t_is_zero, no_edit)
        n_max = ld.shape[1]
        mb["node"] = torch.where(mb["node"] < 0, torch.full_like(mb["node"], n_max), mb["node"])
        return None, Categorical(logits=full), None, value
