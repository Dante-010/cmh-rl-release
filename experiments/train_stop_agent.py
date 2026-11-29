"""
Train and evaluate the agent with a STOP action and one detection per episode
(src/agent/stop_ppo_trainer.py), 2026-11-19.

Training: --init rwhek warm-starts from the he_k agent of the same cell and seed;
--init none trains from scratch. Evaluation: the reward-study targets (up to 300,
Random(42)), on the training detector and on --eval-algs. The detector runs once
per episode at the stop; R detector seeds give the seed-averaged verdict.

Output: analysis/output/stop_agent/<ds>_<alg>_s<seed>_<terminal>_<init>.json
"""
import argparse, json, random, sys, time
from pathlib import Path
import numpy as np
import torch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from src.agent.stop_ppo_trainer import StopPPOTrainer
from src.environment.full import GraphEnvironmentV2
from src.problems.reward_variants import REWARD_VARIANTS

STOCH = {"louvain", "infomap", "label_propagation"}


def make(ds, alg, seed, terminal, init, run_tag, freeze=False):
    env = GraphEnvironmentV2(graph_path=str(ROOT / "dataset" / "data" / f"{ds}.gml"),
                             community_detection_algorithm=alg, beta=None, tau=0.5,
                             problem=REWARD_VARIANTS["base"](), original_budget=False)
    tr = StopPPOTrainer(env, terminal=terminal, init_ckpt=init, freeze_actor=freeze, seed=seed, mode_order="free",
                        run_tag=run_tag, arch="single", encoder="gatv2", num_layers=2, hidden_size=128)
    return tr, env


def evaluate(tr, env, R, max_nodes=300, seed=42):
    g0 = env.original_graph
    elig = [u for u in sorted(env.node_community)
            if len(set(g0.neighbors(u)) & (set(env.node_community[u]) - {u})) > 0]
    nodes = sorted(random.Random(seed).sample(elig, min(max_nodes, len(elig))))
    R = R if env.detection_alg in STOCH else 1
    tr.policy.eval()
    eps = []
    for u in nodes:
        random.seed(seed + u)
        t0 = time.perf_counter()
        r = tr.play(u)
        r["time_s"] = time.perf_counter() - t0
        seeds = [r["goal"]]
        for k in range(1, R):
            random.seed(7_000_000 + 1000 * k + u)
            env.new_community_structure = env.detection.compute_community(env.graph)
            g, _ = env.problem.eval_goal(env)
            seeds.append(int(g) if r["t"] >= 1 else 0)
        r["goal_seeds"] = seeds
        r["he_seed"] = float(np.mean(seeds)) * max(0.0, 1 - r["t"] / r["d"]) if r["t"] >= 1 else 0.0
        r["u"] = int(u)
        eps.append(r)
    m = lambda k: float(np.mean([e[k] for e in eps]))
    return {"n": len(eps), "he": m("he"), "he_seed": m("he_seed"), "sr": m("goal"), "k": m("k"),
            "edits_over_d": float(np.mean([e["t"] / e["d"] for e in eps])), "time_s": m("time_s"), "episodes": eps}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ds", required=True); ap.add_argument("--alg", required=True)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--terminal", default="he_k", choices=["he", "he_k"])
    ap.add_argument("--init", default="rwhek", choices=["rwhek", "none"])
    ap.add_argument("--episodes", type=int, default=3000)
    ap.add_argument("--freeze-actor", action="store_true")
    ap.add_argument("--eval-algs", nargs="*", default=[])
    ap.add_argument("--R", type=int, default=5)
    ap.add_argument("--max-nodes", type=int, default=300)
    a = ap.parse_args()
    random.seed(a.seed); np.random.seed(a.seed); torch.manual_seed(a.seed)
    init = None
    if a.init == "rwhek":
        init = str(ROOT / "logs" / "gated_ppo" / a.ds / a.alg / f"seed_{a.seed}_rwhek" / "best.pth")
    tag = f"stop{a.terminal.replace('_', '')}{a.init}" + ("frozen" if a.freeze_actor else "")
    tr, env = make(a.ds, a.alg, a.seed, a.terminal, init, tag, a.freeze_actor)
    t0 = time.time()
    tr.train(a.episodes)
    train_s = time.time() - t0
    best = Path(tr.get_log_dir()); best = (best if best.is_absolute() else ROOT / best) / "best.pth"
    out = {"ds": a.ds, "alg": a.alg, "seed": a.seed, "terminal": a.terminal, "init": a.init, "frozen": a.freeze_actor,
           "episodes": a.episodes, "train_s": train_s, "ckpt": str(best.relative_to(ROOT)), "eval": {}}
    for alg in [a.alg] + [x for x in a.eval_algs if x != a.alg]:
        random.seed(a.seed); torch.manual_seed(a.seed)
        tr2, env2 = make(a.ds, alg, a.seed, a.terminal, None, tag + "_eval")
        tr2.policy.load_state_dict(torch.load(str(best), map_location=tr2.device)["model"])
        out["eval"][alg] = evaluate(tr2, env2, a.R, a.max_nodes)
        e = out["eval"][alg]
        print(f"[{a.ds}/{alg}] HE {e['he']:.3f} HEseed {e['he_seed']:.3f} SR {e['sr']:.2f} k {e['k']:.2f} edits/d {e['edits_over_d']:.2f}", flush=True)
    d = ROOT / "analysis" / "output" / "stop_agent"; d.mkdir(parents=True, exist_ok=True)
    (d / f"{a.ds}_{a.alg}_s{a.seed}_{a.terminal}_{a.init}{'_frozen' if a.freeze_actor else ''}.json").write_text(json.dumps(out))


if __name__ == "__main__":
    main()
