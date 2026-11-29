"""
External baselines — Original DRL agent, ∇-CMH, ∇-CMH-projected — run on OUR
protocol so the numbers sit in the same table as ours.

What this script is for
-----------------------
The comparison against published work has two halves, and they answer different
questions:

  * SUCCESS RATE / NMI  → take the numbers the authors PUBLISH. Their repository
    reproduces their paper, but we could not reproduce it ourselves: neither by
    training the DRL agent from scratch nor by loading the checkpoint shipped in
    the repository. The published table is the only self-consistent artefact, so
    that is what the thesis quotes.
  * WALL-CLOCK TIME     → must be measured on ONE machine, so every method is
    re-run locally, here. Absolute quality of the re-run baselines may be below
    what the authors obtained; the thesis says so explicitly.

Both halves need this runner: the first as a sanity check on the gap, the second
as the actual measurement.

Two corrections applied to the vendored code (`external_agents/extsrc/`)
------------------------------------------------------------------------
1. **Budget.** The published environment computes ``|E| // |V|`` — half the true
   undirected mean degree, floored. Everything here runs at the intended
   ``2|E|/|V|``. Set ``EXTSRC_ORIGINAL_BUDGET=1`` to reproduce their convention.
2. **Graph loading.** Their loader reads ``.txt`` edge lists and relabels nodes
   by sorted original id; ours reads ``.gml``. Same graph, different labelling
   (edge-set Jaccard 0.006 on vote), so "node 42" meant two different nodes.
   ``extsrc``'s ``import_graph`` now accepts ``.gml`` through exactly our loader,
   and both stacks are verified to produce identical edge sets.

Protocol
--------
Targets come from OUR environment with OUR sampling (`random.Random(seed)` over
the eligible pool), so passing the same `--seed` and `--eval-steps` as
`experiments/test.py` gives an EPISODE-PAIRED comparison. Success is scored with
OUR `eval_goal` on the graph the external method returns, so the criterion is
identical for every method in the table.

Output — same schema and same root as experiments/test.py, so
analysis/reports/testing_report.py and analysis/reports/statistical_testing.py pick it up with
no changes:

    outputs/evaluation/gated/external-{method}/{ds}/{alg}/node_hiding/tau_{τ}/beta_{β}/
        evaluation_node_hiding.json

Usage
-----
    python experiments/external.py --datasets kar words vote --eval-steps 100
    python experiments/external.py --methods drl-agent --datasets vote --betas 1
    python experiments/external.py --methods nabla-cmh nabla-cmh-proj --taus 0.5

Caveats
-------
* ∇-CMH hyperparameters are tabulated per (dataset, τ, β) in
  `extsrc/methods/nabla_cmh/config.py` — broadly only for τ=0.5. Cells without an
  entry are skipped with a warning rather than run on wrong hyperparameters.
* The DRL agent's shipped checkpoint was trained on words/greedy; running it
  elsewhere is a transfer measurement, which is exactly what the thesis reports.
* Detection is limited to greedy / louvain / walktrap (leiden, scd, locale and
  dgcluster need dependencies that are not vendored).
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

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "external_agents"))

from src.environment.full import GraphEnvironmentV2          # noqa: E402
from src.problems.crisp_hiding_v3 import CrispHidingProblemV3        # noqa: E402
from src.agent.gated_ppo_trainer import GatedPPOTrainer              # noqa: E402

TEST_ROOT = ROOT / "outputs" / "evaluation" / "gated"

METHODS = ("drl-agent", "nabla-cmh", "nabla-cmh-proj")

# our detector name → the vendored enum member
ALG_TO_EXT = {"greedy": "GRE", "louvain": "LOUV", "walktrap": "WALK"}
DATASET_TO_EXT = {"kar": "KAR", "words": "WORDS", "vote": "VOTE",
                  "pow": "POW", "fb-75": "FB_75"}

DRL_CHECKPOINT = (ROOT / "external_agents" / "extsrc" / "methods"
                  / "drl_agent" / "models"
                  / "steps-10000_words-gre_eps-0_model.pth")


# ── external environment ──────────────────────────────────────────────────────

def _beta_key(beta: float):
    """∇-CMH's hyperparameter table is keyed 'betaFactor_1' / 'betaFactor_0.5',
    i.e. ints stay ints. Passing 1.0 raises KeyError, so normalise here."""
    return int(beta) if float(beta).is_integer() else float(beta)


def build_ext_env(dataset: str, alg: str, tau: float, beta: float):
    from extsrc.graph_environment.env import GraphEnvironment as ExtEnv
    if dataset not in DATASET_TO_EXT:
        raise ValueError(f"{dataset!r} has no entry in the vendored dataset enum; "
                         f"known: {sorted(DATASET_TO_EXT)}")
    if alg not in ALG_TO_EXT:
        raise ValueError(f"{alg!r} is not vendored; known: {sorted(ALG_TO_EXT)}")
    return ExtEnv(
        graph_name=DATASET_TO_EXT[dataset],
        community_detection_algs=[ALG_TO_EXT[alg]],
        target_node=0,
        budget_multiplier=_beta_key(beta),
        similarity_threshold=tau,
        graph_path=str(ROOT / "dataset" / "data" / f"{dataset}.gml"),
    )


# ── one episode per method; each returns the modified igraph ──────────────────

def run_drl(ext_env, node: int, _args):
    from extsrc.methods.drl_agent.agent import Agent
    ext_env.change_target_node(target_node=node)
    agent = Agent(env=ext_env)
    agent.test(lr=7e-4, gamma=0.95, lambda_metric=0.1, alpha_metric=0.7,
               epsilon_prob=0, model_path=str(DRL_CHECKPOINT))
    return getattr(agent, "graph", None) or ext_env.original_graph


def run_nabla(ext_env, node: int, _args, projected: bool = False):
    if projected:
        from extsrc.methods.nabla_cmh_projection.nabla_cmh_proj import nablaCMH_proj as Cls
    else:
        from extsrc.methods.nabla_cmh.nabla_cmh import nablaCMH as Cls
    ext_env.change_target_node(target_node=node)
    method = Cls(env=ext_env, target_node=node, budget=ext_env.budget)
    out = method.community_membership_hiding()
    return out[0] if isinstance(out, tuple) else out


def _nabla_has_hyperparams(dataset: str, tau: float, beta: float) -> bool:
    from extsrc.methods.nabla_cmh.config import HYPERPARAMETERS
    try:
        HYPERPARAMETERS[dataset]["training_greedy"][f"tau_{tau}"][f"betaFactor_{_beta_key(beta)}"]
        return True
    except KeyError:
        return False


RUNNERS = {
    "drl-agent":       lambda e, n, a: run_drl(e, n, a),
    "nabla-cmh":       lambda e, n, a: run_nabla(e, n, a, projected=False),
    "nabla-cmh-proj":  lambda e, n, a: run_nabla(e, n, a, projected=True),
}


# ── one (method, dataset, alg, tau, beta) cell ────────────────────────────────

def run_cell(method: str, dataset: str, alg: str, tau: float, beta: float,
             args) -> str:
    mid = f"external-{method}"
    out_dir = (TEST_ROOT / mid / dataset / alg / "node_hiding"
               / f"tau_{tau}" / f"beta_{beta}")
    out_file = out_dir / "evaluation_node_hiding.json"
    if args.resume and out_file.exists():
        return "skipped"

    # OUR env: owns the task pool, the hardness covariates and — crucially —
    # eval_goal, so every method in the table is scored by the same criterion.
    graph_path = str(ROOT / "dataset" / "data" / f"{dataset}.gml")
    env = GraphEnvironmentV2(graph_path=graph_path,
                             community_detection_algorithm=alg,
                             beta=beta, tau=tau, problem=CrispHidingProblemV3(),
                             original_budget=False)
    intra = GatedPPOTrainer(env, seed=args.seed)._intra_deg

    ext_env = build_ext_env(dataset, alg, tau, beta)
    # The vendored env rounds its budget as int(int(2E/N)·β), +1 when that is
    # <= 2, while ours is floor(β·2E/N). Same corrected 2E/N factor, different
    # rounding: they disagreed by one edit at β=2 on every graph and at β=1 on
    # pow, and the warning this used to print was ignored for a whole grid.
    # Every method reads `env.budget` (set once at construction), so impose ours.
    if ext_env.budget != env.edge_budget:
        print(f"    budget: external rounding gave {ext_env.budget}, "
              f"using ours ({env.edge_budget} = floor(beta*2E/N))")
        ext_env.budget = env.edge_budget

    eligible = sorted(env.node_community)
    rng = random.Random(args.seed)            # identical stream to experiments/test.py
    log = {method: {"goal": [], "nmi": [], "time": [], "steps": [],
                    "target_node": [], "community_len": [],
                    "degree": [], "intra_degree": []}}

    # ∇-CMH only ships hyperparameters for a few (dataset, τ, β) cells; running
    # outside them would silently use the wrong ones, so refuse instead.
    if method.startswith("nabla") and not _nabla_has_hyperparams(dataset, tau, beta):
        print(f"    ! no ∇-CMH hyperparameters for {dataset} τ={tau} β={beta} — skipped")
        return "skipped"

    n_err = 0
    for ep in range(args.eval_steps):
        node = rng.choice(eligible)
        env.change_target_node(node=node)
        env.reset()
        t0 = time.time()
        try:
            new_graph = RUNNERS[method](ext_env, node, args)
        except Exception as exc:
            n_err += 1
            if n_err <= 3:
                print(f"    ! episode {ep} failed ({type(exc).__name__}: {exc})")
            if n_err > 0.5 * args.eval_steps:
                raise RuntimeError(f"{method} failed on >50% of episodes") from exc
            continue
        dt = time.time() - t0

        env.new_community_structure = env.detection.compute_community(new_graph)
        goal, _ = env.problem.eval_goal(env)
        steps = abs(new_graph.ecount() - env.original_graph.ecount())

        m = log[method]
        m["goal"].append(int(goal))
        m["nmi"].append(float(env.calculate_nmi()))
        m["time"].append(dt)
        m["steps"].append(int(steps))
        m["target_node"].append(int(node))
        m["community_len"].append(len(env.node_community[node]))
        m["degree"].append(env.original_graph.degree(node))
        m["intra_degree"].append(intra[node])

        if (ep + 1) % max(1, args.eval_steps // 10) == 0:
            print(f"\r    episode {ep+1}/{args.eval_steps} "
                  f"(SR {np.mean(m['goal']):.3f})", end="", flush=True)
    print()

    if not log[method]["goal"]:
        return "failed"

    log["env"] = {
        "dataset": dataset, "detection_alg": alg, "tau": tau, "beta": beta,
        "edge_budget": env.edge_budget, "max_steps": env.max_steps,
        "model": mid, "model_path": str(DRL_CHECKPOINT) if method == "drl-agent" else None,
        "nn_type": "external", "agent_type": method,
        "eval_steps": args.eval_steps, "seed": args.seed,
        "episodes_failed": n_err,
        "budget_convention": "2E/N",
        "note": "re-run locally on this thesis' protocol; see experiments/external.py",
    }
    out_dir.mkdir(parents=True, exist_ok=True)
    with open(out_file, "w") as f:
        json.dump(log, f, indent=2)

    m = log[method]
    print(f"    SR {np.mean(m['goal']):.3f} | NMI {np.mean(m['nmi']):.3f} "
          f"| {np.mean(m['time'])*1000:.0f} ms/ep → {out_file.relative_to(ROOT)}")
    return "ok"


# ── main ──────────────────────────────────────────────────────────────────────

def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--methods",  nargs="+", default=list(METHODS), choices=METHODS)
    p.add_argument("--datasets", nargs="+", default=["kar", "words", "vote"])
    p.add_argument("--algs",     nargs="+", default=["greedy"])
    p.add_argument("--taus",     nargs="+", type=float, default=[0.5])
    p.add_argument("--betas",    nargs="+", type=float, default=[1.0])
    p.add_argument("--eval-steps", type=int, default=100)
    p.add_argument("--seed",     type=int, default=42,
                   help="MUST match experiments/test.py for a paired comparison")
    p.add_argument("--no-resume", dest="resume", action="store_false")
    args = p.parse_args()

    cells = list(itertools.product(args.methods, args.datasets, args.algs,
                                   args.taus, args.betas))
    print(f"External grid: {len(cells)} cell(s), {args.eval_steps} episodes each "
          f"(budget 2E/N, seed {args.seed})")
    counts = {"ok": 0, "skipped": 0, "failed": 0}
    for i, (meth, ds, alg, tau, beta) in enumerate(cells):
        print(f"[{i+1}/{len(cells)}] {meth} → {ds}/{alg} τ={tau} β={beta}")
        try:
            counts[run_cell(meth, ds, alg, tau, beta, args)] += 1
        except Exception:
            traceback.print_exc()
            counts["failed"] += 1

    print(f"\ndone: {counts}")
    print("Analyze with: python analysis/reports/testing_report.py")


if __name__ == "__main__":
    main()
