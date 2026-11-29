"""
Do the two "specialist" actors actually specialise?

The intuition behind a dual-actor policy is that one head becomes an ADD expert
and the other a REMOVE expert. The measured architecture ablation says the split
buys nothing (gated-dual − single = +0.0002 HE, t = 0.03, n = 16 paired cells).
This script says WHY, constructively, on a trained checkpoint — no retraining.

Two questions, in order:

1. **Are the heads redundant?** `actor_add` and `actor_remove` read the SAME node
   embeddings h and the same target embedding. If they have converged to nearly
   the same scoring function, no specialisation happened at all.

2. **Could one head do the job of two?** This is the sharper question, because
   two heads with disjoint supports do not need to agree — the ADD head only
   ever scores nodes OUTSIDE the target community and the REMOVE head only ones
   INSIDE it, so they are free to differ and nothing punishes them for it.
   The claim that the split is unnecessary is a claim about REPRESENTABILITY:
   because the candidate sets are disjoint AND "is in the target community" is
   an input node feature, one scoring function restricted to each set can
   reproduce both heads. We test that by DISTILLING: fit a single ActorNetwork
   of the same shape to match both heads' outputs on cached states, and report
   the rank correlation WITHIN each candidate set — which is all a softmax over
   that set can see.

A high within-set Spearman for the distilled single head is a constructive proof
that the second head adds no expressible behaviour, which is stronger than the
negative result from the ablation: the ablation shows the split does not help,
this shows it CANNOT.

Usage
-----
    python analysis/diagnostics/head_redundancy.py --model outputs/training/gated_ppo/vote/greedy/seed_0/best.pth
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import argparse
import json
import random

import numpy as np
import torch
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parents[2]

from src.environment.full import GraphEnvironmentV2          # noqa: E402
from src.problems.crisp_hiding_v3 import CrispHidingProblemV3        # noqa: E402
from src.agent.gated_ppo_trainer import GatedPPOTrainer              # noqa: E402
from src.agent.actor_critic.actor import ActorNetwork                # noqa: E402

OUT = ROOT / "outputs" / "analysis"


def collect_states(trainer, n_states: int, seed: int):
    """Roll the trained policy greedily and cache (h, target, masks) per step."""
    env, rng = trainer.env, random.Random(seed)
    cache = []
    while len(cache) < n_states:
        env.change_target_node(node=rng.choice(trainer.val_nodes))
        env.reset()
        for _ in range(env.max_steps):
            _, add_mask, rem_mask = trainer._action_masks()
            if bool(add_mask.all()) and bool(rem_mask.all()):
                break
            data = env.pyg_data
            with torch.no_grad():
                h = trainer.policy.encoder(data.x, data.edge_index, None)
            cache.append({"h": h, "target": env.node_target,
                          "add_mask": add_mask.cpu(), "rem_mask": rem_mask.cpu()})
            with torch.no_grad():
                sel = trainer._select(greedy=True)
            if sel is None or len(cache) >= n_states:
                break
            _, _, done, _, _ = env.step(sel["node"])
            if done:
                break
    return cache


def within_set_rho(a: torch.Tensor, b: torch.Tensor, mask: torch.Tensor):
    """Spearman between two score vectors on the CANDIDATES only (mask=True is
    forbidden). A softmax over a candidate set sees only the ordering inside it."""
    idx = (~mask).nonzero(as_tuple=True)[0]
    if idx.numel() < 3:
        return None
    r = spearmanr(a.cpu()[idx].numpy(), b.cpu()[idx].numpy()).statistic
    return None if np.isnan(r) else float(r)


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--model", required=True)
    p.add_argument("--dataset", default=None, help="default: the checkpoint's own")
    p.add_argument("--alg", default=None)
    p.add_argument("--tau", type=float, default=0.5)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--n-untrained", type=int, default=5,
                   help="random inits to average the untrained control over; "
                        "one draw is uninformative (see the control comment)")
    p.add_argument("--n-states", type=int, default=400)
    p.add_argument("--distill-steps", type=int, default=3000)
    args = p.parse_args()

    parts = Path(args.model).parts
    i = parts.index("gated_ppo")
    ds = args.dataset or parts[i + 1]
    alg = args.alg or parts[i + 2]

    env = GraphEnvironmentV2(graph_path=str(ROOT / "dataset" / "data" / f"{ds}.gml"),
                             community_detection_algorithm=alg, beta=None, tau=args.tau,
                             problem=CrispHidingProblemV3(), original_budget=False)
    # `random.Random(seed)` was already used for state sampling, but every
    # ActorNetwork built below draws its INIT from torch's global RNG, which was
    # never seeded. That made the untrained control a single arbitrary draw:
    # measured, the same checkpoint gave -0.089/+0.036 on one run and
    # +0.704/-0.274 on the next. Same class of bug as train_generalist.py's.
    torch.manual_seed(args.seed)
    np.random.seed(args.seed)
    trainer = GatedPPOTrainer(env, hidden_size=128, num_layers=2, heads=4, seed=args.seed)
    trainer.load_checkpoint(args.model)
    if trainer.single:
        sys.exit("This checkpoint is the SINGLE architecture — it has one head already.")

    print(f"collecting {args.n_states} states from {ds}/{alg} …")
    cache = collect_states(trainer, args.n_states, args.seed)
    pol = trainer.policy

    # ── Q1: are the two heads already the same function? ─────────────────────
    rho_all, rho_add, rho_rem = [], [], []
    for c in cache:
        h, t = c["h"], c["target"]
        with torch.no_grad():
            a = pol.actor_add(h, t).cpu()
            r = pol.actor_remove(h, t).cpu()
        keep = torch.isfinite(a) & torch.isfinite(r)
        if keep.sum() > 3:
            v = spearmanr(a[keep].numpy(), r[keep].numpy()).statistic
            if not np.isnan(v):
                rho_all.append(float(v))
        v = within_set_rho(a, r, c["add_mask"])
        if v is not None:
            rho_add.append(v)
        v = within_set_rho(a, r, c["rem_mask"])
        if v is not None:
            rho_rem.append(v)

    # ── Q2: can ONE head of the same shape reproduce both? ───────────────────
    device = cache[0]["h"].device
    student = ActorNetwork(hidden_size=pol.actor_add.lin_node.in_features,
                           dropout=0.0).to(device)
    opt = torch.optim.Adam(student.parameters(), lr=1e-3)
    rng = random.Random(args.seed)
    for step in range(args.distill_steps):
        c = rng.choice(cache)
        h, t = c["h"], c["target"]
        with torch.no_grad():
            a = pol.actor_add(h, t)
            r = pol.actor_remove(h, t)
        s = student(h, t)
        # Fit each head only where that head's candidates live — that is the
        # whole requirement: a single function that RESTRICTS correctly on each
        # of the two disjoint supports.
        loss = 0.0
        for tgt, mask in ((a, c["add_mask"]), (r, c["rem_mask"])):
            idx = (~mask).nonzero(as_tuple=True)[0].to(device)
            if idx.numel() >= 2:
                # centre both: a softmax is invariant to an additive constant,
                # so only the SHAPE within the set has to be matched.
                loss = loss + torch.nn.functional.mse_loss(
                    s[idx] - s[idx].mean(), tgt[idx] - tgt[idx].mean())
        if torch.is_tensor(loss):
            opt.zero_grad(); loss.backward(); opt.step()

    # ── Controls. Without these the distillation number means nothing. ───────
    # (a) an UNTRAINED student of the same shape: if it already scored ~0.98 the
    #     agreement would be an artefact of the architecture, not learning.
    # (b) a student distilled onto two INDEPENDENT random target functions on the
    #     same supports: if one head could fit any two unrelated functions, the
    #     fit to the real pair would say nothing about the pair being related.
    # ONE untrained network is one draw from a distribution, and its correlation
    # with a trained head is essentially arbitrary in [-1, 1] — measured across
    # checkpoints it ranged -0.98 to +0.90, which is not a control, it is noise.
    # Average over several inits and report the spread, so the control states
    # what it is meant to state: an untrained head of this shape does not
    # reliably reproduce the trained ones.
    cu_add_runs, cu_rem_runs = [], []
    for init in range(args.n_untrained):
        torch.manual_seed(args.seed + 1000 + init)
        ctrl_untrained = ActorNetwork(
            hidden_size=pol.actor_add.lin_node.in_features, dropout=0.0).to(device)
        ca, cr = [], []
        for c in cache:
            h, t = c["h"], c["target"]
            with torch.no_grad():
                a, r = pol.actor_add(h, t), pol.actor_remove(h, t)
                s = ctrl_untrained(h, t)
            v = within_set_rho(s, a, c["add_mask"])
            if v is not None:
                ca.append(v)
            v = within_set_rho(s, r, c["rem_mask"])
            if v is not None:
                cr.append(v)
        if ca:
            cu_add_runs.append(float(np.mean(ca)))
        if cr:
            cu_rem_runs.append(float(np.mean(cr)))
    cu_add, cu_rem = cu_add_runs, cu_rem_runs

    rnd = {i: (torch.randn_like(pol.actor_add(c["h"], c["target"])),
               torch.randn_like(pol.actor_add(c["h"], c["target"])))
           for i, c in enumerate(cache)}
    ctrl = ActorNetwork(hidden_size=pol.actor_add.lin_node.in_features,
                        dropout=0.0).to(device)
    opt_c = torch.optim.Adam(ctrl.parameters(), lr=1e-3)
    rng = random.Random(args.seed)
    for _ in range(args.distill_steps):
        i = rng.randrange(len(cache))
        c = cache[i]
        s = ctrl(c["h"], c["target"])
        loss = 0.0
        for tgt, mask in zip(rnd[i], (c["add_mask"], c["rem_mask"])):
            idx = (~mask).nonzero(as_tuple=True)[0].to(device)
            if idx.numel() >= 2:
                loss = loss + torch.nn.functional.mse_loss(
                    s[idx] - s[idx].mean(), tgt[idx] - tgt[idx].mean())
        if torch.is_tensor(loss):
            opt_c.zero_grad(); loss.backward(); opt_c.step()
    cr_add, cr_rem = [], []
    for i, c in enumerate(cache):
        with torch.no_grad():
            s = ctrl(c["h"], c["target"])
        v = within_set_rho(s, rnd[i][0], c["add_mask"])
        if v is not None:
            cr_add.append(v)
        v = within_set_rho(s, rnd[i][1], c["rem_mask"])
        if v is not None:
            cr_rem.append(v)

    d_add, d_rem = [], []
    for c in cache:
        h, t = c["h"], c["target"]
        with torch.no_grad():
            a = pol.actor_add(h, t)
            r = pol.actor_remove(h, t)
            s = student(h, t)
        v = within_set_rho(s, a, c["add_mask"])
        if v is not None:
            d_add.append(v)
        v = within_set_rho(s, r, c["rem_mask"])
        if v is not None:
            d_rem.append(v)

    res = {
        "model": args.model, "dataset": ds, "alg": alg, "n_states": len(cache),
        "heads_rho_all_nodes": float(np.mean(rho_all)),
        "heads_rho_within_add_set": float(np.mean(rho_add)),
        "heads_rho_within_remove_set": float(np.mean(rho_rem)),
        "distilled_rho_vs_add_head": float(np.mean(d_add)),
        "distilled_rho_vs_remove_head": float(np.mean(d_rem)),
        "n_add_sets": len(d_add), "n_remove_sets": len(d_rem),
        # Mean over n_untrained random inits, plus the spread and the worst
        # |rho| any single init reached — a control has to report how far a
        # LUCKY draw can get, not just the average.
        "control_untrained_vs_add": float(np.mean(cu_add)),
        "control_untrained_vs_remove": float(np.mean(cu_rem)),
        "control_untrained_sd_add": float(np.std(cu_add, ddof=1)) if len(cu_add) > 1 else 0.0,
        "control_untrained_sd_remove": float(np.std(cu_rem, ddof=1)) if len(cu_rem) > 1 else 0.0,
        "control_untrained_max_abs_add": float(np.max(np.abs(cu_add))) if cu_add else float("nan"),
        "control_untrained_max_abs_remove": float(np.max(np.abs(cu_rem))) if cu_rem else float("nan"),
        "control_untrained_n_inits": len(cu_add),
        "control_random_targets_a": float(np.mean(cr_add)),
        "control_random_targets_b": float(np.mean(cr_rem)),
    }
    OUT.mkdir(parents=True, exist_ok=True)
    tag = f"{ds}_{alg}_" + Path(args.model).parent.name
    (OUT / f"head_redundancy_{tag}.json").write_text(json.dumps(res, indent=2))

    print(f"\n=== {ds}/{alg} · {len(cache)} states")
    print("Q1 do the two heads already agree?  (Spearman between them)")
    print(f"   over all nodes                  {res['heads_rho_all_nodes']:+.3f}")
    print(f"   within the ADD candidate set    {res['heads_rho_within_add_set']:+.3f}")
    print(f"   within the REMOVE candidate set {res['heads_rho_within_remove_set']:+.3f}")
    print("Q2 can ONE head of the same shape reproduce BOTH?  (distilled student)")
    print(f"   student vs ADD head, on ADD set       {res['distilled_rho_vs_add_head']:.3f}"
          f"  ({res['n_add_sets']} sets)")
    print(f"   student vs REMOVE head, on REMOVE set {res['distilled_rho_vs_remove_head']:.3f}"
          f"  ({res['n_remove_sets']} sets)")
    print("controls (both must be far from the distilled numbers above)")
    print(f"   UNTRAINED student vs the two heads   "
          f"{res['control_untrained_vs_add']:+.3f} ± {res['control_untrained_sd_add']:.3f}"
          f" / {res['control_untrained_vs_remove']:+.3f} ± {res['control_untrained_sd_remove']:.3f}"
          f"   (mean over {res['control_untrained_n_inits']} inits; "
          f"worst |rho| {res['control_untrained_max_abs_add']:.3f} / "
          f"{res['control_untrained_max_abs_remove']:.3f})")
    print(f"   student distilled onto RANDOM pairs  "
          f"{res['control_random_targets_a']:+.3f} / {res['control_random_targets_b']:+.3f}")
    print(f"  → {OUT / f'head_redundancy_{tag}.json'}")


if __name__ == "__main__":
    main()
