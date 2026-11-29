"""
Can final-agent's network represent the trivial strategy? (fb-75 sanity check)

Why this script exists
----------------------
On fb-75/Louvain the PPO agent ties the trivial baseline and stays ~95 % ADD.
Two explanations fit: the network cannot express "cut an internal edge"
there, or it can and PPO never gets there (≈40 REMOVE vs ≈5000 ADD
candidates, so an untrained policy almost never samples a removal, and
Louvain's noise flattens the reward). This script separates them with
behaviour cloning: a fresh network with the fb-75 checkpoint's architecture
is trained, with no RL and no detection, to put its probability on REMOVE
candidates along trivial rollouts. The trivial's ORDER among internal edges
is an arbitrary hash order, so the target is the operation, not the edge:

    loss = -log Σ_{v ∈ REMOVE candidates} π(v | s)

If the cloned greedy policy then hides like the trivial under the normal
test.py protocol, the architecture is not the limit.

States come from training targets only (the 100 test targets of the
fb-75 cell, test.py seed 42, are excluded), each rolled out with the trivial's
own removals for up to `--steps` edits, features updated after each one.

Output: `outputs/training/bc_check/fb-75-louvain-bc.pth` (outside outputs/training/gated_ppo, so no
generator discovers it; test.py names it by its stem). Evaluate with
    python experiments/test.py --models outputs/training/bc_check/fb-75-louvain-bc.pth \
        --datasets fb-75 --algs louvain --betas none 1.0 --goal-check 1 \
        --random-baseline --trivial-baseline --eval-steps 100 --out-root outputs/evaluation/bc_check

Usage
-----
    python experiments/bc_trivial.py [--targets 300] [--steps 20] [--epochs 3]
"""

import argparse
import json
import random
import sys
import time
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).parent))

from test import build_trainer                      # noqa: E402
from src.environment.base import REMOVE        # noqa: E402

CKPT = ROOT / "outputs" / "training" / "gated_ppo" / "fb-75" / "louvain" / "seed_0" / "best.pth"
TEST_JSON = (ROOT / "outputs" / "evaluation" / "gated" / "fb-75-louvain-seed_0" / "fb-75" / "louvain"
             / "node_hiding" / "tau_0.5" / "beta_none" / "gc_1" / "evaluation_node_hiding.json")
OUT = ROOT / "outputs" / "training" / "bc_check" / "fb-75-louvain-bc.pth"


def remove_mass(trainer, env):
    """(loss, P(REMOVE)) on the current state, with gradient."""
    _, add_mask, rem_mask = trainer._action_masks()
    data = env.pyg_data
    _, logits, _, _ = trainer.policy(data.x, data.edge_index, env.node_target,
                                     env.episode_context)
    valid = ~(add_mask & rem_mask)
    lv = logits.masked_fill(~valid, float("-inf"))
    lr = logits.masked_fill(rem_mask, float("-inf"))   # rem_mask True = NOT a remove candidate
    log_p = torch.logsumexp(lr, 0) - torch.logsumexp(lv, 0)
    return -log_p, float(log_p.exp())


def rollout_states(trainer, env, node, steps):
    """Yield after each state of a trivial rollout (the caller trains on it)."""
    trainer._set_task(node)
    env.reset()
    for _ in range(steps):
        rem = sorted(env.possible_actions[REMOVE])
        if not rem:
            return
        yield
        env.apply_action(rem[0][1])
        env.update_graph_info()


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--targets", type=int, default=300)
    p.add_argument("--steps", type=int, default=20)
    p.add_argument("--epochs", type=int, default=3)
    p.add_argument("--lr", type=float, default=3e-4)
    p.add_argument("--seed", type=int, default=0)
    args = p.parse_args()

    random.seed(args.seed)
    np.random.seed(args.seed)
    torch.manual_seed(args.seed)
    trainer, env = build_trainer(str(CKPT), "fb-75", "louvain", 0.5, None)
    cfg = torch.load(CKPT, map_location="cpu")["config"]
    # Fresh weights: the question is whether the ARCHITECTURE can express it.
    for m in trainer.policy.modules():
        if hasattr(m, "reset_parameters") and m is not trainer.policy:
            m.reset_parameters()
    trainer.policy.train()
    opt = torch.optim.Adam(trainer.policy.parameters(), lr=args.lr)

    test_targets = set(json.loads(TEST_JSON.read_text())["Agent"]["target_node"])
    pool = sorted(n for n in env.node_community if n not in test_targets)
    rng = random.Random(args.seed)
    train = rng.sample(pool, args.targets)
    held = rng.sample([n for n in pool if n not in set(train)], 50)

    def held_out():
        trainer.policy.eval()
        ps = []
        with torch.no_grad():
            for n in held:
                for _ in rollout_states(trainer, env, n, 3):
                    ps.append(remove_mass(trainer, env)[1])
        trainer.policy.train()
        return float(np.mean(ps))

    log = {"held_out_p_remove": [held_out()], "args": vars(args)}
    print(f"untrained: held-out P(REMOVE) {log['held_out_p_remove'][0]:.4f}", flush=True)
    t0 = time.time()
    for ep in range(args.epochs):
        rng.shuffle(train)
        losses = []
        for i, n in enumerate(train):
            for _ in rollout_states(trainer, env, n, args.steps):
                loss, _ = remove_mass(trainer, env)
                opt.zero_grad()
                loss.backward()
                torch.nn.utils.clip_grad_norm_(trainer.policy.parameters(), 1.0)
                opt.step()
                losses.append(float(loss))
            if (i + 1) % 50 == 0:
                print(f"  epoch {ep} target {i+1}/{len(train)} loss "
                      f"{np.mean(losses[-200:]):.4f} ({time.time()-t0:.0f}s)", flush=True)
        log["held_out_p_remove"].append(held_out())
        print(f"epoch {ep}: held-out P(REMOVE) {log['held_out_p_remove'][-1]:.4f}", flush=True)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    torch.save({"model": trainer.policy.state_dict(), "config": cfg,
                "val_stats": None, "episode": None, "bc_log": log}, OUT)
    (OUT.with_suffix(".json")).write_text(json.dumps(log, indent=2))
    print(f"→ {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
