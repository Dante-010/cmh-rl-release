"""
Diagnosis ladder — is "agent ≈ random" a model problem or an unoptimizable task?

Implements the five separating tests for one (dataset, alg, tau, beta) cell:

  1. Training-time lift      read training_results.json (val SR vs random floor)
  2. Eval-schedule asymmetry same agent under per-step vs logarithmic goal checks
                             (needs --model; random always gets per-step stops)
  3. One-step greedy ORACLE  at each step try every valid action (ADD pool capped
                             at --max-cands random samples), run detection, keep
                             the sim-minimizing edit. Upper bound for this action
                             space:  oracle ≈ random → no exploitable structure;
                             oracle ≫ random → it's a learning problem.
  4. Noise floor             (a) detection re-run stability on the UNMODIFIED
                             graph; (b) spread of one-step sims across candidate
                             actions (flat spread = reward is detection noise)
  5. Policy autopsy          gate ADD fraction + node-actor entropy vs uniform
                             (needs --model). Random over pools is ~all-ADD, so
                             an all-ADD near-uniform agent learned "random".

All methods run on the SAME target sample (paired comparison). Full-graph (V2)
checkpoints only. Output: printed report + JSON under outputs/analysis/diagnose/.

Usage
-----
    python experiments/diagnose.py                                  # vote/greedy
    python experiments/diagnose.py --dataset vote --alg louvain --tau 0.3 --beta 0.5
    python experiments/diagnose.py --model outputs/training/gated_ppo/vote/greedy/seed_0/best.pth
    python experiments/diagnose.py --targets 30 --max-cands 32      # faster
"""

import argparse
import json
import random
import statistics
import sys
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.environment.base import ADD, REMOVE                    # noqa: E402
from src.environment.full import GraphEnvironmentV2          # noqa: E402
from src.agent.gated_ppo_trainer import GatedPPOTrainer              # noqa: E402
from src.agent.actor_critic.gated_dual_actor_critic import MODE_ADD  # noqa: E402
from src.problems.crisp_hiding_v3 import CrispHidingProblemV3        # noqa: E402

OUT_DIR = ROOT / "outputs" / "analysis" / "diagnose"


# ── shared primitives ─────────────────────────────────────────────────────────

def build_env(dataset: str, alg: str, tau: float, beta: float) -> GraphEnvironmentV2:
    return GraphEnvironmentV2(
        graph_path=str(ROOT / "dataset" / "data" / f"{dataset}.gml"),
        community_detection_algorithm=alg, beta=beta, tau=tau,
        problem=CrispHidingProblemV3(), original_budget=False)


def sample_targets(env, n: int, seed: int) -> list:
    pool = sorted(env.node_community)          # nodes of non-singleton communities
    rng = random.Random(seed)
    return pool if len(pool) <= n else rng.sample(pool, n)


def detect_and_eval(env):
    """Run detection on env.graph's CURRENT state → (goal, sim) via eval_goal."""
    env.new_community_structure = env.detection.compute_community(env.graph)
    return env.problem.eval_goal(env)


def candidate_pools(g, target, inside, outside, max_cands, rng):
    """(rem, add) valid candidates; ADD pool subsampled to max_cands."""
    nbrs = set(g.neighbors(target))
    rem = sorted(nbrs & inside)
    add = sorted(outside - nbrs)
    if max_cands is not None and len(add) > max_cands:
        add = rng.sample(add, max_cands)
    return rem, add


def _apply(g, target, v, is_remove):
    if is_remove:
        g.delete_edges(g.get_eid(target, v))
    else:
        g.add_edge(target, v, weight=1.0)


def _probe_sim(env, target, v, is_remove):
    """sim after one hypothetical edit; graph restored before returning."""
    _apply(env.graph, target, v, is_remove)
    goal, sim = detect_and_eval(env)
    _apply(env.graph, target, v, not is_remove)   # revert
    return goal, sim


def manual_episode(env, target, policy, max_cands, rng):
    """One episode with per-step goal checks, mutating env.graph directly.

    policy: 'random' | 'remove_first' | 'oracle'. Returns a result dict; for
    the oracle it includes the step-1 candidate sims (noise-floor data).
    """
    env.change_target_node(node=target)
    env.reset()
    g = env.graph
    inside, outside = set(env.inside_set), set(env.outside_set)
    first_step_sims, n_add, steps = None, 0, 0

    for step in range(env.edge_budget):
        rem, add = candidate_pools(g, target, inside, outside, max_cands, rng)
        if not rem and not add:
            break

        if policy == "oracle":
            probes = [(v, True) for v in rem] + [(v, False) for v in add]
            sims = [_probe_sim(env, target, v, is_rem)[1] for v, is_rem in probes]
            if step == 0:
                first_step_sims = sims
            v, is_remove = probes[int(np.argmin(sims))]
        elif policy == "remove_first":
            v = rng.choice(rem) if rem else rng.choice(add)
            is_remove = bool(rem)
        else:                                     # uniform over the joint pool
            pool = [(v, True) for v in rem] + [(v, False) for v in add]
            v, is_remove = rng.choice(pool)

        _apply(g, target, v, is_remove)
        (inside if is_remove else outside).discard(v)
        n_add += int(not is_remove)
        steps += 1
        goal, sim = detect_and_eval(env)          # per-step check, stop on success
        if goal:
            return dict(goal=1, sim=sim, steps=steps, add_frac=n_add / steps,
                        first_step_sims=first_step_sims)

    goal, sim = detect_and_eval(env)
    return dict(goal=int(goal), sim=sim, steps=steps,
                add_frac=n_add / steps if steps else float("nan"),
                first_step_sims=first_step_sims)


def sr(results) -> float:
    return float(np.mean([r["goal"] for r in results])) if results else float("nan")


def he(results, degrees) -> float:
    """Hiding efficiency over a set of diagnostic episodes.

    SR headroom is the WRONG triage signal in the regime these agents actually
    train in. Unbounded, SR saturates for everybody — so a cell can look dead
    (oracle - random = +0.02 on vote/louvain) while a real agent still beats the
    random floor comfortably ON COST (measured HE 0.328 vs 0.223, a +0.105 lift).
    Triaging on SR would have thrown that cell away. HE is what checkpoint
    selection uses, so it is what the cell has to be judged on.
    """
    if not results:
        return float("nan")
    per = [max(0.0, 1.0 - r["steps"] / max(1.0, d)) if r["goal"] else 0.0
           for r, d in zip(results, degrees)]
    return float(np.mean(per))


# ── step 1: training lift from existing logs ─────────────────────────────────

def report_training_lift(dataset: str, alg: str) -> list:
    rows = []
    for base in (ROOT / "outputs" / "training" / "gated_ppo",):
        for f in sorted(base.glob(f"{dataset}/{alg}/*/training_results.json")):
            log = json.loads(f.read_text())
            final = log["val"][-1] if log.get("val") else {}
            floor = log.get("random_baseline_val", {}).get("sr")
            rows.append(dict(run=f.parent.name, val_sr=final.get("sr"),
                             random_sr=floor,
                             lift=None if floor is None or final.get("sr") is None
                                  else final["sr"] - floor))
    return rows


# ── step 4a: detection stability on the unmodified graph ─────────────────────

def detection_stability(env, targets, reruns: int) -> dict:
    """Re-run detection on the PRISTINE graph; sim of each target's community
    vs the reference partition. sim ≤ τ with zero edits = pure detector noise."""
    sims, spurious = [], 0
    env.reset()
    for _ in range(reruns):
        struct = env.detection.compute_community(env.graph)   # zero edits applied
        # eval_goal is target-specific → loop targets under this same partition
        for t in targets:
            env.change_target_node(node=t)
            env.new_community_structure = struct
            g, s = env.problem.eval_goal(env)
            sims.append(s)
            spurious += int(g)
    n = len(sims)
    return dict(mean_sim=float(np.mean(sims)),
                min_sim=float(np.min(sims)),
                spurious_success_rate=spurious / n if n else float("nan"),
                reruns=reruns, n_targets=len(targets))


# ── steps 2 & 5: agent under both schedules + policy autopsy ─────────────────

def load_agent(model_path: str, env) -> GatedPPOTrainer:
    ckpt = torch.load(model_path, map_location="cpu")
    cfg = ckpt["config"]
    if cfg.get("local"):
        sys.exit("diagnose.py handles full-graph (V2) checkpoints only")
    trainer = GatedPPOTrainer(env, hidden_size=cfg["hidden_size"],
                              num_layers=cfg["num_layers"], heads=cfg["heads"],
                              mode_order=cfg.get("mode_order", "free"))
    trainer.load_checkpoint(model_path)
    trainer.policy.eval()
    return trainer


def agent_episode(trainer, env, target, schedule):
    """Greedy episode. schedule: 1 (per-step stop) or 'log' (test.py behavior).
    Also records gate/entropy stats (step 5) from every decision."""
    env.goal_check = schedule
    env.change_target_node(node=target)
    env.reset()
    modes, ent_ratios, done, steps = [], [], False, 0

    while not done and steps < env.max_steps:
        with torch.no_grad():
            mode_mask, add_mask, rem_mask = trainer._action_masks()
            if bool(mode_mask.all()):
                break
            data = env.pyg_data
            ml, al, rl, _ = trainer.policy(data.x, data.edge_index,
                                           env.node_target, env.episode_context)
            mode_dist, branches = trainer._dists(ml, al, rl,
                                                 mode_mask, add_mask, rem_mask)
        mode = int(mode_dist.probs.argmax())
        node = int(branches[mode].probs.argmax())
        n_valid = int((~(add_mask if mode == MODE_ADD else rem_mask)).sum())
        modes.append(mode)
        if n_valid > 1:   # entropy / log(n_valid) — 1.0 means uniform-over-valid
            ent_ratios.append(float(branches[mode].entropy()) / np.log(n_valid))
        _, done = env.act(node)
        steps += 1

    goal, sim = detect_and_eval(env)   # final ground-truth check (as test.py)
    return dict(goal=int(goal), sim=sim, steps=steps,
                add_frac=float(np.mean([m == MODE_ADD for m in modes]))
                         if modes else float("nan"),
                entropy_ratio=float(np.mean(ent_ratios)) if ent_ratios else float("nan"))


# ── main ──────────────────────────────────────────────────────────────────────

def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--dataset", default="vote")
    p.add_argument("--alg", default="greedy")
    p.add_argument("--tau", type=float, default=0.5)
    # "none" = the UNBOUNDED, node-scaled horizon the agents are actually
    # trained under; a float imposes the budgeted regime used for the external
    # comparisons. The two give different verdicts — see he().
    p.add_argument("--beta", default="1.0",
                   help='budget factor, or "none" for the unbounded regime '
                        "(node-scaled horizon) that training actually uses")
    p.add_argument("--targets", type=int, default=50)
    p.add_argument("--oracle-targets", type=int, default=None,
                   help="oracle sample size (default: same as --targets)")
    p.add_argument("--max-cands", type=int, default=48,
                   help="ADD-pool subsample per step (oracle cost control)")
    p.add_argument("--stability-reruns", type=int, default=5)
    p.add_argument("--model", default=None, help="checkpoint for steps 2 & 5")
    p.add_argument("--seed", type=int, default=0)
    args = p.parse_args()

    random.seed(args.seed)
    np.random.seed(args.seed)
    torch.manual_seed(args.seed)
    rng = random.Random(args.seed)

    args.beta = (None if str(args.beta).lower() in ("none", "unbounded")
                 else float(args.beta))
    env = build_env(args.dataset, args.alg, args.tau, args.beta)
    targets = sample_targets(env, args.targets, args.seed)
    budget = env.edge_budget
    intra = {t: len(set(env.node_community[t]) & set(env.original_graph.neighbors(t)))
             for t in targets}
    feasible = [t for t in targets if intra[t] <= budget]
    cell = f"{args.dataset}/{args.alg} τ={args.tau} β={args.beta} (budget {budget})"
    print(f"\nDiagnosing {cell} — {len(targets)} targets "
          f"({len(feasible)} REMOVE-feasible)\n")
    report = dict(cell=cell, dataset=args.dataset, alg=args.alg, tau=args.tau,
                  beta=args.beta, budget=budget, n_targets=len(targets),
                  seed=args.seed)

    # 1 ─ training lift
    print("── Step 1: training-time lift (existing logs) " + "─" * 25)
    lifts = report_training_lift(args.dataset, args.alg)
    if lifts:
        for r in lifts:
            print(f"  {r['run']:<28} val SR {r['val_sr']:.3f}  "
                  f"random {r['random_sr']:.3f}  lift {r['lift']:+.3f}")
    else:
        print("  no training_results.json found — run experiments/train.py first")
    report["training_lift"] = lifts

    # 4a ─ detection stability
    print("\n── Step 4a: detection stability (zero edits) " + "─" * 26)
    stab = detection_stability(env, targets[:20], args.stability_reruns)
    print(f"  mean sim to reference community {stab['mean_sim']:.3f} "
          f"(min {stab['min_sim']:.3f})")
    print(f"  spurious success rate (hidden with NO edits): "
          f"{stab['spurious_success_rate']:.3f}")
    report["detection_stability"] = stab

    # 3+4b ─ random / remove-first / oracle on the same targets
    print("\n── Steps 3-4: baselines & one-step greedy oracle " + "─" * 22)
    n_oracle = args.oracle_targets or args.targets
    results = {}
    degs = {}
    for policy, tset in (("random", targets), ("remove_first", targets),
                         ("oracle", targets[:n_oracle])):
        results[policy] = [manual_episode(env, t, policy, args.max_cands, rng)
                           for t in tset]
        r = results[policy]
        degs[policy] = [env.original_graph.degree(t) for t in tset]
        feas_sr = sr([x for x, t in zip(r, tset) if t in set(feasible)])
        print(f"  {policy:<13} SR {sr(r):.3f}  HE {he(r, degs[policy]):.3f}  "
              f"(feasible-only SR {feas_sr:.3f}, "
              f"mean steps {np.mean([x['steps'] for x in r]):.1f})")
    headroom = sr(results["oracle"]) - sr(results["random"])
    he_headroom = (he(results["oracle"], degs["oracle"])
                   - he(results["random"], degs["random"]))
    print(f"  → headroom  SR {headroom:+.3f}   HE {he_headroom:+.3f}")
    if args.beta is None:
        print("    NOTE the greedy oracle is a ceiling for SR but NOT for HE: it "
              "minimises\n    SIMILARITY at each step, which is myopic about the "
              "NUMBER of steps.\n    Measured on vote/louvain a trained agent "
              "reached HE 0.328 against the\n    oracle's 0.250 — so read HE "
              "headroom as a floor, never as a ceiling.")

    fss = [x["first_step_sims"] for x in results["oracle"] if x["first_step_sims"]]
    if fss:
        one_step_succ = float(np.mean([np.mean(np.array(s) <= args.tau) for s in fss]))
        gap = float(np.mean([np.median(s) - np.min(s) for s in fss]))
        spread = float(np.mean([statistics.pstdev(s) for s in fss if len(s) > 1]))
        print(f"  step-1 candidates: {one_step_succ:.3f} succeed immediately | "
              f"sim spread σ {spread:.3f} | best-vs-median gap {gap:.3f}")
        report["one_step"] = dict(immediate_success_frac=one_step_succ,
                                  sim_spread=spread, best_vs_median_gap=gap)
    report["baselines"] = {k: dict(sr=sr(v), he=he(v, degs[k]),
                                   mean_steps=float(np.mean([x["steps"] for x in v])))
                           for k, v in results.items()}
    report["headroom"] = headroom
    report["he_headroom"] = he_headroom

    # 2+5 ─ agent under both schedules + autopsy
    if args.model:
        print("\n── Steps 2 & 5: agent schedules + policy autopsy " + "─" * 22)
        trainer = load_agent(args.model, env)
        agent = {}
        for sched, label in ((1, "per-step stop"), ("log", "log schedule (test.py)")):
            eps = [agent_episode(trainer, env, t, sched) for t in targets]
            agent[str(sched)] = eps
            print(f"  agent [{label:<22}] SR {sr(eps):.3f}  "
                  f"mean steps {np.mean([x['steps'] for x in eps]):.1f}")
        eps = agent["1"]
        add_frac = float(np.nanmean([x["add_frac"] for x in eps]))
        ent = float(np.nanmean([x["entropy_ratio"] for x in eps]))
        print(f"  gate ADD fraction {add_frac:.3f} | node entropy / uniform {ent:.3f}"
              f"  (≈1.0 + high ADD = learned 'random')")
        report["agent"] = dict(
            sr_per_step=sr(agent["1"]), sr_log=sr(agent["log"]),
            schedule_gap=sr(agent["1"]) - sr(agent["log"]),
            gate_add_fraction=add_frac, node_entropy_ratio=ent,
            model=args.model)
    else:
        print("\n  (pass --model <ckpt> for steps 2 & 5: schedule gap + policy autopsy)")

    # verdict heuristics
    print("\n── Reading " + "─" * 60)
    if stab["spurious_success_rate"] > 0.1:
        print("  ! detector alone hides targets with zero edits — task partly ill-posed here")
    if args.beta is not None and sr(results["random"]) > 0.6:
        print("  ! random floor > 0.6 — little SR headroom at this budget; either lower "
              "τ/β\n    (hard_regime.py) or judge the cell unbounded, on HE")
    # Under the unbounded regime the verdict is HE's, not SR's: SR saturates for
    # every policy there, so an SR verdict would condemn cells that are perfectly
    # learnable on cost.
    if args.beta is None:
        # Unbounded: the oracle is not a ceiling (see above), so the cell is
        # judged on whether the ACTIONS are distinguishable at all. If the best
        # first move and the median first move barely differ, there is nothing
        # for a policy to learn; if they differ a lot, there is.
        gap = report.get("one_step", {}).get("best_vs_median_gap", float("nan"))
        floor_he = max(he(results["random"], degs["random"]),
                       he(results["remove_first"], degs["remove_first"]))
        print(f"  → floor to beat: HE {floor_he:.3f} "
              f"(max of random and remove-first)")
        if gap == gap and gap < 0.1:
            print(f"  → best vs median first move differ by only {gap:.3f} in "
                  "similarity: the\n    actions are nearly interchangeable here — "
                  "change the cell, not the model")
        else:
            print(f"  → best vs median first move differ by {gap:.3f} in similarity: "
                  "the choice\n    matters, so there is signal to learn")
    elif headroom < 0.1:
        print(f"  → oracle ≈ random on SR ({headroom:+.3f}): little exploitable "
              "structure at this\n    budget; change the cell, not the model "
              "(see experiments/hard_regime.py)")
        print("    Before discarding it, re-run with --beta none: SR saturates "
              "unbounded, so an\n    SR verdict says nothing about the regime "
              "these agents actually train in.")
    else:
        print(f"  → oracle beats random by {headroom:+.3f} on SR: headroom exists "
              "— a learning\n    problem (reward noise / credit assignment before capacity)")
    if args.model and report["agent"]["schedule_gap"] > 0.05:
        print("  ! per-step ≫ log schedule: eval asymmetry is costing the agent —")
        print("    re-test with experiments/test.py --goal-check 1")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUT_DIR / f"{args.dataset}_{args.alg}_tau{args.tau}_beta{args.beta}.json"
    out.write_text(json.dumps(report, indent=2))
    print(f"\nSaved → {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
