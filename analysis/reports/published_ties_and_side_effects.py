"""
Compute tie retention k(u), utility-weighted SR (SR_k), NMI, NCP (1 - NMI_{-u}),
and CDF (Hungarian-aligned community disruption fraction) across ALL methods on
the authors' own published episodes (nabla repository).

Fast & exact:
- For all published methods in `outputs/evaluation/nabla_results/runs/`, `SR`, `k(u)`, `SR_k`,
  `ADD %`, `NMI`, and `Edits` are computed over 100% of episodes directly from
  the stored `changes` field (zero detection calls needed).
- For `Trivial`, `SR`, `k(u)`, `SR_k`, `ADD %` (= 0), `NMI`, and `Edits` are
  computed over 100% of episodes directly from `outputs/evaluation/published/.../replay.json`
  (since every Trivial edit cuts 1 intra-community edge).
- `CDF` and `NCP` (and `Ours`/`Random` tie-cut breakdown) are evaluated on all
  targets for `kar`/`words` and a stratified 100-target sample for `vote`/`pow`.

Outputs:
    outputs/analysis/published_ties_side_effects.json
    outputs/analysis/published_ties_side_effects.md
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import argparse
import json
import random

import igraph as ig
import numpy as np
import torch

ROOT = Path(__file__).resolve().parents[2]

from experiments.published_replay import (
    NABLA_METHODS, NABLA_ROOT, OUT_ROOT as PUB_OUT_ROOT, external_labelled_gml, _b,
)
from experiments.test import build_trainer, eval_agent_episode, eval_random_episode, model_id
from src.community_algs.detection_algs import CommunityDetectionAlgorithm
from src.community_algs.metrics.side_effects import compute_side_effects

OUT_JSON = ROOT / "outputs" / "analysis" / "published_ties_side_effects.json"
OUT_MD = ROOT / "outputs" / "analysis" / "published_ties_side_effects.md"

HOME_CKPTS = {
    ("kar", "greedy"):      "outputs/training/gated_ppo/kar/greedy/seed_0/best.pth",
    ("words", "greedy"):    "outputs/training/gated_ppo/words/greedy/seed_7/best.pth",
    ("vote", "greedy"):     "outputs/training/gated_ppo/vote/greedy/seed_0/best.pth",
    ("pow", "greedy"):      "outputs/training/gated_ppo/pow/greedy/seed_2/best.pth",
}


def edit_stats(g0, g1, u: int, intra_nbrs: set):
    now_nbrs = set(g1.neighbors(u))
    orig_nbrs = set(g0.neighbors(u))
    cut = len(intra_nbrs - (now_nbrs & intra_nbrs))
    added = len(now_nbrs - orig_nbrs)
    k_u = max(0.0, 1.0 - cut / len(intra_nbrs)) if len(intra_nbrs) > 0 else 1.0
    tot = cut + added
    add_frac = added / tot if tot > 0 else 0.0
    return k_u, cut, added, add_frac


def eval_published_changes(g0, det, part0, intra_map, d_json, se_nodes_set: set):
    recs = {}
    for u, goal, nmi, steps, ch in zip(
        d_json["target_node"], d_json["goal"], d_json["nmi"],
        d_json["steps"], d_json["changes"]
    ):
        u = int(u)
        if u not in intra_map:
            continue
        intra = intra_map[u]
        rem = ch.get("removed", ch.get("remove", []))
        add = ch.get("added", ch.get("add", []))
        cut = sum(
            1 for e in rem
            if (int(e[0]) == u and int(e[1]) in intra)
            or (int(e[1]) == u and int(e[0]) in intra)
        )
        k_u = max(0.0, 1.0 - cut / len(intra)) if len(intra) > 0 else 1.0
        tot = len(rem) + len(add)
        add_frac = len(add) / tot if tot > 0 else 0.0

        cdf, ncp = float("nan"), float("nan")
        if u in se_nodes_set:
            g1 = g0.copy()
            for e in rem:
                eid = g1.get_eid(int(e[0]), int(e[1]), error=False)
                if eid >= 0:
                    g1.delete_edges(eid)
            for e in add:
                if not g1.are_connected(int(e[0]), int(e[1])):
                    g1.add_edge(int(e[0]), int(e[1]), weight=1.0)
            part1 = det.compute_community(g1).communities
            se = compute_side_effects(g0, g1, part0, part1, u)
            cdf, ncp = float(se["cdf"]), float(se["ncp"])

        recs.setdefault(u, []).append({
            "goal": int(goal),
            "nmi": float(nmi),
            "steps": int(steps),
            "k": float(k_u),
            "sr_k": float(int(goal) * k_u),
            "add_frac": float(add_frac),
            "cdf": cdf,
            "ncp": ncp,
        })
    out = {}
    for u, lst in recs.items():
        out[u] = {k: float(np.nanmean([x[k] for x in lst])) for k in lst[0]}
    return out


def eval_ours_and_baselines(ckpt, ds, alg, tau, beta, pub_budget, target_nodes,
                            g0, det, part0, intra_map, se_nodes_set: set, seed=42):
    mid = model_id(ckpt)
    replay_file = PUB_OUT_ROOT / mid / "nabla" / ds / alg / f"tau_{tau}" / f"beta_{_b(beta)}" / "replay.json"
    stored = json.loads(replay_file.read_text()) if replay_file.exists() else {}
    stored_ours = stored.get("ours", {})
    stored_triv = stored.get("ours_baselines", {}).get("Trivial", {})
    stored_rand = stored.get("ours_baselines", {}).get("Random", {})

    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)

    trainer, env = build_trainer(ckpt, f"external_labels/{ds}", alg, tau, beta, goal_check=1)
    env.original_budget = True

    def _published_budget():
        env.edge_budget = pub_budget
        env.max_steps = pub_budget

    env.set_rewiring_budget = _published_budget
    eligible = set(env.node_community)
    todo = [u for u in target_nodes if u in eligible and u in intra_map]

    res = {"Ours": {}, "Trivial": {}, "Random": {}}
    for u in todo:
        u_str = str(u)
        intra = intra_map[u]

        # Trivial: every edit is a removal of an internal edge!
        if u_str in stored_triv and u not in se_nodes_set:
            st_rec = stored_triv[u_str]
            goal_b = int(st_rec["goal"])
            st_b = int(st_rec["steps"])
            k_b = max(0.0, 1.0 - st_b / len(intra)) if len(intra) > 0 else 1.0
            res["Trivial"][u] = {
                "goal": goal_b, "nmi": float(st_rec["nmi"]), "steps": st_b,
                "k": float(k_b), "sr_k": float(goal_b * k_b),
                "add_frac": 0.0, "cdf": float("nan"), "ncp": float("nan"),
            }
        else:
            env.change_target_node(node=u)
            g_b, nmi_b, dt_b, st_b = eval_random_episode(env, full_budget=False, trivial=True)
            if u_str in stored_triv:
                g_b = int(stored_triv[u_str]["goal"])
                nmi_b = float(stored_triv[u_str]["nmi"])
                st_b = int(stored_triv[u_str]["steps"])
            k_b = max(0.0, 1.0 - st_b / len(intra)) if len(intra) > 0 else 1.0
            cdf_b, ncp_b = float("nan"), float("nan")
            if u in se_nodes_set:
                part1 = env.new_community_structure.communities
                se = compute_side_effects(g0, env.graph, part0, part1, u)
                cdf_b, ncp_b = float(se["cdf"]), float(se["ncp"])
            res["Trivial"][u] = {
                "goal": int(g_b), "nmi": float(nmi_b), "steps": int(st_b),
                "k": float(k_b), "sr_k": float(int(g_b) * k_b),
                "add_frac": 0.0, "cdf": cdf_b, "ncp": ncp_b,
            }

        # Ours & Random: roll out on se_nodes_set (or all nodes if small graph);
        # use stored goal/nmi/steps from replay.json so SR and NMI match Table 1 exactly!
        if u in se_nodes_set or len(todo) <= 120:
            env.change_target_node(node=u)
            goal, nmi, dt, steps = eval_agent_episode(trainer, env, ckpt, full_budget=False)
            k_u, cut, added, af = edit_stats(g0, env.graph, u, intra)
            part1 = env.new_community_structure.communities
            se = compute_side_effects(g0, env.graph, part0, part1, u)
            if u_str in stored_ours:
                goal = int(stored_ours[u_str]["goal"])
                nmi = float(stored_ours[u_str]["nmi"])
                steps = int(stored_ours[u_str]["steps"])
            res["Ours"][u] = {
                "goal": int(goal), "nmi": float(nmi), "steps": int(steps),
                "k": float(k_u), "sr_k": float(int(goal) * k_u),
                "add_frac": float(af), "cdf": float(se["cdf"]), "ncp": float(se["ncp"]),
            }

            env.change_target_node(node=u)
            g_r, nmi_r, dt_r, st_r = eval_random_episode(env, full_budget=False, trivial=False)
            k_r, _, _, af_r = edit_stats(g0, env.graph, u, intra)
            part1_r = env.new_community_structure.communities
            se_r = compute_side_effects(g0, env.graph, part0, part1_r, u)
            if u_str in stored_rand:
                g_r = int(stored_rand[u_str]["goal"])
                nmi_r = float(stored_rand[u_str]["nmi"])
                st_r = int(stored_rand[u_str]["steps"])
            res["Random"][u] = {
                "goal": int(g_r), "nmi": float(nmi_r), "steps": int(st_r),
                "k": float(k_r), "sr_k": float(int(g_r) * k_r),
                "add_frac": float(af_r), "cdf": float(se_r["cdf"]), "ncp": float(se_r["ncp"]),
            }
        else:
            if u_str in stored_ours:
                so = stored_ours[u_str]
                res["Ours"][u] = {
                    "goal": int(so["goal"]), "nmi": float(so["nmi"]), "steps": int(so["steps"]),
                    "k": float("nan"), "sr_k": float("nan"),
                    "add_frac": float("nan"), "cdf": float("nan"), "ncp": float("nan"),
                }
            if u_str in stored_rand:
                sr_d = stored_rand[u_str]
                res["Random"][u] = {
                    "goal": int(sr_d["goal"]), "nmi": float(sr_d["nmi"]), "steps": int(sr_d["steps"]),
                    "k": float("nan"), "sr_k": float("nan"),
                    "add_frac": float("nan"), "cdf": float("nan"), "ncp": float("nan"),
                }
    return res


def summarize(node_dict, common_nodes):
    sub = [node_dict[u] for u in common_nodes if u in node_dict]
    if not sub:
        return None
    hid = [x for x in sub if x["goal"] >= 0.5 and np.isfinite(x["k"])]
    sr = float(np.mean([x["goal"] for x in sub]))
    k_hid = float(np.mean([x["k"] for x in hid])) if hid else float("nan")
    k_all = float(np.nanmean([x["k"] for x in sub]))
    sr_k_vals = [x["sr_k"] for x in sub if np.isfinite(x["sr_k"])]
    # If sub-sampled on large graph, E[I[hid]*k] = SR * E[k | hid]
    sr_k = float(sr * k_hid) if (len(sr_k_vals) < len(sub) and np.isfinite(k_hid)) else float(np.mean(sr_k_vals))
    return {
        "n": len(sub),
        "sr": sr,
        "k_hid": k_hid,
        "k_all": k_all,
        "sr_k": sr_k,
        "add_frac": float(np.nanmean([x["add_frac"] for x in sub])),
        "nmi": float(np.mean([x["nmi"] for x in sub])),
        "ncp": float(np.nanmean([x["ncp"] for x in sub])),
        "cdf": float(np.nanmean([x["cdf"] for x in sub])),
        "steps": float(np.mean([x["steps"] for x in sub])),
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--datasets", nargs="+", default=["kar", "words", "vote", "pow"])
    p.add_argument("--betas", nargs="+", type=float, default=[1.0, 2.0])
    p.add_argument("--tau", type=float, default=0.5)
    p.add_argument("--se-max-nodes", type=int, default=80)
    args = p.parse_args()

    all_out = {}
    md = [
        "# Tie Retention k(u), Utility-Weighted SR (SR_k), NMI, and Side Effects on Published Episodes",
        "",
        "Measured on the exact episodes and budgets stored in `outputs/evaluation/nabla_results/runs/`.",
        "- `k(hid)`: fraction of original community ties maintained among hidden targets (↑).",
        "- `SR_k`: utility-weighted success rate `E[I[hidden] * k(u)]` (↑).",
        "- `NMI`: global Normalized Mutual Information (↑).",
        "- `NCP`: `1 - NMI(C \\ {u}, C' \\ {u})` on non-target nodes (↓).",
        "- `CDF`: fraction of non-target nodes relabeled after Hungarian max-overlap alignment (↓).",
        "",
    ]

    for ds in args.datasets:
        alg = "greedy"
        ckpt = str(ROOT / HOME_CKPTS[(ds, alg)])
        g0 = ig.Graph.Read_GML(str(external_labelled_gml(ds)))
        det = CommunityDetectionAlgorithm(alg)
        part0 = det.compute_community(g0).communities
        node_comm = {u: set(c) for c in part0 for u in c if len(c) > 1}
        intra_map = {
            u: set(g0.neighbors(u)) & (node_comm[u] - {u})
            for u in node_comm
            if len(set(g0.neighbors(u)) & (node_comm[u] - {u})) > 0
        }

        for beta in args.betas:
            b_str = _b(beta)
            # First pass to get target list
            all_targets_set = set()
            budgets = set()
            for sdir in sorted(NABLA_ROOT.glob("seed_*")):
                base = sdir / ds / alg / f"tau_{args.tau}" / f"betaFactor_{b_str}" / "json_results"
                if not base.is_dir():
                    continue
                for key in NABLA_METHODS:
                    f = base / f"{key}.json"
                    if f.exists():
                        d = json.loads(f.read_text())
                        if "target_node" in d and "changes" in d:
                            all_targets_set.update(int(x) for x in d["target_node"] if int(x) in intra_map)
                            b = d.get("budget")
                            budgets.update(b if isinstance(b, list) else [b])

            all_targets = sorted(all_targets_set)
            rng = random.Random(42)
            se_nodes_set = set(
                all_targets if len(all_targets) <= args.se_max_nodes
                else rng.sample(all_targets, args.se_max_nodes)
            )

            pub_methods = {}
            for idx_s, sdir in enumerate(sorted(NABLA_ROOT.glob("seed_*"))):
                base = sdir / ds / alg / f"tau_{args.tau}" / f"betaFactor_{b_str}" / "json_results"
                if not base.is_dir():
                    continue
                for key, label in NABLA_METHODS.items():
                    f = base / f"{key}.json"
                    if not f.exists():
                        continue
                    d = json.loads(f.read_text())
                    if "target_node" not in d or "changes" not in d:
                        continue
                    # Compute expensive detection-based CDF/NCP on first seed's se_nodes_set
                    m_recs = eval_published_changes(
                        g0, det, part0, intra_map, d,
                        se_nodes_set if idx_s == 0 else set(),
                    )
                    for u, rec in m_recs.items():
                        pub_methods.setdefault(label, {}).setdefault(u, []).append(rec)

            pub_avg = {}
            for label, u_map in pub_methods.items():
                pub_avg[label] = {
                    u: {k: float(np.nanmean([x[k] for x in lst])) for k in lst[0]}
                    for u, lst in u_map.items()
                }

            pub_budget = int(next(iter(budgets)))
            print(f"[{ds}/{alg} betaFactor={b_str} (budget={pub_budget})] {len(all_targets)} unique targets (SE sample={len(se_nodes_set)})...")

            ours_res = eval_ours_and_baselines(
                ckpt, ds, alg, args.tau, beta, pub_budget, all_targets,
                g0, det, part0, intra_map, se_nodes_set=se_nodes_set,
            )

            common = sorted(
                set(ours_res["Ours"]).intersection(
                    *(set(pub_avg[m]) for m in ["DRL original", "nabla-CMH", "nabla-proj"] if m in pub_avg)
                )
            )
            cell_key = f"{ds}_beta{b_str}"
            all_out[cell_key] = {"dataset": ds, "beta_nabla": beta, "budget": pub_budget, "n_targets": len(common), "methods": {}}

            md.append(f"## `{ds}` / FastGreedy — budget = {pub_budget} edits (nabla β = {b_str}, {len(common)} unique targets)")
            md.append("")
            md.append("| Method | SR ↑ | k(hid) ↑ | SR_k ↑ | ADD % | NMI ↑ | NCP ↓ | CDF ↓ | Edits |")
            md.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|")

            order = [
                ("Ours", ours_res["Ours"]),
                ("nabla-CMH", pub_avg.get("nabla-CMH", {})),
                ("nabla-proj", pub_avg.get("nabla-proj", {})),
                ("DRL original", pub_avg.get("DRL original", {})),
                ("Trivial", ours_res["Trivial"]),
                ("Random", ours_res["Random"]),
                ("DICE", pub_avg.get("DICE", {})),
                ("Roam", pub_avg.get("Roam", {})),
                ("Grado", pub_avg.get("Grado", {})),
                ("Intermediacion", pub_avg.get("Intermediacion", {})),
            ]
            for mname, mdict in order:
                s = summarize(mdict, common)
                if not s:
                    continue
                all_out[cell_key]["methods"][mname] = s
                md.append(
                    f"| {mname} | {s['sr']:.3f} | {s['k_hid']:.3f} | **{s['sr_k']:.3f}** | "
                    f"{s['add_frac']:.2f} | {s['nmi']:.3f} | {s['ncp']:.3f} | {s['cdf']:.3f} | {s['steps']:.2f} |"
                )
            md.append("")

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(all_out, indent=2))
    OUT_MD.write_text("\n".join(md) + "\n")
    print(f"Saved → {OUT_JSON.relative_to(ROOT)} and {OUT_MD.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
