"""
Evaluate Minimal-Feature, Community-Free, 1-Feature, and 0-Feature Agents
across Modularity (`greedy`, `louvain`) AND Non-Modularity (`walktrap`, `infomap`, `label_propagation`)
detectors on `polb` and `football`.

Feature sets compared:
  - full (8 feats)      : [] (all 8 features)
  - drop58 (6 feats)    : [5,8] (0 community-detector features! Purely topological!)
  - drop345678 (2 feats): [3,4,5,6,7,8] (ONLY [degree_percentile, is_target])
  - drop2345678 (1 feat): [2,3,4,5,6,7,8] (ONLY [degree_percentile])
  - drop1345678 (1 feat): [1,3,4,5,6,7,8] (ONLY [is_target])
  - drop12345678 (0 f.) : [1,2,3,4,5,6,7,8] (All-zero features — pure uniform random over valid actions)

Outputs:
  outputs/analysis/minimal_features_study.json
  outputs/analysis/minimal_features_study.md
"""

import json
import random
import sys
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from experiments.test import build_trainer
from src.environment.base import ADD

OUT_JSON = ROOT / "outputs" / "analysis" / "minimal_features_study.json"
OUT_MD = ROOT / "outputs" / "analysis" / "minimal_features_study.md"

MODEL_SUFFIXES = [
    ("8-feat (Full)", ""),
    ("6-feat (No-Comm `drop58`)", "_drop58"),
    ("2-feat (`[deg, is_target]`)", "_drop345678"),
    ("1-feat (`[deg]` only)", "_drop2345678"),
    ("1-feat (`[is_target]` only)", "_drop1345678"),
    ("0-feat (Feature-less)", "_drop12345678"),
]
MODELS = [(lbl, f"seed_0{suf}") for lbl, suf in MODEL_SUFFIXES]

ALGS = ["greedy", "louvain", "walktrap", "infomap", "label_propagation"]


def eval_ckpt(ckpt_path: Path, ds: str, alg: str, seed: int = 42) -> dict:
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)

    trainer, env = build_trainer(str(ckpt_path), ds, alg, 0.5, None, top_k=None, goal_check=1)
    g0 = env.original_graph
    eligible = [
        u for u in sorted(env.node_community)
        if len(set(g0.neighbors(u)) & (set(env.node_community[u]) - {u})) > 0
    ]

    srs, hes, ks, he_ks, add_pcts, costs = [], [], [], [], [], []
    eps = []
    for u in eligible:
        random.seed(seed + u)
        trainer._set_task(u)
        env.reset()
        orig_nbrs = set(g0.neighbors(u))
        orig_intra = orig_nbrs & set(env.inside_set)
        deg0 = max(1, len(orig_nbrs))
        idg0 = max(1, len(orig_intra))

        hidden = 0
        steps = 0
        n_adds = 0
        for step_idx in range(1, env.max_steps + 1):
            with torch.no_grad():
                sel = trainer._select(greedy=True)
            if sel is None:
                break
            if sel["mode"] == ADD:
                n_adds += 1
            consumed, _ = env.apply_action(sel["node"])
            if consumed == 0:
                break
            env.update_graph_info()
            steps = step_idx
            env.new_community_structure = env.detection.compute_community(env.graph)
            g_flag, _ = env.problem.eval_goal(env)
            if g_flag:
                hidden = 1
                break

        now_nbrs = set(env.graph.neighbors(u))
        cut = len(orig_intra - (now_nbrs & orig_intra))
        k_u = max(0.0, 1.0 - cut / idg0)
        he = max(0.0, 1.0 - steps / deg0) if hidden else 0.0
        srs.append(hidden)
        hes.append(he)
        ks.append(k_u)
        he_ks.append(he * k_u)
        add_pcts.append(n_adds / max(1, steps))
        costs.append(steps)
        eps.append({"u": int(u), "deg": int(deg0), "hidden": int(hidden), "cost": int(steps), "he": float(he), "k": float(k_u), "add_frac": float(n_adds / max(1, steps))})

    return {
        "sr": float(np.mean(srs)),
        "he": float(np.mean(hes)),
        "k": float(np.mean(ks)),
        "he_k": float(np.mean(he_ks)),
        "add_pct": float(np.mean(add_pcts)),
        "cost": float(np.mean(costs)),
        "episodes": eps,
    }


def main():
    import argparse
    global MODELS, OUT_JSON, OUT_MD
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", nargs="+", type=int, default=[0])
    ap.add_argument("--datasets", nargs="+", default=["polb", "football"])
    ap.add_argument("--out-suffix", default="")
    args = ap.parse_args()
    MODELS = [(f"{lbl} s{sd}", f"seed_{sd}{suf}") for sd in args.seeds for lbl, suf in MODEL_SUFFIXES]
    if args.out_suffix:
        OUT_JSON = OUT_JSON.with_name(f"minimal_features_study_{args.out_suffix}.json")
        OUT_MD = OUT_MD.with_name(f"minimal_features_study_{args.out_suffix}.md")
    out_data = {}
    md = [
        "# Minimal-Feature, Community-Free & Feature-Less Agent Study",
        "",
        "Evaluating how few node features are needed, whether removing community-derived features (`drop58`)",
        "or reducing to 1–2 purely topological features (`[deg, is_target]` or `[deg]` alone) improves",
        "**zero-shot transfer across non-modularity detectors** (`walktrap`, `infomap`, `label_propagation`).",
        "",
    ]

    for ds in args.datasets:
        out_data[ds] = {}
        for label, folder in MODELS:
            ckpt = ROOT / "outputs" / "training" / "gated_ppo" / ds / "greedy" / folder / "best.pth"
            if not ckpt.exists():
                continue
            out_data[ds][folder] = {"label": label, "algs": {}}
            for alg in ALGS:
                print(f"Evaluating {ds} | {folder} -> {alg} ...")
                res = eval_ckpt(ckpt, ds, alg)
                out_data[ds][folder]["algs"][alg] = res

        # Build summary table across all 5 detectors for ds
        md.append(f"## Dataset: `{ds}` (trained on `greedy`, evaluated zero-shot across 5 detectors)")
        md.append("")
        md.append("| Feature Set | `greedy` HE (HE_k) | `louvain` HE (HE_k) | `walktrap` HE (HE_k) | `infomap` HE (HE_k) | `label_prop` HE (HE_k) | **5-Alg Mean HE** ↑ | **5-Alg Mean HE_k** ↑ | ADD % |")
        md.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|")

        for label, folder in MODELS:
            if folder not in out_data[ds]:
                continue
            algs_d = out_data[ds][folder]["algs"]
            mean_he = float(np.mean([algs_d[a]["he"] for a in ALGS]))
            mean_hek = float(np.mean([algs_d[a]["he_k"] for a in ALGS]))
            mean_add = float(np.mean([algs_d[a]["add_pct"] for a in ALGS]))
            out_data[ds][folder]["mean_he"] = mean_he
            out_data[ds][folder]["mean_he_k"] = mean_hek

            cells = [f"{algs_d[a]['he']:.3f} ({algs_d[a]['he_k']:.3f})" for a in ALGS]
            md.append(
                f"| {label} | {cells[0]} | {cells[1]} | {cells[2]} | {cells[3]} | {cells[4]} "
                f"| **{mean_he:.3f}** | **{mean_hek:.3f}** | {mean_add*100:.0f}% |"
            )
        md.append("")

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(out_data, indent=2))
    OUT_MD.write_text("\n".join(md) + "\n")
    print(f"Saved -> {OUT_JSON.relative_to(ROOT)} and {OUT_MD.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
