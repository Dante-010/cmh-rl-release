"""
The three iterations of the agent, side by side (`sec:abl-iteraciones`).

The thesis narrates three iterations (cap5, tab:iteraciones): single-agent,
dual-agent and final-agent. The first two trained with A2C, the flat -0.05 step
cost and two features normalised by the graph's maximum degree, and no longer
existed in the code. `train.py --iterations single-agent dual-agent` rebuilds them
inside the current stack, changing exactly those three things (and, for
dual-agent, the gated two-head network); see INTERNAL_DOCS §38. Run tags:

  seed_N            final-agent   (single head, PPO, normalised reward, percentile features)
  seed_N_itsingle   single-agent  (single head, A2C, fixed reward, max-degree features)
  seed_N_itdual     dual-agent    (gated two heads, A2C, fixed reward, max-degree features)

Same grid and seeds as arch_ablation.py (vote x {greedy, louvain} x 8, polb and
football x greedy x 3), so everything is PAIRED within (dataset, detector, seed):
the three runs share the validation split and the baselines. Statistic = best
validation HE, as in arch_ablation (SR saturates without a budget). Raw HE is
never pooled across cells (sec:he): the per-cell block shows levels, and only the
paired DIFFERENCES are pooled.

    python analysis/reports/iteration_report.py   # -> tables/versiones.tex
                                          #    + outputs/analysis/iteration_report.md

HE is reported twice: the best validation HE (what checkpoint selection maximises,
so an optimistic estimate) and the HE of the selected checkpoint on an independent
target sequence (test.py --betas none --goal-check 1, seed 42, 300 episodes; same
targets for the three versions, checked here), which no selection step has seen.

ONE table since 2026-10-16 (`tab:versiones`): SR at the canonical point tau=0.5,
beta=1 (test.py --betas 1.0; same targets for the three versions and the trivial
baseline) next to test HE without a budget, per cell, and below them every step
of the evolution, seed against seed, in both metrics. It replaced two tables
(SR + NMI, then HE test + validation) that the thesis read four sections apart.
The validation-HE block stays in the markdown report only.
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import json
import re
from collections import defaultdict

import numpy as np
from scipy import stats

ROOT = Path(__file__).resolve().parents[2]
LOG_ROOT = ROOT / "outputs" / "training" / "gated_ppo"
OUT_MD = ROOT / "outputs" / "analysis" / "iteration_report.md"
OUT_TEX = ROOT / "latex" / "tesis_rollback" / "tables" / "versiones.tex"
TEST_ROOT = ROOT / "outputs" / "evaluation" / "gated"
RUN_SUFFIX = {"final": "", "single-agent": "_itsingle", "dual-agent": "_itdual"}
PILOT_SEEDS = {90}
TAGS = {None: "final", "itsingle": "single-agent", "itdual": "dual-agent"}
ORDER = ["single-agent", "dual-agent", "final"]
LABEL = {"single-agent": r"\emph{single-agent}", "dual-agent": r"\emph{dual-agent}",
         "final": r"\emph{final-agent}"}


def load():
    """(dataset, alg, seed) -> {iteration: metrics}; only cells where the two
    rebuilt iterations were trained, so `final` never enters unpaired."""
    cells = defaultdict(dict)
    for f in sorted(LOG_ROOT.glob("*/*/*/training_results.json")):
        ds, alg, run = f.relative_to(LOG_ROOT).parts[:3]
        m = re.fullmatch(r"seed_(\d+)(?:_(itsingle|itdual))?", run)
        if not m or int(m.group(1)) in PILOT_SEEDS:
            continue
        r = json.loads(f.read_text())
        val = r.get("val") or []
        if not val:
            continue
        best = max(val, key=lambda v: v.get("hiding_efficiency", -1))
        base = max((r.get("random_baseline_val") or {}).get("hiding_efficiency", 0.0),
                   (r.get("trivial_baseline_val") or {}).get("hiding_efficiency", 0.0))
        cells[(ds, alg, int(m.group(1)))][TAGS[m.group(2)]] = {
            "he": best["hiding_efficiency"],
            "coverage": best.get("coverage", best.get("sr")),
            "add_ratio": float(np.mean(r["add_ratio"][-20:])) if r.get("add_ratio") else float("nan"),
            "baseline": base,
            "episodes": (r.get("config") or {}).get("total_episodes"),
        }
    return {k: v for k, v in cells.items() if "single-agent" in v or "dual-agent" in v}


def paired(cells, a, b, key=lambda c: True):
    """Delta = b - a (the LATER iteration minus the earlier one)."""
    d = [v[b]["he"] - v[a]["he"] for c, v in sorted(cells.items())
         if a in v and b in v and key(c)]
    if len(d) < 2:
        return None
    d = np.array(d)
    t, p = stats.ttest_1samp(d, 0.0)
    return {"n": len(d), "mean": d.mean(), "p": p, "wins": int((d > 0).sum())}


def hiding_efficiency(goal, steps, degree):
    g = np.asarray(goal)
    st = np.asarray(steps, dtype=float)
    d = np.maximum(np.asarray(degree, dtype=float), 1.0)
    return float(np.where(g == 1, np.maximum(0.0, 1.0 - st / d), 0.0).mean())


def load_test_he(cells):
    """(dataset, alg, seed) -> {version: {"he": ...}, "baseline": ...} from the unbounded
    per-step evaluations (beta_none/gc_1). Only kept when the three versions were
    scored on the SAME target sequence; the baselines come from final-agent's cell."""
    out = {}
    for (ds, alg, seed) in cells:
        row, targets = {}, {}
        for k, suf in RUN_SUFFIX.items():
            f = (TEST_ROOT / f"{ds}-{alg}-seed_{seed}{suf}" / ds / alg / "node_hiding"
                 / "tau_0.5" / "beta_none" / "gc_1" / "evaluation_node_hiding.json")
            if not f.exists():
                continue
            d = json.loads(f.read_text())
            a = d["Agent"]
            row[k] = {"he": hiding_efficiency(a["goal"], a["steps"], a["degree"]),
                      "coverage": float(np.mean(a["goal"]))}
            targets[k] = list(a["target_node"])
            if k == "final":
                row["baseline"] = max(hiding_efficiency(d[b]["goal"], d[b]["steps"], d[b]["degree"])
                                      for b in ("Random", "Trivial") if b in d)
        if all(k in row for k in ORDER) and "baseline" in row:
            if len({tuple(t) for t in targets.values()}) != 1:
                print(f"WARNING {ds}/{alg}/seed_{seed}: versions saw different targets, skipped")
                continue
            out[(ds, alg, seed)] = row
    return out


def load_budgeted(cells):
    """(dataset, alg, seed) -> {version: {sr, nmi}, 'Random': ..., 'Trivial': ...}
    from the tau=0.5, beta=1 evaluations. Baselines are read from the final-agent's
    cell (same seed, same target sequence for every model of that cell)."""
    out = {}
    for (ds, alg, seed) in cells:
        row = {}
        for k, suf in RUN_SUFFIX.items():
            f = (TEST_ROOT / f"{ds}-{alg}-seed_{seed}{suf}" / ds / alg / "node_hiding"
                 / "tau_0.5" / "beta_1.0" / "evaluation_node_hiding.json")
            if not f.exists():
                continue
            d = json.loads(f.read_text())
            row[k] = {"sr": float(np.mean(d["Agent"]["goal"])), "nmi": float(np.mean(d["Agent"]["nmi"]))}
            if k == "final":
                for b in ("Random", "Trivial"):
                    if b in d:
                        row[b] = {"sr": float(np.mean(d[b]["goal"])), "nmi": float(np.mean(d[b]["nmi"]))}
        if all(k in row for k in ORDER):
            out[(ds, alg, seed)] = row
    return out


def ttest(d):
    d = np.asarray(d, dtype=float)
    p = stats.ttest_1samp(d, 0.0).pvalue if len(d) > 1 else np.nan
    return {"n": len(d), "mean": float(d.mean()), "p": float(p), "wins": int((d > 0).sum())}


def ptxt(p):
    return "$<0{,}001$" if p < 5e-4 else num(p)


def emit_table(cells, test, groups, md):
    """`tab:versiones`: SR (beta=1) and test HE (unbounded) side by side."""
    b = load_budgeted(cells)
    if not b or not test:
        print("versions table needs beta=1 and unbounded test evaluations of the three versions")
        return
    rows = []
    for ds, alg in groups:
        sb = [v for c, v in b.items() if c[:2] == (ds, alg)]
        st = [v for c, v in test.items() if c[:2] == (ds, alg)]
        if not sb or not st:
            continue
        sr = {k: float(np.mean([v[k]["sr"] for v in sb])) for k in ORDER}
        triv = float(np.mean([v["Trivial"]["sr"] for v in sb]))
        he = {k: float(np.mean([v[k]["he"] for v in st])) for k in ORDER}
        base = float(np.mean([v["baseline"] for v in st]))
        bs, bh = max(sr, key=sr.get), max(he, key=he.get)
        rows.append(rf"\texttt{{{ds}}}, {ALG_ES.get(alg, alg)} & ${len(sb)}$ & {num(triv)} & "
                    + " & ".join(num(sr[k], bold=(k == bs)) for k in ORDER) + " & "
                    + f"{num(base)} & "
                    + " & ".join(num(he[k], bold=(k == bh)) for k in ORDER) + r" \\")
    steps = []
    md += ["", "## Pasos (SR con beta=1, HE de prueba)", "",
           "| paso | n | ΔSR | p | ΔHE | p | gana (HE) |", "|---|---|---|---|---|---|---|"]
    for a_, b_ in (("single-agent", "dual-agent"), ("dual-agent", "final"),
                   ("single-agent", "final")):
        r_sr = ttest([v[b_]["sr"] - v[a_]["sr"] for v in b.values()])
        r_he = paired(test, a_, b_)
        md.append(f"| {a_} → {b_} | {r_sr['n']} | {r_sr['mean']:+.3f} | {r_sr['p']:.3f} | "
                  f"{r_he['mean']:+.3f} | {r_he['p']:.3f} | {r_he['wins']}/{r_he['n']} |")
        short = {k: LABEL[k].replace("-agent", "") for k in ORDER}
        steps.append(rf"{short[a_]} $\to$ {short[b_]} & ${r_sr['n']}$ & "
                     rf"\multicolumn{{2}}{{r}}{{{num(r_sr['mean'], signed=True)}}} & "
                     rf"\multicolumn{{2}}{{r}}{{{ptxt(r_sr['p'])}}} & "
                     rf"\multicolumn{{2}}{{r}}{{{num(r_he['mean'], signed=True)}}} & "
                     rf"{ptxt(r_he['p'])} & ${r_he['wins']}/{r_he['n']}$ \\")
    vers = " & ".join(LABEL[k].replace(r"\emph{", r"\emph{").replace("-agent", "") for k in ORDER)
    tex = "\n".join([
        "% GENERATED by analysis/reports/iteration_report.py — do not edit by hand.",
        r"\begin{tabular}{lrrrrrrrrr}", r"\toprule",
        r" & & \multicolumn{4}{c}{SR con presupuesto, $\beta = 1$} & "
        r"\multicolumn{4}{c}{HE, presupuesto no acotado} \\",
        r"\cmidrule(lr){3-6}\cmidrule(l){7-10}",
        r"Celda & Semillas & Trivial & " + vers + r" & Mejor baseline & " + vers + r" \\",
        r"\midrule", *rows, r"\midrule",
        r"Paso & Semillas & \multicolumn{2}{r}{Diferencia de SR} & \multicolumn{2}{r}{$p$} & "
        r"\multicolumn{2}{r}{Diferencia de HE} & $p$ & Gana \\",
        r"\midrule", *steps, r"\bottomrule", r"\end{tabular}", ""])
    OUT_TEX.write_text(tex, encoding="utf-8")
    print(f"-> {OUT_TEX.relative_to(ROOT)}")


ALG_ES = {"greedy": "FastGreedy", "louvain": "Louvain"}


def num(x, nd=3, signed=False, bold=False):
    t = (f"{x:+.{nd}f}" if signed else f"{x:.{nd}f}").replace(".", "{,}")
    return rf"$\mathbf{{{t}}}$" if bold else f"${t}$"


def he_block(cells, groups, md, title):
    """Per-cell level rows and pooled paired-step rows for one HE source."""
    md += ["", f"## {title}", "",
           "| celda | n | mejor baseline | single-agent | dual-agent | final-agent |",
           "|---|---|---|---|---|---|"]
    lvl = []
    for ds, alg in groups:
        sub = [v for c, v in cells.items() if c[:2] == (ds, alg) and all(k in v for k in ORDER)]
        if not sub:
            continue
        means = {k: float(np.mean([v[k]["he"] for v in sub])) for k in ORDER}
        base = float(np.mean([v["final"]["baseline"] if "baseline" in v["final"] else v["baseline"]
                              for v in sub]))
        best = max(means, key=means.get)
        md.append(f"| {ds}/{alg} | {len(sub)} | {base:.3f} | "
                  + " | ".join(f"{means[k]:.3f}" for k in ORDER) + " |")
        lvl.append(rf"\texttt{{{ds}}}, {ALG_ES.get(alg, alg)} & ${len(sub)}$ & {num(base)} & "
                   + " & ".join(num(means[k], bold=(k == best)) for k in ORDER) + r" \\")
    steps = [("single-agent", "dual-agent"), ("dual-agent", "final"), ("single-agent", "final")]
    md += ["", "| paso | celda | n | Δ HE | p | gana el posterior |", "|---|---|---|---|---|---|"]
    st = []
    for a, b in steps:
        rows = [("Global", paired(cells, a, b))]
        rows += [(f"{ds}/{alg}", paired(cells, a, b, lambda c, d=ds, g=alg: c[:2] == (d, g)))
                 for ds, alg in groups]
        for name, r in rows:
            if r is None:
                continue
            md.append(f"| {a} → {b} | {name} | {r['n']} | {r['mean']:+.3f} | {r['p']:.3f} | {r['wins']}/{r['n']} |")
        g = rows[0][1]
        if g is not None:
            p_txt = "$<0{,}001$" if g["p"] < 5e-4 else num(g["p"])
            st.append(rf"{LABEL[a]} $\to$ {LABEL[b]} & \multicolumn{{2}}{{r}}{{${g['n']}$}} & "
                      rf"{num(g['mean'], signed=True)} & {p_txt} & ${g['wins']}/{g['n']}$ \\")
    return lvl, st


def main():
    cells = load()
    if not cells:
        print("no rebuilt-iteration runs on disk (train.py --iterations ...)")
        return
    groups = sorted({(c[0], c[1]) for c in cells})
    md = ["# Las tres iteraciones del agente"]
    lvl, st = he_block(cells, groups, md, "HE de validación (mejor de cada corrida)")
    test = load_test_he(cells)
    t_lvl, t_st = he_block(test, groups, md, "HE de prueba (secuencia independiente)") if test else ([], [])
    md += ["", "| iteración | fracción ADD media |", "|---|---|"]
    for k in ORDER:
        xs = [v[k]["add_ratio"] for v in cells.values() if k in v]
        md.append(f"| {k} | {np.nanmean(xs):.2f} |")
    emit_table(cells, test, groups, md)
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
