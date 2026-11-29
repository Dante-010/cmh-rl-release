"""
Chapter 5 figures that replace tables in the body (Esteban, 2026-10-21: «¿qué SE VE
en la figura?»). Each one draws the numbers its table generator dumped through
`analysis/plotdata.py`, so figure and table cannot disagree. Since 2026-10-21 the
tables are not in the thesis at all (author: a table goes only where it shows something
the plot does not); their .tex files are still written and serve as the record.

    fig                      table (record only)         generator that dumps the data
    vs_externos.pdf          tab:vs-externos             paper_tables.py
    tiempos.pdf              tab:tiempos                 paper_tables.py
    costo_crudo.pdf          tab:costo-crudo             raw_cost_table.py
    ablaciones.pdf           tab:abl-gate, tab:feat-drop, tab:encoder
                                                         arch_ablation.py, feature_drop_report.py,
                                                         encoder_report.py
    topk.pdf                 tab:topk, tab:topk-amz      heuristics_tables.py (reads its md)
    heldout_det.pdf          (none)                      heldout_detector_report.py

Run the generators first; this script only reads.

    python analysis/figures/cap5_plots.py
    python analysis/figures/cap5_plots.py --only ablaciones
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
from scipy import stats

ROOT = Path(__file__).resolve().parents[2]

from analysis.figures.cap6_figures import STYLE, INK, MUTED, GRID, N_NODES, es_axis, grid   # noqa: E402
from analysis.plotdata import load                                          # noqa: E402

FIG_DIR = ROOT / "latex" / "figures"

plt.rcParams.update({
    "font.size": 9, "axes.titlesize": 9.5, "axes.labelsize": 9,
    "legend.fontsize": 8, "figure.dpi": 150, "savefig.bbox": "tight",
    "axes.spines.top": False, "axes.spines.right": False,
})

C_AG = STYLE["Agent"]["color"]
C_TR = STYLE["Trivial"]["color"]
C_RA = STYLE["Random"]["color"]
C_DRL = STYLE["external-drl-agent"]["color"]
C_CMH = STYLE["external-nabla-cmh"]["color"]


def save(fig, name):
    from analysis.figlang import maybe_english
    en = maybe_english(fig, name)
    if en is not None:                      # CMH_LANG=en: English copy only, Spanish untouched
        fig.savefig(en, bbox_inches="tight"); plt.close(fig); print(f"→ {en.relative_to(ROOT)}")
        return
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG_DIR / f"{name}.pdf")
    fig.savefig(ROOT / "outputs" / "analysis" / f"{name}.png", dpi=130)
    plt.close(fig)
    print(f"→ latex/figures/{name}.pdf")


def comma(x, nd=1):
    return f"{x:.{nd}f}".replace(".", ",")


# ── previous methods ─────────────────────────────────────────────────────────

def fig_vs_externos():
    rows = load("vs_externos")
    if not rows:
        print("  skip vs_externos: run paper_tables.py first")
        return
    # Same order as the table: graph, then budget.
    marks = [  # key, label, color, marker, filled
        ("Aleatoria", "aleatoria", C_RA, "x", True),
        ("Trivial", "trivial", C_TR, "s", False),
        ("DRL original", "DRL original", C_DRL, "^", True),
        (r"$\nabla$-proy.", r"$\nabla$-proy.", C_CMH, "D", False),
        (r"$\nabla$-CMH", r"$\nabla$-CMH", C_CMH, "v", True),
        ("Agente", "agente", C_AG, "o", True),
    ]
    fig, ax = plt.subplots(figsize=(6.3, 3.9))
    ys = np.arange(len(rows))[::-1]
    for y, r in zip(ys, rows):
        vals = [r[k] for k, *_ in marks if np.isfinite(r.get(k, np.nan))]
        ax.plot([min(vals), max(vals)], [y, y], color=GRID, lw=2.2, zorder=1)
        for k, _, c, m, filled in marks:
            v = r.get(k)
            if v is None or not np.isfinite(v):
                continue
            kw = dict(color=c) if m == "x" else (
                dict(color=c, edgecolor="white", linewidth=.7) if filled
                else dict(facecolor="white", edgecolor=c, linewidth=1.4))
            ax.scatter(v, y, marker=m, s=46 if k == "Agente" else 38,
                       zorder=5 if k == "Agente" else 3, **kw)
    ax.set_yticks(ys)
    ax.set_yticklabels([f"{r['dataset']}, {r['budget']} modif." for r in rows],
                       fontfamily="monospace", fontsize=8)
    for y, r, nxt in zip(ys[:-1], rows[:-1], rows[1:]):
        if nxt["dataset"] != r["dataset"]:
            ax.axhline(y - .5, color=GRID, lw=.8)
    ax.set_xlabel("Tasa de éxito (SR), FastGreedy, $\\tau = 0{,}5$")
    es_axis(ax, "x")
    grid(ax, "x")
    handles = [Line2D([], [], ls="", marker=m, color=c, markersize=6,
                      markerfacecolor=(c if filled or m == "x" else "white"),
                      markeredgecolor=c, label=lab)
               for _, lab, c, m, filled in reversed(marks)]
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(.5, -.15), ncol=6,
              frameon=False, handletextpad=.3, columnspacing=1.0)
    save(fig, "vs_externos")


# ── time per episode ─────────────────────────────────────────────────────────

def fig_tiempos():
    rows = load("tiempos")
    if not rows:
        print("  skip tiempos: run paper_tables.py first")
        return
    rows = sorted(rows, key=lambda r: r["M"])
    M = np.array([r["M"] for r in rows], float)
    fig, ax = plt.subplots(figsize=(5.6, 3.5))
    # The baselines are competitors too (author, 2026-10-28). They sit on top of
    # the agent's line, so a legend replaces the end-of-line labels.
    for key, lab, c, m, filled in (("drl_ms", "DRL original", C_DRL, "^", True),
                                   ("cmh_ms", r"$\nabla$-CMH", C_CMH, "v", True),
                                   ("random_ms", "aleatoria", C_RA, "x", True),
                                   ("trivial_ms", "trivial", C_TR, "s", False),
                                   ("agent_ms", "agente", C_AG, "o", True)):
        y = np.array([r.get(key, np.nan) for r in rows], float)
        ok = np.isfinite(y)
        if not ok.any():
            continue
        kw = (dict(markeredgecolor="white") if filled and m != "x"
              else dict(markerfacecolor="white", markeredgecolor=c) if not filled else {})
        ax.plot(M[ok], y[ok], color=c, lw=1.8 if key == "agent_ms" else 1.2, marker=m,
                markersize=6 if key == "agent_ms" else 5, label=lab,
                zorder=4 if key == "agent_ms" else 3, **kw)
    # The speed-up factors are what the text quotes; with the table gone they
    # are printed next to the original agent's markers.
    for r in rows:
        f = r["drl_ms"] / r["agent_ms"]
        ax.annotate(f"{comma(f)}×", (r["M"], r["drl_ms"]), xytext=(-5, 6),
                    textcoords="offset points", ha="right", fontsize=7.3, color=C_DRL)
    for r in rows:
        ax.axvline(r["M"], color=GRID, lw=.8, zorder=0)
        ax.text(r["M"], 1.01, r["dataset"], transform=ax.get_xaxis_transform(),
                ha="center", va="bottom", fontsize=7.3, color=MUTED, fontfamily="monospace")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("Aristas del grafo, $M$")
    ax.set_ylabel("Milisegundos por episodio")
    fmt = matplotlib.ticker.FuncFormatter(
        lambda v, _: f"{v:,.0f}".replace(",", ".") if v >= 1 else comma(v, 1))
    ax.xaxis.set_major_formatter(fmt)
    ax.yaxis.set_major_formatter(fmt)
    ax.set_xlim(right=M.max() * 4)
    grid(ax, "both")
    ax.legend(loc="upper left", fontsize=7.5, frameon=False)
    save(fig, "tiempos")


# ── cost in edits ────────────────────────────────────────────────────────────

def fig_costo():
    rows = load("costo_crudo")
    if not rows:
        print("  skip costo_crudo: run raw_cost_table.py first")
        return
    # Largest n on top (author, 2026-10-23: the order by ratio read as arbitrary).
    rows = sorted(rows, key=lambda r: (r["n"], r["cell"]))
    fig, ax = plt.subplots(figsize=(5.8, 3.6))
    for y, r in enumerate(rows):
        c = r["cost"]
        ax.plot([c["Agent"], c["Trivial"]], [y, y], color="#c4c8ce", lw=1.6, zorder=1)
        ax.scatter(c["Random"], y, marker="x", s=30, color=C_RA, zorder=2)
        ax.scatter(c["Trivial"], y, marker="s", s=44, color=C_TR, edgecolor="white",
                   linewidth=.7, zorder=3)
        ax.scatter(c["Agent"], y, marker="o", s=44, color=C_AG, edgecolor="white",
                   linewidth=.7, zorder=4)
        # In the trivial's colour: in grey it read as the random baseline's factor.
        ax.annotate(f"{comma(r['ratio'])}×", (max(c.values()), y), xytext=(6, 0),
                    textcoords="offset points", va="center", fontsize=7.5, color=C_TR)
    ax.set_yticks(range(len(rows)))
    # n: nodes all three policies hide, the population of each row (the
    # appendix table that carried it was dropped, 2026-10-21).
    ax.set_yticklabels([r["cell"].replace("greedy", "FastGreedy").replace("louvain", "Louvain")
                        + f" ($n = {r['n']:.0f}$)" for r in rows], fontsize=8)
    ax.set_xscale("log")
    ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:g}"))
    ax.set_xticks([1, 2, 5, 10, 20])
    ax.set_xlabel("Modificaciones medias hasta ocultar (escala logarítmica)")
    grid(ax, "x")
    handles = [Line2D([], [], ls="", marker="o", color=C_AG, label="agente"),
               Line2D([], [], ls="", marker="s", color=C_TR, label="trivial"),
               Line2D([], [], ls="", marker="x", color=C_RA, label="aleatoria")]
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(.5, -.17), ncol=3,
              frameon=False)
    save(fig, "costo_crudo")


# ── ablations: one forest plot ───────────────────────────────────────────────

def fig_ablaciones():
    gate, feat, enc = load("abl_gate"), load("feat_drop"), load("encoder")
    rows = []          # (group, label, per-seed diffs, p)
    if gate:
        g = gate["gated-dual|single"]["all"]
        rows.append(("Arquitectura y orden", "dos cabezas con selector", g["d"], g["p"]))
        r = gate["gated-dual|remove-first"]["all"]
        # The table reports free − remove-first; here every row is
        # «variant − configuration it replaces», so the sign flips.
        rows.append(("Arquitectura y orden", "eliminar primero", [-x for x in r["d"]], r["p"]))
    if feat:
        for f in feat:
            d = [x for v in f["per_ds"].values() for x in v]
            n, _, name = f["label"].partition(". ")
            if name and not name.startswith("Jaccard"):   # a name keeps its capital
                name = name[0].lower() + name[1:]
            lab = f"sin la {n}: {name}" if name else f"sin las {f['label']}"
            rows.append(("Sin una característica", lab, d, f["p"]))
    if enc:
        for ds, epi in (("vote", "8000 ep."), ("polblogs", "2048 ep.")):
            for e, name in (("gat", "GAT"), ("gcn", "GCN")):
                c = enc.get(f"{ds}|{e}")
                if c:
                    rows.append((f"Codificador, {ds} ({epi})", f"{name} en lugar de GATv2",
                                 c["d"], c["p"]))
    if not rows:
        print("  skip ablaciones: run arch_ablation.py, feature_drop_report.py, encoder_report.py")
        return

    # Layout: group headers as their own rows.
    lay, last = [], None
    for grp, lab, d, p in rows:
        if grp != last:
            lay.append(("header", grp))
            last = grp
        lay.append(("row", (lab, d, p)))
    fig, ax = plt.subplots(figsize=(6.3, .2 * len(lay) + .9))
    y = len(lay)
    ticks, labels = [], []
    rng = np.random.default_rng(0)
    for kind, val in lay:
        y -= 1
        if kind == "header":
            ax.text(-.005, y, val, transform=ax.get_yaxis_transform(), ha="right",
                    va="center", fontsize=8.3, fontweight="bold", color=INK)
            continue
        lab, d, p = val
        d = np.asarray(d, float)
        m = d.mean()
        hw = (stats.t.ppf(.975, len(d) - 1) * d.std(ddof=1) / np.sqrt(len(d))
              if len(d) > 1 else 0)
        sig = np.isfinite(p) and p < .05
        col = (C_TR if m < 0 else C_AG) if sig else MUTED
        ax.scatter(d, y + rng.uniform(-.18, .18, len(d)), s=9, color="#b7bdc5", zorder=1,
                   linewidths=0)
        ax.plot([m - hw, m + hw], [y, y], color=col, lw=1.6, zorder=2)
        ax.scatter(m, y, s=36, marker="o", zorder=3,
                   **(dict(color=col, edgecolor="white", linewidth=.7) if sig
                      else dict(facecolor="white", edgecolor=col, linewidth=1.3)))
        ticks.append(y)
        labels.append(lab)
    ax.axvline(0, color=INK, lw=.8, zorder=0)
    ax.set_yticks(ticks)
    ax.set_yticklabels(labels, fontsize=7.8)
    ax.set_ylim(-.7, len(lay) - .3)
    ax.set_xlabel("Diferencia de HE con la configuración final\n(negativa: la variante rinde peor)")
    es_axis(ax, "x", sign=True)
    grid(ax, "x")
    handles = [Line2D([], [], ls="", marker="o", color="#b7bdc5", markersize=4,
                      label="una semilla"),
               Line2D([], [], marker="o", color=C_TR, markeredgecolor="white",
                      label="media, peor (significativa)"),
               Line2D([], [], marker="o", color=MUTED, markerfacecolor="white",
                      label="media, no significativa")]
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(.5, -.1 - 1.6 / len(lay)),
              ncol=3, frameon=False)
    save(fig, "ablaciones")


# ── top-K ────────────────────────────────────────────────────────────────────

def fig_topk():
    from analysis.tables.heuristics_tables import read_md
    vote, _ = read_md("topk_impact.md")
    pol, _ = read_md("topk_impact_amz_louvain_policy.md")
    rnd, _ = read_md("topk_impact_amz_louvain_random.md")
    if not vote:
        print("  skip topk: no topk_impact.md")
        return
    # local vs global SR: K is faithful when the two meet (author, 2026-10-29; replaced
    # the local/global agreement, which said the same thing less clearly)
    series = (("sr_global", "SR según el\ngrafo completo", C_AG, "o"),
              ("sr_local", "SR según\nel subgrafo", C_CMH, "s"),
              ("trivially_hidden", "oculto antes\nde modificar", C_TR, "^"))
    # amz: policy-chosen and random top-K nodes in separate panels (author, 2026-10-29:
    # overlaid they were too much to read)
    panels = [("(a) vote", [(vote, "-", None)])]
    if pol:
        panels.append(("(b) amz, top-$K$ de la política", [(pol, "-", None)]))
    if rnd:
        panels.append(("(c) amz, top-$K$ al azar", [(rnd, "-", None)]))
    fig, axes = plt.subplots(1, len(panels), figsize=(6.3, 2.9), sharey=True, sharex=True)
    axes = np.atleast_1d(axes)
    for ax, (title, sets) in zip(axes, panels):
        for rows, ls, _ in sets:
            if not rows:
                continue
            K = [float(r["top_k"]) for r in rows]
            for key, lab, c, m in series:
                ax.plot(K, [float(r[key]) for r in rows], ls=ls, color=c, marker=m,
                        markersize=4.5, lw=1.6 if ls == "-" else 1.2,
                        markerfacecolor=c if ls == "-" else "white")
        ax.axvline(20, color=GRID, lw=3, zorder=0)
        ax.set_xscale("log")
        ax.set_xticks([1, 5, 20, 80])
        ax.set_xlim(.8, 200)
        ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:g}"))
        ax.set_xlabel("Nodos top-$K$")
        ax.set_title(title, loc="left", fontsize=8.5)
        es_axis(ax, "y")
        grid(ax, "y")
    axes[0].set_ylabel("Fracción de nodos")
    handles = [Line2D([], [], color=c, marker=m, markersize=4.5, label=lab)
               for _, lab, c, m in series]
    fig.legend(handles=handles, loc="upper center", bbox_to_anchor=(.5, -.04), ncol=3,
               frameon=False)
    save(fig, "topk")


# ── generalist against the home specialist ───────────────────────────────────

ALG_ES = {"louvain": "Louvain", "greedy": "FastGreedy", "walktrap": "Walktrap",
          "infomap": "Infomap", "eigenvector": "autovector principal"}


def _dumbbell(name, panels, other_label):
    """General policy (circle) vs a specialist (square), one row per graph.

    panels: [(header, rows)], each row {dataset, alg, gen, other}. Inside a panel the
    rows are grouped by detection algorithm and sorted by number of nodes, shown in
    the label."""
    C_GEN, C_SPEC = C_CMH, C_AG
    order = list(ALG_ES)
    lay = []
    for head, rows in panels:
        if not rows:
            continue
        lay.append(("header", head))
        for alg in sorted({r["alg"] for r in rows}, key=order.index):
            lay.append(("sub", ALG_ES[alg]))
            lay += [("row", r) for r in sorted((r for r in rows if r["alg"] == alg),
                                                key=lambda r: N_NODES.get(r["dataset"], 0))]
    fig, ax = plt.subplots(figsize=(5.6, .22 * len(lay) + .8))
    y = len(lay)
    ticks, labels = [], []
    for kind, r in lay:
        y -= 1
        if kind != "row":
            ax.text(-.01, y, r, transform=ax.get_yaxis_transform(), ha="right", va="center",
                    fontsize=8.3 if kind == "header" else 8,
                    fontweight="bold" if kind == "header" else "normal",
                    color=INK if kind == "header" else MUTED)
            continue
        if r["other"] is not None:
            ax.plot([r["other"], r["gen"]], [y, y], color="#c4c8ce", lw=1.6, zorder=1)
            ax.scatter(r["other"], y, marker="s", s=40, color=C_SPEC, edgecolor="white",
                       linewidth=.7, zorder=3)
        ax.scatter(r["gen"], y, marker="o", s=40, color=C_GEN, edgecolor="white",
                   linewidth=.7, zorder=4)
        ticks.append(y)
        n = N_NODES.get(r["dataset"])
        mark = "*" if r.get("val") else ""
        labels.append(f"{r['dataset']}{mark} ({n:,})".replace(",", ".") if n
                      else r["dataset"] + mark)
    ax.axvline(0, color=INK, lw=.8, zorder=0)
    ax.set_yticks(ticks)
    ax.set_yticklabels(labels, fontsize=8)
    ax.set_ylim(-.7, len(lay) - .3)
    ax.set_xlabel("Ganancia de HE sobre la baseline en ese grafo")
    es_axis(ax, "x", sign=True)
    grid(ax, "x")
    handles = [Line2D([], [], ls="", marker="o", color=C_GEN, label="política general"),
               Line2D([], [], ls="", marker="s", color=C_SPEC, label=other_label)]
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(.5, -.12 - .8 / len(lay)),
              ncol=2, frameon=False)
    save(fig, name)


def fig_gen_vs_home():
    rows = load("gen_vs_home")
    if not rows:
        print("  skip gen_vs_home: run paper_tables.py first")
        return
    rows = [dict(r, other=r["home"]) for r in rows]
    _dumbbell("gen_vs_home",
              [("En el pool de la general", [r for r in rows if r["in_pool"]]),
               ("Fuera del pool", [r for r in rows if not r["in_pool"]])],
              "especialista entrenado\nen el grafo")


# ── detectors no policy was trained on ───────────────────────────────────────

def fig_heldout_det():
    rows = load("heldout_det")
    if not rows:
        print("  skip heldout_det: run heldout_detector_report.py first")
        return
    rows = [dict(r, val=r["dataset"] == "p2p") for r in rows]   # general policy's validation graph
    _dumbbell("heldout_det",
              [("Especialista del grafo", [r for r in rows if r["panel"] == "home"]),
               ("Especialistas de vote",
                [r for r in rows if r["panel"] == "vote"])],
              "especialista entrenado\ncon Louvain")


FIGS = {"vs_externos": fig_vs_externos, "tiempos": fig_tiempos, "costo": fig_costo,
        "ablaciones": fig_ablaciones, "topk": fig_topk, "gen_vs_home": fig_gen_vs_home,
        "heldout_det": fig_heldout_det}


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--only", nargs="+", choices=list(FIGS))
    args = p.parse_args()
    for name in args.only or FIGS:
        FIGS[name]()


if __name__ == "__main__":
    main()
