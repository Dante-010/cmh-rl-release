"""Encoder ablation: GATv2 against GAT (v1), GCN and GraphSAGE, everything else fixed.

Reads the runs `experiments/train.py --encoders ...` writes
(`outputs/training/gated_ppo/{ds}/greedy/seed_{s}[_enc-{e}]`) and pairs each encoder with the
untagged GATv2 run of the same graph and seed. The statistic is the best
validation HE, the one checkpoint selection uses (same as arch_ablation.py and
feature_drop_report.py). Data only: nothing is trained or evaluated here.

Cells: polblogs (dense, real structure: where attention should matter) and vote
(sparse: the easy control). Cut on 2026-10-05 so the grid finished in a day:
polblogs had seeds 0-3 at 1536 episodes; on 2026-10-28 seeds 0-3 were retrained to 2048
(GATv2 seeds 1 and 3 in `seed_{1,3}_ep2048`, so the main grid keeps its own dirs), vote seeds 0-5 at
8000; GraphSAGE was dropped. Two polblogs GATv2 runs were trained for 3000 episodes; their
validation history is read only up to episode 2048, which is exactly the run a
2048-episode budget produces (nothing in the trainer depends on the total episode
count). The pilot seed is never read.

Writes:
  outputs/analysis/encoder.md
  latex/tesis_rollback/tables/encoder.tex

    python analysis/reports/encoder_report.py
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import json

import numpy as np
from scipy import stats

ROOT = Path(__file__).resolve().parents[2]
LOGS = ROOT / "outputs" / "training" / "gated_ppo"
OUT = ROOT / "outputs" / "analysis" / "encoder.md"
TAB = ROOT / "latex" / "tesis_rollback" / "tables" / "encoder.tex"

DATASETS = ["vote", "polblogs"]
ALG = "greedy"
SEEDS = {"vote": [0, 1, 2, 3, 4, 5], "polblogs": [0, 1, 2, 3]}
MAX_EPISODE = {"vote": None, "polblogs": 2048}
ENCODERS = [("gatv2", "GATv2"), ("gat", "GAT"), ("gcn", "GCN")]


def best_val_he(run_dir: Path, max_episode=None):
    f = run_dir / "training_results.json"
    if not f.exists():
        return None
    vals = [v.get("hiding_efficiency") for v in json.loads(f.read_text()).get("val", [])
            if max_episode is None or v.get("episode", 0) <= max_episode]
    vals = [v for v in vals if v is not None]
    return max(vals) if vals else None


RUN_DIR_OVERRIDE = {("polblogs", "gatv2", 1): "seed_1_ep2048",
                    ("polblogs", "gatv2", 3): "seed_3_ep2048"}


def run_dir(ds, enc, s):
    if (ds, enc, s) in RUN_DIR_OVERRIDE:
        return LOGS / ds / ALG / RUN_DIR_OVERRIDE[(ds, enc, s)]
    return LOGS / ds / ALG / (f"seed_{s}" if enc == "gatv2" else f"seed_{s}_enc-{enc}")


def num(x, signed=False):
    s = f"{x:+.3f}" if signed else f"{x:.3f}"
    return "$" + s.replace(".", "{,}") + "$"


def main():
    cells = {}   # (ds, enc) -> dict
    for ds in DATASETS:
        seeds, cap = SEEDS[ds], MAX_EPISODE[ds]
        base = {s: best_val_he(run_dir(ds, "gatv2", s), cap) for s in seeds}
        for enc, _ in ENCODERS:
            he = {s: best_val_he(run_dir(ds, enc, s), cap) for s in seeds}
            pairs = [(he[s], base[s]) for s in seeds
                     if he[s] is not None and base[s] is not None]
            if not pairs:
                continue
            d = [a - b for a, b in pairs]
            cells[(ds, enc)] = {
                "he": float(np.mean([a for a, _ in pairs])),
                "sd": float(np.std([a for a, _ in pairs], ddof=1)) if len(pairs) > 1 else 0.0,
                "n": len(pairs),
                "delta": float(np.mean(d)),
                "p": (float(stats.ttest_rel([a for a, _ in pairs], [b for _, b in pairs]).pvalue)
                      if enc != "gatv2" and len(pairs) > 1 else float("nan")),
                "worse": int(sum(x < 0 for x in d)),
                "d": d,
            }
    if not cells:
        sys.exit("No encoder runs found under outputs/training/gated_ppo.")

    md = ["# Encoder ablation", "",
          "Best validation HE, FastGreedy, τ=0.5, unbounded. Δ = encoder − GATv2, "
          "paired by seed; p from a paired t test; 'peor' = seeds where it is below GATv2.", "",
          "| encoder | " + " | ".join(f"{ds} HE | {ds} Δ | {ds} p | {ds} worse" for ds in DATASETS) + " |",
          "|---|" + "---|" * (4 * len(DATASETS))]
    body = []
    for enc, name in ENCODERS:
        row_md, row_tex = [], []
        for ds in DATASETS:
            c = cells.get((ds, enc))
            if c is None:
                row_md += ["n/d"] * 4
                row_tex += ["n/d"] * 3
                continue
            row_md += [f"{c['he']:.3f} ± {c['sd']:.3f} (n={c['n']})",
                       "—" if enc == "gatv2" else f"{c['delta']:+.3f}",
                       "—" if enc == "gatv2" else f"{c['p']:.3f}",
                       "—" if enc == "gatv2" else f"{c['worse']}/{c['n']}"]
            he_sd = "$" + f"{c['he']:.3f} \\pm {c['sd']:.3f}".replace(".", "{,}") + "$"
            if enc == "gatv2":
                row_tex += [he_sd, "", ""]
            else:
                p_txt = "$<0{,}001$" if c["p"] < 5e-4 else num(c["p"])
                row_tex += [he_sd, num(c["delta"], signed=True), p_txt]
        md.append(f"| {name} | " + " | ".join(row_md) + " |")
        body.append(f"{name} & " + " & ".join(row_tex) + r" \\")
        if enc == "gatv2":
            body.append(r"\midrule")

    n_txt = ", ".join(f"{ds}: {cells[(ds, 'gatv2')]['n']}" for ds in DATASETS
                      if (ds, "gatv2") in cells)
    md += ["", f"Seeds per cell — {n_txt}."]
    from analysis.plotdata import dump
    dump("encoder", {f"{ds}|{enc}": c for (ds, enc), c in cells.items()})
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(md) + "\n")
    TAB.parent.mkdir(parents=True, exist_ok=True)
    TAB.write_text("\n".join([
        "% GENERATED by analysis/reports/encoder_report.py — do not edit by hand.",
        r"\begin{tabular}{lrrrrrr}", r"\toprule",
        r" & \multicolumn{3}{c}{\texttt{vote}} & \multicolumn{3}{c}{\texttt{polblogs}} \\",
        r"\cmidrule(lr){2-4}\cmidrule(lr){5-7}",
        r"Codificador & HE & Diferencia & $p$ & HE & Diferencia & $p$ \\",
        r"\midrule", *body, r"\bottomrule", r"\end{tabular}"]) + "\n")
    print("\n".join(md))
    print(f"→ {OUT.relative_to(ROOT)}\n→ {TAB.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
