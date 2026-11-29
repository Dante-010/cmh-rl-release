"""
Consolidated training script — gated dual-actor PPO over a grid of configurations.

Runs the cartesian product of datasets × detection algorithms × seeds ×
mode-orders, sequentially and RESUMABLY: a combination whose run directory
already contains training_results.json is skipped, so the script can be left
running on a server, killed, and relaunched without repeating work.

BUDGET — the default is UNBOUNDED (`--beta none`). Agents are trained to hide a
node in as FEW edits as possible; the budget is a property of the *evaluation*,
imposed by `experiments/test.py --betas`. Only the comparison experiments
against the external baselines (Original / ∇-CMH) run under a fixed
⌊β·2E/N⌋ budget, because that is what makes those numbers commensurable.
Rationale: SR(β) = P(cost(u) ≤ ⌊β·2E/N⌋), so one unbounded agent reproduces the
success rate under ANY budget rule, and `cost(u)` is a far more informative
per-node quantity than a binary success against an arbitrary constant.

Each run saves (under outputs/training/gated_ppo/{dataset}/{alg}/seed_{s}[_{tag}]/):
    best.pth / last.pth          checkpoints (best = highest validation SR)
    training_results.json        full log incl. validation history + random floor
    training_curves.png          diagnostics figure

Pipelines
---------
default        GraphEnvironmentV2 + GatedPPOTrainer — full-graph episodes.
               Right choice up to ~10k nodes.
--local        GraphEnvironmentV3 + LocalGatedPPOTrainer — localized episodes
               (top-K anchor subgraph, subgraph-local detection). Required for
               amz/dblp scale; adds fidelity metrics (agreement, trivially_hidden)
               to the validation log.

Mode order (grid dimension, both trainable as separate runs):
    free           learned ADD/REMOVE gate (the contribution)
    remove_first   forced REMOVE-until-exhausted (the baseline)

Usage
-----
    python experiments/train.py                                     # vote/greedy/seed 0
    python experiments/train.py --datasets vote words --algs greedy louvain --seeds 0 1 2
    python experiments/train.py --mode-orders free remove_first     # + forced baseline
    python experiments/train.py --datasets amz --algs louvain --local --episodes 4000
    python experiments/train.py --datasets vote --algs louvain --local --top-k 10
    nohup python experiments/train.py --datasets vote pow --seeds 0 1 2 3 4 &   # server
"""

import argparse
import itertools
import json
import random
import sys
import time
import traceback
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import torch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.environment.full import GraphEnvironmentV2          # noqa: E402
from src.environment.local import GraphEnvironmentV3          # noqa: E402
from src.agent.gated_ppo_trainer import GatedPPOTrainer              # noqa: E402
from src.agent.local_gated_ppo_trainer import LocalGatedPPOTrainer   # noqa: E402
from src.problems.crisp_hiding_v3 import (                           # noqa: E402
    CrispHidingProblemV3, FixedStepCrispHidingProblemV3)
from src.problems.overlapping_hiding import (  # noqa: E402
    OverlappingHidingProblemV3, TotalOverlappingHidingProblemV3)

# Overlapping detectors put a node in several communities; the crisp goal
# ("the" community containing u) is not well defined there, so the problem class
# has to change with the detector rather than being an independent flag.
OVERLAPPING_ALGS = {"bigclam", "slpa", "demon"}

# The three iterations the thesis narrates (cap5, tab:iteraciones), rebuilt
# inside the current code. `final` is final-agent, the default and untagged.
# The other two change EXACTLY the three things that define them in that table:
# the update rule (A2C), the reward (flat -0.05 step cost) and the max-degree
# normalisation of features 1 and 6; dual-agent also has the gated two-head
# network. Everything else (encoder, features otherwise, horizon, validation,
# checkpoint selection on HE) is shared, so the comparison isolates the
# iterations' design and not the legacy training mechanisms of tab:removed,
# which are deliberately NOT reproduced. INTERNAL_DOCS §38.
ITERATIONS = {
    "final":        dict(arch=None,         algo="ppo", fixed=False, legacy=False, tag=""),
    "single-agent": dict(arch="single",     algo="a2c", fixed=True,  legacy=True,  tag="itsingle"),
    "dual-agent":   dict(arch="gated-dual", algo="a2c", fixed=True,  legacy=True,  tag="itdual"),
}


# ── diagnostics figure ────────────────────────────────────────────────────────

def _ema(values, alpha: float = 0.1) -> np.ndarray:
    out = np.empty(len(values))
    s = values[0]
    for i, v in enumerate(values):
        s = (1 - alpha) * s + alpha * v
        out[i] = s
    return out


def plot_training(log: dict, out_dir: Path, title: str = "") -> None:
    episodes = np.array(log["episodes"], dtype=float)
    tau = log["config"]["tau"]

    panels = [
        ("Reward  R",         log["mean_reward"],      "#1B4F8A", None),
        ("Success Rate & HE", None,                    None,      None),  # custom
        ("Final Similarity",  log["final_similarity"], "#6A0DAD", tau),
        ("ADD fraction",      log["add_ratio"],        "#2E8B57", None),
        ("Critic Loss",       log["value_loss"],       "#C0392B", None),
        ("Entropy  H",        log["entropy"],          "#16A085", None),
        ("Clip fraction",     log["clip_frac"],        "#B8860B", None),
        ("Grad Norm",         log["grad_norm"],        "#884400", None),
    ]

    fig, axes = plt.subplots(2, 4, figsize=(14, 6), constrained_layout=True)
    if title:
        fig.suptitle(title, fontsize=11)

    for ax, (label, data, color, hline) in zip(axes.flat, panels):
        if label == "Success Rate & HE":
            train_sr = np.array(log["train_sr"], dtype=float)
            ax.plot(episodes, train_sr, color="#1B4F8A", alpha=0.25, linewidth=0.6)
            ax.plot(episodes, _ema(train_sr), color="#1B4F8A", linewidth=1.6,
                    label="train (sampled)")
            if log["val"]:
                v_ep = [v["episode"] for v in log["val"]]
                ax.plot(v_ep, [v["sr"] for v in log["val"]], color="#D97706",
                        linewidth=1.6, marker="o", markersize=3.5,
                        label="validation (greedy)")
                if "agreement" in log["val"][0]:
                    ax.plot(v_ep, [v["agreement"] for v in log["val"]],
                            color="#666666", linewidth=1.0, linestyle=":",
                            label="local↔global agreement")
                # SR SATURATES under the unbounded default -- it is a flat 1.0
                # from the first validation onward, so on its own this panel
                # would show nothing. HE is what checkpoint selection actually
                # uses, and it is only readable against the FLOORS: the agent
                # has to beat whichever of random / trivial is higher, and on
                # sparse graphs that is the trivial one.
                if "hiding_efficiency" in log["val"][0]:
                    ax.plot(v_ep, [v["hiding_efficiency"] for v in log["val"]],
                            color="#0F766E", linewidth=1.8, marker="s",
                            markersize=3.5, label="validation HE")
                for key, colour, lbl in (
                        ("random_baseline_val",  "#94A3B8", "HE floor: random"),
                        ("trivial_baseline_val", "#B45309", "HE floor: trivial")):
                    floor = log.get(key) or {}
                    if "hiding_efficiency" in floor:
                        ax.axhline(floor["hiding_efficiency"], color=colour,
                                   linewidth=1.0, linestyle="--", label=lbl)
            ax.set_ylim(-0.02, 1.02)
            ax.legend(fontsize=6, frameon=False, ncol=2)
        else:
            raw = np.array(data, dtype=float)
            ax.plot(episodes, raw, color=color, alpha=0.25, linewidth=0.6)
            ax.plot(episodes, _ema(raw.tolist()), color=color, linewidth=1.6)
            if hline is not None:
                ax.axhline(hline, color="#888888", linewidth=0.8, linestyle="--")
        ax.set_title(label, fontsize=9)
        ax.set_xlabel("Episode", fontsize=8)
        ax.tick_params(labelsize=7)
        ax.grid(True, alpha=0.2)
        for spine in ("top", "right"):
            ax.spines[spine].set_visible(False)

    fig.savefig(out_dir / "training_curves.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


# ── single run ────────────────────────────────────────────────────────────────

def run_one(dataset: str, alg: str, seed: int, mode_order: str, arch: str,
            encoder: str, num_layers: int, hidden: int, args, drop: str = "",
            iteration: str = "final") -> dict:
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)

    it = ITERATIONS[iteration]
    if it["arch"] is not None:
        arch = it["arch"]
    tag_parts = []
    if args.local:
        tag_parts.append("local")
        if args.top_k != 20:
            tag_parts.append(f"topk{args.top_k}")
    # Non-default τ/β get their own run dir — otherwise a hard-regime run
    # (e.g. hard_regime.py at τ=0.3) would silently resume/overwrite the
    # default-cell checkpoint.
    if args.tau != 0.5:
        tag_parts.append(f"tau{args.tau}")
    if args.beta is not None:
        tag_parts.append(f"beta{args.beta}")     # unbounded (the default) gets no tag
    # "dual-forced" IS mode_order="remove_first" — one tag, so --archs and
    # --mode-orders cannot train the same configuration twice.
    if arch == "dual-forced":
        mode_order = "remove_first"
    if getattr(args, "heuristics", None) not in (None, "topk"):
        # 'none'/'goal-check'/'both' name an eval-time schedule that the default
        # run dir does not encode; give them their own so a with/without pair
        # never overwrites itself.
        tag_parts.append(f"heur-{args.heuristics}")
    if mode_order == "remove_first":
        tag_parts.append("remfirst")
    # `single` — ONE actor, ONE critic, no mode gate — is the DEFAULT and the
    # architecture every headline number in the thesis is measured with, so it
    # gets the untagged run dir. `gated-dual` is the ablation variant and is the
    # one that carries a tag. This was the other way round until 2026-09-08;
    # the swap is why `outputs/training/gated_ppo/` and `outputs/evaluation/gated/` were archived and the
    # whole grid re-run (see PROGRESS.md).
    # `single` + remove_first is rejected by the trainer (the single actor has
    # no gate to force), so "remfirst" can only ever mean the gated network
    # under the forced order — no ambiguity in leaving it untagged by arch.
    if it["tag"]:
        tag_parts.append(it["tag"])      # carries the arch too: no "gated" on top
    elif arch == "gated-dual" and mode_order != "remove_first":
        tag_parts.append("gated")
    if encoder != "gatv2":
        tag_parts.append(f"enc-{encoder}")
    if num_layers != 2:
        tag_parts.append(f"L{num_layers}")
    if hidden != 128:
        tag_parts.append(f"h{hidden}")
    # Base-feature ablation: "5" drops feature 5, "3,4" drops the pair. 1-based
    # like the thesis's feature table; tag "drop5" / "drop34" (no hyphen, so the
    # "-seed_" splits in analysis/ keep working).
    drop_idx = tuple(sorted({int(x) - 1 for x in drop.split(",") if x.strip()}))
    if drop_idx:
        tag_parts.append("drop" + "".join(str(i + 1) for i in drop_idx))
    # Overlap only: "one" (escape the targeted community C_i) is the default and
    # keeps the untagged dir; "all" (escape EVERY membership) is a DIFFERENT
    # problem -- different goal predicate and a wider REMOVE support -- so it
    # gets its own dir and can never be pooled with the default by a report.
    overlap_goal = getattr(args, "overlap_goal", "one")
    if overlap_goal == "all" and alg.lower() in OVERLAPPING_ALGS:
        tag_parts.append("ovall")
    # The flat -0.05 reward as a grid option (fig:reward-comparison panel (a)), and
    # a non-default horizon cap. Both change what the run IS, so both get a tag;
    # without the cap tag a `--budget-cap 200` run would resume over (or be skipped
    # in favour of) the default cap-400 run in the same directory. Every run on
    # disk before 2026-10-02 used cap 400 and the normalized reward, so neither
    # tag moves an existing run. The --iterations variants carry their own reward
    # and tag, so --reward is ignored for them.
    fixed_reward = it["fixed"] or (args.reward == "fixed" and iteration == "final")
    if args.reward == "fixed" and iteration == "final":
        tag_parts.append("rwfixed")
    if args.budget_cap != 400:
        tag_parts.append(f"cap{args.budget_cap}")
    # PPO update hyperparameters (2026-10-14, INTERNAL_DOCS §44): the recipe is
    # shared by every canonical run, so a non-default value is a different
    # training regime and gets its own tag. No hyphens (the "-seed_" splits in
    # analysis/ rely on that).
    if args.lr != 3e-4:
        tag_parts.append(f"lr{args.lr:g}")
    if args.k_epochs != 4:
        tag_parts.append(f"ke{args.k_epochs}")
    if args.episodes_per_update != 32:
        tag_parts.append(f"epu{args.episodes_per_update}")
    if args.entropy_coeff != 0.01:
        tag_parts.append(f"ent{args.entropy_coeff:g}")
    if args.mode_prior != "none":
        tag_parts.append("priorbal")
    # Warm start (2026-10-20, experiments/bc_trivial.py): a run that starts from
    # other weights is a different regime. Tag from the file stem, hyphens and
    # dots dropped (the "-seed_" splits in analysis/ rely on that).
    if args.init_from:
        tag_parts.append("init" + "".join(c for c in Path(args.init_from).stem if c.isalnum()))
    run_tag = "-".join(tag_parts)

    graph_path = str(ROOT / "dataset" / "data" / f"{dataset}.gml")
    env_cls = GraphEnvironmentV3 if args.local else GraphEnvironmentV2
    overlapping = alg.lower() in OVERLAPPING_ALGS
    if not overlapping:
        problem = (FixedStepCrispHidingProblemV3() if fixed_reward
                   else CrispHidingProblemV3())
    elif overlap_goal == "all":
        problem = TotalOverlappingHidingProblemV3()
    else:
        problem = OverlappingHidingProblemV3()
    env = env_cls(graph_path=graph_path, community_detection_algorithm=alg,
                  beta=args.beta, tau=args.tau, problem=problem,
                  original_budget=args.original_budget, budget_cap=args.budget_cap,
                  horizon_factor=args.horizon_factor, horizon_min=args.horizon_min,
                  patience=args.patience)
    env.drop_features = drop_idx
    env.legacy_features = it["legacy"]

    # Architecture/PPO hyperparameters come from the trainer signature (their
    # single source of truth) and are recorded in each checkpoint's config.
    # val_fraction is the exception we surface: it scales with graph size (unlike
    # a fixed node count) so the val-SR estimate keeps a comparable CI width
    # across datasets — the whole point of the fraction-based split.
    common = dict(seed=seed, mode_order=mode_order, run_tag=run_tag,
                  eval_goal_check=getattr(args, "goal_check", "log"),
                  arch=arch, encoder=encoder,
                  num_layers=num_layers, hidden_size=hidden,
                  val_fraction=args.val_fraction,
                  val_max_nodes=args.val_max_nodes,
                  minibatch_size=args.minibatch_size,
                  max_batch_edges=args.max_batch_edges,
                  val_every_updates=args.val_every_updates,
                  lr=args.lr, k_epochs=args.k_epochs,
                  mode_prior=args.mode_prior,
                  episodes_per_update=args.episodes_per_update,
                  entropy_coeff=args.entropy_coeff,
                  algo=it["algo"])
    if it["algo"] == "a2c":
        # The legacy A2C (OLD/src/agent/agent.py) took ONE gradient step per
        # EPISODE, so its advantages were normalised within the episode too
        # (a tab:removed mechanism that comes back for free here). Validation
        # stays every 256 episodes, as for PPO (8 updates x 32 episodes).
        common.update(episodes_per_update=1, val_every_updates=256)
    if args.local:
        trainer = LocalGatedPPOTrainer(env, top_k=args.top_k,
                                       global_check=not args.no_global_check,
                                       **common)
    else:
        trainer = GatedPPOTrainer(env, **common)

    if args.init_from:
        # Weights only: the architecture must match (same config), the
        # optimizer starts fresh.
        trainer.policy.load_state_dict(
            torch.load(args.init_from, map_location=trainer.device)["model"])
        print(f"  initialised from {args.init_from}")

    out_dir = Path(trainer.get_log_dir())
    if args.resume and (out_dir / "training_results.json").exists():
        print(f"  [skip] {out_dir} — already trained")
        return {"skipped": True, "dir": str(out_dir)}

    budget_str = f"unbounded (horizon {env.edge_budget})" if args.beta is None else str(env.edge_budget)
    print(f"  budget={budget_str} | train pool {len(trainer.train_nodes)} "
          f"| val {len(trainer.val_nodes)} nodes"
          + (f" | top_k={args.top_k}" if args.local else ""))
    print(f"  arch={arch} encoder={encoder} L={num_layers} hidden={hidden} "
          f"| {trainer.policy.num_parameters():,} parameters")
    if overlapping:
        multi = sum(1 for cs in env.node_communities.values() if len(cs) > 1)
        print(f"  OVERLAPPING ({alg}): {multi}/{len(env.node_communities)} nodes in "
              f">1 community | goal = max over ALL communities containing u "
              f"(strictly harder than crisp)")
    # TWO reference points, both driven through the same code path as the agent.
    # The trivial one matters: cutting every intra-community edge leaves the node
    # a singleton, so it "hides" by construction at a cost of deg_int(u). It is
    # the degenerate strategy a real defender would spot instantly, and on sparse
    # graphs it is a STRONG baseline on HE (vote: 0.27 vs random's 0.21) — the
    # agent has to beat it, not just beat random.
    rnd = trainer.validate(policy="random")
    triv = trainer.validate(policy="trivial")
    print(f"  restricted-random floor: SR={rnd['sr']:.3f} "
          f"HE={rnd.get('hiding_efficiency', float('nan')):.3f} "
          f"cost={rnd.get('mean_cost', float('nan')):.2f} edits")
    print(f"  trivial (cut all intra):  SR={triv['sr']:.3f} "
          f"HE={triv.get('hiding_efficiency', float('nan')):.3f} "
          f"cost={triv.get('mean_cost', float('nan')):.2f} edits")

    t0 = time.time()
    log = trainer.train(args.episodes)
    log["random_baseline_val"] = rnd
    log["trivial_baseline_val"] = triv
    log["wallclock_s"] = time.time() - t0
    trainer._save_log(log)
    plot_training(log, out_dir,
                  title=f"GatedPPO — {dataset}/{alg} τ={args.tau} β={args.beta or '∞'} "
                        f"seed={seed} {run_tag}")

    final = log["val"][-1] if log["val"] else {}
    # Under an unbounded budget SR saturates, so the headline comparison against
    # the restricted-random floor is on EDIT COST (lower is better).
    print(f"  done in {log['wallclock_s']/60:.1f} min | "
          f"val SR={final.get('sr', float('nan')):.3f} "
          f"(random {rnd['sr']:.3f}) | "
          f"cost={final.get('mean_cost', float('nan')):.2f} "
          f"(random {rnd.get('mean_cost', float('nan')):.2f})")
    return {"skipped": False, "dir": str(out_dir),
            "val_sr": final.get("sr"), "random_sr": rnd["sr"],
            "val_cost": final.get("mean_cost"),
            "random_cost": rnd.get("mean_cost")}


# ── main ──────────────────────────────────────────────────────────────────────

def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--datasets",    nargs="+", default=["vote"])
    p.add_argument("--algs",        nargs="+", default=["louvain"])
    p.add_argument("--seeds",       nargs="+", type=int, default=[0])
    p.add_argument("--mode-orders", nargs="+", default=["free"],
                   choices=["free", "remove_first"])
    p.add_argument("--episodes",    type=int, default=8000)
    
    # Held-out validation share of the eligible task pool. Kept as a fraction (not
    # a node count) so the val set — and thus the checkpoint-selection signal —
    # grows with the graph; 0.2 matches the trainer default. Random, un-stratified
    # by design: an unbiased population estimate, with node-difficulty analysis
    # deferred to test time. Same value across the grid so val-SR is comparable
    # between cells.
    p.add_argument("--val-fraction", type=float, default=0.2,
                   help="held-out validation share of the eligible task pool")
    p.add_argument("--val-every-updates", type=int, default=8,
                   help="validate every N PPO updates (default 8 = every 256 "
                        "episodes). On dense graphs one validation pass costs "
                        "minutes, so a short run there can validate less often.")
    p.add_argument("--val-max-nodes", type=int, default=400,
                   help="absolute cap on the validation set. A fraction does not "
                        "scale: validation costs one full episode per node, and "
                        "precision depends on the sample SIZE, not on the share "
                        "of the graph covered (400 nodes => HE to ~±0.03 at any "
                        "graph size). 0 disables the cap.")
    # PPO update batching. The update collates transitions into one PyG Batch
    # of disjoint graphs — memory grows with (minibatch × edges per graph), so
    # --max-batch-edges caps it and shrinks the minibatch automatically on dense
    # graphs. Measured on this machine (RX 7600, 8.5 GB): vote at 32 peaks at
    # 1.15 GB, so ~6 runs fit on the GPU at once; 64 doubles that for no speedup.
    # Architecture axes. --archs is the Single vs Dual comparison; the encoder
    # / depth / width axes are the network-size appendix. Each non-default point
    # gets its own run dir, so one resumable grid covers both experiments.
    p.add_argument("--archs", nargs="+", default=["single"],
                   choices=["gated-dual", "dual-forced", "single"],
                   help="'dual-forced' is the same run as --mode-orders remove_first")
    p.add_argument("--encoders", nargs="+", default=["gatv2"],
                   choices=["gatv2", "gat", "gcn", "sage"])
    p.add_argument("--num-layers", nargs="+", type=int, default=[2])
    p.add_argument("--hidden-sizes", nargs="+", type=int, default=[128])
    p.add_argument("--overlap-goal", choices=("one", "all"), default="one",
                   help="OVERLAPPING detectors only. 'one' (default): hide the "
                        "target from the community the episode targets, C_i. "
                        "'all': hide it from EVERY community it belongs to -- a "
                        "different goal predicate AND a wider REMOVE support "
                        "(the union of its memberships), so it is a different "
                        "problem, trained separately, tagged 'ovall', and scored "
                        "against the trivial_all baseline rather than trivial. "
                        "Under a partition the two coincide.")
    p.add_argument("--drop-features", nargs="+", default=[""],
                   help="base-feature ablation: each value is one run variant, a "
                        "1-based feature or comma-joined group ('5', '3,4'); the "
                        "columns are zeroed in the policy input. Numbered in the "
                        "ENV column order (base.py: 1 degree percentile, "
                        "2 is target, 3 current neighbour, 4 original neighbour, "
                        "5 in target community, 6 common neighbours, 7 Jaccard, "
                        "8 external density), which is NOT the thesis's "
                        "tab:features order; analysis/reports/feature_drop_report.py maps "
                        "it. Default: none.")
    p.add_argument("--iterations", nargs="+", default=["final"],
                   choices=list(ITERATIONS),
                   help="which design iteration to train: 'final' (final-agent, "
                        "default, untagged), or the earlier 'single-agent' / "
                        "'dual-agent' rebuilt in the current code (tags "
                        "'itsingle' / 'itdual'). The two earlier ones override "
                        "--archs.")
    p.add_argument("--reward", choices=["normalized", "fixed"], default="normalized",
                   help="'normalized' (-1/T_max per step, the default and final-agent's) "
                        "or 'fixed' (the legacy flat -0.05, FixedStepCrispHidingProblemV3), "
                        "tag 'rwfixed'. With --budget-cap 200 it re-creates the archived "
                        "fixed-reward grid that fig:reward-comparison (a) compares against.")
    p.add_argument("--minibatch-size", type=int, default=32,
                   help="transitions per gradient step (0 = one step per epoch)")
    p.add_argument("--max-batch-edges", type=int, default=300_000,
                   help="VRAM guard: caps edges per batched update")
    p.add_argument("--lr", type=float, default=3e-4, help="Adam learning rate (tag lr{x})")
    p.add_argument("--k-epochs", type=int, default=4, help="PPO epochs per update (tag ke{k})")
    p.add_argument("--episodes-per-update", type=int, default=32,
                   help="episodes collected per PPO update (tag epu{n})")
    p.add_argument("--entropy-coeff", type=float, default=0.01, help="entropy bonus (tag ent{x})")
    p.add_argument("--init-from", default=None,
                   help="start from this checkpoint's weights (tag init{stem})")
    p.add_argument("--mode-prior", choices=["none", "balanced"], default="none",
                   help="'balanced' offsets REMOVE logits by log(n_add/n_remove) so the "
                        "untrained policy splits evenly between the operations "
                        "(single arch only, tag 'priorbal'; INTERNAL_DOCS §48)")
    p.add_argument("--tau",         type=float, default=0.5)
    p.add_argument("--beta",        default="none",
                   help="edit budget factor. DEFAULT 'none' = UNBOUNDED: the "
                        "agent is trained to hide in as FEW edits as possible "
                        "and the budget is imposed at EVALUATION time instead "
                        "(experiments/test.py --betas). Pass a float to train "
                        "under a fixed ⌊β·2E/N⌋ constraint.")
    # Unbounded-horizon shape. The horizon is NODE-scaled (2·deg(u)) rather than
    # one global constant: a flat cap is the mean-degree budget's mistake one
    # level up. Measured on polblogs, the old flat cap of 50 truncated episodes
    # that would have succeeded — the restricted-random floor's coverage rose
    # from 0.883 to 1.000 once the horizon scaled with the node.
    p.add_argument("--budget-cap",  type=int, default=400,
                   help="ABSOLUTE ceiling on the unbounded horizon (safety net "
                        "for pathological hubs, not the operating horizon)")
    p.add_argument("--horizon-factor", type=float, default=2.0,
                   help="unbounded horizon = ceil(factor × deg(u))")
    p.add_argument("--horizon-min", type=int, default=10,
                   help="floor on the node-scaled horizon")
    p.add_argument("--patience", type=int, default=None,
                   help="TRAINING-only stagnation stop: end the episode after "
                        "this many steps with no similarity improvement. "
                        "Default None = node-scaled (max(15, deg(u))); 0 = off. "
                        "Never applied at evaluation, where truncation would "
                        "corrupt the measured cost.")
    p.add_argument("--original-budget", action="store_true",
                   help="use the original authors' E/N budget (half the true "
                        "mean degree) for comparison; default is 2E/N")
    p.add_argument("--local",       action="store_true",
                   help="localized pipeline (V3 env + top-K anchor subgraphs)")
    # One switch that names a heuristic CONFIGURATION, so every model has a
    # with/without twin and the tables can sit them side by side. Note the
    # asymmetry, which is deliberate and explained in docs/methods/README.md §5:
    # only top-K applies at TRAINING time. The goal-check schedule is an
    # evaluation-time device — env.step() always detects, because a stale
    # reward is not a saving — so "goal-check" here is a no-op for training and
    # is recorded in the checkpoint for test.py to pick up.
    p.add_argument("--heuristics", default=None,
                   choices=["none", "goal-check", "topk", "both"],
                   help="heuristic configuration. 'topk'/'both' imply --local; "
                        "'goal-check'/'both' set the eval-time schedule recorded "
                        "in the checkpoint. Overrides --local when given.")
    # 20, not 5: the anchor count sets the FIDELITY of the local reward.
    # Measured (analysis/diagnostics/topk_impact.py, vote/louvain) — at K=5 the local verdict
    # agrees with global detection only 50% of the time and 40% of episodes are
    # already "hidden" before any edit; at K=20, agreement 0.79 and 16%, for
    # 1.5x the per-node cost. See LocalGatedPPOTrainer for the full table.
    p.add_argument("--top-k",       type=int, default=20,
                   help="anchor count for the --local top-K heuristic (ignored "
                        "without --local); non-default values get their own run "
                        "dir (tag 'topk{K}')")
    p.add_argument("--no-global-check", action="store_true",
                   help="skip global detection during --local validation")
    p.add_argument("--no-resume",   dest="resume", action="store_false",
                   help="retrain even if results already exist")
    args = p.parse_args()
    args.beta = None if str(args.beta).lower() in ("none", "unbounded") else float(args.beta)

    # --heuristics is sugar over the individual switches; resolve it here so the
    # rest of the script keeps seeing exactly one source of truth.
    args.goal_check = "log"
    if args.heuristics is not None:
        args.local = args.heuristics in ("topk", "both")
        args.goal_check = "log" if args.heuristics in ("goal-check", "both") else "1"

    grid = list(itertools.product(args.datasets, args.algs, args.seeds,
                                  args.mode_orders, args.archs, args.encoders,
                                  args.num_layers, args.hidden_sizes,
                                  args.drop_features, args.iterations))
    # --archs dual-forced and --mode-orders remove_first name the same run;
    # collapse the duplicate rather than training it twice.
    seen, uniq = set(), []
    for ds, alg, seed, morder, arch, enc, nl, h, drop, itn in grid:
        if ITERATIONS[itn]["arch"] is not None:
            arch = ITERATIONS[itn]["arch"]
        key = (ds, alg, seed,
               "remove_first" if arch == "dual-forced" else morder,
               arch if arch != "dual-forced" else "gated-dual", enc, nl, h, drop, itn)
        if key not in seen:
            seen.add(key)
            uniq.append((ds, alg, seed, morder, arch, enc, nl, h, drop, itn))
    grid = uniq

    print(f"Training grid: {len(grid)} run(s)")
    results = []
    for i, (ds, alg, seed, morder, arch, enc, nl, h, drop, itn) in enumerate(grid):
        print(f"\n[{i+1}/{len(grid)}] {ds} / {alg} / seed {seed} / {morder}"
              f" / {arch} / {enc} / L{nl} / h{h}"
              f"{' / drop ' + drop if drop else ''}"
              f"{' / local' if args.local else ''}"
              f"{' / ' + itn if itn != 'final' else ''}")
        try:
            results.append(run_one(ds, alg, seed, morder, arch, enc, nl, h, args, drop,
                                   itn))
        except Exception:
            traceback.print_exc()
            results.append({"skipped": False, "error": True,
                            "dir": f"{ds}/{alg}/seed_{seed}/{morder}"})

    print("\n" + "=" * 70)
    for r in results:
        if r.get("error"):
            print(f"  FAILED  {r['dir']}")
        elif r["skipped"]:
            print(f"  skipped {r['dir']}")
        else:
            print(f"  ok      {r['dir']}  val SR {r['val_sr']:.3f} "
                  f"(random {r['random_sr']:.3f})  cost {r['val_cost']:.2f} "
                  f"(random {r['random_cost']:.2f})")
    print("\nAnalyze with: python analysis/reports/training_report.py")


if __name__ == "__main__":
    main()
