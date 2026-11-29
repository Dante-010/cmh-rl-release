"""Does TRAINING under a budget damage the policy, and where?

`sec:budget` argues that training under a mean-degree budget starves the policy
of signal on high-intra-degree nodes: those nodes stay in the sampling pool but
roughly half their episodes return the failure return whatever the agent did, so
they contribute variance and little gradient. That was an argument. This makes it
a measurement.

Design — the same graph, the same detector, the same seeds, one difference:

    train unbounded  (outputs/training/gated_ppo/vote/{alg}/seed_{s}/)
    train at beta=1  (outputs/training/gated_ppo/vote/{alg}/seed_{s}_beta1.0/)

Both are then evaluated the SAME way: unbounded, per-step goal checks, on the
same 400 degree-stratified nodes (seed 42), via experiments/cost_to_hide.py. So
any difference is attributable to the training regime and nothing else.

The prediction the thesis makes: the two match on nodes whose intra-community
degree fits the budget, and the budget-trained one falls behind on the tail —
i.e. the budget did not merely make those nodes unscorable, it made them
unlearnable.

    python analysis/reports/budget_training_impact.py
    python analysis/reports/budget_training_impact.py --dataset vote --algs greedy louvain

Writes outputs/analysis/budget_training_impact.md and the thesis table
latex/tesis_rollback/tables/budget_training.tex.
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import argparse, json
from collections import defaultdict

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
TEST = ROOT / "outputs" / "evaluation" / "gated"
OUT = ROOT / "outputs" / "analysis"
# The DEFENDED thesis is `latex/tesis_rollback/`. This used to write into
# `archives/tesis_es_frozen_20260928/` (ex `latex/tesis_es/`), a FROZEN ARCHIVE that is never rebuilt — so the copy the
# defended thesis actually \input{}s never regenerated and drifted from the
# prose. Root cause of the "generated table disagrees with the text, and must
# not be fixed by hand" problem (PROGRESS.md §4).
TABLES = ROOT / "latex" / "tesis_rollback" / "tables"


def load(model, ds, alg, tau="0.5"):
    p = TEST / model / ds / alg / "cost" / f"tau_{tau}" / "cost_to_hide.json"
    return json.loads(p.read_text()) if p.exists() else None


def he_of(d, pol, mask, weights):
    """Weighted HE over the masked nodes (the sample is degree-stratified)."""
    deg = np.asarray(d["degree"], float)
    cost = np.asarray([np.nan if c is None else c for c in d[pol]["cost"]], float)
    gain = np.where(np.isfinite(cost), np.maximum(0.0, 1 - cost / np.maximum(deg, 1)), 0.0)
    w = weights[mask]
    return float(np.sum(gain[mask] * w) / w.sum()) if w.sum() > 0 else float("nan")


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dataset", default="vote")
    ap.add_argument("--algs", nargs="+", default=["greedy", "louvain"])
    ap.add_argument("--seeds", nargs="+", type=int, default=[0, 1, 2])
    ap.add_argument("--tau", default="0.5")
    a = ap.parse_args()

    lines = ["# Training under a budget: does it cost anything?", "",
             "Same graph, same detector, same seeds, same 400 degree-stratified",
             "evaluation nodes. The only difference is the TRAINING budget; both are",
             "evaluated UNBOUNDED, so the comparison isolates the training regime.", ""]
    rows, plot_rows = [], []
    for alg in a.algs:
        pairs = []
        for s in a.seeds:
            u = load(f"{a.dataset}-{alg}-seed_{s}", a.dataset, alg, a.tau)
            b = load(f"{a.dataset}-{alg}-seed_{s}_beta1.0", a.dataset, alg, a.tau)
            if u is None or b is None:
                print(f"  skip {alg}/seed {s}: "
                      f"{'unbounded' if u is None else 'budgeted'} run missing")
                continue
            if u["nodes"] != b["nodes"]:
                print(f"  skip {alg}/seed {s}: DIFFERENT node samples — not comparable")
                continue
            pairs.append((s, u, b))
        if not pairs:
            continue

        d0 = pairs[0][1]
        env = d0["env"]
        budget = int(2 * env["e"] / env["n"])          # floor(2E/N), beta_mul = 1
        idg = np.asarray(d0["intra_degree"], float)
        w = np.asarray(d0["weight"], float)
        fits, tail = idg <= budget, idg > budget
        allm = np.ones_like(fits, dtype=bool)

        lines += [f"## {a.dataset}/{alg} — training budget {budget} "
                  f"(β=1), {len(pairs)} paired seeds", "",
                  "| stratum | n | unbounded-trained | budget-trained | Δ (per seed) |",
                  "|---|--:|--:|--:|--:|"]
        strata = (("todos", r"todos", allm),
                  (f"deg_int <= {budget} (cabe)",
                   rf"$\deg_{{\mathrm{{int}}}} \le {budget}$ (cabe)", fits),
                  (f"deg_int > {budget} (cola)",
                   rf"$\deg_{{\mathrm{{int}}}} > {budget}$ (cola)", tail))
        for name, tex_name, mask in strata:
            hu = [he_of(u, "Agent", mask, w) for _, u, _ in pairs]
            hb = [he_of(b, "Agent", mask, w) for _, _, b in pairs]
            d = [x - y for x, y in zip(hu, hb)]
            per_seed = ", ".join(f"s{s}: {x:+.3f}" for (s, _, _), x in zip(pairs, d))
            lines.append(f"| {name} | {int(mask.sum())} | "
                         f"{np.mean(hu):.3f} ± {np.std(hu):.3f} | "
                         f"{np.mean(hb):.3f} ± {np.std(hb):.3f} | "
                         f"**{np.mean(d):+.3f}** ({per_seed}) |")
            rows.append((alg, tex_name, int(mask.sum()), float(np.mean(hu)),
                         float(np.std(hu)), float(np.mean(hb)),
                         float(np.std(hb)), float(np.mean(d))))
            plot_rows.append({"alg": alg, "stratum": name.split(" ")[-1].strip("()"),
                              "budget": budget, "n": int(mask.sum()), "d": d})
        lines.append("")

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "budget_training_impact.md").write_text("\n".join(lines))
    from analysis.plotdata import dump
    dump("budget_training", plot_rows)
    print("\n".join(lines))
    print(f"→ {(OUT / 'budget_training_impact.md').relative_to(ROOT)}")

    if rows:
        f = lambda x: f"{x:.3f}".replace(".", "{,}")
        t = [r"% generated by analysis/reports/budget_training_impact.py — do not edit by hand",
             r"\begin{table}[H]", r"\centering\small",
             r"\caption[Entrenar con presupuesto o sin él]{Mismo grafo, mismo algoritmo de "
             r"detección, "
             r"mismas semillas y los \emph{mismos} $400$ nodos de evaluación "
             r"(estratificados por grado, semilla $42$). La única diferencia es el "
             r"presupuesto de \emph{entrenamiento}: sin tope o con $\beta = 1$. Los dos se "
             r"evalúan sin tope de presupuesto y con verificación en cada paso, de modo que la diferencia "
             r"aísla el régimen de entrenamiento. HE, media $\pm$ desvío sobre $3$ semillas. "
             r"$\Delta$: sin tope menos con $\beta = 1$.}",
             r"\label{tab:budget-training}",
             r"\begin{tabular}{llrrrr}", r"\toprule",
             r" & & & \multicolumn{2}{c}{HE, entrenado} & \\", r"\cmidrule(lr){4-5}",
             r"Celda & Estrato & $n$ & sin tope & con $\beta = 1$ & $\Delta$ \\", r"\midrule"]
        last = None
        for alg, name, n, hu, su, hb, sb, dd in rows:
            cell = rf"\texttt{{vote}}/{alg}" if alg != last else ""
            last = alg
            t.append(rf"{cell} & {name} & ${n}$ & ${f(hu)} \pm {f(su)}$ & "
                     rf"${f(hb)} \pm {f(sb)}$ & ${dd:+.3f}$ \\".replace("+0.", "+0{,}").replace("-0.", "-0{,}"))
            if "(cola)" in name:
                t.append(r"\midrule")
        if t[-1] == r"\midrule":
            t.pop()
        t += [r"\bottomrule", r"\end{tabular}", r"\end{table}", ""]
        TABLES.mkdir(parents=True, exist_ok=True)
        (TABLES / "budget_training.tex").write_text("\n".join(t))
        print(f"→ {(TABLES / 'budget_training.tex').relative_to(ROOT)}")


if __name__ == "__main__":
    main()
