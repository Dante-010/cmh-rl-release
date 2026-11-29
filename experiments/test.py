"""
Consolidated evaluation script — trained checkpoints over a grid of
datasets × detection algorithms × τ × β, resumably.

Model discovery: pass checkpoint paths with --models, or omit to auto-discover
every outputs/training/gated_ppo/**/best.pth. Each checkpoint carries its own config
(architecture, mode_order, local pipeline), so the right env/trainer is
reconstructed automatically. Evaluating a model on a dataset or detection
algorithm it was NOT trained on is allowed — that IS the transferability
experiment; the result path encodes both the model identity and the
evaluation environment.

Evaluation protocol (deliberately different from the legacy NodeHiding runner):
every episode draws a FRESH uniform random target node (and its community).
The legacy runner fixed one community per preferred-size pass and overwrote
all but the last pass when saving; results produced here are cleaner and
self-consistent with how the gated agents are trained and validated.

Output (same JSON schema the plot/analysis scripts consume):
    outputs/evaluation/gated/{model_id}/{dataset}/{alg}/node_hiding/tau_{τ}/beta_{β}/
        evaluation_node_hiding.json
    { "Agent": {goal, nmi, time, steps, target_node, community_len,
                degree, intra_degree},   # hardness covariates for stratified SR
      "Random": {...}                     # with --random-baseline
      "env":   {dataset, detection_alg, tau, beta, edge_budget, model, ...} }

A combination whose output JSON already exists is skipped (--no-resume to force).

Usage
-----
    python experiments/test.py                                  # all discovered models
    python experiments/test.py --models outputs/training/gated_ppo/vote/greedy/seed_0/best.pth
    python experiments/test.py --datasets vote pow --algs greedy louvain \\
        --taus 0.3 0.5 0.8 --betas 0.5 1 2 --eval-steps 300     # τ×β sweep grid
    python experiments/test.py --random-baseline
    python experiments/test.py --models outputs/training/gated_ppo/vote/louvain/seed_0_local/best.pth \\
        --top-k 10                                                # override trained top-K
    python experiments/test.py --goal-check final               # goal-check impact (full-graph models)
    # Sweeping either heuristic across values: analysis/diagnostics/topk_impact.py / goal_check_impact.py
    nohup python experiments/test.py --eval-steps 500 &         # server
"""

import argparse
import itertools
import json
import random
import sys
import time
import traceback
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.environment.full import GraphEnvironmentV2          # noqa: E402
from src.environment.local import GraphEnvironmentV3          # noqa: E402
from src.agent.gated_ppo_trainer import GatedPPOTrainer              # noqa: E402
from src.agent.local_gated_ppo_trainer import LocalGatedPPOTrainer   # noqa: E402
from src.environment.base import ADD, REMOVE                    # noqa: E402
from src.problems.crisp_hiding_v3 import CrispHidingProblemV3        # noqa: E402
from src.problems.overlapping_hiding import (  # noqa: E402
    OverlappingHidingProblemV3, TotalOverlappingHidingProblemV3)

OVERLAPPING_ALGS = {"bigclam", "slpa", "demon"}

TEST_ROOT = ROOT / "outputs" / "evaluation" / "gated"


# ── model bookkeeping ─────────────────────────────────────────────────────────

def discover_models() -> list:
    return sorted(str(p) for p in (ROOT / "outputs" / "training" / "gated_ppo").glob("**/best.pth"))


def model_id(path: str) -> str:
    """outputs/training/gated_ppo/vote/greedy/seed_0_remfirst/best.pth → vote-greedy-seed_0_remfirst"""
    parts = Path(path).parts
    try:
        i = parts.index("gated_ppo")
        return "-".join(parts[i + 1:-1])
    except ValueError:
        return Path(path).stem


def build_trainer(ckpt_path: str, dataset: str, alg: str, tau: float, beta: float,
                   top_k: int = None, goal_check=None, force_local: bool = False,
                   overlap_goal: str = None):
    """top_k: override the checkpoint's trained top-K anchor count (--local
    models only) — lets test.py re-evaluate a fixed policy under a different
    anchor budget without retraining (the top-K impact study).
    goal_check: override env.goal_check (full-graph models only; --local
    models run their own per-step local detection, see LocalGatedPPOTrainer).
    force_local: run a full-graph checkpoint through the subgraph pipeline. The
    weights do not depend on the environment, so this is the same policy; used
    by analysis/diagnostics/topk_impact.py to probe the heuristic on graphs nobody trained
    a --local model for."""
    ckpt = torch.load(ckpt_path, map_location="cpu")
    cfg = dict(ckpt["config"])
    if force_local:
        cfg["local"] = True
    graph_path = str(ROOT / "dataset" / "data" / f"{dataset}.gml")

    env_cls = GraphEnvironmentV3 if cfg.get("local") else GraphEnvironmentV2
    # The problem class follows the DETECTOR: a crisp goal is not well defined
    # when the target sits in several communities at once.
    #
    # Under overlap there are TWO problems (see src/problems/overlapping_hiding.py):
    # escape the targeted community C_i ("one", the default) or escape every
    # membership ("all"). Which one a cell measures is a property of the CELL,
    # not of the checkpoint, so it can be asked of any policy -- including one
    # trained under the other goal, or under a crisp detector, which is exactly
    # what sec:overlapping-transfer does. Default: the goal the checkpoint was
    # trained on, so an unflagged re-run reproduces itself.
    if alg.lower() not in OVERLAPPING_ALGS:
        problem = CrispHidingProblemV3()
    else:
        goal = overlap_goal or cfg.get("overlap_goal", "one")
        problem = (TotalOverlappingHidingProblemV3() if goal == "all"
                   else OverlappingHidingProblemV3())
    env = env_cls(graph_path=graph_path, community_detection_algorithm=alg,
                  beta=beta, tau=tau, problem=problem,
                  original_budget=cfg.get("original_budget", False),
                  budget_cap=cfg.get("budget_cap", 400),
                  horizon_factor=cfg.get("horizon_factor", 2.0),
                  horizon_min=cfg.get("horizon_min", 10),
                  patience=cfg.get("patience"))
    env.drop_features = tuple(cfg.get("drop_features", ()))
    env.legacy_features = bool(cfg.get("legacy_features", False))
    if goal_check is not None and not cfg.get("local"):
        env.goal_check = goal_check

    common = dict(hidden_size=cfg["hidden_size"], num_layers=cfg["num_layers"],
                  heads=cfg["heads"], mode_order=cfg.get("mode_order", "free"),
                  arch=cfg.get("arch", "gated-dual"),
                  encoder=cfg.get("encoder", "gatv2"),
                  mode_prior=cfg.get("mode_prior", "none"))
    if cfg.get("local"):
        trainer = LocalGatedPPOTrainer(env, top_k=top_k or cfg.get("top_k", 20), **common)
    else:
        trainer = GatedPPOTrainer(env, **common)
    trainer.load_checkpoint(ckpt_path)
    trainer._config.update(cfg)   # keep training-time metadata (e.g. objective)
    trainer._config["top_k"] = trainer.top_k if cfg.get("local") else None
    trainer._config["goal_check"] = str(env.goal_check) if not cfg.get("local") else None

    print("\n" + "="*50)
    print(f"--- Model & Environment Data ---")
    print(f"Checkpoint:  {ckpt_path}")
    print(f"Trainer:     {trainer.__class__.__name__}")
    print(f"Environment: {env.__class__.__name__}")
    print(f"Config/Architecture/Parameters:")

    for key, value in trainer._config.items():
        print(f"  {key}: {value}")
        
    print("="*50 + "\n")

    return trainer, env


# ── episode runners ───────────────────────────────────────────────────────────

def eval_agent_episode(trainer, env, model_path: str, full_budget: bool = False):
    """One greedy episode; returns (goal, nmi, seconds, steps).

    full_budget: run the agent to the budget cap (ignoring its own goal-check
    stop) and score with a single end-of-episode goal check, mirroring the
    random baseline exactly — isolates policy quality from stopping-rule luck.
    """
    t0 = time.time()
    new_graph = trainer.test(model_path, full_budget=full_budget)
    env.new_community_structure = env.detection.compute_community(new_graph)
    dt = time.time() - t0
    goal, _ = env.problem.eval_goal(env)
    nmi = env.calculate_nmi()
    return goal, nmi, dt, env.used_edge_budget


def eval_random_episode(env, full_budget: bool = False, trivial: bool = False):
    """One baseline episode on the FULL graph (V2 semantics).

    trivial=False  restricted random — uniform over the AGENT's own action space
                   (ADD only outside C_i, REMOVE only inside). A genuinely
                   informed random, not a uniform one.
    trivial=True   the DEGENERATE strategy: cut every edge to the community and
                   nothing else. It hides by construction (a node with no
                   intra-community edges left is its own singleton, so the
                   similarity to the old community is 0) at a cost of exactly
                   deg_int(u). Included because "did it hide?" alone cannot tell
                   a good policy from this one — only the COST can, which is the
                   argument for HE. Measured: on vote it beats restricted random
                   on HE (0.27 vs 0.21); on polblogs it loses badly (0.17 vs
                   0.32), because there the intra-community edges ARE the node.
    """
    t0 = time.time()
    env.reset() if not isinstance(env, GraphEnvironmentV3) else None
    if isinstance(env, GraphEnvironmentV3):
        # random baseline needs no policy/subgraph: operate on a full-graph copy
        g = env.full_graph.copy()
        target = env.node_target_global
        inside = set(env.community_target_global) - {target}
        outside = set(range(g.vcount())) - set(env.community_target_global)
        steps = 0
        for _ in range(env.max_steps):
            nbrs = set(g.neighbors(target))
            rem = list(nbrs & inside)
            add = list(outside - nbrs)
            pool = rem if trivial else rem + add
            if not pool:
                break
            v = pool[0] if trivial else random.choice(pool)
            if v in inside:
                g.delete_edges(g.get_eid(target, v))
                inside.discard(v)
            else:
                g.add_edge(target, v, weight=1.0)
                outside.discard(v)
            steps += 1
            # Same stopping rule as on V2 (2026-10-17; it used to spray the whole
            # horizon): a GLOBAL detection after every edit, stop at the first
            # success. --full-budget keeps the old behaviour.
            if not full_budget:
                env.new_community_structure = env.detection.compute_community(g)
                env.node_target = env.node_target_global
                env.community_target = list(env.community_target_global)
                if env.problem.eval_goal(env)[0]:
                    break
        env.new_community_structure = env.detection.compute_community(g)
        env.node_target = env.node_target_global
        env.community_target = list(env.community_target_global)
        goal, _ = env.problem.eval_goal(env)
        nmi = env.calculate_nmi()
        return goal, nmi, time.time() - t0, steps

    # Restricted random: ADD only outside C_i, REMOVE only inside C_i — exactly
    # the agent's action space. Driven through env.act() so it obeys the SAME
    # goal-check schedule and the same stopping rule as the agent; scoring it
    # with per-step checks (env.step) while the agent runs on a log schedule
    # hands the baseline a free advantage.
    done, steps = False, 0
    while (full_budget or not done) and steps < env.max_steps:
        if trivial:
            acts = sorted(env.possible_actions[REMOVE])
            if not acts:
                break
            choice = acts[0][1]
        else:
            acts = list(env.possible_actions[ADD] | env.possible_actions[REMOVE])
            if not acts:
                break
            choice = random.choice(acts)[1]
        _, done = env.act(choice)
        steps += 1
    env.new_community_structure = env.detection.compute_community(env.graph)
    goal, _ = env.problem.eval_goal(env)
    nmi = env.calculate_nmi()
    return int(goal), nmi, time.time() - t0, steps


# ── one (model, dataset, alg, tau, beta) cell ─────────────────────────────────

def run_cell(ckpt_path: str, dataset: str, alg: str, tau: float, beta: float,
             args) -> str:
    mid = model_id(ckpt_path)
    out_dir = ((ROOT / args.out_root if args.out_root else TEST_ROOT) / mid / dataset / alg / "node_hiding"
               / f"tau_{tau}" / f"beta_{beta if beta is not None else 'none'}")
    if args.top_k is not None:
        out_dir = out_dir / f"topk_{args.top_k}"
    if str(args.goal_check) != "log":
        out_dir = out_dir / f"gc_{args.goal_check}"
    if args.full_budget:
        out_dir = out_dir / "full_budget"
    # The overlapping GOAL is a property of the cell, not of the checkpoint, so
    # a cell measured under the total goal must never land on top of one
    # measured under the default. Only the non-default gets a subdir, so every
    # existing path keeps its meaning.
    if getattr(args, "overlap_goal", None) == "all" and alg.lower() in OVERLAPPING_ALGS:
        out_dir = out_dir / "goal_all"
    out_file = out_dir / "evaluation_node_hiding.json"
    if args.resume and out_file.exists():
        # Resuming on existence alone silently mixes runs: a cell left behind by
        # a 25-episode smoke test sits in the same path a 150-episode pass would
        # write, gets skipped, and is then POOLED with the full cells by every
        # analysis script — a different sample size, averaged as if it were the
        # same measurement. Skip only when the stored run matches what is being
        # asked for; otherwise re-run and say why.
        try:
            prev = json.loads(out_file.read_text()).get("env", {})
        except Exception:
            prev = {}
        same = (prev.get("eval_steps") == args.eval_steps
                and prev.get("seed") == args.seed)
        if same:
            return "skipped"
        print(f"    re-running: on disk eval_steps={prev.get('eval_steps')} "
              f"seed={prev.get('seed')}, requested {args.eval_steps}/{args.seed}")

    sched = args.goal_check
    if not getattr(args, "goal_check_explicit", True):
        cfg = torch.load(ckpt_path, map_location="cpu").get("config", {})
        sched = cfg.get("eval_goal_check", args.goal_check)
    goal_check = sched if sched in ("log", "final") else int(sched)
    trainer, env = build_trainer(ckpt_path, dataset, alg, tau, beta,
                                 overlap_goal=getattr(args, "overlap_goal", None),
                                 top_k=args.top_k, goal_check=goal_check)
    eligible = sorted(env.node_community)
    rng = random.Random(args.seed)
    # The restricted-random baseline draws its ACTIONS from the GLOBAL `random`
    # module (see eval_random_episode / GatedPPOTrainer._play_episode), which
    # this script used to leave unseeded: the target sequence was reproducible
    # but the baseline's rollout was not, so two runs of the same command
    # returned different floors. Seed it per cell, so the whole evaluation —
    # agent, random and trivial — is a function of (--seed, cell).
    random.seed(args.seed)

    methods = (["Agent"] + (["Random"] if args.random_baseline else [])
               + (["Trivial"] if args.trivial_baseline else []))
    # target_node / degree / intra_degree / community_len are per-episode hardness
    # covariates: analysis can stratify SR by them (e.g. feasibility =
    # intra_degree <= edge_budget) or correlate failures with node structure.
    log = {m: {"goal": [], "nmi": [], "time": [], "steps": [],
               "target_node": [], "community_len": [],
               "degree": [], "intra_degree": []} for m in methods}

    def record(method, node, goal, nmi, dt, steps):
        log[method]["goal"].append(int(goal))
        log[method]["nmi"].append(float(nmi))
        log[method]["time"].append(dt)
        log[method]["steps"].append(int(steps))
        log[method]["target_node"].append(int(node))
        log[method]["community_len"].append(len(env.node_community[node]))
        log[method]["degree"].append(env.original_graph.degree(node))
        log[method]["intra_degree"].append(trainer._intra_deg[node])

    progress_every = max(1, args.eval_steps // 10)
    for ep in range(args.eval_steps):
        node = rng.choice(eligible)
        env.change_target_node(node=node)
        record("Agent", node,
               *eval_agent_episode(trainer, env, ckpt_path,
                                   full_budget=args.full_budget))

        if args.random_baseline:
            env.change_target_node(node=node)
            record("Random", node, *eval_random_episode(env, full_budget=args.full_budget))

        if args.trivial_baseline:
            env.change_target_node(node=node)
            record("Trivial", node, *eval_random_episode(env, full_budget=args.full_budget,
                                                         trivial=True))

        if (ep + 1) % progress_every == 0 or ep + 1 == args.eval_steps:
            sr_so_far = np.mean(log["Agent"]["goal"])
            print(f"\r    episode {ep+1}/{args.eval_steps} "
                  f"(SR so far {sr_so_far:.3f})", end="", flush=True)
    print()

    log["env"] = {
        "dataset": dataset, "detection_alg": alg, "tau": tau, "beta": beta,
        "edge_budget": env.edge_budget, "max_steps": env.max_steps,
        "model": mid, "model_path": ckpt_path,
        "nn_type": "PPO", "agent_type": trainer.method_label,
        "eval_steps": args.eval_steps, "seed": args.seed,
        "top_k": trainer._config.get("top_k"),
        "goal_check": trainer._config.get("goal_check"),
        "full_budget": args.full_budget,
    }
    out_dir.mkdir(parents=True, exist_ok=True)
    with open(out_file, "w") as f:
        json.dump(log, f, indent=2)

    sr = float(np.mean(log["Agent"]["goal"]))
    extra = (f" | random {np.mean(log['Random']['goal']):.3f}"
             if args.random_baseline else "")
    extra += (f" | trivial {np.mean(log['Trivial']['goal']):.3f}"
              if args.trivial_baseline else "")
    print(f"    SR {sr:.3f} | NMI {np.mean(log['Agent']['nmi']):.3f}{extra}"
          f" → {out_file.relative_to(ROOT)}")
    return "ok"


# ── main ──────────────────────────────────────────────────────────────────────

def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--models",   nargs="+", default=None,
                   help="checkpoint paths; default: all outputs/training/gated_ppo/**/best.pth")
    p.add_argument("--datasets", nargs="+", default=None,
                   help="eval datasets; default: each model's training dataset")
    p.add_argument("--algs",     nargs="+", default=None,
                   help="eval detection algs; default: each model's training alg")
    p.add_argument("--taus",     nargs="+", type=float, default=[0.5])
    p.add_argument("--betas",    nargs="+", default=["1.0"],
                   help='budget factors. A float imposes ⌊β·2E/N⌋ — use this for '
                        'the COMPARISON experiments against the external '
                        'baselines. "none" evaluates with an unbounded budget '
                        '(results land under beta_none/), which is what the '
                        'cost-to-hide analysis uses.')
    p.add_argument("--top-k",    type=int, default=None,
                   help="override the checkpoint's trained top-K anchor count "
                        "(--local models only); default: use the trained value. "
                        "Results land under a topk_{K} subdir when set.")
    p.add_argument("--heuristics", default=None,
                   choices=["none", "goal-check", "topk", "both"],
                   help="evaluate under a named heuristic configuration: "
                        "'none'/'topk' force per-step goal checks (exact cost), "
                        "'goal-check'/'both' use the logarithmic schedule. "
                        "Overrides --goal-check. Without it, each checkpoint's "
                        "own recorded eval_goal_check is used.")
    p.add_argument("--goal-check", default=None,
                   help='override the eval-time goal-check schedule for '
                        'full-graph models: "log" (default), "final", or an '
                        'integer k (every k steps). Non-default values land '
                        'under a gc_{schedule} subdir.')
    p.add_argument("--eval-steps", type=int, default=100)
    p.add_argument("--seed",     type=int, default=42)
    p.add_argument("--random-baseline", action="store_true",
                   help="restricted random over the agent's own action space")
    p.add_argument("--trivial-baseline", action="store_true",
                   help="the degenerate 'cut every intra-community edge' "
                        "strategy: hides by construction at cost deg_int(u). "
                        "The reference a useful policy must beat on COST.")
    p.add_argument("--overlap-goal", choices=("one", "all"), default=None,
                   help="OVERLAPPING detectors only: which goal this EVALUATION "
                        "scores. 'one' = escape the community the episode "
                        "targets; 'all' = escape every membership. Default: the "
                        "goal the checkpoint was trained on, so an unflagged "
                        "re-run reproduces itself. Passing 'all' explicitly is "
                        "how a policy trained under another goal (or under a "
                        "crisp detector) is asked the total question; those "
                        "cells land under a goal_all/ subdir.")
    p.add_argument("--full-budget", action=argparse.BooleanOptionalAction,
                   default=False,
                   help="spend the whole budget instead of stopping at the "
                        "first detected success. DEFAULT is off: agents are "
                        "trained (unbounded budget, step cost) to hide in as "
                        "few edits as possible, so the matching evaluation lets "
                        "them stop. The random baseline obeys the same rule, so "
                        "the two are symmetric either way. Results land under "
                        "full_budget/ when set.")
    p.add_argument("--no-resume", dest="resume", action="store_false")
    p.add_argument("--out-root", default=None,
                   help="results root instead of outputs/evaluation/gated, for experiments no "
                        "analysis generator may pool yet (e.g. outputs/evaluation/heldout_detector)")
    args = p.parse_args()
    args.betas = [None if str(b).lower() in ("none", "unbounded") else float(b)
                  for b in args.betas]
    if args.heuristics is not None:
        args.goal_check = "log" if args.heuristics in ("goal-check", "both") else "1"
    # Remember whether the schedule was chosen HERE. If it was not, each
    # checkpoint's own recorded eval_goal_check wins, so a model trained under
    # --heuristics none is evaluated the way it was registered instead of
    # silently picking up the default log schedule.
    args.goal_check_explicit = args.goal_check is not None
    if args.goal_check is None:
        args.goal_check = "log"

    models = args.models or discover_models()
    if not models:
        sys.exit("No checkpoints found under outputs/training/gated_ppo/. Train first.")

    cells = []
    for m in models:
        # default eval env = the model's own training env (from its path)
        parts = Path(m).parts
        i = parts.index("gated_ppo") if "gated_ppo" in parts else None
        train_ds = parts[i + 1] if i is not None else None
        train_alg = parts[i + 2] if i is not None else None
        for ds, alg, tau, beta in itertools.product(
                args.datasets or [train_ds], args.algs or [train_alg],
                args.taus, args.betas):
            if ds and alg:
                cells.append((m, ds, alg, tau, beta))

    print(f"Evaluation grid: {len(cells)} cell(s), {args.eval_steps} episodes each")
    counts = {"ok": 0, "skipped": 0, "failed": 0}
    for i, (m, ds, alg, tau, beta) in enumerate(cells):
        print(f"[{i+1}/{len(cells)}] {model_id(m)} → {ds}/{alg} τ={tau} β={beta}")
        try:
            counts[run_cell(m, ds, alg, tau, beta, args)] += 1
        except Exception:
            traceback.print_exc()
            counts["failed"] += 1

    print(f"\ndone: {counts}")
    print("Analyze with: python analysis/reports/testing_report.py")


if __name__ == "__main__":
    main()
