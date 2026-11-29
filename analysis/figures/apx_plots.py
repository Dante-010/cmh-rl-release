"""
Appendix figures that replace their tables (author, 2026-10-21: a table stays only if
it shows something the plot does not). Same contract as `cap5_plots.py`: every
figure draws the numbers its table generator dumped through `analysis/plotdata.py`,
and the .tex tables are kept only as the record.

    fig                 replaces               data dumped by
    superpuestas.pdf    tab:overlapping        paper_tables.py
    objetivos.pdf       tab:abl-objectives     objectives_report.py
    cabezas.pdf         tab:cabezas            head_redundancy_table.py

The other appendix figures (grilla_sr, gen_vs_spec) are drawn by `cap6_figures.py`,
which already loads the evaluation cells.

    python analysis/figures/apx_plots.py
    python analysis/figures/apx_plots.py --only cabezas
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import argparse

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D

ROOT = Path(__file__).resolve().parents[2]

from analysis.figures.cap5_plots import save, C_AG, C_TR                       # noqa: E402
from analysis.figures.cap6_figures import INK, MUTED, GRID, es_axis, grid      # noqa: E402
from analysis.plotdata import load                                     # noqa: E402

ALG = {"greedy": "FastGreedy", "louvain": "Louvain"}


def legend_below(fig, handles, ncol, y=-.02):
    fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(.5, y), ncol=ncol,
               frameon=False, handletextpad=.4, columnspacing=1.2)


def pt(color, marker, label, hollow=False, ls=""):
    return Line2D([], [], ls=ls, marker=marker, color=color, markersize=6, label=label,
                  markerfacecolor="white" if hollow else color, markeredgecolor=color)


# ── tab:overlapping ──────────────────────────────────────────────────────────

def fig_superpuestas():
    """One row per (graph, problem), every seed drawn: the agent's validation HE
    and SR next to the trivial's on the same nodes. A mean ± sd hid that the
    football/total cell is two good seeds and one collapsed one."""
    rows = load("superpuestas")
    if not rows:
        print("  skip superpuestas: run paper_tables.py first"); return
    keys = []
    for r in rows:
        k = (r["dataset"], r["problem"])
        if k not in keys:
            keys.append(k)
    prob = {"one": "una pertenencia", "ovall": "total"}
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 0.55 * len(keys) + 1.2), sharey=True)
    rng = np.random.default_rng(0)
    for ax, (f_ag, f_tr, title) in zip(axes, (("he", "triv_he", "(a) HE"),
                                              ("sr", "triv_sr", "(b) tasa de éxito"))):
        for i, k in enumerate(keys):
            sub = [r for r in rows if (r["dataset"], r["problem"]) == k]
            a = np.array([r[f_ag] for r in sub]); t = np.array([r[f_tr] for r in sub])
            jit = rng.uniform(-.12, .12, len(sub))
            ax.scatter(t, i + .14 + jit * .5, marker="s", s=30, facecolor="white",
                       edgecolor=C_TR, lw=1.1, zorder=3)
            ax.scatter(a, i - .14 + jit * .5, marker="o", s=30, color=C_AG,
                       edgecolor="white", lw=.6, zorder=4)
            ax.plot([t.mean()] * 2, [i + .02, i + .3], color=C_TR, lw=2, zorder=2)
            ax.plot([a.mean()] * 2, [i - .3, i - .02], color=C_AG, lw=2, zorder=2)
        ax.set_title(title, loc="left")
        grid(ax, "x")
        es_axis(ax, "x", nd=1)
        ax.set_xlim(-.03, 1.03 if f_ag == "sr" else .7)
        ax.tick_params(axis="y", length=0)
        for i in range(1, len(keys)):
            if keys[i][0] != keys[i - 1][0]:
                ax.axhline(i - .5, color=GRID, lw=.8)
    axes[0].set_yticks(range(len(keys)), [f"{d}, {prob.get(p, p)}" for d, p in keys])
    axes[0].set_ylim(len(keys) - .5, -.5)
    legend_below(fig, [pt(C_AG, "o", "agente (una semilla)"),
                       pt(C_TR, "s", "trivial (una semilla)", hollow=True),
                       Line2D([], [], color=INK, lw=2, label="media")], 3)
    fig.tight_layout(rect=(0, .07, 1, 1))
    save(fig, "superpuestas")


# ── tab:abl-objectives ───────────────────────────────────────────────────────

def fig_objetivos(dataset="vote", tau=0.5):
    """Six metrics, four objectives, each detector as its own marker. The HE panel
    carries the across-seed spread of one configuration (±0,03, sec:abl-gate) as
    a band around `sr`, which is what the differences have to clear. The NMI
    panel adds the same Louvain checkpoints under β = 1 with one final check,
    where the order between objectives flips."""
    rows = load("objetivos")
    if not rows:
        print("  skip objetivos: run objectives_report.py first"); return
    objs = ["sr", "budget", "f1", "side_effects"]
    names = {"sr": "SR", "budget": "presupuesto", "f1": "$F_1$",
             "side_effects": "efectos sec."}

    def cell(alg, beta, gc):
        out = {}
        for r in rows:
            # Only the four objective agents: other vote checkpoints evaluated under
            # the same protocol also carry objective "sr".
            if "_obj-" not in r["model"]:
                continue
            if (r["dataset"], r["alg"], r["τ"], r["β"], r["gc"]) == (dataset, alg, tau, beta, gc):
                out[r["objective"]] = r
        return out if all(o in out for o in objs) else None

    series = [("louvain", None, "1", dict(color=C_AG, marker="o", hollow=False),
               "Louvain"),
              ("greedy", None, "1", dict(color=INK, marker="D", hollow=True), "FastGreedy")]
    series = [(c, st, lab) for alg, b, gc, st, lab in series if (c := cell(alg, b, gc))]
    final = cell("louvain", 1.0, "final")
    if not series:
        print("  skip objetivos: no complete cell"); return
    panels = [("he", "HE", True), ("sr", "tasa de éxito", True), ("steps", "modificaciones", False),
              ("nmi", "NMI", True), ("cdf", "CDF", False), ("ncp", "NCP", False)]
    fig, axes = plt.subplots(2, 3, figsize=(9.0, 4.4), sharey=True)
    for ax, (key, title, up) in zip(axes.ravel(), panels):
        for k, (c, st, lab) in enumerate(series):
            xs = [c[o][key] for o in objs]
            ys = np.arange(len(objs)) + (k - (len(series) - 1) / 2) * .18
            ax.scatter(xs, ys, marker=st["marker"], s=34, zorder=3,
                       facecolor="white" if st["hollow"] else st["color"],
                       edgecolor=st["color"], lw=1.1 if st["hollow"] else .6)
            if key == "he" and k == 0:
                x0 = c["sr"]["he"]
                ax.axvspan(x0 - .03, x0 + .03, color=GRID, alpha=.7, zorder=1, lw=0)
        if key == "nmi" and final:
            ax.scatter([final[o]["nmi"] for o in objs], np.arange(len(objs)) + .3,
                       marker="^", s=30, color=MUTED, zorder=3, edgecolor="white", lw=.5)
        ax.set_title(f"{title} {'↑' if up else '↓'}", loc="left")
        grid(ax, "x")
        es_axis(ax, "x", nd=2 if key not in ("steps",) else 1)
        ax.tick_params(axis="y", length=0)
        ax.margins(x=.15)
    for ax in axes[:, 0]:
        ax.set_yticks(range(len(objs)), [f"objetivo: {names[o]}" for o in objs])
    axes[0, 0].set_ylim(len(objs) - .5, -.5)
    handles = [pt(st["color"], st["marker"], f"{lab}, sin tope, verificando en cada paso",
                  hollow=st["hollow"]) for _, st, lab in series]
    if final:
        handles.append(pt(MUTED, "^", r"Louvain, $\beta = 1$, verificación final"))
    handles.append(Line2D([], [], color=GRID, lw=6, alpha=.7,
                          label="desvío entre semillas (HE)"))
    legend_below(fig, handles, 2, y=-.06)
    fig.tight_layout(rect=(0, .08, 1, 1))
    save(fig, "objetivos")


# ── tab:cabezas ──────────────────────────────────────────────────────────────

def fig_cabezas():
    """(a) Spearman ρ between the two heads' scores, over all nodes and within each
    head's candidate set; (b) ρ of a single distilled head against each original
    one. Panel (b) is the result (always near 1), panel (a) the reading that
    does not carry over from vote."""
    rows = load("cabezas")
    if not rows:
        print("  skip cabezas: run head_redundancy_table.py first"); return

    def lab(k):
        p = k.replace("_gated", "").split("_")
        return f"{p[0]}/{ALG.get(p[1], p[1])}, semilla {p[-1]}"

    n = len(rows)
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 0.36 * n + 1.3), sharey=True,
                             gridspec_kw=dict(width_ratios=(1.6, 1)))
    ya = np.arange(n)
    a = axes[0]
    a.axvline(0, color=INK, lw=.8)
    for key, mk, hol, dy in (("heads_rho_all_nodes", "o", False, 0),
                             ("heads_rho_within_add_set", "^", True, -.18),
                             ("heads_rho_within_remove_set", "v", True, .18)):
        a.scatter([r[key] for r in rows], ya + dy, marker=mk, s=32, zorder=3,
                  facecolor="white" if hol else C_AG, edgecolor=C_AG, lw=1.1 if hol else .6)
    a.set_xlim(-1.05, 1.05)
    a.set_xticks(np.arange(-1, 1.01, .5))
    a.set_title("(a) entre las dos cabezas", loc="left")
    b = axes[1]
    for key, mk, dy in (("distilled_rho_vs_add_head", "^", -.12),
                        ("distilled_rho_vs_remove_head", "v", .12)):
        b.scatter([r[key] for r in rows], ya + dy, marker=mk, s=32, zorder=3,
                  color=INK, edgecolor="white", lw=.5)
    lo = min(min(r["distilled_rho_vs_add_head"], r["distilled_rho_vs_remove_head"]) for r in rows)
    b.set_xlim(min(.9, lo - .01), 1.005)
    b.set_title("(b) cabeza destilada contra cada una", loc="left")
    for ax in axes:
        grid(ax, "x")
        es_axis(ax, "x", nd=2 if ax is b else 1)
        ax.tick_params(axis="y", length=0)
        for i in range(1, n):
            if rows[i]["checkpoint"].split("_")[0] != rows[i - 1]["checkpoint"].split("_")[0] \
                    and rows[i - 1]["checkpoint"].startswith("vote"):
                ax.axhline(i - .5, color=GRID, lw=.8)
    axes[0].set_yticks(ya, [lab(r["checkpoint"]) for r in rows])
    axes[0].set_ylim(n - .5, -.5)
    axes[0].set_xlabel(r"$\rho$ de Spearman")
    axes[1].set_xlabel(r"$\rho$ de Spearman")
    legend_below(fig, [pt(C_AG, "o", "todos los nodos"),
                       pt(C_AG, "^", "candidatos a agregar", hollow=True),
                       pt(C_AG, "v", "candidatos a eliminar", hollow=True),
                       pt(INK, "^", "contra la de agregar"),
                       pt(INK, "v", "contra la de eliminar")], 5, y=-.04)
    fig.tight_layout(rect=(0, .08, 1, 1))
    save(fig, "cabezas")


FIGS = {"superpuestas": fig_superpuestas, "objetivos": fig_objetivos, "cabezas": fig_cabezas}


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--only", nargs="+", choices=list(FIGS))
    args = p.parse_args()
    for name in args.only or FIGS:
        FIGS[name]()


if __name__ == "__main__":
    main()
