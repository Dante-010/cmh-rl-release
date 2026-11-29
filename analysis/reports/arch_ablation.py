"""
Architecture vs gate: the paired ablation, as a script instead of an ad-hoc query.

Three variants share reward, features and PPO recipe EXACTLY, so a difference
between them is attributable to what changed:

  single         ONE actor, ONE critic, ONE softmax over the union of the ADD and
                 REMOVE candidate sets, no mode gate. THE DEFAULT, and the
                 architecture every headline number in the thesis is measured
                 with — so it is the untagged run dir (`seed_N`).
  gated-dual     π(mode,node) = π_gate(mode)·π_mode(node) — two node heads + a
                 learned gate on the same encoder and critic (`seed_N_gated`).
  remove-first   the GATED network under the env's forced REMOVE-until-exhausted
                 ordering (`--archs dual-forced` / `--mode-orders remove_first`),
                 i.e. the gate never chooses (`seed_N_remfirst`). It has to be
                 the gated network: `single` has no gate to force, and the
                 trainer rejects that combination outright.

Two comparisons, and they answer different questions:

  gated-dual − single         does the ARCHITECTURE (two heads + gate) help?
  gated-dual − remove-first   does the FREEDOM TO CHOOSE THE MODE help?

Both keep the sign convention of earlier drafts, so a positive number still
means "the extra machinery helped". The reference point for the absolute-level
table, though, is `single` — that is the architecture the thesis ships.

Everything is PAIRED within (dataset, detector, seed): the variants see the same
held-out validation split and the same floors, so the difference is within-cell
and the seed variance cancels. Unpaired means across seeds would drown both
effects — measured, seed sd is ±0.03 while the gate effect is +0.034.

The statistic is the best validation HE of the run, which is what checkpoint
selection uses. HE, not SR: under the unbounded default SR saturates at 1.000
and cannot separate the variants at all.

Usage
-----
    python analysis/reports/arch_ablation.py
    python analysis/reports/arch_ablation.py --datasets vote football polb
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import argparse
import json
import re
from collections import defaultdict

import numpy as np
from scipy import stats

ROOT = Path(__file__).resolve().parents[2]

LOG_ROOT = ROOT / "outputs" / "training" / "gated_ppo"
OUT = ROOT / "outputs" / "analysis"
PILOT_SEEDS = {90}          # run_all.sh --stages pilot; see analysis/reports/testing_report.py

VARIANTS = {"": "single", "_gated": "gated-dual", "_remfirst": "remove-first"}


def load():
    """(dataset, alg, seed) → {variant: metrics}."""
    cells = defaultdict(dict)
    for f in sorted(LOG_ROOT.glob("*/*/*/training_results.json")):
        ds, alg, run = f.relative_to(LOG_ROOT).parts[:3]
        m = re.fullmatch(r"seed_(\d+)(_gated|_remfirst)?", run)
        if not m or int(m.group(1)) in PILOT_SEEDS:
            continue                       # objective/feature/topk runs are not this study
        seed, variant = int(m.group(1)), VARIANTS[m.group(2) or ""]
        r = json.loads(f.read_text())
        val = r.get("val") or []
        if not val:
            continue
        best = max(val, key=lambda v: v.get("hiding_efficiency", -1))
        cfg = r.get("config", {})
        eps = cfg.get("total_episodes") or 0
        wall = r.get("wallclock_s")
        cells[(ds, alg, seed)][variant] = {
            "he": best["hiding_efficiency"],
            "cost": best.get("mean_cost"),
            # Wall-clock, the half of the cost argument that `sec:abl-gate` used
            # to assert without measuring. A RATE, not the total: total wallclock
            # includes the validation passes, which every variant pays in
            # proportion to its own forward cost, so ms/episode is the fair
            # comparison and is comparable across differently-sized runs.
            "wallclock_s": wall,
            "ms_per_episode": (1000.0 * wall / eps) if (wall and eps) else float("nan"),
            "n_parameters": cfg.get("n_parameters"),
            "add_ratio": float(np.mean(r["add_ratio"][-20:])) if r.get("add_ratio") else float("nan"),
            "random_he": (r.get("random_baseline_val") or {}).get("hiding_efficiency"),
            "trivial_he": (r.get("trivial_baseline_val") or {}).get("hiding_efficiency"),
        }
    return cells


def paired(cells, a, b, key=lambda c: True):
    """Δ = a − b over the cells where BOTH variants ran."""
    d, seen = [], []
    for cell, v in sorted(cells.items()):
        if a in v and b in v and key(cell):
            d.append(v[a]["he"] - v[b]["he"])
            seen.append(cell)
    if len(d) < 2:
        return None
    d = np.array(d)
    t, p = stats.ttest_1samp(d, 0.0)
    hw = stats.t.ppf(0.975, len(d) - 1) * d.std(ddof=1) / np.sqrt(len(d))
    return {"n": len(d), "mean": d.mean(), "t": t, "p": p, "d": d.tolist(),
            "lo": d.mean() - hw, "hi": d.mean() + hw,
            "wins": int((d > 0).sum()), "cells": seen}


ALG_ES = {"greedy": "FastGreedy", "louvain": "Louvain"}


def _tex_num(x, nd=3, bold=False, signed=False):
    """LaTeX math with a Spanish decimal comma. Bold goes through \\mathbf so it
    stays inside math mode — \\textbf{$-$0{,}014} typesets the minus in a
    different font from the digits."""
    t = f"{x:+.{nd}f}" if signed else f"{x:.{nd}f}"
    t = t.replace(".", "{,}")
    return rf"$\mathbf{{{t}}}$" if bold else f"${t}$"


def _emit_tex(cells, groups):
    """`tab:abl-gate` for the defended thesis.

    Hand-written until 2026-09-08, like four other tables here, and like them it
    had drifted: it still carried the pre-re-run numbers. Generated now, for the
    same reason (PROGRESS.md §4).
    """
    tab = ROOT / "latex" / "tesis_rollback" / "tables" / "abl_gate.tex"
    body = []
    # Block titles in words: "a − b" read as a dash or a separator, not a minus.
    for a, b, head in (("gated-dual", "single",
                        r"\emph{Arquitectura}: dual con selector frente a cabeza única"),
                       ("gated-dual", "remove-first",
                        r"\emph{Orden}: elección libre frente a eliminar primero")):
        body += [r"\midrule", rf"\multicolumn{{5}}{{l}}{{{head}}} \\", r"\midrule"]
        rows = [("\\textbf{Global}", paired(cells, a, b), True)]
        rows += [(rf"\texttt{{{ds}}}, {ALG_ES.get(alg, alg)}",
                  paired(cells, a, b, lambda c, d=ds, g=alg: c[0] == d and c[1] == g),
                  False) for ds, alg in groups]
        for name, r, strong in rows:
            if r is None:
                continue
            p_txt = "$<0{,}001$" if r["p"] < 5e-4 else _tex_num(r["p"], 3)
            body.append(
                f"{name} & ${r['n']}$ & "
                f"{_tex_num(r['mean'], 3, strong, signed=True)} & "
                f"{p_txt} & ${r['wins']}/{r['n']}$ \\\\")
    tex = "\n".join([
        r"% GENERATED by analysis/reports/arch_ablation.py — do not edit by hand.",
        r"\begin{tabular}{lrrrr}", r"\toprule",
        r"Celda & Semillas & Diferencia de HE & $p$ & Gana la primera \\",
        *body, r"\bottomrule", r"\end{tabular}"]) + "\n"
    tab.parent.mkdir(parents=True, exist_ok=True)
    tab.write_text(tex, encoding="utf-8")
    print(f"  → {tab.relative_to(ROOT)}")


def _emit_add_fraction_tex(cells, groups):
    """The ADD-fraction table of `sec:abl-gate` (the mechanism behind the
    remove-first result), hand-typed until 2026-09-21.

    Only the cells where BOTH variants of the comparison were trained: the
    table's claim is "the restriction hurts where adding is useful", and a row
    with one of the two columns missing supports neither half of it.
    """
    tab = ROOT / "latex" / "tesis_rollback" / "tables" / "add_fraction.tex"
    rows = []
    for ds, alg in groups:
        col = {}
        for v in ("gated-dual", "remove-first"):
            xs = [c[v]["add_ratio"] for k, c in cells.items()
                  if k[0] == ds and k[1] == alg and v in c]
            col[v] = float(np.mean(xs)) if xs else None
        if col["gated-dual"] is None or col["remove-first"] is None:
            continue
        rows.append((ds, alg, col["gated-dual"], col["remove-first"]))
    if not rows:
        print("  (sin celdas con las dos variantes: no se generó add_fraction.tex)")
        return
    rows.sort(key=lambda r: -r[2])           # most ADD first, as the prose reads
    body = [rf"\texttt{{{ds}}}, {ALG_ES.get(alg, alg)} & {_tex_num(g, 2)} & {_tex_num(r, 2)} \\"
            for ds, alg, g, r in rows]
    tex = "\n".join([
        r"% GENERATED by analysis/reports/arch_ablation.py — do not edit by hand.",
        r"\begin{tabular}{lcc}", r"\toprule",
        r"Fracción de adiciones & Dual, orden libre & Eliminar primero \\",
        r"\midrule", *body, r"\bottomrule", r"\end{tabular}"]) + "\n"
    tab.parent.mkdir(parents=True, exist_ok=True)
    tab.write_text(tex, encoding="utf-8")
    print(f"  → {tab.relative_to(ROOT)}")


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--datasets", nargs="+", default=None)
    p.add_argument("--algs", nargs="+", default=None)
    args = p.parse_args()

    cells = load()
    if args.datasets:
        cells = {k: v for k, v in cells.items() if k[0] in args.datasets}
    if args.algs:
        cells = {k: v for k, v in cells.items() if k[1] in args.algs}
    if not cells:
        sys.exit("No (dataset, alg, seed) cells found under outputs/training/gated_ppo/.")

    groups = sorted({(ds, alg) for ds, alg, _ in cells})
    out = ["# Architecture vs gate — paired ablation", "",
           "Paired within (dataset, detector, seed). Statistic: best validation HE "
           "(what checkpoint selection uses). Under the unbounded default SR "
           "saturates at 1.000 and separates nothing.", ""]

    for a, b, label in (("gated-dual", "single", "ARCHITECTURE: two heads + gate vs one softmax"),
                        ("gated-dual", "remove-first", "GATE: free mode choice vs forced remove-first")):
        out += [f"### {label}", "",
                "| cell | n | mean ΔHE | t | p | 95% CI | wins |", "|---|---|---|---|---|---|---|"]
        rows = [("**pooled**", paired(cells, a, b))]
        rows += [(f"{ds}/{alg}", paired(cells, a, b, lambda c, d=ds, g=alg: c[0] == d and c[1] == g))
                 for ds, alg in groups]
        for name, r in rows:
            if r is None:
                continue
            out.append(f"| {name} | {r['n']} | **{r['mean']:+.4f}** | {r['t']:.2f} | "
                       f"{r['p']:.3f} | [{r['lo']:+.3f}, {r['hi']:+.3f}] | {r['wins']}/{r['n']} |")
        out.append("")

    # The mechanism: ADD fraction is what distinguishes the variants' behaviour.
    out += ["### Mechanism — fraction of actions that are ADD (last 20 updates)", "",
            "| cell | gated-dual | single | remove-first |", "|---|---|---|---|"]
    for ds, alg in groups:
        col = {}
        for v in ("gated-dual", "single", "remove-first"):
            xs = [c[v]["add_ratio"] for k, c in cells.items()
                  if k[0] == ds and k[1] == alg and v in c]
            col[v] = f"{np.mean(xs):.2f}" if xs else "—"
        out.append(f"| {ds}/{alg} | {col['gated-dual']} | {col['single']} | {col['remove-first']} |")
    out.append("")

    # COST of the architecture: parameters (structural) and wall-clock (measured).
    # `sec:abl-gate` concludes that the second head buys no accuracy; without
    # these two columns "and it costs more" was an assertion, not a result.
    out += ["### What the extra head COSTS — parameters (clean) and wall-clock (CONFOUNDED)", "",
            "**Do not quote the ms/episode columns.** They are kept only to show "
            "why they cannot be used. `run_all.sh` trains three runs at a time in "
            "a job pool, so a run's total wall-clock is dominated by which other "
            "runs shared the machine, and by community detection (one call per "
            "step — the real bottleneck), not by the policy network. Measured "
            "this way the 2026-09-08 grid reported the GATED network as *faster*, "
            "which is impossible: it is the single-head network plus a second "
            "actor and a gate on the same encoder and critic.", "",
            "The clean measurement is `analysis/diagnostics/arch_timing.py`, an isolated "
            "micro-benchmark of both networks on the same fixed input with no "
            "environment and no detection: **+17.8 % forward on `polb`, +18.9 % "
            "on `vote`, +6.2 % on `polblogs`, +0.6 % on `fb-75`** — the cost of "
            "the gate is a SMALL-GRAPH phenomenon and amortizes away as the "
            "shared encoder comes to dominate. The parameter columns below are "
            "structural and stand as they are.", "",
            "Paired within (dataset, detector, seed), same episode count, same "
            "machine. ms/episode is total run time / episodes.", "",
            "| cell | n | params single | params gated | Δ params | ms/ep single "
            "| ms/ep gated | Δ ms/ep | gated / single |",
            "|---|---|---|---|---|---|---|---|---|"]

    def _cost_rows(key):
        rows = []
        for cell, v in sorted(cells.items()):
            if "single" in v and "gated-dual" in v:
                a, b = v["single"][key], v["gated-dual"][key]
                if a and b and np.isfinite(a) and np.isfinite(b):
                    rows.append((cell, a, b))
        return rows

    ms_all, par_all = [], []
    for name, sel in [("**pooled**", lambda c: True)] + \
                     [(f"{ds}/{alg}", lambda c, d=ds, g=alg: c[0] == d and c[1] == g)
                      for ds, alg in groups]:
        ms = [(a, b) for c, a, b in _cost_rows("ms_per_episode") if sel(c)]
        pr = [(a, b) for c, a, b in _cost_rows("n_parameters") if sel(c)]
        if not ms:
            continue
        sa, sb = np.mean([m[0] for m in ms]), np.mean([m[1] for m in ms])
        pa = np.mean([m[0] for m in pr]) if pr else float("nan")
        pb = np.mean([m[1] for m in pr]) if pr else float("nan")
        if name == "**pooled**":
            ms_all, par_all = ms, pr
        out.append(f"| {name} | {len(ms)} | {pa:,.0f} | {pb:,.0f} | "
                   f"{pb - pa:+,.0f} | {sa:.0f} | {sb:.0f} | {sb - sa:+.0f} | "
                   f"{sb / sa:.3f}× |")
    if ms_all:
        d = np.array([b - a for a, b in ms_all])
        t, p = stats.ttest_1samp(d, 0.0)
        out += ["", f"Paired t-test on Δ ms/episode over {len(d)} cells: "
                    f"mean {d.mean():+.1f} ms/ep, t = {t:.2f}, p = {p:.4f}.", ""]
    out.append("")

    # Absolute level against the floors — a Δ means nothing without them.
    _emit_tex(cells, groups)
    _emit_add_fraction_tex(cells, groups)
    from analysis.plotdata import dump
    dump("abl_gate", {f"{a}|{b}": {f"{ds}/{alg}": (lambda r: None if r is None else
                                                    {"d": r["d"], "p": float(r["p"])})(
            paired(cells, a, b, lambda c, d_=ds, g=alg: c[0] == d_ and c[1] == g))
            for ds, alg in groups} | {"all": {"d": paired(cells, a, b)["d"],
                                              "p": float(paired(cells, a, b)["p"])}}
        for a, b in (("gated-dual", "single"), ("gated-dual", "remove-first"))})

    out += ["### Absolute level vs the floors (single = the shipped agent, mean ± sd over seeds)", "",
            "| cell | agent HE | random floor | trivial floor | lift over the higher floor |",
            "|---|---|---|---|---|"]
    for ds, alg in groups:
        he = [c["single"]["he"] for k, c in cells.items()
              if k[0] == ds and k[1] == alg and "single" in c]
        rf = [c["single"]["random_he"] for k, c in cells.items()
              if k[0] == ds and k[1] == alg and "single" in c
              and c["single"]["random_he"] is not None]
        tf = [c["single"]["trivial_he"] for k, c in cells.items()
              if k[0] == ds and k[1] == alg and "single" in c
              and c["single"]["trivial_he"] is not None]
        if not he:
            continue
        floor = max(np.mean(rf) if rf else 0.0, np.mean(tf) if tf else 0.0)
        out.append(f"| {ds}/{alg} | {np.mean(he):.3f} ± {np.std(he):.3f} "
                   f"| {(f'{np.mean(rf):.3f}' if rf else '—')} "
                   f"| {(f'{np.mean(tf):.3f}' if tf else '—')} "
                   f"| **{np.mean(he) - floor:+.3f}** |")
    out.append("")

    text = "\n".join(out)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "arch_ablation.md").write_text(text)
    print(text)
    print(f"→ {OUT / 'arch_ablation.md'}")


if __name__ == "__main__":
    main()
