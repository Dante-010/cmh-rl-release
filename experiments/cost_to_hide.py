"""
Per-node edit cost c(u) under an UNBOUNDED budget, with structural covariates.

Why this script exists
----------------------
Everything the thesis says about budgets reduces to one quantity: how many
edits a given node actually needs. Measure c(u) once per node and you get,
without any further runs:

  * the whole SR-vs-budget curve, for ANY budget rule —
        SR(β) = P[ c(u) ≤ ⌊β·2E/N⌋ ]        (graph-level, the original rule)
        H(b)  = P[ c(u) ≤ b·deg(u) ]        (per-node, the HE family)
    so the budget critique stops being an argument and becomes a plot;
  * hiding efficiency HE = E[max(0, 1 − c(u)/deg(u))] directly;
  * the hardness analysis: c(u) against degree, intra-community degree,
    embeddedness, clustering, community size, mean neighbour degree.

Protocol
--------
One GREEDY episode per eligible node, unbounded budget (β = None), with
**per-step** community detection — c(u) must be the exact first step at which
`eval_goal` fires, so the logarithmic eval-time schedule (which can only
over-estimate it) is deliberately not used. `--random-baseline` replays the
same nodes with the restricted-random policy through the same code path, so
the two cost distributions are paired node-by-node.

Nodes never hidden within the horizon get `cost = null` (c = ∞); they score 0
in HE and fail at every budget, which is the honest treatment — dropping them
is the selection bias HE exists to avoid.

Output
------
    outputs/evaluation/gated/{model_id}/{dataset}/{alg}/cost/tau_{τ}/cost_to_hide.json
    { "nodes": [...], "cost": [...], "hidden": [...], "degree": [...], ... ,
      "summary": {he, coverage, mean_cost, ...},
      "sr_vs_beta": {...}, "hiding_curve": {...} }

Usage
-----
    python experiments/cost_to_hide.py                       # every discovered checkpoint
    python experiments/cost_to_hide.py --models outputs/training/gated_ppo/vote/louvain/seed_0/best.pth \
        --random-baseline
    python experiments/cost_to_hide.py --datasets vote --taus 0.3 0.5 --max-nodes 400
"""

import argparse
import json
import random
import sys
import time
import traceback
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).parent))

from test import build_trainer, discover_models, model_id   # noqa: E402

TEST_ROOT = ROOT / "outputs" / "evaluation" / "gated"
BETAS = [0.25, 0.5, 1.0, 1.5, 2.0, 3.0]


# ── structural covariates ─────────────────────────────────────────────────────

def covariates(env, nodes) -> dict:
    """Hardness covariates on the ORIGINAL graph, vectorised over the edge list
    (per-node neighbours() calls are prohibitively slow at large scale)."""
    g = env.original_graph
    n = g.vcount()

    membership = np.full(n, -1, dtype=np.int64)
    comm_size = np.zeros(n, dtype=np.int64)
    for i, c in enumerate(env.original_community_structure.communities):
        idx = list(c)
        membership[idx] = i
        comm_size[idx] = len(c)

    deg = np.asarray(g.degree(), dtype=np.int64)
    edges = np.asarray(g.get_edgelist(), dtype=np.int64)
    intra = np.zeros(n, dtype=np.int64)
    nbr_deg_sum = np.zeros(n, dtype=np.float64)
    if edges.size:
        same = membership[edges[:, 0]] == membership[edges[:, 1]]
        np.add.at(intra, edges[same, 0], 1)
        np.add.at(intra, edges[same, 1], 1)
        np.add.at(nbr_deg_sum, edges[:, 0], deg[edges[:, 1]])
        np.add.at(nbr_deg_sum, edges[:, 1], deg[edges[:, 0]])

    safe_deg = np.maximum(deg, 1)
    clustering = np.asarray(g.transitivity_local_undirected(mode="zero"),
                            dtype=np.float64)
    idx = np.asarray(nodes, dtype=np.int64)
    return {
        "degree":            deg[idx].tolist(),
        "intra_degree":      intra[idx].tolist(),
        "embeddedness":      (intra[idx] / safe_deg[idx]).round(4).tolist(),
        "clustering":        clustering[idx].round(4).tolist(),
        "community_size":    comm_size[idx].tolist(),
        "community_frac":    (comm_size[idx] / n).round(5).tolist(),
        "mean_nbr_degree":   (nbr_deg_sum[idx] / safe_deg[idx]).round(3).tolist(),
    }


# ── choosing WHICH nodes to measure ───────────────────────────────────────────

def sample_nodes(eligible, degrees, k, seed, stratify: str):
    """Pick k nodes to measure, and return their estimator weights.

    HE is an EXPECTATION over nodes, so a sample estimates the same quantity the
    full pool would — the question is only which sample gives the tightest
    estimate and the most useful breakdown.

    "uniform"  every eligible node equally likely. Unbiased, trivially correct,
               and dominated by low-degree nodes because real degree
               distributions are heavy-tailed — so it says almost nothing about
               HUBS, which is exactly the population the budget critique is
               about (see analysis/diagnostics/budget_feasibility.py).
    "degree"   equal-sized samples from each degree DECILE, reweighted by the
               true decile sizes. Still an unbiased estimate of the SAME
               population HE (stratified estimation with known weights), with
               two advantages: lower variance whenever cost varies across
               strata — which is the whole premise, c(u) tracks degree — and a
               per-stratum HE that answers "is the agent good on hubs?" without
               a second experiment.

    Returns (nodes, weights, strata) with sum(weights) == 1.
    """
    deg = np.asarray([degrees[n] for n in eligible], dtype=float)
    rng = np.random.default_rng(seed)

    if stratify != "degree" or k >= len(eligible):
        idx = np.arange(len(eligible)) if k >= len(eligible) else \
            rng.choice(len(eligible), size=k, replace=False)
        idx = np.sort(idx)
        n = len(idx)
        return ([eligible[i] for i in idx], np.full(n, 1.0 / n),
                np.zeros(n, dtype=int))

    # Deciles by degree. Ties are common (many nodes share a degree), so cut on
    # rank rather than on value, which keeps the strata balanced.
    order = np.argsort(deg, kind="stable")
    stratum = np.empty(len(eligible), dtype=int)
    stratum[order] = np.minimum(
        (np.arange(len(eligible)) * 10) // len(eligible), 9)

    nodes, weights, strata = [], [], []
    per = max(1, k // 10)
    for h in range(10):
        pool = np.flatnonzero(stratum == h)
        if pool.size == 0:
            continue
        take = min(per, pool.size)
        pick = rng.choice(pool, size=take, replace=False)
        w_h = pool.size / len(eligible)          # TRUE stratum weight
        for i in np.sort(pick):
            nodes.append(eligible[i])
            weights.append(w_h / take)           # w_h spread over its sample
            strata.append(h)
    w = np.asarray(weights, dtype=float)
    return nodes, w / w.sum(), np.asarray(strata, dtype=int)


# ── sampled HE: an estimate needs an interval ─────────────────────────────────

def he_scores(cost, degree) -> np.ndarray:
    """Per-node HE contribution, max(0, 1 - c(u)/deg(u)); 0 for a failure."""
    return np.array([
        0.0 if c is None else max(0.0, 1.0 - c / max(1.0, d))
        for c, d in zip(cost, degree)], dtype=float)


def he_bootstrap_ci(cost, degree, weights=None, seed: int = 42,
                    n_boot: int = 2000, alpha: float = 0.05):
    """Percentile bootstrap CI for HE.

    HE is a mean over nodes, so on a graph too large to run every node it is
    estimated from a SAMPLE — fine, the estimator is unbiased, as long as the
    interval is reported with it. Width shrinks like 1/sqrt(K) and does NOT
    depend on N: measured per-node sd is ~0.33, so ~100 nodes gives ±0.065 and
    ~400 gives ±0.03, on a 900-node graph and on a 900,000-node one alike.
    That is the whole reason a huge graph needs no new metric.
    """
    per_node = he_scores(cost, degree)
    if per_node.size == 0:
        return [None, None]
    w = np.full(per_node.size, 1.0 / per_node.size) if weights is None \
        else np.asarray(weights, dtype=float)
    rng = np.random.default_rng(seed)
    draws = rng.integers(0, per_node.size, size=(n_boot, per_node.size))
    # resample the (score, weight) pairs together, then renormalise
    sw = (per_node * w)[draws].sum(axis=1) / w[draws].sum(axis=1)
    lo, hi = np.quantile(sw, [alpha / 2, 1 - alpha / 2])
    return [round(float(lo), 4), round(float(hi), 4)]


def he_by_stratum(cost, degree, strata) -> dict:
    """HE within each degree decile — 'is it any good on hubs?' for free."""
    per_node = he_scores(cost, degree)
    strata = np.asarray(strata)
    out = {}
    for h in sorted(set(strata.tolist())):
        m = strata == h
        out[f"decile_{h}"] = {
            "he": round(float(per_node[m].mean()), 4),
            "mean_degree": round(float(np.asarray(degree)[m].mean()), 1),
            "coverage": round(float(np.mean(
                [c is not None for c, keep in zip(cost, m) if keep])), 4),
            "n": int(m.sum()),
        }
    return out


# ── derived curves ────────────────────────────────────────────────────────────

def curves(cost, degree, n, e) -> dict:
    """Everything the budget section needs, from the costs alone.

    sr_vs_beta   SR under the GRAPH-level rule ⌊β·2E/N⌋ (the original one, and
                 the same quantity under the authors' halved E/N convention)
    hiding_curve H(b) = P[c(u) ≤ b·deg(u)] on a grid of b — the per-node rule
                 HE integrates over; its mean IS the HE reported in `summary`.
    """
    c = np.array([np.inf if x is None else x for x in cost], dtype=float)
    d = np.asarray(degree, dtype=float).clip(min=1.0)
    mean_deg = 2.0 * e / n

    sr_vs_beta = {}
    for beta in BETAS:
        for tag, factor in (("", 2.0), ("_orig", 1.0)):
            budget = max(1, int(factor * e / n * beta))
            sr_vs_beta[f"beta{beta}{tag}"] = {
                "budget": budget, "sr": round(float((c <= budget).mean()), 4)}

    grid = np.round(np.arange(0.0, 1.0001, 0.05), 2)
    hiding_curve = {str(b): round(float((c <= b * d).mean()), 4) for b in grid}

    return {"mean_degree": round(mean_deg, 3),
            "sr_vs_beta": sr_vs_beta,
            "hiding_curve": hiding_curve}


# ── one (model, dataset, alg, tau) cell ───────────────────────────────────────

def run_cell(ckpt_path: str, dataset: str, alg: str, tau: float, args) -> str:
    mid = model_id(ckpt_path)
    out_dir = TEST_ROOT / mid / dataset / alg / "cost" / f"tau_{tau}"
    out_file = out_dir / (f"cost_to_hide_{args.out_tag}.json" if args.out_tag
                          else "cost_to_hide.json")
    if args.resume and out_file.exists():
        return "skipped"

    # beta=None: the budget must not truncate the measurement. The horizon
    # (budget_cap) is the only stop, and it is what makes c(u) = ∞ observable.
    trainer, env = build_trainer(ckpt_path, dataset, alg, tau, None)
    pool = sorted(env.node_community)
    all_deg = {n: env.original_graph.degree(n) for n in pool}
    k = args.max_nodes or len(pool)
    eligible, weights, strata = sample_nodes(pool, all_deg, k, args.seed,
                                             args.stratify)

    # The restricted-random baseline draws its ACTIONS from the GLOBAL `random`
    # module (GatedPPOTrainer._play_episode / _action_sequence), which this
    # script used to leave unseeded: the node SAMPLE was reproducible but the
    # baseline's rollout was not. Seed it so c(u) is a function of (--seed, cell)
    # for all three policies.
    random.seed(args.seed)

    methods = (["Agent"] + (["Random"] if args.random_baseline else [])
               + (["Trivial"] if args.trivial_baseline else [])
               + (["TrivialAll"] if args.trivial_all_baseline else []))
    out = {"nodes": eligible, "weight": [round(float(w), 8) for w in weights],
           "stratum": [int(x) for x in strata], **covariates(env, eligible)}
    progress_every = max(1, len(eligible) // 10)

    for method in methods:
        policy = {"Agent": "greedy", "Random": "random",
                  "Trivial": "trivial", "TrivialAll": "trivial_all"}[method]
        cost, sims, secs, calls, rolled = [], [], [], [], []
        t_all = time.time()
        for i, node in enumerate(eligible):
            t0 = time.time()
            c, steps, n_calls = trainer.cost_of(node, policy=policy,
                                                schedule=args.schedule)
            secs.append(time.time() - t0)
            cost.append(c)
            calls.append(n_calls)
            rolled.append(steps)
            sims.append(float(env.problem.eval_goal(env)[1]))
            if (i + 1) % progress_every == 0 or i + 1 == len(eligible):
                cov = float(np.mean([c is not None for c in cost]))
                print(f"\r    {method}: {i+1}/{len(eligible)} "
                      f"(coverage {cov:.3f})", end="", flush=True)
        print()

        hidden = [int(c is not None) for c in cost]
        summary = trainer.cost_metrics(
            hidden, [c if c is not None else r for c, r in zip(cost, rolled)],
            out["degree"])
        # Under stratified sampling the population estimate is the WEIGHTED mean
        # (equal-sized strata, unequal true sizes); cost_metrics returns the
        # unweighted one, which is only the population HE when sampling uniform.
        scores = he_scores(cost, out["degree"])
        summary["hiding_efficiency"] = float(np.average(scores, weights=weights))
        out[method] = {
            "cost": cost, "hidden": hidden, "final_similarity": sims,
            "seconds": [round(x, 4) for x in secs],
            "detection_calls": calls,
            "mean_detection_calls": round(float(np.mean(calls)), 2),
            "summary": {k: (None if v != v else round(v, 4)) for k, v in summary.items()},
            "he_ci95": he_bootstrap_ci(cost, out["degree"], weights=weights,
                                       seed=args.seed),
            "he_by_degree_decile": he_by_stratum(cost, out["degree"], strata),
            "wallclock_s": round(time.time() - t_all, 1),
            **curves(cost, out["degree"], env.original_graph.vcount(),
                     env.original_graph.ecount()),
        }
        m = out[method]["summary"]
        lo, hi = out[method]["he_ci95"]
        print(f"    {method}: HE {m['hiding_efficiency']} [{lo}, {hi}] | coverage "
              f"{m['coverage']} | mean cost {m['mean_cost']} edits | "
              f"{out[method]['mean_detection_calls']} detections/node")

    out["env"] = {
        "dataset": dataset, "detection_alg": alg, "tau": tau, "beta": None,
        "max_steps": env.max_steps, "n": env.original_graph.vcount(),
        "e": env.original_graph.ecount(), "model": mid, "model_path": ckpt_path,
        "agent_type": trainer.method_label, "n_nodes": len(eligible),
        "n_eligible_total": len(pool), "stratify": args.stratify,
        "schedule": args.schedule, "seed": args.seed,
    }
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file.write_text(json.dumps(out, indent=2))
    print(f"    → {out_file.relative_to(ROOT)}")
    return "ok"


# ── main ──────────────────────────────────────────────────────────────────────

def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--models", nargs="+", default=None,
                   help="checkpoints; default: all outputs/training/gated_ppo/**/best.pth")
    p.add_argument("--datasets", nargs="+", default=None,
                   help="default: each model's training dataset")
    p.add_argument("--algs", nargs="+", default=None,
                   help="default: each model's training alg")
    p.add_argument("--taus", nargs="+", type=float, default=[0.5])
    p.add_argument("--max-nodes", type=int, default=None,
                   help="uniform sample of the eligible pool (default: every "
                        "node). HE is a mean over nodes, so a sample estimates "
                        "it without bias — the reported he_ci95 is the price.")
    p.add_argument("--stratify", default="uniform", choices=["uniform", "degree"],
                   help='how to pick the sample when --max-nodes is set. '
                        '"uniform" is unbiased but heavy-tailed degrees mean it '
                        'is nearly all low-degree nodes. "degree" takes equal '
                        'samples per degree DECILE and reweights by the true '
                        'decile sizes: same population HE, lower variance, and '
                        'a per-decile breakdown that answers "how does it do on '
                        'hubs?" — the question the budget critique turns on.')
    p.add_argument("--schedule", default="exact", choices=["exact", "bisect"],
                   help='how to locate c(u). "exact" = one detection per step '
                        '(the definition). "bisect" = roll out detection-free, '
                        'then binary-search the first successful prefix: '
                        'O(log H) detections instead of O(H), which is what '
                        'makes this affordable on a graph where detection '
                        'costs seconds. Exact under goal monotonicity; '
                        'measure the gap with analysis/diagnostics/cost_schedule_impact.py.')
    p.add_argument("--random-baseline", action="store_true",
                   help="replay the same nodes with the restricted-random policy")
    p.add_argument("--trivial-baseline", action="store_true",
                   help="replay the same nodes with the degenerate 'cut every "
                        "intra-community edge' strategy — it hides by "
                        "construction at cost deg_int(u), so its c(u) curve is "
                        "the one a useful policy has to sit under")
    p.add_argument("--trivial-all-baseline", action="store_true",
                   help="WIP, not yet run anywhere (see PROGRESS.md): like "
                        "--trivial-baseline, but under an OVERLAPPING detector "
                        "cuts every edge into EVERY community the node "
                        "belongs to, not only the one the episode targets. "
                        "Identical to --trivial-baseline under a partition. "
                        "Exists because eval_goal under overlap checks the max "
                        "similarity over ALL of u's current communities, not "
                        "only the one --trivial-baseline edits, so it is not "
                        "obvious which is the 'fair' degenerate strategy there")
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--out-tag", default="",
                   help="suffix for the output file, e.g. --out-tag overlap "
                        "writes cost_to_hide_overlap.json instead of "
                        "cost_to_hide.json, so a side study (like "
                        "--trivial-all-baseline) cannot collide with, resume "
                        "past, or overwrite the main grid's cell")
    p.add_argument("--no-resume", dest="resume", action="store_false")
    args = p.parse_args()

    models = args.models or discover_models()
    if not models:
        sys.exit("No checkpoints found under outputs/training/gated_ppo/. Train first.")

    cells = []
    for m in models:
        parts = Path(m).parts
        i = parts.index("gated_ppo")
        train_ds, train_alg = parts[i + 1], parts[i + 2]
        for ds in (args.datasets or [train_ds]):
            for alg in (args.algs or [train_alg]):
                for tau in args.taus:
                    cells.append((m, ds, alg, tau))

    print(f"cost-to-hide: {len(cells)} cell(s)\n")
    results = []
    for k, (m, ds, alg, tau) in enumerate(cells, 1):
        print(f"[{k}/{len(cells)}] {model_id(m)} → {ds}/{alg} τ={tau}")
        try:
            results.append(run_cell(m, ds, alg, tau, args))
        except Exception:
            traceback.print_exc()
            results.append("failed")

    print("\n" + "=" * 60)
    for state in ("ok", "skipped", "failed"):
        n = results.count(state)
        if n:
            print(f"  {state}: {n}")
    print("\nPlot with: python analysis/figures/plot_budget.py")


if __name__ == "__main__":
    main()
