"""Held-out vs. trained-on targets (review R4: overlap of evaluation and training targets).

Training holds out a fixed validation set (GatedPPOTrainer: Random(seed).sample of the
eligible pool, 20%, at most 400 nodes) that is never used as a training target, only for
checkpoint selection. This script rebuilds that split for every reward-study checkpoint and
splits the stored per-episode results into held-out and trained-on targets.
No new rollouts: it reads outputs/analysis/reward_functions_study_s0to9_*.json."""
import glob, json, random, re, sys
from pathlib import Path
import numpy as np
from scipy import stats
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
try:
    from src.environment.full import GraphEnvironmentV2
except ImportError:  # older layout on the main PC
    from src.environment.graph_env_v2 import GraphEnvironmentV2
from src.problems.reward_variants import REWARD_VARIANTS

OUT = ROOT / "outputs" / "analysis"
if not OUT.exists():
    OUT = ROOT / "analysis" / "output"

def val_nodes(ds, alg, seed, frac=0.2, cap=400):
    env = GraphEnvironmentV2(graph_path=str(ROOT / "dataset" / "data" / f"{ds}.gml"),
                             community_detection_algorithm=alg, beta=None, tau=0.5,
                             problem=REWARD_VARIANTS["base"](), original_budget=False)
    elig = sorted(env.node_community)
    n = min(len(elig), max(1, round(frac * len(elig))), cap)
    return set(random.Random(seed).sample(elig, n))

rows = []
for f in sorted(glob.glob(str(OUT / "reward_functions_study_s0to9_*.json"))):
    for key, v in json.load(open(f)).items():
        m = re.match(r"train:(\w+)/(\w+)\(s(\d+)\) -> eval:(\w+)/(\w+)", key)
        tds, talg, s, eds, ealg = m.groups()
        if ealg != talg:
            continue
        random.seed(0); np.random.seed(0)
        vs = val_nodes(tds, talg, int(s))
        for rw, r in v.items():
            ep = r["episodes"]
            he = lambda sel: np.mean([e["he"] for e in sel]) if sel else np.nan
            ho = [e for e in ep if e["u"] in vs]; tr = [e for e in ep if e["u"] not in vs]
            rows.append(dict(cell=f"{tds}/{talg}", seed=int(s), rw=rw, n_ho=len(ho), n_tr=len(tr),
                             he_ho=he(ho), he_tr=he(tr),
                             sr_ho=np.mean([e["hidden"] for e in ho]) if ho else np.nan,
                             sr_tr=np.mean([e["hidden"] for e in tr]) if tr else np.nan))
json.dump(rows, open(OUT / "heldout_targets_check.json", "w"), indent=1)
out = ["| Cell | Reward | held-out n | HE held-out | HE trained-on | diff | p |", "|---|---|---:|---:|---:|---:|---:|"]
for cell in sorted({r["cell"] for r in rows}):
    for rw in ("base", "he_k"):
        x = [r for r in rows if r["cell"] == cell and r["rw"] == rw and r["n_ho"] > 0]
        d = np.array([r["he_ho"] - r["he_tr"] for r in x])
        p = stats.wilcoxon(d).pvalue if len(d) > 1 and np.any(d) else float("nan")
        out.append(f"| {cell} | {rw} | {np.mean([r['n_ho'] for r in x]):.0f} | {np.mean([r['he_ho'] for r in x]):.3f} | "
                   f"{np.mean([r['he_tr'] for r in x]):.3f} | {d.mean():+.3f} | {p:.3f} |")
allx = np.array([r["he_ho"] - r["he_tr"] for r in rows if r["n_ho"] > 0 and r["rw"] in ("base", "he_k")])
out.append(f"\nPooled over cells, seeds and both rewards: diff {allx.mean():+.4f}, n={len(allx)}, "
           f"Wilcoxon p={stats.wilcoxon(allx).pvalue:.3f}")
(OUT / "heldout_targets_check.md").write_text("\n".join(out) + "\n")
print("\n".join(out))
