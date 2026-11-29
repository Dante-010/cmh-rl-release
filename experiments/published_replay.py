"""
Replay the published external-baseline episodes with OUR agent.

Why this exists
---------------
`experiments/external.py` re-runs the vendored external code on our protocol.
That comparison is paired, but it is a LOCAL RE-RUN, and the thesis has to say
so: the original DRL agent's published numbers could not be reproduced here,
neither by retraining nor from the shipped checkpoint, so its local column sits
below what its authors report and cannot carry a quality claim.

This script attacks the same comparison from the other side. Both upstream
repositories ship their own result files, and those files record the results
their papers report — including, per episode, the TARGET NODE. So instead of
re-running their code we replay OUR agent on THEIR episodes and put our number
next to the one they published:

    outputs/evaluation/original_results/{ds}/{alg}/node_hiding/tau_{t}/beta_{b}/
        evaluation_node_hiding.json          <- original DRL agent + 5 heuristics
    outputs/evaluation/nabla_results/runs/seed_{s}/{ds}/{alg}/tau_{t}/betaFactor_{b}/
        json_results/{method}.json           <- nabla-CMH, nabla-proj, DRL, heuristics

The result is a comparison against PUBLISHED numbers, paired episode by episode,
which is strictly stronger than the local re-run and does not depend on being
able to reproduce their training.

The node-labelling problem, and why it is not a problem
------------------------------------------------------
The published runs were produced BEFORE our `.gml` patch to the vendored stack,
so their `target_node` ids are in the upstream labelling: sort the node ids
appearing in `dataset/raw/{ds}.txt`, then relabel 0..N-1. Our `.gml` files use
a different labelling of the SAME graph (measured edge-set Jaccard 0.006 on
`vote` — "node 42" is two different nodes).

We do not try to invert that map. We rebuild the graph in THEIR labelling from
the `.txt` edge list, using their exact rule, and evaluate on it. That is sound
because the two graphs are isomorphic (verified here: N, E and degree sequence
match on every dataset used) and because nothing our agent reads is a node id:
all 8 features are structural, and the GNN is permutation-equivariant. A policy
trained on our labelling is the same policy on theirs.

Budget convention
-----------------
Their budget is `|E| // |V|` — half the intended undirected mean degree, floored
(the thesis's `sec:budget` argument). We replay under THEIR convention
(`original_budget=True`), because the point here is to meet their numbers where
they were measured, not to re-litigate the budget. Verified against the budget
each published file records for itself.

Usage
-----
    python experiments/published_replay.py --datasets kar words vote pow
    python experiments/published_replay.py --sources original nabla --taus 0.5
    python experiments/published_replay.py --models outputs/training/gated_ppo/vote/greedy/seed_0/best.pth

Output
------
    outputs/evaluation/published/{model_id}/{source}/{ds}/{alg}/tau_{t}/beta_{b}/replay.json
        {"ours": {node: {goal, nmi, steps, time}},
         "published": {method: {target_node, goal, nmi, steps, time}},
         "env": {...}}

Read it with `analysis/reports/published_comparison.py`.
"""

import argparse
import json
import random
import sys
import time
from pathlib import Path

import igraph as ig
import numpy as np
import torch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from experiments.test import (build_trainer, model_id, discover_models,   # noqa: E402
                              eval_agent_episode, eval_random_episode)

EXT_DIR = ROOT / "dataset" / "data" / "external_labels"
OUT_ROOT = ROOT / "outputs" / "evaluation" / "published"
ORIG_ROOT = ROOT / "outputs" / "evaluation" / "original_results"
NABLA_ROOT = ROOT / "outputs" / "evaluation" / "nabla_results" / "runs"

# The published files name methods differently; one dictionary, so the table
# generator downstream never has to know which repository a row came from.
NABLA_METHODS = {
    "drl-agent":            "DRL original",
    "nabla-cmh":            "nabla-CMH",
    "nabla-cmh-projected":  "nabla-proj",
    "random":               "Aleatoria (suya)",
    "degree":               "Grado",
    "betweenness":          "Intermediacion",
    "roam":                 "Roam",
    "dice":                 "DICE",
}
ORIG_METHODS = {
    "Agent":      "DRL original",
    "Random":     "Aleatoria (suya)",
    "Degree":     "Grado",
    "Centrality": "Intermediacion",
    "Roam":       "Roam",
    "Greedy":     "Greedy (suyo)",
}


# ── the graph, in the authors' node labelling ─────────────────────────────────

def external_labelled_gml(dataset: str) -> Path:
    """`dataset/raw/{ds}.txt` → a .gml in the UPSTREAM labelling, cached.

    Upstream rule (`extsrc/utils/utils.py: import_graph` / `pre_process_graph`):
    read the edge list, `sorted(set(nodes))` → 0..N-1, simplify, largest
    connected component. The shipped `.txt` files are already pre-processed
    (that function writes back), so this is idempotent, but running it costs
    nothing and makes the script correct on a fresh checkout too.
    """
    out = EXT_DIR / f"{dataset}.gml"
    if out.exists():
        return out
    src = ROOT / "dataset" / "raw" / f"{dataset}.txt"
    if not src.exists():
        raise FileNotFoundError(
            f"{src} is missing — the published runs are keyed to the upstream "
            f".txt labelling, so this comparison needs the .txt edge list.")
    edges = []
    for line in src.read_text().split("\n"):
        parts = line.split()
        if len(parts) >= 2:                      # extra columns are weights
            edges.append((int(parts[0]), int(parts[1])))
    nodes = sorted({n for e in edges for n in e})
    remap = {o: i for i, o in enumerate(nodes)}
    g = ig.Graph(edges=[(remap[a], remap[b]) for a, b in edges], directed=False)
    g = g.simplify(multiple=True, loops=True).connected_components().giant()
    g.vs["name"] = [str(i) for i in range(g.vcount())]
    g.vs["id"] = list(range(g.vcount()))
    EXT_DIR.mkdir(parents=True, exist_ok=True)
    g.write_gml(str(out))
    return out


def check_isomorphic_shape(dataset: str, ext_gml: Path) -> dict:
    """N / E / degree sequence against our own `.gml`. Not a full isomorphism
    test — it is the cheap invariant that would catch a wrong .txt or a
    different preprocessing, which is the failure mode that actually happens."""
    from src.environment.base import load_graph
    # load_graph, NOT a raw read_gml: it applies the largest-connected-component
    # rule, which is what the env actually trains and evaluates on. Comparing the
    # raw file instead is how this check first reported fb-75 as a mismatch —
    # correctly, as it turned out: the file was not LCC-reduced and the env was
    # silently using the fragments too (fixed in graph_env.load_graph).
    ours = load_graph(str(ROOT / "dataset" / "data" / f"{dataset}.gml"))
    theirs = ig.Graph.Read_GML(str(ext_gml))
    same = (ours.number_of_nodes() == theirs.vcount()
            and ours.number_of_edges() == theirs.ecount()
            and sorted(d for _, d in ours.degree()) == sorted(theirs.degree()))
    return {"ours_N": ours.number_of_nodes(), "ours_E": ours.number_of_edges(),
            "theirs_N": theirs.vcount(), "theirs_E": theirs.ecount(),
            "degree_sequence_matches": bool(same)}


# ── the published episodes ────────────────────────────────────────────────────

def load_published_original(ds, alg, tau, beta) -> dict:
    f = (ORIG_ROOT / ds / alg / "node_hiding" / f"tau_{tau}" / f"beta_{_b(beta)}"
         / "evaluation_node_hiding.json")
    if not f.exists():
        return {}
    raw = json.loads(f.read_text())
    out = {"_budget": {int((raw.get("env") or {}).get("edge_budget", -1))}}
    for key, label in ORIG_METHODS.items():
        d = raw.get(key)
        if not isinstance(d, dict) or "target_node" not in d:
            continue
        out[label] = {"target_node": [int(x) for x in d["target_node"]],
                      "goal": [int(x) for x in d["goal"]],
                      "nmi": [float(x) for x in d.get("nmi", [])],
                      "steps": [int(x) for x in d.get("steps", [])],
                      "time": []}
    return out


def load_published_nabla(ds, alg, tau, beta) -> dict:
    """Averaged over whichever of the authors' seeds shipped this cell.

    Their per-episode lists are per seed, so they are concatenated: every
    episode keeps its own target node, which is all the pairing needs.
    """
    out = {}
    for seed_dir in sorted(NABLA_ROOT.glob("seed_*")):
        base = seed_dir / ds / alg / f"tau_{tau}" / f"betaFactor_{_b(beta)}" / "json_results"
        if not base.is_dir():
            continue
        for key, label in NABLA_METHODS.items():
            f = base / f"{key}.json"
            if not f.exists():
                continue
            d = json.loads(f.read_text())
            if "target_node" not in d:
                continue        # e.g. nabla-cmh_additional.json — a side log,
                                # not an episode record
            b = d.get("budget")
            out.setdefault("_budget", set()).update(b if isinstance(b, list) else [b])
            rec = out.setdefault(label, {"target_node": [], "goal": [], "nmi": [],
                                         "steps": [], "time": []})
            rec["target_node"] += [int(x) for x in d["target_node"]]
            rec["goal"] += [int(x) for x in d["goal"]]
            rec["nmi"] += [float(x) for x in d.get("nmi", [])]
            rec["steps"] += [int(x) for x in d.get("steps", [])]
            rec["time"] += [float(x) for x in d.get("time", [])]
    return out


def _b(beta):
    """1.0 → '1', 0.5 → '0.5' — both published trees spell the integer betas
    without a decimal part, and one of them uses the same spelling in the path
    and in the JSON."""
    return str(int(beta)) if float(beta).is_integer() else str(beta)


# ── replay ────────────────────────────────────────────────────────────────────

def replay_cell(ckpt, source, ds, alg, tau, beta, args) -> str:
    mid = model_id(ckpt)
    out_dir = (OUT_ROOT / mid / source / ds / alg / f"tau_{tau}" / f"beta_{_b(beta)}")
    # --full-budget is THEIR stopping rule (spend the whole budget, one goal
    # check at the end); it gets its own file so no reader pools the two rules.
    out_file = out_dir / ("replay_full.json" if args.full_budget else "replay.json")
    if args.baselines_only:
        if not out_file.exists():
            return "no replay to add baselines to"
        prev = json.loads(out_file.read_text())
        if "ours_baselines" in prev and args.resume:
            return "skipped (baselines present)"
    elif args.resume and out_file.exists():
        return "skipped"

    pub = (load_published_original if source == "original"
           else load_published_nabla)(ds, alg, tau, beta)
    budgets = pub.pop("_budget", set())
    if not pub:
        return "no published data"
    # The budget is READ from the published file, never recomputed. Recomputing
    # it as floor(beta*E/N) missed the authors' "+1 when E//N <= 2" rule: on kar
    # and pow our agent got fewer edits than the agents it was compared with
    # (kar beta=2: 4 vs 6), and on words beta=2 the nabla repository used 6 where
    # the formula gives 7.
    if len(budgets) != 1 or min(budgets) < 1:
        print(f"    REFUSING {source}/{ds} beta={beta}: published budget not unique ({budgets})")
        return "budget unknown"
    pub_budget = int(next(iter(budgets)))

    ext_gml = external_labelled_gml(ds)
    shape = check_isomorphic_shape(ds, ext_gml)
    if not shape["degree_sequence_matches"]:
        print(f"    REFUSING {ds}: the .txt and .gml graphs differ "
              f"({shape}) — a replay on them would not be the same task.")
        return "graph mismatch"

    # Their budget convention, on their graph. `build_trainer` reads the graph
    # from dataset/data/{name}.gml, so the cached external-labelled copy is
    # addressed by its own name.
    trainer, env = build_trainer(ckpt, f"external_labels/{ds}", alg, tau, beta,
                                 goal_check=1)
    env.original_budget = True

    def _published_budget():
        env.edge_budget = pub_budget
        env.max_steps = pub_budget
    env.set_rewiring_budget = _published_budget
    env.change_target_node(node=sorted(env.node_community)[0])
    assert env.edge_budget == pub_budget
    if args.full_budget:
        env.goal_check = "final"     # one detection at the end, nothing to stop on
    random.seed(args.seed)

    nodes = sorted({n for rec in pub.values() for n in rec["target_node"]})
    eligible = set(env.node_community)
    todo = [n for n in nodes if n in eligible]
    skipped = len(nodes) - len(todo)

    ours, base = {}, {"Random": {}, "Trivial": {}}
    for i, node in enumerate(todo, 1):
        if not args.baselines_only:
            env.change_target_node(node=node)
            goal, nmi, dt, steps = eval_agent_episode(trainer, env, ckpt,
                                                      full_budget=args.full_budget)
            ours[str(node)] = {"goal": int(goal), "nmi": float(nmi),
                               "steps": int(steps), "time": dt}
        # Our own baselines on the same node, same rule, same run: under a
        # stochastic detector the published baselines are not a reference for
        # a number measured with different detection runs.
        if args.baselines or args.baselines_only:
            for name, triv in (("Random", False), ("Trivial", True)):
                env.change_target_node(node=node)
                g, n_, t_, st = eval_random_episode(env, full_budget=args.full_budget,
                                                    trivial=triv)
                base[name][str(node)] = {"goal": int(g), "nmi": float(n_),
                                         "steps": int(st), "time": t_}
        if i % max(1, len(todo) // 10) == 0 and ours:
            print(f"\r    {i}/{len(todo)} nodes "
                  f"(SR {np.mean([v['goal'] for v in ours.values()]):.3f})",
                  end="", flush=True)
    print()

    if args.baselines_only:
        # Keep the agent's episodes exactly as they were: only the baselines are new.
        prev["ours_baselines"] = base
        prev["env"]["baselines_seed"] = args.seed
        out_file.write_text(json.dumps(prev, indent=2))
        sr_t = float(np.mean([v["goal"] for v in base["Trivial"].values()])) if base["Trivial"] else float("nan")
        print(f"    trivial SR {sr_t:.3f} over {len(todo)} targets → baselines added to "
              f"{out_file.relative_to(ROOT)}")
        return "ok"

    log = {"ours": ours, "published": pub,
           **({"ours_baselines": base} if args.baselines else {}),
           "env": {"source": source, "dataset": ds, "detection_alg": alg,
                   "tau": tau, "beta": beta, "edge_budget": env.edge_budget,
                   "original_budget": True, "model": mid, "model_path": ckpt,
                   "seed": args.seed, "graph_shape": shape,
                   "full_budget": bool(args.full_budget),
                   "n_published_nodes": len(nodes),
                   "n_replayed": len(todo),
                   "n_skipped_singleton": skipped}}
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file.write_text(json.dumps(log, indent=2))
    sr = float(np.mean([v["goal"] for v in ours.values()])) if ours else float("nan")
    print(f"    ours SR {sr:.3f} over {len(todo)} of {len(nodes)} published "
          f"targets ({skipped} singleton) → {out_file.relative_to(ROOT)}")
    return "ok"


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--models", nargs="+", default=None)
    p.add_argument("--sources", nargs="+", default=["original", "nabla"],
                   choices=["original", "nabla"])
    p.add_argument("--datasets", nargs="+", default=["kar", "words", "vote", "pow"])
    p.add_argument("--algs", nargs="+", default=["greedy"])
    p.add_argument("--taus", nargs="+", type=float, default=[0.5])
    p.add_argument("--betas", nargs="+", type=float, default=[0.5, 1.0, 2.0])
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--full-budget", action="store_true",
                   help="their stopping rule: spend the whole budget, check once "
                        "at the end (writes replay_full.json)")
    p.add_argument("--baselines", action="store_true",
                   help="also replay our random and trivial baselines on the same "
                        "nodes, same rule, same run")
    p.add_argument("--baselines-only", action="store_true",
                   help="add our random and trivial baselines to EXISTING replay files "
                        "without re-running the agent (its episodes stay as published "
                        "in the thesis)")
    p.add_argument("--no-resume", dest="resume", action="store_false")
    args = p.parse_args()

    models = args.models or discover_models()
    if not models:
        sys.exit("No checkpoints under outputs/training/gated_ppo/. Train first.")
    random.seed(args.seed)
    np.random.seed(args.seed)
    torch.manual_seed(args.seed)

    for ckpt in models:
        for source in args.sources:
            for ds in args.datasets:
                for alg in args.algs:
                    for tau in args.taus:
                        for beta in args.betas:
                            print(f"\n[{model_id(ckpt)}] {source} {ds}/{alg} "
                                  f"tau={tau} beta={beta}")
                            try:
                                print("   ", replay_cell(ckpt, source, ds, alg,
                                                         tau, beta, args))
                            except Exception as e:               # one bad cell
                                print(f"    FAILED: {type(e).__name__}: {e}")


if __name__ == "__main__":
    main()
