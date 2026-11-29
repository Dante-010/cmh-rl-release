"""Is `deg_int(u) > beta` really "harder to hide"? — measured, not assumed.

`sec:budget` argues that a node whose intra-community degree exceeds the budget
loses the degenerate strategy's GUARANTEE (it cannot cut all its anchoring edges
within budget), which intuitively should make it harder to hide — not that it
is impossible. It would only be impossible under the stronger, unstated premise

    "leaving a community requires cutting ALL the edges that anchor you to it"

and that premise is FALSE. Hiding means the detector stops assigning `u` to a
community similar to `C_i`; that can happen by removing SOME anchors, by ADDING
edges that pull `u` elsewhere, or simply because the removals reorganise the
partition. Cutting every intra edge is one sufficient strategy (the degenerate
one), not a necessary condition.

This script measures the difference. For every `cost_to_hide.json` on disk it
reads the per-node cost `c(u)` — the number of edits until the goal first fires,
measured with an UNBOUNDED rollout — and asks:

    of the nodes with deg_int(u) > beta, what fraction has c(u) <= beta ?

`c(u) <= beta` means that exact policy, on that exact node, reached the goal
within the budget that the degenerate strategy could not have satisfied. Any
positive count refutes the (unstated) impossibility premise; the size of the
gap against the other stratum is the "harder, not impossible" claim that
survives.

    python analysis/reports/infeasibility_check.py
    python analysis/reports/infeasibility_check.py --beta-mul 0.5 1 2

Writes outputs/analysis/infeasibility_check.md and the thesis table
latex/tesis_rollback/tables/infeasibility.tex.
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import argparse, json, re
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
POLICIES = ("Agent", "Random", "Trivial")
ES = {"Agent": "Agente", "Random": "Aleatoria", "Trivial": "Trivial"}


def collect(beta_mul: float, include_pilot: bool = False, include_variants: bool = False):
    """(dataset, alg) → per-policy counts, pooled over seeds.

    Only DEFAULT runs are pooled. A model id carries its run tag
    (`vote-greedy-seed_0_beta1.0`, `..._gated`, `..._remfirst`, …), and those
    are different training regimes: pooling them under one label would mix
    populations. `--include-variants` opts back in.
    """
    agg = defaultdict(lambda: defaultdict(lambda: [0, 0, 0, 0]))
    betas, seeds = {}, defaultdict(set)
    for p in sorted(TEST.glob("*/*/*/cost/tau_*/cost_to_hide.json")):
        model = p.parts[len(TEST.parts)]
        if not include_pilot and "seed_90" in model:
            continue                                     # the pilot slice
        if not include_variants and not re.fullmatch(r".+-seed_\d+", model):
            continue                                     # a tagged variant
        d = json.loads(p.read_text())
        env = d["env"]
        cell = (env["dataset"], env["detection_alg"])
        if cell[1] in ("slpa", "demon", "bigclam"):
            continue                                     # overlapping: sec:overlapping only
        beta = int(beta_mul * 2 * env["e"] / env["n"])    # floor(beta_mul * 2E/N)
        if beta < 1:
            continue
        betas[cell] = beta
        seeds[cell].add(model)
        idg = np.asarray(d["intra_degree"], float)
        infeas = idg > beta
        if not infeas.any():
            continue
        for pol in POLICIES:
            if pol not in d:
                continue
            cost = np.asarray([np.nan if c is None else c for c in d[pol]["cost"]], float)
            within = np.isfinite(cost) & (cost <= beta)   # hidden INSIDE the budget
            a = agg[cell][pol]
            a[0] += int((within & infeas).sum());  a[1] += int(infeas.sum())
            a[2] += int((within & ~infeas).sum()); a[3] += int((~infeas).sum())
    return agg, betas, seeds


def report(beta_muls, include_pilot=False, include_variants=False):
    OUT.mkdir(parents=True, exist_ok=True)
    lines = ["# Is `deg_int(u) > beta` actually impossible?", "",
             "`SR | infeasible` = fraction of the nodes without the degenerate",
             "strategy's budget guarantee (`deg_int(u) > beta`) that were nonetheless",
             "hidden with `c(u) <= beta` edits.",
             "**Any value above zero refutes the impossibility claim.**", ""]
    tex_rows = []
    for bm in beta_muls:
        agg, betas, seeds = collect(bm, include_pilot, include_variants)
        if not agg:
            continue
        lines += [f"## beta_mul = {bm}", "",
                  "| celda | política | beta | n infeas. | SR \\| infeasible | SR \\| feasible | brecha |",
                  "|---|---|--:|--:|--:|--:|--:|"]
        for cell in sorted(agg):
            for pol in POLICIES:
                if pol not in agg[cell]:
                    continue
                hi, ni, hf, nf = agg[cell][pol]
                si, sf = hi / max(ni, 1), hf / max(nf, 1)
                lines.append(f"| {cell[0]}/{cell[1]} | {pol} | {betas[cell]} | {ni} | "
                             f"**{si:.3f}** | {sf:.3f} | {sf - si:+.3f} |")
                if bm == 1.0 and pol == "Agent":
                    tex_rows.append([cell, betas[cell], ni, si, sf, len(seeds[cell]), None, None])
                if bm == 1.0 and pol == "Trivial" and tex_rows and tex_rows[-1][0] == cell:
                    tex_rows[-1][6], tex_rows[-1][7] = si, sf
        lines.append("")
    (OUT / "infeasibility_check.md").write_text("\n".join(lines))
    print("\n".join(lines))
    print(f"→ {(OUT / 'infeasibility_check.md').relative_to(ROOT)}")

    if tex_rows and TABLES.parent.exists():   # thesis tree absent in the code release
        t = [r"% generated by analysis/reports/infeasibility_check.py — do not edit by hand",
             r"\begin{table}[H]", r"\centering\small",
             r"\caption[¿Son más difíciles?]{Tasa de éxito del agente y de la "
             r"baseline trivial sobre los nodos \emph{sin garantía}, aquellos cuyo grado "
             r"intra-comunitario supera el presupuesto (Tabla~\ref{tab:budget-unreachable}) "
             r"y a los que, por lo tanto, no les alcanza para la estrategia trivial, y "
             r"sobre los nodos \emph{con garantía}, el resto. Punto de operación canónico, "
             r"$\beta = 1$, con el presupuesto $\lfloor 2M/N \rfloor$ en modificaciones. "
             r"Se cuenta un éxito cuando $c(u)$ no supera ese presupuesto, es decir, cuando "
             r"la política alcanzó el objetivo \emph{dentro} del presupuesto. Costos "
             r"medidos sin tope de presupuesto y truncados al presupuesto, agregados sobre "
             r"semillas.}",
             r"\label{tab:infeasibility-check}",
             r"\setlength{\tabcolsep}{4pt}",
             r"\begin{tabular}{lrrrrrrr}", r"\toprule",
             r" & & & & \multicolumn{2}{c}{SR, sin garantía} & \multicolumn{2}{c}{SR, con garantía} \\",
             r"\cmidrule(lr){5-6}\cmidrule(lr){7-8}",
             r"Celda & Presupuesto & Semillas & Nodos sin gar. & Agente & Trivial & Agente & Trivial \\",
             r"\midrule"]
        for (ds, alg), beta, ni, si, sf, ns, ti, tf in tex_rows:
            f = lambda x: "n/d" if x is None else f"{x:.3f}".replace(".", "{,}")

            def pair(a, b):
                # Bold marks the WINNER of the agent/trivial pair, nothing on a tie. It
                # used to bold the agent's no-guarantee SR unconditionally, including
                # where trivial was higher (email/louvain 0.693 vs 0.716).
                fa, fb = f(a), f(b)
                if a is not None and b is not None and fa != fb:
                    if a > b:
                        fa = rf"\mathbf{{{fa}}}"
                    else:
                        fb = rf"\mathbf{{{fb}}}"
                return rf"${fa}$ & ${fb}$"
            t.append(rf"\texttt{{{ds}}}/{alg} & ${beta}$ & ${ns}$ & ${ni}$ & "
                     rf"{pair(si, ti)} & {pair(sf, tf)} \\")
        t += [r"\bottomrule", r"\end{tabular}", r"\end{table}", ""]
        (TABLES / "infeasibility.tex").write_text("\n".join(t))
        from analysis.plotdata import dump
        dump("infeasibility", [{"dataset": ds, "alg": alg, "budget": beta, "n_tail": ni,
                                "agent_tail": si, "agent_fits": sf, "seeds": ns,
                                "trivial_tail": ti, "trivial_fits": tf}
                               for (ds, alg), beta, ni, si, sf, ns, ti, tf in tex_rows])
        print(f"→ {(TABLES / 'infeasibility.tex').relative_to(ROOT)}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--beta-mul", nargs="+", type=float, default=[0.5, 1.0, 2.0])
    ap.add_argument("--include-pilot", action="store_true")
    ap.add_argument("--include-variants", action="store_true",
                    help="also pool tagged runs (_beta1.0, _gated, _remfirst, …). "
                         "Off by default: they are different training regimes.")
    a = ap.parse_args()
    report(a.beta_mul, a.include_pilot, a.include_variants)
