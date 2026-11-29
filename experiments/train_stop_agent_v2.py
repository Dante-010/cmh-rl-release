"""
STOP-action agent, round 2 (2026-11-19). Changes against train_stop_agent.py:
  --lm-feats      the stop head also sees the Louvain local-move test of the target with
                  full-graph totals (reference partition known, no detector run);
  --terminal-R    terminal reward averaged over R detector runs (stochastic detectors);
  threshold       the stop threshold is tuned on the trainer's validation users;
  evaluation      one greedy trajectory per test user up to the cap, detector run after
                  every edit (R runs on stochastic detectors), P(stop) and the local-move
                  verdict recorded per step. Every stopping rule is scored offline on it.
--episodes 0 with --init rwhek traces the original he_k policy (no stop head training):
the baselines (d/2, local-move rule, first confirmed step) on the thesis-style policy.

Output: analysis/output/stop_agent_v2/<ds>_<alg>_s<seed>_<tag>.json
"""
import argparse, json, random, sys, time
from pathlib import Path
import numpy as np
import torch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from src.agent.stop_ppo_trainer import StopPPOTrainer, STOCH
from src.environment.full import GraphEnvironmentV2
from src.problems.reward_variants import REWARD_VARIANTS

TAUS = [0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8]


def make(ds, alg, seed, init, run_tag, freeze, lm, tR):
    env = GraphEnvironmentV2(graph_path=str(ROOT / "dataset" / "data" / f"{ds}.gml"),
                             community_detection_algorithm=alg, beta=None, tau=0.5,
                             problem=REWARD_VARIANTS["base"](), original_budget=False)
    tr = StopPPOTrainer(env, terminal="he_k", init_ckpt=init, freeze_actor=freeze, seed=seed, mode_order="free",
                        run_tag=run_tag, arch="single", encoder="gatv2", num_layers=2, hidden_size=128,
                        lm_feats=lm, terminal_R=tR)
    return tr, env


def he_at(tr, t):
    s = tr["steps"][t - 1]
    return s["goals"][0] * max(0.0, 1 - t / tr["d"])


def stop_tau(tr, tau):
    for s in tr["steps"]:
        if s["p"] > tau:
            return s["t"]
    return tr["steps"][-1]["t"]


def traces(trainer, nodes, R):
    out = []
    for u in nodes:
        random.seed(u)
        out.append(trainer.trace(u, R))
    return [x for x in out if x["steps"]]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ds", required=True); ap.add_argument("--alg", required=True)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--episodes", type=int, default=6000)
    ap.add_argument("--freeze-actor", action="store_true")
    ap.add_argument("--lm-feats", action="store_true")
    ap.add_argument("--terminal-R", type=int, default=3)
    ap.add_argument("--R", type=int, default=5)
    ap.add_argument("--max-nodes", type=int, default=300)
    ap.add_argument("--tag", required=True)
    a = ap.parse_args()
    random.seed(a.seed); np.random.seed(a.seed); torch.manual_seed(a.seed)
    init = str(ROOT / "logs" / "gated_ppo" / a.ds / a.alg / f"seed_{a.seed}_rwhek" / "best.pth")
    tr, env = make(a.ds, a.alg, a.seed, init, f"stop2{a.tag}", a.freeze_actor, a.lm_feats, a.terminal_R)
    t0 = time.time()
    if a.episodes > 0:
        tr.train(a.episodes)
        best = Path(tr.get_log_dir()); best = (best if best.is_absolute() else ROOT / best) / "best.pth"
        tr.policy.load_state_dict(torch.load(str(best), map_location=tr.device)["model"])
    train_s = time.time() - t0
    tr.policy.eval()
    R = a.R if a.alg in STOCH else 1
    val = traces(tr, tr.val_nodes, 1)
    taus = {tau: float(np.mean([he_at(x, stop_tau(x, tau)) for x in val])) for tau in TAUS} if val else {}
    tau_best = max(taus, key=taus.get) if taus else 0.5
    g0 = env.original_graph
    elig = [u for u in sorted(env.node_community)
            if len(set(g0.neighbors(u)) & (set(env.node_community[u]) - {u})) > 0]
    nodes = sorted(random.Random(42).sample(elig, min(a.max_nodes, len(elig))))
    t1 = time.time()
    test = traces(tr, nodes, R)
    out = {"ds": a.ds, "alg": a.alg, "seed": a.seed, "tag": a.tag, "episodes": a.episodes, "frozen": a.freeze_actor,
           "lm_feats": a.lm_feats, "terminal_R": a.terminal_R, "R": R, "train_s": train_s, "eval_s": time.time() - t1,
           "val_he_by_tau": taus, "tau": tau_best, "n_val": len(val), "test": test}
    d = ROOT / "analysis" / "output" / "stop_agent_v2"; d.mkdir(parents=True, exist_ok=True)
    (d / f"{a.ds}_{a.alg}_s{a.seed}_{a.tag}.json").write_text(json.dumps(out))
    print(f"[{a.ds}/{a.alg} s{a.seed} {a.tag}] tau {tau_best} val {taus} n_test {len(test)} train {train_s:.0f}s", flush=True)


if __name__ == "__main__":
    main()
