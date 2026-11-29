"""
Train and evaluate the new Reward Function Variants (`he_aligned`, `he_k`,
`he_k_shaped`) against the baseline reward (`base`: `CrispHidingProblemV3`).

What this tests:
  1. Does `he_aligned` (degree-scaled step penalty + HE bonus) reduce edit count
     and boost raw HE?
  2. Does `he_k` (asymmetric penalty for cutting intra-community ties + terminal
     HE_k bonus) eliminate the remove-only seed collapse (e.g. `vote/greedy/seed_0`,
     `football/louvain`) and dominate on the `(HE, k(u))` and `HE_k` front?
  3. Does `he_k_shaped` (adding Ng et al. potential-based similarity shaping
     `eta * (sim_{t-1} - sim_t)`) speed up learning and improve performance on
     stochastic/dense cells?
  4. How well do policies trained with `he_k` / `he_k_shaped` transfer zero-shot
     to unseen NON-MODULARITY detectors (`walktrap`, `infomap`, `label_propagation`)?

Saves checkpoints under separate run tags (`rw-he_aligned`, `rw-he_k`, `rw-he_k_shaped`)
so canonical thesis checkpoints are never touched.

Outputs:
    outputs/analysis/reward_functions_study.json
    outputs/analysis/reward_functions_study.md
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

from src.agent.gated_ppo_trainer import GatedPPOTrainer
from src.community_algs.metrics.side_effects import compute_side_effects
from src.environment.full import GraphEnvironmentV2
from src.problems.reward_variants import REWARD_VARIANTS

OUT_JSON = ROOT / "outputs" / "analysis" / "reward_functions_study.json"
OUT_MD = ROOT / "outputs" / "analysis" / "reward_functions_study.md"


FRESH_BASE = False


def train_or_load(ds: str, alg: str, seed: int, rw_name: str, episodes: int = 4000, resume: bool = True) -> Path:
    if rw_name == "base" and not FRESH_BASE:
        ckpt = ROOT / "outputs" / "training" / "gated_ppo" / ds / alg / f"seed_{seed}" / "best.pth"
        if ckpt.exists():
            return ckpt
    run_tag = ("rwbase" if FRESH_BASE else "") if rw_name == "base" else f"rw{rw_name.replace('_', '')}"
    out_dir = ROOT / "outputs" / "training" / "gated_ppo" / ds / alg / (f"seed_{seed}_{run_tag}" if run_tag else f"seed_{seed}")
    best_pth = out_dir / "best.pth"
    if resume and (out_dir / "training_results.json").exists() and best_pth.exists():
        print(f"  [skip train] {out_dir.relative_to(ROOT)} exists")
        return best_pth

    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)

    graph_path = str(ROOT / "dataset" / "data" / f"{ds}.gml")
    problem = REWARD_VARIANTS[rw_name]()
    env = GraphEnvironmentV2(
        graph_path=graph_path,
        community_detection_algorithm=alg,
        beta=None,
        tau=0.5,
        problem=problem,
        original_budget=False,
    )
    trainer = GatedPPOTrainer(
        env,
        seed=seed,
        mode_order="free",
        run_tag=run_tag,
        arch="single",
        encoder="gatv2",
        num_layers=2,
        hidden_size=128,
    )
    print(f"  [train] {ds}/{alg} seed={seed} reward={rw_name} ({episodes} eps) -> {out_dir.relative_to(ROOT)}")
    log = trainer.train(episodes)
    trainer._save_log(log)
    return best_pth if best_pth.exists() else (out_dir / "last.pth")


def evaluate_policy_cell(ckpt_path: Path, eval_ds: str, eval_alg: str,
                         max_nodes: int = 120, seed: int = 42) -> dict:
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)

    graph_path = str(ROOT / "dataset" / "data" / f"{eval_ds}.gml")
    env = GraphEnvironmentV2(
        graph_path=graph_path,
        community_detection_algorithm=eval_alg,
        beta=None,
        tau=0.5,
        problem=REWARD_VARIANTS["base"](),
        original_budget=False,
    )
    env.goal_check = 1
    trainer = GatedPPOTrainer(env, seed=seed, arch="single", encoder="gatv2", num_layers=2, hidden_size=128)
    ckpt = torch.load(str(ckpt_path), map_location=trainer.device)
    trainer.policy.load_state_dict(ckpt["model"])
    trainer.policy.eval()

    g0 = env.original_graph
    part0 = env.original_community_structure.communities
    eligible = [
        u for u in sorted(env.node_community)
        if len(set(g0.neighbors(u)) & (set(env.node_community[u]) - {u})) > 0
    ]
    rng = random.Random(seed)
    nodes = sorted(rng.sample(eligible, min(max_nodes, len(eligible))))

    goals, hes, he_ks, ks_hid, ks_all, add_fracs, costs, nmis, ncps, cdfs = (
        [], [], [], [], [], [], [], [], [], []
    )

    eps = []
    for u in nodes:
        random.seed(seed + u)
        trainer._set_task(u)
        env.reset()
        orig_nbrs = set(g0.neighbors(u))
        orig_intra = orig_nbrs & set(env.inside_set)
        deg0 = max(1, len(orig_nbrs))
        idg0 = max(1, len(orig_intra))

        # Roll out greedy episode with per-step goal check
        hidden = 0
        steps_used = 0
        for step_idx in range(1, env.max_steps + 1):
            with torch.no_grad():
                sel = trainer._select(greedy=True)
            if sel is None:
                break
            consumed, _ = env.apply_action(sel["node"])
            if consumed == 0:
                break
            env.update_graph_info()
            steps_used = step_idx
            env.new_community_structure = env.detection.compute_community(env.graph)
            g_flag, _ = env.problem.eval_goal(env)
            if g_flag:
                hidden = 1
                break

        now_nbrs = set(env.graph.neighbors(u))
        cut = len(orig_intra - (now_nbrs & orig_intra))
        added = len(now_nbrs - orig_nbrs)
        k_u = max(0.0, 1.0 - cut / idg0)
        tot_ed = cut + added
        af = added / tot_ed if tot_ed > 0 else 0.0
        he_u = max(0.0, 1.0 - steps_used / deg0) if hidden else 0.0

        part1 = env.new_community_structure.communities
        nmi_u = float(env.calculate_nmi() or 0.0)
        se = compute_side_effects(g0, env.graph, part0, part1, u)

        goals.append(hidden)
        hes.append(he_u)
        he_ks.append(he_u * k_u)
        ks_all.append(k_u)
        add_fracs.append(af)
        nmis.append(nmi_u)
        ncps.append(float(se["ncp"]))
        cdfs.append(float(se["cdf"]))
        eps.append({"u": int(u), "deg": int(deg0), "deg_int": int(len(orig_intra)), "hidden": int(hidden), "cost": int(steps_used), "he": float(he_u), "k": float(k_u), "add_frac": float(af), "nmi": nmi_u, "ncp": float(se["ncp"]), "cdf": float(se["cdf"])})
        if hidden:
            ks_hid.append(k_u)
            costs.append(steps_used)

    return {
        "n": len(nodes),
        "sr": float(np.mean(goals)),
        "he": float(np.mean(hes)),
        "he_k": float(np.mean(he_ks)),
        "k_hid": float(np.mean(ks_hid)) if ks_hid else float("nan"),
        "k_all": float(np.mean(ks_all)),
        "add_frac": float(np.mean(add_fracs)),
        "mean_cost": float(np.mean(costs)) if costs else float("nan"),
        "nmi": float(np.mean(nmis)),
        "ncp": float(np.mean(ncps)),
        "cdf": float(np.mean(cdfs)),
        "episodes": eps,
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--episodes", type=int, default=4000)
    p.add_argument("--max-nodes", type=int, default=120)
    p.add_argument("--seeds", nargs="+", type=int, default=[0])
    p.add_argument("--rewards", nargs="+", default=["base", "he_aligned", "he_k", "he_k_shaped"])
    p.add_argument("--out-suffix", default="", help="appended to the output file names")
    p.add_argument("--fresh-base", action="store_true", help="train base with this script (4000 eps, tag rwbase) instead of reusing thesis checkpoints")
    p.add_argument("--cells", nargs="+", default=None, help="subset like polb/greedy football/louvain")
    args = p.parse_args()
    global OUT_JSON, OUT_MD, FRESH_BASE
    FRESH_BASE = args.fresh_base
    if args.out_suffix:
        OUT_JSON = OUT_JSON.with_name(f"reward_functions_study_{args.out_suffix}.json")
        OUT_MD = OUT_MD.with_name(f"reward_functions_study_{args.out_suffix}.md")

    # Cells to train and compare (football/louvain and vote/greedy are where the base
    # reward collapsed to remove-only on seed 0).
    cells = [
        ("polb", "greedy", ["greedy", "walktrap", "infomap", "label_propagation"]),
        ("football", "greedy", ["greedy", "walktrap", "infomap", "label_propagation"]),
        ("football", "louvain", ["louvain", "greedy", "walktrap", "infomap"]),
        ("vote", "greedy", ["greedy", "louvain", "walktrap", "infomap", "label_propagation"]),
        ("kar", "greedy", ["greedy", "louvain", "walktrap", "infomap", "label_propagation"]),
        ("words", "greedy", ["greedy", "louvain", "walktrap", "infomap", "label_propagation"]),
        ("polb", "louvain", ["louvain", "greedy", "walktrap", "infomap", "label_propagation"]),
    ]
    if args.cells:
        cells = [c for c in cells if f"{c[0]}/{c[1]}" in args.cells]
    train_Specs = [(ds, alg, s, ev) for s in args.seeds for ds, alg, ev in cells]
    rewards = args.rewards

    all_res = {}
    md = [
        "# Reward Function Study: Base vs. HE-Aligned vs. Utility-Weighted `HE_k` vs. Shaped `HE_k`",
        "",
        "All policies share the exact same single-head GATv2 architecture, features, seed, and `eval_goal`.",
        "Only the training reward changes (`src/problems/reward_variants.py`).",
        "",
    ]

    for ds, train_alg, seed, eval_algs in train_Specs:
        ckpts = {}
        for rw in rewards:
            ckpts[rw] = train_or_load(ds, train_alg, seed, rw, episodes=args.episodes)

        for eval_alg in eval_algs:
            cell_key = f"train:{ds}/{train_alg}(s{seed}) -> eval:{ds}/{eval_alg}"
            print(f"\n=== Evaluating {cell_key} ===")
            all_res[cell_key] = {}
            md.append(f"## `{cell_key}`")
            md.append("")
            md.append("| Reward Function | SR ↑ | HE ↑ | k(hid) ↑ | **HE_k** ↑ | ADD % | Cost ↓ | NMI ↑ | NCP ↓ | CDF ↓ |")
            md.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")

            for rw in rewards:
                s = evaluate_policy_cell(ckpts[rw], ds, eval_alg, max_nodes=args.max_nodes)
                all_res[cell_key][rw] = s
                print(
                    f"  {rw:12s} | SR={s['sr']:.3f} | HE={s['he']:.3f} | k={s['k_hid']:.3f} "
                    f"| HE_k={s['he_k']:.3f} | ADD%={s['add_frac']:.2f} | Cost={s['mean_cost']:.2f} | CDF={s['cdf']:.3f}"
                )
                md.append(
                    f"| `{rw}` | {s['sr']:.3f} | {s['he']:.3f} | {s['k_hid']:.3f} "
                    f"| **{s['he_k']:.3f}** | {s['add_frac']:.2f} | {s['mean_cost']:.2f} "
                    f"| {s['nmi']:.3f} | {s['ncp']:.3f} | {s['cdf']:.3f} |"
                )
            md.append("")

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(all_res, indent=2))
    OUT_MD.write_text("\n".join(md) + "\n")
    print(f"Saved → {OUT_JSON.relative_to(ROOT)} and {OUT_MD.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
