"""
Chapter 6 and 7 figures that replace their tables (author, 2026-10-21: a table stays
only if it shows something the plot does not). Same contract as `cap5_plots.py`:
every figure draws the numbers its table generator dumped through
`analysis/plotdata.py`, and the .tex tables are kept only as the record.

    fig                 replaces                              data dumped by
    vinculos.pdf        tab:firma                             signature_check.py
    cotas.pdf           tab:techo, tab:oraculo-estabilidad    cost_ceiling.py --tables-only,
                                                              oracle_stability.py --tables-only
    garantia.pdf        tab:budget-unreachable,               budget_feasibility.py (its json),
                        tab:infeasibility-check               infeasibility_check.py
    regimen.pdf         tab:regimen, tab:budget-training      paper_tables.py,
                                                              budget_training_impact.py
    dificultad.pdf      tab:hardness-corr                     hardness_report.py

    python analysis/figures/cap67_plots.py
    python analysis/figures/cap67_plots.py --only cotas
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import argparse
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D

ROOT = Path(__file__).resolve().parents[2]

from analysis.figures.cap5_plots import save, comma, C_AG, C_TR, C_RA, C_CMH   # noqa: E402
from analysis.figures.cap6_figures import INK, MUTED, GRID, es_axis, grid       # noqa: E402
from analysis.plotdata import load                                      # noqa: E402

ALG = {"greedy": "FastGreedy", "louvain": "Louvain"}
C_BOUND = INK


def cell_label(c):
    ds, alg = c.split("/")
    return f"{ds}/{ALG.get(alg, alg)}"


def legend_below(ax, handles, ncol, y=-.16):
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(.5, y), ncol=ncol,
              frameon=False, handletextpad=.4, columnspacing=1.2)


def pt(color, marker, label, hollow=False, ls=""):
    return Line2D([], [], ls=ls, marker=marker, color=color, markersize=6, label=label,
                  markerfacecolor="white" if hollow else color, markeredgecolor=color)


# ── tab:firma ────────────────────────────────────────────────────────────────

def fig_vinculos():
    d = load("firma")
    if not d:
        print("  skip vinculos: run signature_check.py first")
        return
    by = {}
    for r in d["canonical"]:
        by.setdefault(r["cell"], []).append(r)
    rows = []
    for c, rs in by.items():
        rows.append((cell_label(c), np.mean([r["Agent"]["keep"] for r in rs]),
                     np.mean([r["Trivial"]["keep"] for r in rs]), len(rs)))
    rows.sort(key=lambda r: r[1] - r[2])
    dense = [(cell_label(r["cell"]), r["Agent"]["keep"], r["Trivial"]["keep"], 1)
             for r in d["dense"]]
    lay = [("row", r) for r in rows]
    if dense:
        lay = [("row", r) for r in dense] + [("gap", None)] + lay
    fig, ax = plt.subplots(figsize=(5.6, .27 * len(lay) + .9))
    ticks, labels = [], []
    for y, (kind, r) in enumerate(lay):
        if kind == "gap":
            ax.axhline(y, color=GRID, lw=.8)
            continue
        lab, a, t, n = r
        ax.plot([t, a], [y, y], color="#c4c8ce", lw=1.6, zorder=1)
        ax.scatter(t, y, marker="s", s=40, color=C_TR, edgecolor="white", linewidth=.7, zorder=3)
        ax.scatter(a, y, marker="o", s=40, color=C_AG, edgecolor="white", linewidth=.7, zorder=4)
        ticks.append(y)
        labels.append(lab)
    ax.set_yticks(ticks)
    ax.set_yticklabels(labels, fontsize=8)
    ax.set_xlim(0, 1.02)
    ax.set_xlabel("Fracción de sus vínculos con la propia comunidad que conserva el usuario")
    es_axis(ax, "x")
    grid(ax, "x")
    legend_below(ax, [pt(C_AG, "o", "agente"), pt(C_TR, "s", "trivial")], 2,
                 y=-.1 - 1 / len(lay))
    save(fig, "vinculos")


# ── tab:techo + tab:oraculo-estabilidad ──────────────────────────────────────

def fig_cotas():
    techo = load("techo")
    if not techo:
        print("  skip cotas: run cost_ceiling.py --tables-only first")
        return
    fig, ax = plt.subplots(figsize=(6.3, 2.7))
    for y, d in enumerate(techo[::-1]):
        lo, hi = d["he_ceiling_oracle"], d["he_ceiling_structural"]
        ax.plot([lo, hi], [y, y], color="#d7dbe0", lw=7, solid_capstyle="butt", zorder=0)
        ax.plot([d["trivial_he"], d["he_agent"]], [y, y], color="#c4c8ce", lw=1.4, zorder=1)
        ax.scatter(d["random_he"], y, marker="x", s=30, color=C_RA, zorder=2)
        ax.scatter(d["trivial_he"], y, marker="s", s=40, color=C_TR, edgecolor="white", zorder=3)
        ax.scatter(d["he_agent"], y, marker="o", s=44, color=C_AG, edgecolor="white", zorder=4)
        for v in (lo, hi):
            ax.plot([v, v], [y - .25, y + .25], color=C_BOUND, lw=1.4, zorder=2)
    ax.set_yticks(range(len(techo)))
    ax.set_yticklabels([f"{d['dataset']}/{d['name']}" for d in techo[::-1]], fontsize=8)
    ax.set_xlim(0, 1)
    ax.set_xlabel("HE (presupuesto no acotado, nodos de validación)")
    ax.set_title("Dónde queda el agente entre las baselines y las cotas del óptimo",
                 loc="left")
    es_axis(ax, "x")
    grid(ax, "x")
    handles = [pt(C_RA, "x", "aleatoria"), pt(C_TR, "s", "trivial"), pt(C_AG, "o", "agente"),
               Line2D([], [], color="#d7dbe0", lw=7,
                      label="óptimo: entre el nivel alcanzable y la cota estructural")]
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(.5, -.3), ncol=4,
              frameon=False, fontsize=7.5, handletextpad=.6, columnspacing=.9,
              handlelength=1.6)

    save(fig, "cotas")


# ── tab:budget-unreachable + tab:infeasibility-check ────────────────────────

def fig_garantia():
    f = ROOT / "outputs" / "analysis" / "budget_feasibility.json"
    inf = load("infeasibility")
    if not f.exists() or not inf:
        print("  skip garantia: run budget_feasibility.py and infeasibility_check.py first")
        return
    wanted = ["football", "vote", "email", "polblogs", "fb-ego", "pow", "fb-75", "erdos"]
    by = {r["dataset"]: r for r in json.loads(f.read_text())}
    rows = [by[d] for d in wanted if d in by]
    fig, axes = plt.subplots(1, 3, figsize=(7.0, 3.0),
                             gridspec_kw=dict(width_ratios=[1.1, 1, 1.1], wspace=1.05))
    ax, bx, cx = axes
    ys = np.arange(len(rows))[::-1]
    shades = {0.5: "#9fb4cf", 1.0: C_AG, 2.0: "#0f2f55"}
    for y, r in zip(ys, rows):
        v = [100 * r[f"beta{b}_unreachable"] for b in (0.5, 1.0, 2.0)]
        ax.plot([min(v), max(v)], [y, y], color=GRID, lw=2, zorder=0)
        for b, x in zip((0.5, 1.0, 2.0), v):
            ax.scatter(x, y, s=30, color=shades[b], edgecolor="white", linewidth=.6, zorder=2)
        a_, b_ = r["beta1.0_deg_reachable"], r["beta1.0_deg_unreachable"]
        if b_ == b_:
            bx.plot([a_, b_], [y, y], color="#c4c8ce", lw=1.5, zorder=0)
            bx.scatter(b_, y, s=34, color=C_TR, marker="s", edgecolor="white", zorder=2)
        bx.scatter(a_, y, s=34, color=C_AG, edgecolor="white", zorder=3)
    ax.set_yticks(ys)
    ax.set_yticklabels([r["dataset"] for r in rows], fontsize=8, fontfamily="monospace")
    ax.set_xlabel("% de nodos sin garantía")
    ax.set_xlim(-3, 100)
    ax.set_title("(a) Cuántos", loc="left")
    grid(ax, "x")
    # "{,}": mathtext spaces a bare comma as punctuation ("0, 5").
    ax.legend(handles=[pt(shades[b], "o", f"$\\beta = {comma(b, 1).replace(',', '{,}')}$")
                       for b in (0.5, 1.0, 2.0)],
              loc="upper center", bbox_to_anchor=(.45, -.2), ncol=3, frameon=False,
              fontsize=7, handletextpad=.1, columnspacing=.5)
    bx.set_yticks(ys)
    bx.set_yticklabels([])
    bx.set_xscale("log")
    bx.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:g}"))
    bx.set_xlabel("Grado medio ($\\beta = 1$)")
    bx.set_title("(b) Quiénes", loc="left")
    grid(bx, "x")
    bx.legend(handles=[pt(C_AG, "o", "con garantía"), pt(C_TR, "s", "sin garantía")],
              loc="upper center", bbox_to_anchor=(.5, -.2), ncol=1, frameon=False, fontsize=7)

    inf = sorted(inf, key=lambda r: r["agent_tail"] - r["trivial_tail"])
    yy = np.arange(len(inf))
    for y, r in zip(yy, inf):
        cx.plot([r["trivial_tail"], r["agent_tail"]], [y, y], color="#c4c8ce", lw=1.5, zorder=0)
        cx.scatter(r["trivial_tail"], y, marker="s", s=34, color=C_TR, edgecolor="white", zorder=2)
        cx.scatter(r["agent_tail"], y, marker="o", s=34, color=C_AG, edgecolor="white", zorder=3)
    cx.set_yticks(yy)
    cx.set_yticklabels([f"{r['dataset']}/{ALG.get(r['alg'], r['alg'])}" for r in inf],
                       fontsize=7.3)
    cx.set_xlim(0, 1.03)
    cx.set_xlabel("SR sobre los nodos sin garantía")
    cx.set_title("(c) ¿Se ocultan igual?", loc="left")
    es_axis(cx, "x", nd=1)
    grid(cx, "x")
    cx.legend(handles=[pt(C_AG, "o", "agente"), pt(C_TR, "s", "trivial")],
              loc="upper center", bbox_to_anchor=(.4, -.2), ncol=2, frameon=False, fontsize=7)
    save(fig, "garantia")


# ── tab:regimen + tab:budget-training ────────────────────────────────────────

def fig_regimen():
    reg, bt = load("regimen"), load("budget_training")
    if not reg:
        print("  skip regimen: run paper_tables.py first")
        return
    fig, axes = plt.subplots(1, 2 if bt else 1, figsize=(6.6, 2.9),
                             gridspec_kw=dict(width_ratios=[1.2, 1], wspace=.6) if bt else None)
    axes = np.atleast_1d(axes)
    ax = axes[0]
    mets = (("sr", "SR", C_AG, "o", -.2), ("nmi", "NMI", C_CMH, "s", 0), ("f1", "$F_1$", C_TR, "^", .2))
    for y, r in enumerate(reg[::-1]):
        for k, lab, c, m, off in mets:
            v = np.asarray(r[k], float)
            ax.scatter(v, np.full(len(v), y + off), s=9, color=c, alpha=.45, linewidths=0)
            ax.scatter(v.mean(), y + off, s=34, marker=m, color=c, edgecolor="white",
                       linewidth=.6, zorder=3)
    ax.axvline(0, color=INK, lw=.8)
    ax.set_yticks(range(len(reg)))
    ax.set_yticklabels([f"{r['dataset']}/{ALG.get(r['alg'], r['alg'])}" for r in reg[::-1]],
                       fontsize=8)
    ax.set_xlabel("Sin tope menos con $\\beta = 1$")
    ax.set_title("(a) Evaluados con $\\beta = 1$", loc="left")
    es_axis(ax, "x", sign=True)
    grid(ax, "x")
    ax.legend(handles=[pt(c, m, lab) for _, lab, c, m, _ in mets], loc="upper center",
              bbox_to_anchor=(.45, -.2), ncol=3, frameon=False, fontsize=7.5)
    if bt:
        bx = axes[1]
        order = ["todos", "cabe", "cola"]
        names = {"todos": "todos", "cabe": "caben en el\npresupuesto",
                 "cola": "no caben\n(cola)"}
        algs = sorted({r["alg"] for r in bt})
        for j, alg in enumerate(algs):
            for i, st in enumerate(order):
                r = next((x for x in bt if x["alg"] == alg and x["stratum"] == st), None)
                if r is None:
                    continue
                y = len(order) - 1 - i + (.15 if j == 0 else -.15)
                c = C_AG if j == 0 else C_CMH
                d = np.asarray(r["d"], float)
                bx.scatter(d, np.full(len(d), y), s=10, color=c, alpha=.45, linewidths=0)
                bx.scatter(d.mean(), y, s=36, color=c, edgecolor="white", zorder=3)
        bx.axvline(0, color=INK, lw=.8)
        bx.set_yticks(range(len(order)))
        bx.set_yticklabels([names[s] for s in order[::-1]], fontsize=7.5)
        bx.set_xlabel("HE, sin tope menos con $\\beta = 1$")
        bx.set_title("(b) vote, sin tope", loc="left")
        es_axis(bx, "x", sign=True)
        grid(bx, "x")
        bx.legend(handles=[pt(C_AG if j == 0 else C_CMH, "o", ALG.get(a, a))
                           for j, a in enumerate(algs)],
                  loc="upper center", bbox_to_anchor=(.45, -.2), ncol=2, frameon=False,
                  fontsize=7.5)
    save(fig, "regimen")


# ── tab:hardness-corr ────────────────────────────────────────────────────────

def fig_dificultad():
    d = load("hardness_corr")
    if not d:
        print("  skip dificultad: run hardness_report.py first")
        return
    names = {"embeddedness": "embeddedness", "degree": "grado",
             "intra_degree": "grado intra-comunitario", "community_len": "tamaño de comunidad"}
    keys = [k for k in names if d.get(k)]
    fig, ax = plt.subplots(figsize=(5.8, 2.6))
    rng = np.random.default_rng(0)
    for y, k in enumerate(keys[::-1]):
        v = np.asarray(d[k], float)
        c = C_AG if k == "embeddedness" else MUTED
        ax.scatter(v, y + rng.uniform(-.28, .28, len(v)), s=5, color=c, alpha=.35, linewidths=0)
        ax.plot([np.median(v)] * 2, [y - .36, y + .36], color=INK, lw=1.8)
        pos = (np.sign(v) == np.sign(np.median(v))).mean()
        ax.text(1.02, y, f"{100 * pos:.0f}%", transform=ax.get_yaxis_transform(),
                va="center", fontsize=7.5, color=INK)
    ax.axvline(0, color=INK, lw=.8)
    ax.set_yticks(range(len(keys)))
    ax.set_yticklabels([names[k] for k in keys[::-1]], fontsize=8)
    ax.set_xlim(-1, 1)
    # Ticks every 0,5: the default 0,25 steps printed as "0,2" and "0,8" with one decimal.
    ax.set_xticks(np.arange(-1, 1.01, .5))
    ax.set_xlabel(f"Correlación con el costo relativo $\\hat c(u)$, una por celda "
                  f"({len(d[keys[0]])} celdas)")
    ax.text(1.02, len(keys) - .35, "signo\nconsistente", transform=ax.get_yaxis_transform(),
            fontsize=7, color=MUTED, va="bottom")
    es_axis(ax, "x", nd=1, sign=True)
    grid(ax, "x")
    save(fig, "dificultad")


FIGS = {"vinculos": fig_vinculos, "cotas": fig_cotas, "garantia": fig_garantia,
        "regimen": fig_regimen, "dificultad": fig_dificultad}


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--only", nargs="+", choices=list(FIGS))
    args = p.parse_args()
    for name in args.only or FIGS:
        FIGS[name]()


if __name__ == "__main__":
    main()
