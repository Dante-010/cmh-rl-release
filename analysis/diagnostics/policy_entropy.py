"""
Policy entropy, decomposed — is a high-entropy policy undecided, or just spread
over interchangeable nodes?

Read-only (no training, no detection beyond the env's own initial partition).
For each trained checkpoint it rebuilds the env, takes the run's own validation
targets, and at the FIRST decision of each episode computes the policy's
distribution over the candidate nodes (the same masked softmax `_select` samples
from). Then:

    H_node   entropy over candidate nodes                (what training logs)
    H_rel    H_node / log|A|, |A| = number of candidates  (1 = uniform)
    H_comm   entropy of the mass aggregated by the candidate's community in the
             env's partition (the target's own community holds the REMOVE ones)
    H_within H_node - H_comm  (chain rule: spread INSIDE the chosen communities)
    *_unif   the same two numbers for a uniform policy over the same candidates
    p_remove mass on REMOVE candidates

Control: the SAME architecture, untrained (fresh init, same seed), on the SAME
targets. Training lowers H_comm well below H_comm_unif while H_within stays
near its uniform value ⇔ the policy has learned WHERE to edit and is
indifferent about WHICH member, which is a high node entropy that is not a
learning failure.

Usage
-----
    python analysis/diagnostics/policy_entropy.py                      # the default run list
    python analysis/diagnostics/policy_entropy.py --runs polblogs:louvain:outputs/training/gated_ppo/polblogs/louvain/seed_0/best.pth
    HIP_VISIBLE_DEVICES="" python analysis/diagnostics/policy_entropy.py   # CPU, when the GPU is busy

Output: outputs/analysis/policy_entropy.{json,md}
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import argparse
import json
import math
import random

import numpy as np
import torch

ROOT = Path(__file__).resolve().parents[2]

from src.agent.gated_ppo_trainer import GatedPPOTrainer            # noqa: E402
from src.environment.full import GraphEnvironmentV2         # noqa: E402
from src.problems.crisp_hiding_v3 import CrispHidingProblemV3       # noqa: E402

OUT = ROOT / "outputs" / "analysis"
TAB = ROOT / "latex" / "tesis_rollback" / "tables" / "entropia.tex"

DEFAULT_RUNS = [
    f"{ds}:{alg}:outputs/training/gated_ppo/{ds}/{alg}/seed_0/best.pth"
    for ds, alg in [("polb", "greedy"), ("football", "greedy"), ("words", "louvain"),
                    ("vote", "greedy"), ("vote", "louvain"), ("celegans", "louvain"),
                    ("email", "louvain"), ("polblogs", "greedy"), ("polblogs", "louvain")]
]


def entropy(p):
    p = p[p > 0]
    return float(-(p * np.log(p)).sum())


def build(ds, alg, ckpt):
    cfg = torch.load(ckpt, map_location="cpu", weights_only=False)["config"]
    random.seed(0); np.random.seed(0); torch.manual_seed(0)
    env = GraphEnvironmentV2(
        graph_path=str(ROOT / "dataset" / "data" / f"{ds}.gml"),
        community_detection_algorithm=alg, beta=None, tau=0.5,
        problem=CrispHidingProblemV3(), original_budget=False,
        budget_cap=cfg.get("budget_cap", 400), horizon_factor=cfg.get("horizon_factor", 2.0),
        horizon_min=cfg.get("horizon_min", 10), patience=cfg.get("patience"))
    env.drop_features = tuple(cfg.get("drop_features", ()))
    env.legacy_features = cfg.get("legacy_features", False)
    tr = GatedPPOTrainer(env, seed=0, arch=cfg.get("arch", "single"),
                         encoder=cfg.get("encoder", "gatv2"),
                         num_layers=cfg.get("num_layers", 2),
                         hidden_size=cfg.get("hidden_size", 128), run_tag="entropy")
    untrained = {k: v.clone() for k, v in tr.policy.state_dict().items()}
    tr.load_checkpoint(ckpt)
    trained = {k: v.clone() for k, v in tr.policy.state_dict().items()}
    return env, tr, trained, untrained


def first_decision(env, tr, node, comm_of):
    """Distribution over candidates at step 0 for target `node`."""
    env.change_target_node(node=node)
    env.reset()
    add_mask, rem_mask = tr._action_masks()[1:]
    data = env.pyg_data
    with torch.no_grad():
        _, add_logits, _, _ = tr.policy(data.x, data.edge_index, env.node_target,
                                        env.episode_context,
                                        edge_attr=getattr(data, "edge_attr", None))
        probs = tr._single_dist(add_logits, add_mask, rem_mask).probs.cpu().numpy()
    valid = (~(add_mask & rem_mask)).cpu().numpy()
    cand = np.flatnonzero(valid)
    p = probs[cand]
    labels = np.array([comm_of.get(int(v), -1 - int(v)) for v in cand])
    _, inv = np.unique(labels, return_inverse=True)
    pc = np.bincount(inv, weights=p)
    uc = np.bincount(inv) / len(cand)
    h_node, h_comm = entropy(p), entropy(pc)
    h_node_u, h_comm_u = math.log(len(cand)), entropy(uc)
    return dict(n_cand=len(cand), n_comm=int(len(pc)),
                h_node=h_node, h_rel=h_node / h_node_u if len(cand) > 1 else float("nan"),
                h_comm=h_comm, h_comm_unif=h_comm_u,
                h_within=h_node - h_comm, h_within_unif=h_node_u - h_comm_u,
                top_comm_mass=float(pc.max()),
                p_remove=float(p[~rem_mask.cpu().numpy()[cand]].sum()))


def run_one(spec, max_nodes):
    ds, alg, ckpt = spec.split(":", 2)
    env, tr, trained, untrained = build(ds, alg, ckpt)
    comm_of = {}
    for i, c in enumerate(env.original_community_structure.communities):
        for v in c:
            comm_of[int(v)] = i
    targets = tr.val_nodes[:max_nodes]
    res = {}
    for name, sd in (("trained", trained), ("untrained", untrained)):
        tr.policy.load_state_dict(sd)
        tr.policy.eval()
        rows = [first_decision(env, tr, n, comm_of) for n in targets]
        res[name] = {k: float(np.nanmean([r[k] for r in rows])) for k in rows[0]}
    # The same reading at matched TRAINING AGE, from the run's own log: the logged entropy is
    # the buffer mean over all steps of an update, so dividing by log|A| at the first decision
    # is an approximation (later steps have slightly fewer candidates); it is only compared
    # across runs at the same episode, never against the first-decision H_rel above.
    log = Path(ckpt).parent / "training_results.json"
    if log.exists():
        d = json.loads(log.read_text())
        ep, H = np.array(d["episodes"]), np.array(d["entropy"])
        la = math.log(res["trained"]["n_cand"])
        at = lambda e: float(H[np.abs(ep - e) <= 64].mean() / la) if (np.abs(ep - e) <= 64).any() else float("nan")
        res["log_h_rel"] = {"768": at(768), "2000": at(2000)}
    print(f"  {ds}/{alg}: {len(targets)} targets, |A| {res['trained']['n_cand']:.0f}, "
          f"H_rel {res['trained']['h_rel']:.2f} (untrained {res['untrained']['h_rel']:.2f}), "
          f"H_comm {res['trained']['h_comm']:.2f} vs uniform {res['trained']['h_comm_unif']:.2f}")
    return {"dataset": ds, "alg": alg, "checkpoint": ckpt, "n_targets": len(targets), **res}


def num(x, nd=2):
    return "n/d" if x is None or not np.isfinite(x) else f"{x:.{nd}f}".replace(".", "{,}")


ALG_ES = {"greedy": "FastGreedy", "louvain": "Louvain"}


def write_tex(results):
    """tab:entropia — one row per cell, ordered by number of candidates."""
    rows = sorted(results, key=lambda r: r["trained"]["n_cand"])
    body = []
    for r in rows:
        t = r["trained"]
        lg = r.get("log_h_rel", {})
        within = t["h_within"] / t["h_within_unif"] if t["h_within_unif"] > 0 else float("nan")
        body.append(rf"\texttt{{{r['dataset']}}} & {ALG_ES.get(r['alg'], r['alg'])} & {t['n_cand']:.0f} & "
                    rf"{num(t['h_rel'])} & {num(t['top_comm_mass'])} & {num(within)} & "
                    rf"{num(lg.get('768'))} & {num(lg.get('2000'))} \\")
    tex = "\n".join([
        r"% GENERATED by analysis/diagnostics/policy_entropy.py --tex — do not edit by hand.",
        r"\begin{tabular}{llrrrrrr}",
        r"\toprule",
        r"\multicolumn{8}{c}{Concentración de la política entrenada} \\",
        r"\midrule",
        r" & & & \multicolumn{3}{c}{Primera decisión ($100$ nodos de validación)} & \multicolumn{2}{c}{\shortstack{Entropía rel. en\\el entrenamiento}} \\",
        r"\cmidrule(lr){4-6} \cmidrule(l){7-8}",
        r"Grafo & Algoritmo & \shortstack{Candidatos\\(promedio)} & \shortstack{Entropía\\relativa} & \shortstack{Prob.\ de la\\comunidad\\más elegida} & \shortstack{Entropía rel.\\dentro de\\la comunidad} & ep.\ $768$ & ep.\ $2000$ \\",
        r"\midrule", *body, r"\bottomrule", r"\end{tabular}"]) + "\n"
    TAB.write_text(tex)
    print(f"→ {TAB.relative_to(ROOT)}")


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--runs", nargs="+", default=DEFAULT_RUNS, help="dataset:alg:checkpoint")
    p.add_argument("--max-nodes", type=int, default=100)
    p.add_argument("--out", default="policy_entropy")
    p.add_argument("--tex", action="store_true",
                   help="also write latex/tesis_rollback/tables/entropia.tex (tab:entropia)")
    p.add_argument("--tables-only", action="store_true",
                   help="rewrite entropia.tex from the saved JSON, without running policies")
    args = p.parse_args()
    if args.tables_only:
        write_tex(json.loads((OUT / f"{args.out}.json").read_text()))
        return

    OUT.mkdir(parents=True, exist_ok=True)
    results = [run_one(s, args.max_nodes) for s in args.runs]
    (OUT / f"{args.out}.json").write_text(json.dumps(results, indent=2))

    md = ["# Policy entropy at the first decision (trained vs untrained, same targets)", "",
          "| cell | |A| | comms | H_rel | H_rel untr. | H_comm | H_comm unif | H_comm untr. "
          "| H_within | H_within unif | top comm mass | p_remove |",
          "|" + "---|" * 13]
    for r in results:
        t, u = r["trained"], r["untrained"]
        md.append(f"| {r['dataset']}/{r['alg']} | {t['n_cand']:.0f} | {t['n_comm']:.1f} | "
                  f"{t['h_rel']:.2f} | {u['h_rel']:.2f} | {t['h_comm']:.2f} | "
                  f"{t['h_comm_unif']:.2f} | {u['h_comm']:.2f} | {t['h_within']:.2f} | "
                  f"{t['h_within_unif']:.2f} | {t['top_comm_mass']:.2f} | {t['p_remove']:.2f} |")
    (OUT / f"{args.out}.md").write_text("\n".join(md) + "\n")
    if args.tex:
        write_tex(results)
    print("\n".join(md))
    print(f"→ {(OUT / (args.out + '.md')).relative_to(ROOT)}")


if __name__ == "__main__":
    main()
