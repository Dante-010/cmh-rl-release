"""
Top-K impact study — how much does the --local anchor budget (top_k in
LocalGatedPPOTrainer._pick_anchors, see docs/PROJECT.md) affect the honest success
rate and the local-detection approximation it relies on?

The anchor set is picked once per episode from a FIXED trained policy's
ADD-actor logits (LocalGatedPPOTrainer._pick_anchors), so top_k can be varied
at evaluation time on a single checkpoint without retraining — this script
does exactly that: for one --local checkpoint, sweep top_k over a list of
values and run trainer.validate() (held-out val_nodes) at each, reporting the
fields LocalGatedPPOTrainer.validate() already computes:

    sr_global        the honest metric (full-graph detection on the applied edits)
    sr_local         what the reward saw during training (subgraph detection)
    agreement        fraction of episodes where local/global verdicts match
                     (heuristic fidelity — low agreement means the local reward
                     was a poor proxy at that top_k)
    trivially_hidden fraction "hidden" by the subgraph cut alone at step 0
                     (artifact-success upper bound)

Usage
-----
    python analysis/diagnostics/topk_impact.py --model outputs/training/gated_ppo/vote/louvain/seed_0_local/best.pth
    python analysis/diagnostics/topk_impact.py --model <ckpt> --top-ks 1 3 5 10 20
    python analysis/diagnostics/topk_impact.py --model <ckpt> --dataset vote --alg louvain --tau 0.5 --beta 1
Outputs → outputs/analysis/topk_impact.md + .png (+ printed table)
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import argparse
import random
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[2]

from experiments.test import build_trainer   # noqa: E402

OUT_DIR = ROOT / "outputs" / "analysis"


def infer_dataset_alg(ckpt_path: str):
    parts = Path(ckpt_path).parts
    i = parts.index("gated_ppo")
    return parts[i + 1], parts[i + 2]


def run(ckpt_path: str, dataset: str, alg: str, tau: float, beta, top_ks: list,
        force_local: bool = False, max_nodes: int = None, anchors: str = "policy",
        seed: int = 0) -> list:
    rows = []
    for k in top_ks:
        trainer, env = build_trainer(ckpt_path, dataset, alg, tau, beta, top_k=k,
                                     force_local=force_local)
        if not trainer._config.get("local"):
            sys.exit(f"{ckpt_path} is not a --local checkpoint (pass --as-local).")
        subsample(trainer, max_nodes, seed)
        if anchors == "random":
            use_random_anchors(trainer, seed)
        t0 = time.time()
        val = trainer.validate()
        dt = time.time() - t0
        rows.append({
            "top_k": k, "sr_global": val["sr_global"], "sr_local": val["sr_local"],
            "agreement": val["agreement"], "trivially_hidden": val["trivially_hidden"],
            "he": val.get("hiding_efficiency", float("nan")),
            "mean_sim": val["mean_sim"], "n": val["n"],
            "s_per_node": dt / max(val["n"], 1),
        })
        print(f"  top_k={k:<3d} sr_global={val['sr_global']:.3f} "
              f"sr_local={val['sr_local']:.3f} agreement={val['agreement']:.3f} "
              f"trivially_hidden={val['trivially_hidden']:.3f} he={rows[-1]['he']:.3f} "
              f"({dt/max(val['n'],1):.2f} s/node)", flush=True)
    return rows


def subsample(trainer, max_nodes, seed):
    """Same seeded subset of the validation pool for every K (the pool itself is
    seeded by the trainer), so the rows are paired node by node."""
    if max_nodes and len(trainer.val_nodes) > max_nodes:
        rng = random.Random(seed)
        trainer.val_nodes = sorted(rng.sample(list(trainer.val_nodes), max_nodes))


def use_random_anchors(trainer, seed):
    """Control: K outside nodes drawn uniformly instead of the policy's top-K.
    Seeded per target, and the first K of one fixed permutation, so a larger K
    is a superset of a smaller one exactly as with the policy's ranking."""
    def pick():
        env = trainer.env
        outside = sorted(env.outside_set)
        rng = random.Random(seed * 1_000_003 + int(env.node_target_global))
        rng.shuffle(outside)
        return outside[:min(trainer.top_k, len(outside))]
    trainer._pick_anchors = pick


def zero_edit_rate(ckpt_path, dataset, alg, tau, beta, force_local, max_nodes, seed):
    """How often the detector ALONE calls the target hidden: one global
    re-detection per node with no edits. A high rate means the cell is
    ill-posed under that detector (see diagnose.py, spurious success)."""
    trainer, env = build_trainer(ckpt_path, dataset, alg, tau, beta, top_k=1,
                                 force_local=force_local)
    subsample(trainer, max_nodes, seed)
    hits = []
    for node in trainer.val_nodes:
        trainer._set_task(node)
        env._edits = []
        hits.append(env.global_eval()[0])
    return float(sum(hits) / max(len(hits), 1)), len(hits)


def baselines(ckpt_path, dataset, alg, tau, beta, force_local, max_nodes, seed):
    """Trivial and restricted random on the FULL graph, on the same seeded targets
    and the same cached global partition as the sweep, so they pair node by node
    with every row of it (2026-10-17, for the amz paragraph of sec:scalability).

    Both edit the full graph and run a GLOBAL detection after every edit,
    stopping at the first one that declares the target hidden; the verdict is a
    fresh global detection on the final graph, as for the agent's sr_global.
    Trivial: cut the target's edges into its community in sorted order (V2's
    order). Random: uniform over the union of the agent's candidate sets on the
    full graph (REMOVE inside C_i, ADD to a non-neighbour outside). The
    per-step global detection is exactly the cost the subgraph heuristic avoids,
    so s_per_node is the price of NOT using it."""
    from src.agent.gated_ppo_trainer import GatedPPOTrainer
    from src.environment.base import ADD, REMOVE
    trainer, env = build_trainer(ckpt_path, dataset, alg, tau, beta, top_k=1,
                                 force_local=force_local)
    subsample(trainer, max_nodes, seed)
    g = env.full_graph
    out = {}
    for method in ("Trivial", "Random"):
        rng = random.Random(seed)
        goals, steps_l, t0 = [], [], time.time()
        for node in trainer.val_nodes:
            GatedPPOTrainer._set_task(trainer, node)      # global target, no anchors
            u = env.node_target_global
            comm = set(env.community_target_global)
            inside = sorted(set(g.neighbors(u)) & (comm - {u}))
            outside = [v for v in range(g.vcount()) if v not in comm]
            added, env._edits = set(), []
            hidden = False
            while not hidden and len(env._edits) < env.max_steps:
                if method == "Trivial":
                    if not inside:
                        break
                    env._edits.append((REMOVE, u, inside.pop(0)))
                else:
                    nbrs = set(g.neighbors(u)) | added
                    n_add = len(outside) - sum(1 for v in nbrs if v not in comm)
                    if not inside and n_add <= 0:
                        break
                    i = rng.randrange(len(inside) + n_add)
                    if i < len(inside):
                        env._edits.append((REMOVE, u, inside.pop(i)))
                    else:
                        while True:
                            v = outside[rng.randrange(len(outside))]
                            if v not in nbrs and v != u:
                                break
                        added.add(v)
                        env._edits.append((ADD, u, v))
                hidden = bool(env.global_eval()[0])
            goals.append(float(env.global_eval()[0]))     # fresh detection judges
            steps_l.append(len(env._edits))
        out[method] = {"sr_global": float(np.mean(goals)), "n": len(goals),
                       "s_per_node": (time.time() - t0) / max(len(goals), 1),
                       **trainer.cost_metrics(goals, steps_l,
                                              trainer._degrees_of(trainer.val_nodes))}
        print(f"  {method}: {out[method]}", flush=True)
    return out


def plot(rows: list, out_path: Path, title: str):
    ks = [r["top_k"] for r in rows]
    fig, axes = plt.subplots(1, 2, figsize=(10, 4), constrained_layout=True)
    fig.suptitle(title, fontsize=11)

    ax = axes[0]
    ax.plot(ks, [r["sr_global"] for r in rows], "o-", color="#1B4F8A", label="SR (global, honest)")
    ax.plot(ks, [r["sr_local"] for r in rows], "o--", color="#D97706", label="SR (local, reward-seen)")
    ax.set_xlabel("top_k"); ax.set_ylabel("Success rate"); ax.set_ylim(-0.02, 1.02)
    ax.legend(fontsize=8, frameon=False); ax.grid(alpha=0.2)

    ax = axes[1]
    ax.plot(ks, [r["agreement"] for r in rows], "o-", color="#2E8B57", label="local↔global agreement")
    ax.plot(ks, [r["trivially_hidden"] for r in rows], "o-", color="#B22222", label="trivially hidden")
    ax.set_xlabel("top_k"); ax.set_ylim(-0.02, 1.02)
    ax.legend(fontsize=8, frameon=False); ax.grid(alpha=0.2)

    fig.savefig(out_path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def to_markdown(rows: list) -> str:
    cols = ["top_k", "sr_global", "sr_local", "agreement", "trivially_hidden",
            "he", "mean_sim", "n", "s_per_node"]
    header = "| " + " | ".join(cols) + " |"
    sep = "|" + "|".join("---" for _ in cols) + "|"
    body = ["| " + " | ".join(
        f"{r[c]:.3f}" if isinstance(r[c], float) else str(r[c]) for c in cols
    ) + " |" for r in rows]
    return "\n".join(["# Top-K impact", "", header, sep, *body])


def full_graph_agent(ckpt_path, dataset, alg, tau, beta, max_nodes, seed):
    """The same policy WITHOUT the subgraph heuristic (2026-10-29, author: the
    heuristic was never compared against not using it). Same seeded targets as
    the sweep; full-graph environment (GraphEnvironmentV2), the network reads the
    whole graph and a global detection runs after every edit, stopping at the
    first one that declares the target hidden. As for sr_global, a FRESH global
    detection on the final graph judges success."""
    import gc
    trainer, _ = build_trainer(ckpt_path, dataset, alg, tau, beta, top_k=1, force_local=True)
    subsample(trainer, max_nodes, seed)
    nodes = list(trainer.val_nodes)
    del trainer, _
    gc.collect()
    trainer, env = build_trainer(ckpt_path, dataset, alg, tau, beta, goal_check=1)
    goals, steps_l, sims = [], [], []
    t0 = time.time()
    for i, node in enumerate(nodes):
        _, _, n_steps = trainer._play_episode(node)
        u, orig = env.node_target, [n for n in env.community_target if n != env.node_target]
        part = env.detection.compute_community(env.graph)
        new = next((c for c in part.communities if u in c), [])
        new = [n for n in new if n != u]
        sim = env.community_similarity(new, orig) if new and orig else 0.0
        goals.append(float(sim <= tau))
        steps_l.append(n_steps)
        sims.append(sim)
        if (i + 1) % 20 == 0:
            print(f"  {i + 1}/{len(nodes)} sr={np.mean(goals):.3f} "
                  f"{(time.time() - t0) / (i + 1):.1f} s/node", flush=True)
    out = {"sr_global": float(np.mean(goals)), "mean_sim": float(np.mean(sims)),
           "n": len(goals), "s_per_node": (time.time() - t0) / max(len(goals), 1),
           **trainer.cost_metrics(goals, steps_l, trainer._degrees_of(nodes))}
    print(f"  full graph: {out}", flush=True)
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--model", required=True, help="checkpoint (best.pth)")
    p.add_argument("--dataset", default=None, help="default: inferred from checkpoint path")
    p.add_argument("--alg", default=None, help="default: inferred from checkpoint path")
    p.add_argument("--tau", type=float, default=0.5)
    p.add_argument("--beta", default="1.0", help="float, or 'none' for unbounded")
    p.add_argument("--top-ks", nargs="+", type=int, default=[1, 3, 5, 10, 20])
    p.add_argument("--as-local", action="store_true",
                   help="run a full-graph checkpoint through the subgraph pipeline")
    p.add_argument("--max-nodes", type=int, default=None,
                   help="seeded subsample of the validation pool, same for every K")
    p.add_argument("--anchors", choices=["policy", "random"], default="policy")
    p.add_argument("--zero-edit", action="store_true",
                   help="first measure how often detection alone hides the target")
    p.add_argument("--baselines", action="store_true",
                   help="ONLY run trivial and restricted random on the full graph "
                        "(same targets), to <stem>_baselines.md; no sweep")
    p.add_argument("--full-graph", action="store_true",
                   help="ONLY run the same policy WITHOUT the heuristic (full-graph "
                        "detection), same targets, to <stem>_fullgraph.md; no sweep")
    p.add_argument("--seed", type=int, default=0)
    args = p.parse_args()
    beta = None if str(args.beta).lower() == "none" else float(args.beta)

    ds_default, alg_default = infer_dataset_alg(args.model)
    dataset, alg = args.dataset or ds_default, args.alg or alg_default
    print(f"Top-K impact: {args.model}\n  {dataset}/{alg} τ={args.tau} β={beta}"
          f"  top_ks={args.top_ks} anchors={args.anchors}", flush=True)

    if args.full_graph:
        r = full_graph_agent(args.model, dataset, alg, args.tau, beta, args.max_nodes, args.seed)
        OUT_DIR.mkdir(parents=True, exist_ok=True)
        cols = ["sr_global", "hiding_efficiency", "coverage", "mean_cost", "n", "s_per_node"]
        md = [f"# Agent WITHOUT the subgraph heuristic, {dataset}/{alg}, τ={args.tau}, β={beta}", "",
              f"`{args.model}`; same targets as `topk_impact.py --max-nodes {args.max_nodes} "
              f"--seed {args.seed}`; global detection after every edit, fresh global "
              "detection judges.", "",
              "| " + " | ".join(cols) + " |", "|" + "---|" * len(cols),
              "| " + " | ".join(f"{r[c]:.3f}" if isinstance(r[c], float) else str(r[c])
                                for c in cols) + " |"]
        f = OUT_DIR / f"topk_impact_{dataset}_{alg}_fullgraph.md"
        f.write_text("\n".join(md) + "\n"); print("\n".join(md)); print(f"→ {f}")
        return

    if args.baselines:
        b = baselines(args.model, dataset, alg, args.tau, beta, args.as_local,
                      args.max_nodes, args.seed)
        OUT_DIR.mkdir(parents=True, exist_ok=True)
        cols = ["sr_global", "hiding_efficiency", "coverage", "mean_cost", "n", "s_per_node"]
        md = [f"# Baselines on the full graph, {dataset}/{alg}, τ={args.tau}, β={beta}", "",
              f"Same targets as `topk_impact.py --max-nodes {args.max_nodes} --seed {args.seed}`; "
              "global detection after every edit, fresh global detection judges.", "",
              "| method | " + " | ".join(cols) + " |", "|---|" + "---|" * len(cols)]
        md += [f"| {m} | " + " | ".join(f"{r[c]:.3f}" if isinstance(r[c], float) else str(r[c])
                                        for c in cols) + " |" for m, r in b.items()]
        f = OUT_DIR / f"topk_impact_{dataset}_{alg}_baselines.md"
        f.write_text("\n".join(md) + "\n"); print("\n".join(md)); print(f"→ {f}")
        return

    header = []
    if args.zero_edit:
        rate, n = zero_edit_rate(args.model, dataset, alg, args.tau, beta,
                                 args.as_local, args.max_nodes, args.seed)
        header = [f"Zero-edit success (detector alone): {rate:.3f} over {n} nodes", ""]
        print(header[0], flush=True)

    rows = run(args.model, dataset, alg, args.tau, beta, args.top_ks,
               force_local=args.as_local, max_nodes=args.max_nodes,
               anchors=args.anchors, seed=args.seed)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    # vote/greedy with policy anchors is tab:topk and keeps the historical file
    # name (FastGreedy is deterministic, so the sweep measures the subgraph cut
    # and not detector noise: Louvain alone "hides" 18.5 % of vote's targets).
    stem = ("topk_impact" if (dataset, alg, args.anchors) == ("vote", "greedy", "policy")
            else f"topk_impact_{dataset}_{alg}_{args.anchors}")
    title = f"Top-K impact — {dataset}/{alg} τ={args.tau} β={beta} ({args.anchors} anchors)"
    plot(rows, OUT_DIR / f"{stem}.png", title)
    text = to_markdown(rows).replace("# Top-K impact", "# Top-K impact\n\n"
                                     f"`{args.model}` on {dataset}/{alg}, τ={args.tau}, "
                                     f"β={beta}, anchors={args.anchors}\n\n" + "\n".join(header))
    (OUT_DIR / f"{stem}.md").write_text(text)
    print("\n" + text)
    print(f"\n→ {OUT_DIR/(stem + '.md')}, {OUT_DIR/(stem + '.png')}")


if __name__ == "__main__":
    main()
