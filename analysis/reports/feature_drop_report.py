"""Base-feature ablation: how much HE the policy loses when one feature is zeroed.

Reads the runs `experiments/train.py --drop-features ...` writes
(`outputs/training/gated_ppo/{ds}/greedy/seed_{s}_drop{k}`) and compares each with the
untagged base run of the same graph and seed. The statistic is the best
validation HE, the one checkpoint selection uses (same as arch_ablation.py and
netsize_report.py). Data only: nothing is trained or evaluated here.

Numbering. Run tags use the ENV column order (base.py builds the feature
matrix as degree, is-target, current neighbour, original neighbour,
in-community, common neighbours, Jaccard, external density). The thesis's
tab:features lists the same eight in another order, so every row printed here
is relabelled to the THESIS number and name.

Writes:
  outputs/analysis/feature_drop.md
  latex/tesis_rollback/tables/feat_drop.tex

    python analysis/reports/feature_drop_report.py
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
OUT = ROOT / "outputs" / "analysis" / "feature_drop.md"
TAB = ROOT / "latex" / "tesis_rollback" / "tables" / "feat_drop.tex"

DATASETS = ["vote", "polb", "football"]
ALG = "greedy"
SEEDS = [0, 1, 2]

# env column (1-based) -> (thesis number, Spanish name in tab:features)
THESIS = {
    1: (4, "Percentil de grado"),
    2: (1, "Es el objetivo"),
    3: (5, "Vecino actual"),
    4: (2, "Vecino inicial"),
    5: (3, "En la comunidad objetivo"),
    6: (6, "Vecinos comunes"),
    7: (7, "Jaccard"),
    8: (8, "Densidad externa"),
}
# tag suffix -> env columns dropped
VARIANTS = {f"drop{k}": (k,) for k in range(1, 9)}
VARIANTS["drop34"] = (3, 4)
VARIANTS["drop67"] = (6, 7)
# Paper task X7: every dynamic feature but the degree percentile off at once (env 3, 6, 7, 8;
# thesis 5 to 8). Reported in the markdown only: the handed-in thesis table stays as it was.
VARIANTS["drop3678"] = (3, 6, 7, 8)
PAPER_ONLY = {"drop3678"}


def best_val_he(run_dir: Path):
    f = run_dir / "training_results.json"
    if not f.exists():
        return None
    vals = [v.get("hiding_efficiency") for v in json.loads(f.read_text()).get("val", [])]
    vals = [v for v in vals if v is not None]
    return max(vals) if vals else None


def label(cols):
    nums = sorted(THESIS[c][0] for c in cols)
    if len(cols) == 1:
        n, name = THESIS[cols[0]]
        return f"{n}. {name}"
    return " y ".join(str(n) for n in nums) + " juntas"


def num(x, signed=True):
    s = f"{x:+.3f}" if signed else f"{x:.3f}"
    return "$" + s.replace(".", "{,}") + "$"


def main():
    rows = []
    for tag, cols in VARIANTS.items():
        per_ds, alld = {}, []
        for ds in DATASETS:
            d = []
            for s in SEEDS:
                base = best_val_he(LOGS / ds / ALG / f"seed_{s}")
                var = best_val_he(LOGS / ds / ALG / f"seed_{s}_{tag}")
                if base is not None and var is not None:
                    d.append(var - base)
            per_ds[ds] = d
            alld += d
        if not alld:
            continue
        p = float(stats.ttest_1samp(alld, 0.0).pvalue) if len(alld) > 1 else float("nan")
        rows.append({"tag": tag, "cols": cols, "per_ds": per_ds, "all": alld,
                     "mean": float(np.mean(alld)), "p": p,
                     "worse": int(sum(x < 0 for x in alld))})
    if not rows:
        sys.exit("No --drop-features runs found under outputs/training/gated_ppo.")

    # order: single features by thesis number, then the pairs
    rows.sort(key=lambda r: (len(r["cols"]) > 1, min(THESIS[c][0] for c in r["cols"])))

    md = ["# Base-feature ablation", "",
          "Δ = best validation HE with the feature(s) zeroed − base run, same graph "
          "and seed (FastGreedy, τ=0.5, unbounded). Negative = the policy needs it.", "",
          "| feature (thesis numbering) | " + " | ".join(DATASETS) + " | mean Δ | p | worse |",
          "|---|" + "---|" * (len(DATASETS) + 3)]
    body = []
    for r in rows:
        cells = []
        for ds in DATASETS:
            d = r["per_ds"][ds]
            cells.append(f"{np.mean(d):+.3f} ({len(d)})" if d else "n/d")
        md.append(f"| {label(r['cols'])} | " + " | ".join(cells)
                  + f" | {r['mean']:+.3f} | {r['p']:.3f} | {r['worse']}/{len(r['all'])} |")
        tex_cells = [num(np.mean(r["per_ds"][ds])) if r["per_ds"][ds] else "n/d"
                     for ds in DATASETS]
        p_txt = "$<0{,}001$" if r["p"] < 5e-4 else num(r["p"], signed=False)
        strong = r["p"] < 0.05
        mean_txt = num(r["mean"])
        if strong:
            mean_txt = mean_txt.replace("$", "$\\mathbf{", 1)[:-1] + "}$"
        if r["tag"] in PAPER_ONLY:
            continue
        if len(r["cols"]) > 1 and not any(len(x["cols"]) > 1 for x in rows[:rows.index(r)]):
            body.append(r"\midrule")
        body.append(f"{label(r['cols'])} & " + " & ".join(tex_cells)
                    + f" & {mean_txt} & {p_txt} & ${r['worse']}/{len(r['all'])}$ \\\\")

    from analysis.plotdata import dump
    dump("feat_drop", [{"label": label(r["cols"]), "cols": list(r["cols"]),
                        "per_ds": r["per_ds"], "p": r["p"]} for r in rows
                       if r["tag"] not in PAPER_ONLY])
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(md) + "\n")
    TAB.parent.mkdir(parents=True, exist_ok=True)
    TAB.write_text("\n".join([
        "% GENERATED by analysis/reports/feature_drop_report.py — do not edit by hand.",
        r"\begin{tabular}{lrrrrrr}", r"\toprule",
        r" & \multicolumn{3}{c}{Diferencia de HE por grafo} & & & \\",
        r"\cmidrule(lr){2-4}",
        r"Anulada & \texttt{vote} & \texttt{polb} & \texttt{football}"
        r" & Media & $p$ & Empeora \\",
        r"\midrule", *body, r"\bottomrule", r"\end{tabular}"]) + "\n")
    print("\n".join(md))
    print(f"→ {OUT.relative_to(ROOT)}\n→ {TAB.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
