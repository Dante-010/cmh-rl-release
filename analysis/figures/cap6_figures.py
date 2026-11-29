"""
Chapter 6 figures — the plots that sit beside its densest tables.

Data-only, and it writes NO table: every number is pulled through the same
functions that generate (or, for the hand-typed ones, reproduce) the table the
figure illustrates, so a figure cannot disagree with its table.

    fig                              table it replaced         data source
    principal_sr_he.pdf              tab:principal             paper_tables.principal_blocks + paired_tests
    grilla_lineas.pdf                (agent − trivial)         paper_tables.grilla_score
    grilla_sr.pdf                    tab:grilla, tab:grilla-grafos, tab:supp-sr   paper_tables.grilla_score
    transfer_det_heatmap.pdf         tab:transfer-detector     paper_tables.transfer_det_grid
    transfer_dataset_scatter.pdf     tab:transfer-dataset      transfer_report.build_rows
    gen_vs_spec.pdf                  tab:gen-vs-spec           transfer_report.doubly_neutral_cells

Since 2026-10-21 none of those tables is in the thesis (a table stays only where it
shows something the plot does not); their generators still write them as the record.

Partial-information (sec:partial-info) no longer has a figure here: its reduced
scope (2026-09-18, one question, one small table) is served directly by
`analysis/reports/partial_info_report.py` → `tables/partial_info.tex`. The old 8-cell,
5-column heatmap (`fig:partial-seis`) was retired with the wider probe it
illustrated; see PROGRESS.md and the thesis's Trabajo Futuro section.

Every label is Spanish (UBA rule), with decimal commas on numeric axes only —
never on a categorical axis (the `reward_comparison_rb` defect).

    python analysis/figures/cap6_figures.py
    python analysis/figures/cap6_figures.py --only grilla transfer_dataset
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import argparse
import json
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm
from matplotlib.ticker import FuncFormatter

ROOT = Path(__file__).resolve().parents[2]

import analysis.tables.paper_tables as pt                                  # noqa: E402
import analysis.reports.transfer_report as tr                               # noqa: E402

FIG_DIR = ROOT / "latex" / "figures"
OUT_MD = ROOT / "outputs" / "analysis" / "cap6_figures.md"

plt.rcParams.update({
    "font.size": 9, "axes.titlesize": 9.5, "axes.labelsize": 9,
    "legend.fontsize": 8, "figure.dpi": 150, "savefig.bbox": "tight",
    "axes.spines.top": False, "axes.spines.right": False,
})

# One identity and colour per method across every Chapter 5 figure
STYLE = {
    "Agent":   dict(label="Agente",    color="#1B4F8A", marker="o"),
    # "#9CA3AF" was too light against the grid on paper (2026-09-17).
    "Random":  dict(label="Aleatoria", color="#6b7480", marker="x"),
    "Trivial": dict(label="Trivial",   color="#B45309", marker="s"),
    "external-drl-agent":      dict(label="DRL original",    color="#8E44AD", marker="^"),
    "external-nabla-cmh":      dict(label=r"$\nabla$-CMH",   color="#059669", marker="v"),
    # Hollow wherever it is drawn: same hue as ∇-CMH, the variant of the same method.
    "external-nabla-cmh-proj": dict(label=r"$\nabla$-proy.", color="#059669", marker="D"),
}
INK, MUTED, GRID = "#1f2328", "#6b7280", "#e5e7eb"
# Diverging: Trivial's brown (the baseline wins / retention lost) through a
# neutral grey to the agent's blue (the agent gains / retention kept).
DIVERGING = LinearSegmentedColormap.from_list(
    "cap6_div", ["#8a3f06", "#B45309", "#e9c9a8", "#f2f2f0", "#b3c7de", "#1B4F8A", "#0f2f55"])

DET_ES = {"greedy": "FastGreedy", "louvain": "Louvain", "walktrap": "Walktrap",
          "slpa": "SLPA", "demon": "DEMON"}
# N after the 2026-09-08 largest-connected-component correction (docs/PROJECT.md).
N_NODES = {"kar": 34, "polb": 105, "words": 112, "football": 115, "celegans": 297,
           "vote": 889, "email": 986, "polblogs": 1222, "fb-ego": 4039,
           "ca-grqc": 4158, "pow": 4941, "p2p": 6299, "fb-75": 6370}


def es(v, nd=2, sign=False):
    """0.056 → '0,06' / '+0,06'."""
    if abs(v) < 0.5 * 10 ** -nd:          # no "−0,00" / "+0,0"
        return f"{0:.{nd}f}".replace(".", ",")
    t = f"{v:+.{nd}f}" if sign else f"{v:.{nd}f}"
    return t.replace(".", ",").replace("-", "−")


def esm(v, nd=2, sign=False):
    """Same, for inside $...$: mathtext spaces a bare ',' as punctuation."""
    return es(v, nd, sign).replace(",", "{,}").replace("\u2212", "-")


def es_axis(ax, axis="both", nd=2, sign=False):
    fmt = FuncFormatter(lambda v, _: es(0.0 if abs(v) < 1e-12 else v, nd, sign))
    if axis in ("both", "x"):
        ax.xaxis.set_major_formatter(fmt)
    if axis in ("both", "y"):
        ax.yaxis.set_major_formatter(fmt)


def grid(ax, axis="both"):
    ax.grid(axis=axis, color=GRID, lw=.7)
    ax.set_axisbelow(True)


def save(fig, name, md):
    from analysis.figlang import maybe_english
    en = maybe_english(fig, name)
    if en is not None:                      # CMH_LANG=en: English copy only, Spanish untouched
        fig.savefig(en, bbox_inches="tight"); plt.close(fig); print(f"→ {en.relative_to(ROOT)}")
        return
    p = FIG_DIR / f"{name}.pdf"
    fig.savefig(p, bbox_inches="tight")
    fig.savefig(ROOT / "outputs" / "analysis" / f"{name}.png", dpi=160, bbox_inches="tight")
    plt.close(fig)
    md.append(f"\n→ `{p.relative_to(ROOT)}`\n")
    print(f"  → {p.relative_to(ROOT)}")


# ── 1. tab:principal — agente contra trivial, bloque por bloque ─────────────

def fig_principal(rows, md, tau=0.5, beta=1.0):
    """Dot plot, one row per block: the agent and the trivial baseline, in SR
    under β = 1 (left) and in HE without a budget (right). Policies trained on
    the graph above, transferred ones below, as in the table's two panels.

    The segment joining the two dots is dark where the paired test
    (`paired_tests.py`, Holm) finds a difference and light where it does not,
    so the reader sees at once which gaps are noise. It replaces a quadrant
    scatter of margins that used HE under β = 1 (2026-10-16).
    """
    from analysis.reports import paired_tests
    res = paired_tests.compute(rows, tau, beta)
    sig = {(r["block"], fam): r["p_holm"] < 0.05 for fam in ("sr", "he_none")
           for r in res[fam]}
    blocks = pt.principal_blocks(rows, tau, beta)
    items = []
    for ds, alg, home, lines, _ in blocks:
        v = {m: sr for m, sr, *_ in lines}
        nmi = {m: x for m, _, _, x, *_ in lines}
        he0 = pt.he_unbounded(rows, ds, alg, tau)
        items.append(dict(ds=ds, alg=alg, home=home, key=f"{ds}/{alg}",
                          sr=(v["Agent"], v["Trivial"]),
                          he=(he0.get("Agent"), he0.get("Trivial")),
                          rnd={"sr": v.get("Random"), "he": he0.get("Random")},
                          nmi=nmi))
    if not items:
        print("  skip principal: no blocks"); return
    home = [i for i in items if i["home"]]
    away = [i for i in items if not i["home"]]

    def layout(field):
        """Row positions: each group sorted by the LOWER of the two values in
        `field`, increasing from the top (author, 2026-10-20). Both panels use
        the order of panel (a), SR, so a row is the same block across the
        figure (author, 2026-10-21); blocks without a value go last."""
        def k(it):
            v = it[field]
            return (1, 0.0) if None in v else (0, min(v))
        y, pos = {}, 0.0
        for grp in (sorted(home, key=k), sorted(away, key=k)):
            for it in grp:
                y[it["key"]] = pos
                pos += 1.0
            pos += 1.0                      # gap between the two panels
        return y

    ymax = len(items)
    ca, ct = STYLE["Agent"]["color"], STYLE["Trivial"]["color"]
    cr = STYLE["Random"]["color"]
    fig, axes = plt.subplots(1, 3, figsize=(11.0, 0.30 * (len(items) + 1) + 1.3), sharey=True,
                             gridspec_kw=dict(width_ratios=(1, 1, .8)))
    y = layout("sr")
    for ax, field, fam, title in ((axes[0], "sr", "sr", r"(a) SR con presupuesto, $\beta = 1$"),
                                  (axes[1], "he", "he_none", "(b) HE con presupuesto no acotado")):
        for it in items:
            yy = y[it["key"]]
            a_, t_ = it[field]
            if a_ is None or t_ is None:
                ax.text(.02, yy, "n/d", transform=ax.get_yaxis_transform(),
                        va="center", fontsize=7.5, color=MUTED)
                continue
            r_ = it["rnd"][field]
            if r_ is not None:
                ax.scatter(r_, yy, marker="x", s=26, color=cr, zorder=3, linewidth=1.1)
            strong = sig.get((it["key"], fam), False)
            ax.plot([t_, a_], [yy, yy], color=INK if strong else "#c4c8ce",
                    lw=1.8 if strong else 1.2, zorder=2, solid_capstyle="round")
            ax.scatter(t_, yy, marker="s", s=52, color=ct, zorder=3,
                       edgecolor="white", linewidth=.8)
            ax.scatter(a_, yy, marker="o", s=40, color=ca, zorder=4,
                       edgecolor="white", linewidth=.8)
        ax.set_title(title, loc="left")
        grid(ax, "x")
        es_axis(ax, "x", nd=1)
        ax.set_xlim(-0.02, 1.02)
        ax.axhline(len(home), color=GRID, lw=.8)
        ax.tick_params(axis="y", length=0)
        ax.text(1.0, -.55, "entrenadas en el grafo", transform=ax.get_yaxis_transform(),
                ha="right", va="bottom", fontsize=7.5, color=MUTED)
        ax.text(1.0, len(home) + .45, "transferidas", transform=ax.get_yaxis_transform(),
                ha="right", va="bottom", fontsize=7.5, color=MUTED)
    # (c) NMI of the agent and the two baselines. The previous methods were here
    # too, but only in four blocks; they are compared in sec:replicacion
    # (author, 2026-10-23).
    ax = axes[2]
    for it in items:
        yy = y[it["key"]]
        it["nmi"] = {m: x for m, x in it["nmi"].items() if m in ("Agent", "Trivial", "Random")}
        vals = [x for x in it["nmi"].values() if x is not None and np.isfinite(x)]
        if not vals:
            continue
        ax.plot([min(vals), max(vals)], [yy, yy], color="#c4c8ce", lw=1.0, zorder=1)
        for m, x in it["nmi"].items():
            if x is None or not np.isfinite(x):
                continue
            st = STYLE[m]
            hollow = m == "external-nabla-cmh-proj"
            if m == "Random":
                ax.scatter(x, yy, marker="x", s=26, color=st["color"], linewidth=1.1, zorder=3)
                continue
            ax.scatter(x, yy, marker=st["marker"], s=30,
                       color=st["color"] if not hollow else "white",
                       edgecolor=st["color"] if hollow else "white",
                       linewidth=1.1 if hollow else .6, zorder=4 if m == "Agent" else 3)
    ax.set_title(r"(c) NMI con presupuesto, $\beta = 1$", loc="left")
    grid(ax, "x")
    es_axis(ax, "x", nd=1)
    ax.axhline(len(home), color=GRID, lw=.8)
    ax.tick_params(axis="y", length=0)
    axes[0].set_yticks([y[i["key"]] for i in items],
                       [f"{i['ds']}/{DET_ES.get(i['alg'], i['alg'])}" for i in items])
    axes[0].set_ylim(ymax + .7, -.7)
    from matplotlib.lines import Line2D
    handles = [Line2D([], [], marker="o", ls="", color=ca, label="agente"),
               Line2D([], [], marker="s", ls="", color=ct, label="trivial"),
               Line2D([], [], marker="x", ls="", color=cr, label="aleatoria"),
               Line2D([], [], color=INK, lw=1.8, label="diferencia significativa"),
               Line2D([], [], color="#c4c8ce", lw=1.2, label="no significativa")]
    fig.legend(handles=handles, loc="lower center", ncol=5, frameon=False,
               bbox_to_anchor=(.5, -.02), columnspacing=1.0, handletextpad=.3)
    fig.tight_layout(rect=(0, .08, 1, 1))

    md += [f"## principal_sr_he (τ={tau}, SR con β={beta}, HE sin presupuesto)", "",
           "| bloque | origen | SR ag | SR triv | sig | HE ag | HE triv | sig |",
           "|---|---|---|---|---|---|---|---|"]
    for it in items:
        f = lambda v: "n/d" if v is None else f"{v:.3f}"
        md.append(f"| {it['key']} | {'propio' if it['home'] else 'transferido'} | "
                  f"{f(it['sr'][0])} | {f(it['sr'][1])} | {sig.get((it['key'], 'sr'), '')} | "
                  f"{f(it['he'][0])} | {f(it['he'][1])} | {sig.get((it['key'], 'he_none'), '')} |")
    save(fig, "principal_sr_he", md)


# ── 2. tab:grilla-grafos — agente menos trivial, grafo por grafo ─────────────

def fig_grilla(rows, md, datasets=("kar", "words", "vote", "pow"), alg="greedy"):
    """Heatmap, graphs × (β, τ), of agent − trivial SR. It replaces a line plot
    of the 4-graph average, where kar's −0,30 alone decided the sign of most
    cells (§15.2 of TODO_IN_MAIN_PC)."""
    taus, betas = pt.GRILLA_TAUS, pt.GRILLA_BETAS
    cols = [(b, t) for b in betas for t in taus]
    D = np.full((len(datasets), len(cols)), np.nan)
    for i, ds in enumerate(datasets):
        for j, (b, t) in enumerate(cols):
            a_ = pt.grilla_score(rows, [ds], alg, t, b, "Agent")
            t_ = pt.grilla_score(rows, [ds], alg, t, b, "Trivial")
            D[i, j] = a_ - t_
    if not np.isfinite(D).any():
        print("  skip grilla: no cells"); return
    lim = float(np.nanmax(np.abs(D)))
    fig, ax = plt.subplots(figsize=(8.6, 2.9))
    im = ax.imshow(D, cmap=DIVERGING, norm=TwoSlopeNorm(0.0, -lim, lim), aspect="auto")
    for i in range(D.shape[0]):
        for j in range(D.shape[1]):
            v = D[i, j]
            if not np.isfinite(v):
                continue
            ax.text(j, i, es(v, 2, sign=True), ha="center", va="center", fontsize=8,
                    color="white" if abs(v) > .55 * lim else INK)
    home = {ds for ds in datasets
            if any(r["model"].startswith(f"{ds}-{alg}-seed_") for r in rows)}
    ax.set_yticks(range(len(datasets)),
                  [ds + ("" if ds in home else r"$^{\dagger}$") for ds in datasets])
    ax.set_xticks(range(len(cols)), [f"$\\tau = {esm(t, 1)}$" for _, t in cols], fontsize=7.5)
    for k, b in enumerate(betas):
        ax.text(k * len(taus) + (len(taus) - 1) / 2, -0.75, f"$\\beta = {esm(b, 1)}$",
                ha="center", va="bottom", fontsize=9)
        if k:
            ax.axvline(k * len(taus) - .5, color="white", lw=3)
    ax.tick_params(length=0)
    for sp in ax.spines.values():
        sp.set_visible(False)
    cb = fig.colorbar(im, ax=ax, fraction=.03, pad=.02)
    cb.set_label("SR agente $-$ SR trivial", fontsize=8)
    cb.ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: es(v, 1, sign=True)))
    fig.tight_layout()

    md += [f"\n## grilla_lineas → heatmap ({alg})", "",
           "| grafo | " + " | ".join(f"β={b} τ={t}" for b, t in cols) + " |",
           "|---|" + "---|" * len(cols)]
    for i, ds in enumerate(datasets):
        md.append(f"| {ds} | " + " | ".join(f"{v:+.3f}" for v in D[i]) + " |")
    save(fig, "grilla_lineas", md)


# ── 2a. tab:grilla, tab:grilla-grafos, tab:supp-sr — la grilla entera ────────

def fig_grilla_sr(rows, md, datasets=("kar", "words", "vote", "pow"), alg="greedy"):
    """Small multiples, one panel per (τ, graph): SR of every method against the
    budget, β = 0,5, 1 and 2. The unbounded run is left out (author, 2026-10-28): with no
    cap almost every node is hidden, so it says nothing. It replaces the
    three appendix tables of the grid (author, 2026-10-21); `grilla_score` is the
    function those tables used, one graph at a time."""
    taus, betas = pt.GRILLA_TAUS, pt.GRILLA_BETAS
    xs = list(range(len(betas)))
    methods = pt.GRILLA_COLS
    fig, axes = plt.subplots(len(taus), len(datasets), figsize=(9.2, 6.6),
                             sharex=True, sharey=True)
    md += [f"\n## grilla_sr ({alg})", "",
           "| grafo | τ | β | " + " | ".join(methods) + " |",
           "|---|---|---|" + "---|" * len(methods)]
    found = False
    for i, tau in enumerate(taus):
        for j, ds in enumerate(datasets):
            ax = axes[i, j]
            for m in methods:
                ys = [pt.grilla_score(rows, [ds], alg, tau, b, m) for b in betas]
                st = STYLE[m]
                hollow = m == "external-nabla-cmh-proj"
                kw = dict(color=st["color"], marker=st["marker"],
                          markersize=4.5 if m != "Agent" else 5,
                          markerfacecolor="white" if hollow else st["color"],
                          lw=1.6 if m == "Agent" else 1.0,
                          zorder=4 if m == "Agent" else 3)
                if np.isfinite(ys).any():
                    found = True
                    ax.plot(xs, ys, **kw)
                for b, v in zip(betas, ys):
                    if np.isfinite(v):
                        md.append(f"| {ds} | {tau} | {b} | {m} | {v:.3f} |")
            grid(ax, "y")
            if i == 0:
                ax.set_title(ds, loc="center")
            if j == 0:
                ax.set_ylabel(f"$\\tau = {esm(tau, 1)}$\nSR")
    if not found:
        plt.close(fig); print("  skip grilla_sr: no cells"); return
    for ax in axes[-1]:
        ax.set_xticks(xs, [es(b, 1) for b in betas])
        ax.set_xlabel(r"$\beta$")
    es_axis(axes[0, 0], "y", nd=1)
    from matplotlib.lines import Line2D
    handles = [Line2D([], [], color=STYLE[m]["color"], marker=STYLE[m]["marker"],
                      markerfacecolor="white" if m.endswith("proj") else STYLE[m]["color"],
                      lw=1.6 if m == "Agent" else 1.0, label=STYLE[m]["label"])
               for m in methods]
    fig.legend(handles=handles, loc="lower center", ncol=len(methods), frameon=False,
               bbox_to_anchor=(.5, -.01))
    fig.tight_layout(rect=(0, .04, 1, 1))
    save(fig, "grilla_sr", md)


# ── 2b. de dónde sale la diferencia de HE: la curva de ocultamiento ─────────

def fig_curva_ocultamiento(md, cellset=(("vote", "greedy"), ("polblogs", "louvain")), tau=0.5):
    """H(b), the share of nodes hidden with at most b·deg(u) edits (HE is its
    area), for the agent and both baselines on the `tab:costo-crudo` runs.

    It shows WHERE the HE gap of sec:res-principal comes from: small per-node
    budgets. Near b = 1 the trivial catches up and on vote/greedy passes the
    agent, which is the same fact as "the trivial is strong when the budget is
    loose". Curves are averaged over the cell's seeds on the same node pool."""
    from analysis.reports.signature_check import cells
    by = defaultdict(list)
    for _, env, d in cells(tau):
        by[(env["dataset"], env["detection_alg"])].append(d)
    b = np.linspace(0, 1, 201)

    def curve(ds, pol):
        hs = []
        for d in ds:
            deg = np.maximum(np.asarray(d["degree"], float), 1.0)
            c = np.asarray(d[pol]["cost"], float)
            hid = np.asarray(d[pol]["hidden"], bool)
            w = np.asarray(d.get("weight") or np.ones(len(deg)), float)
            w = w / w.sum()
            rel = np.where(hid, c / deg, np.inf)
            hs.append([(w * (rel <= x)).sum() for x in b])
        return np.mean(hs, axis=0)

    cellset = [c for c in cellset if c in by]
    if not cellset:
        print("  skip curva_ocultamiento: no cost_to_hide runs"); return
    fig, axes = plt.subplots(1, len(cellset), figsize=(4.3 * len(cellset), 3.0), sharey=True)
    axes = np.atleast_1d(axes)
    md += [f"\n## curva_ocultamiento (τ={tau})", "",
           "| celda | semillas | HE ag | HE triv | H(1) ag | H(1) triv | último b con agente ≥ trivial |",
           "|---|---|---|---|---|---|---|"]
    for ax, key in zip(axes, cellset):
        H = {p: curve(by[key], p) for p in ("Agent", "Trivial", "Random")}
        for p in ("Random", "Trivial", "Agent"):
            st = STYLE[p]
            ax.plot(b, H[p], color=st["color"], lw=2 if p == "Agent" else 1.6,
                    ls=":" if p == "Random" else "-", label=st["label"])
        ax.fill_between(b, H["Trivial"], H["Agent"], where=H["Agent"] >= H["Trivial"],
                        color=STYLE["Agent"]["color"], alpha=.10, lw=0)
        ax.set_title(f"{key[0]}/{DET_ES.get(key[1], key[1])}", loc="left")
        ax.set_xlabel(r"presupuesto por nodo, $b$ (fracción de $\deg(u)$)")
        ax.set_xlim(0, 1); ax.set_ylim(0, 1.02)
        grid(ax); es_axis(ax, nd=1)
        ge = b[H["Agent"] >= H["Trivial"] - 1e-12]
        md.append(f"| {key[0]}/{key[1]} | {len(by[key])} | {np.trapezoid(H['Agent'], b):.3f} | "
                  f"{np.trapezoid(H['Trivial'], b):.3f} | {H['Agent'][-1]:.3f} | "
                  f"{H['Trivial'][-1]:.3f} | {ge.max():.2f} |")
        cross = b[(H["Agent"] < H["Trivial"]) & (b > .2)]
        md.append(f"|  | cruce (agente < trivial, b > 0,2) desde b = "
                  f"{cross.min() if cross.size else float('nan'):.3f} | | | | | |")
    axes[0].set_ylabel(r"nodos ocultos, $H(b)$")
    h, l = axes[0].get_legend_handles_labels()
    fig.legend(h[::-1], l[::-1], loc="lower center", ncol=3, frameon=False, bbox_to_anchor=(.5, -.06))
    fig.tight_layout(rect=(0, .06, 1, 1))
    save(fig, "curva_ocultamiento", md)


# ── 3. tab:transfer-detector — heatmap de ganancia ───────────────────────────

def fig_transfer_det(rows, md, datasets=("vote", "polb", "football"), tau=0.5):
    """Colour = gain over the destination baseline, NOT retention.

    Retention divides by the in-domain gain, and on the Louvain row that
    denominator is +0.018 ± 0.023 — the thesis's own rule says a retention
    over a home gain not separated from zero is not readable. The gain is.

    One panel per source graph (2026-10-21: the figure replaces
    tab:transfer-detector in the body, which covers the three graphs).
    """
    grids = []
    for ds in datasets:
        g, algs = pt.transfer_det_grid(rows, ds, tau)
        if g:
            grids.append((ds, g, algs))
    if not grids:
        print("  skip transfer_det: no crossed cells"); return
    lim = max(.06, max(abs(m) for _, g, _ in grids for m, _, _ in g.values()))
    fig, axes = plt.subplots(1, len(grids), figsize=(2.25 * len(grids) + .9, 2.5),
                             gridspec_kw=dict(wspace=.12))
    axes = np.atleast_1d(axes)
    md += [f"\n## transfer_det_heatmap (τ={tau}, β no acotado)", "",
           "| grafo | entrena | evalúa | ganancia | sd | n |", "|---|---|---|---|---|---|"]
    for k, (ax, (ds, g, algs)) in enumerate(zip(axes, grids)):
        trains = [a for a in algs if any(x[0] == a for x in g)]
        tests = [a for a in algs if any(x[1] == a for x in g)]
        M = np.full((len(trains), len(tests)), np.nan)
        for (a, b), (m, _, _) in g.items():
            M[trains.index(a), tests.index(b)] = m
        im = ax.imshow(np.ma.masked_invalid(M), cmap=DIVERGING,
                       norm=TwoSlopeNorm(0, -lim, lim), aspect="auto")
        for i, a in enumerate(trains):
            for j, b in enumerate(tests):
                if (a, b) not in g:
                    continue
                m = g[(a, b)][0]
                ax.text(j, i, es(m, 2, True), ha="center", va="center", fontsize=8,
                        color="white" if abs(m) > .6 * lim else INK,
                        fontweight="bold" if a == b else "normal")
                if a == b:
                    ax.add_patch(plt.Rectangle((j - .5, i - .5), 1, 1, fill=False,
                                               ec=INK, lw=1.6))
        ax.set_xticks(range(len(tests)), [DET_ES[b] + ("*" if b not in trains else "")
                                          for b in tests], fontsize=7.5,
                      rotation=25, ha="right", rotation_mode="anchor")
        ax.set_yticks(range(len(trains)), [DET_ES[a] for a in trains] if k == 0 else [])
        ax.set_title(ds, fontfamily="monospace", loc="left")
        ax.tick_params(length=0)
        for s_ in ax.spines.values():
            s_.set_visible(False)
        md += [f"| {ds} | {a} | {b} | {m:+.3f} | {sd:.3f} | {n} |"
               for (a, b), (m, sd, n) in sorted(g.items())]
    axes[0].set_ylabel("entrenada con")
    fig.supxlabel("evaluada con (* ninguna política se entrenó con él)", fontsize=8.5, y=-.14)
    cb = fig.colorbar(im, ax=list(axes), shrink=.9, pad=.02)
    cb.set_label("ganancia de HE sobre la baseline", fontsize=8)
    cb.ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: es(v, 2, True)))
    cb.outline.set_visible(False)
    save(fig, "transfer_det_heatmap", md)


# ── 4. tab:transfer-dataset — ganancia contra fuerza de la baseline ─────────

def fig_transfer_dataset(md, origin="vote", tau=0.5):
    from scipy.stats import spearmanr
    rows = tr.build_rows(tau=tau, beta="none", variants=("single",))
    # REAL destinations only. The LFR sweeps (sec:transfer-dataset) answer a
    # different question -- they move size and structure one at a time, by
    # construction -- and pooling them here changes the population the two rank
    # correlations are computed over, which is what this figure reports.
    sub = [r for r in rows if r["train_dataset"] == origin and r["test_alg"] == r["train_alg"]
           and not r["test_dataset"].startswith("lfr-")
           and r["test_dataset"] not in tr.TRANSFER_DATASET_EXCLUDED]
    by = defaultdict(list)
    for r in sub:
        by[r["test_dataset"]].append(r)
    if len(by) < 3:
        print("  skip transfer_dataset: too few destinations"); return
    D = []
    for ds, rs in by.items():
        lifts = [r["lift"] for r in rs]
        D.append(dict(ds=ds, floor=float(np.mean([r["floor"] for r in rs])),
                      gain=float(np.mean(lifts)),
                      sd=float(np.std(lifts, ddof=1)) if len(lifts) > 1 else 0.0,
                      n=len(lifts), N=N_NODES.get(ds, np.nan),
                      triv=sum(r["floor_which"] == "Trivial" for r in rs) / len(rs)))
    dest = [d for d in D if d["ds"] != origin]
    rho, p = spearmanr([d["floor"] for d in dest], [d["gain"] for d in dest])
    rho_n, p_n = spearmanr([d["N"] for d in dest], [d["gain"] for d in dest])

    fig, ax = plt.subplots(figsize=(6.6, 4.1))
    cmap = LinearSegmentedColormap.from_list("n", ["#8fa9c6", "#1B4F8A", "#0b2340"])
    logN = np.log10([d["N"] for d in D])
    norm = plt.Normalize(logN.min(), logN.max())
    ax.axhline(0, color=INK, lw=.8)
    for d, ln in zip(D, logN):
        home = d["ds"] == origin
        ax.errorbar(d["floor"], d["gain"], yerr=d["sd"] if d["n"] > 1 else None,
                    fmt="none", ecolor="#8c96a3", elinewidth=1.1, capsize=2, zorder=2)
        ax.scatter(d["floor"], d["gain"], s=90 if home else 46, zorder=3,
                   marker="*" if home else "o", color=cmap(norm(ln)),
                   edgecolor="white", linewidths=.8)
        name = d["ds"] + (" (origen)" if home else "") + ("" if d["n"] > 1 else "  [1 política]")
        ax.annotate(name, (d["floor"], d["gain"]),
                    xytext=DS_OFFSET.get(d["ds"], (6, 3)), textcoords="offset points",
                    fontsize=7.3, color=INK)
    sm = plt.cm.ScalarMappable(cmap=cmap, norm=norm)
    cb = fig.colorbar(sm, ax=ax, pad=.02, shrink=.9)
    ticks = [2, 3, np.log10(5000)]
    cb.set_ticks([t for t in ticks if norm.vmin - 1e-9 <= t <= norm.vmax + 1e-9] or [norm.vmin, norm.vmax])
    cb.ax.yaxis.set_major_formatter(FuncFormatter(
        lambda v, _: f"{10 ** v:,.0f}".replace(",", ".")))   # 1.000, as in the text
    cb.set_label("nodos del destino (escala log.)")
    cb.outline.set_visible(False)
    ax.set_xlabel("HE de la baseline en el destino (la mayor entre aleatoria y trivial)")
    ax.set_ylabel("ganancia de HE sobre esa baseline")
    ax.text(.99, .98,
            "barras: desvío entre semillas",   # ρ_s and p are quoted in the text
            transform=ax.transAxes, ha="right", va="top", fontsize=7.5, color=MUTED)
    es_axis(ax, "x", nd=1)
    es_axis(ax, "y", nd=2, sign=True)
    grid(ax)
    fig.tight_layout()

    md += [f"\n## transfer_dataset_scatter (origen {origin}, τ={tau}, β no acotado)", "",
           f"ρ_s(baseline, ganancia) = {rho:+.3f} (p={p:.3f}); "
           f"ρ_s(N, ganancia) = {rho_n:+.3f} (p={p_n:.3f}); {len(dest)} destinos", "",
           "| destino | N | baseline | ganancia | sd | n | fracción trivial = baseline |",
           "|---|---|---|---|---|---|---|"]
    md += [f"| {d['ds']} | {d['N']} | {d['floor']:.3f} | {d['gain']:+.3f} | {d['sd']:.3f} "
           f"| {d['n']} | {d['triv']:.2f} |" for d in sorted(D, key=lambda d: -d["gain"])]
    save(fig, "transfer_dataset_scatter", md)


DS_OFFSET = {"fb-ego": (-8, -13), "p2p": (-22, 6), "words": (-12, -12), "vote": (7, 2), "celegans": (6, 4),
             "polb": (6, -9), "pow": (-20, -12), "kar": (6, -3), "ca-grqc": (6, 3),
             "email": (6, -3), "polblogs": (6, 4), "football": (6, -3)}


# ── 5. tab:partial-seis — retención por celda ────────────────────────────────

# Ordered by how realistic the scenario is, not by how much it removes. The two
# leftmost are the ones an attacker actually faces: the detector belongs to the
# defender, so NOT having it is the normal case, while the graph can often be
# downloaded. The last two are hypothetical and are marked as such in the
# caption: a detector that answers for free, and no stopping decision at all.
# ── 6. tab:gen-vs-spec — las dos familias, destino por destino ───────────────

def fig_gen_vs_spec(md, tau=0.5):
    rows = tr.build_rows(tau=tau, beta="none", variants=("single",))
    cells = tr.doubly_neutral_cells(rows)
    if not cells:
        print("  skip gen_vs_spec: no doubly-neutral cells"); return
    for c in cells:
        c["dg"], c["ds_"] = float(np.mean(c["gen"])), float(np.mean(c["spec"]))
        c["delta"] = c["dg"] - c["ds_"]
    cells.sort(key=lambda c: c["delta"])
    C_GEN, C_SPEC = "#1B4F8A", "#7c8fa6"

    fig, ax = plt.subplots(figsize=(6.4, 0.5 * len(cells) + 1.4))
    ax.axvline(0, color=INK, lw=.8)
    rng = np.random.default_rng(0)
    for i, c in enumerate(cells):
        ax.plot([c["dg"], c["ds_"]], [i, i], color="#aab3bd", lw=3, zorder=1,
                solid_capstyle="round")
        # Every individual policy, so "(1)" and "(11)" are visible as such.
        for vals, col, dy in ((c["spec"], C_SPEC, -.17), (c["gen"], C_GEN, .17)):
            ax.scatter(vals, i + dy + rng.uniform(-.05, .05, len(vals)), s=9,
                       color=col, alpha=.55, lw=0, zorder=2)
        ax.scatter(c["ds_"], i, s=62, marker="s", color=C_SPEC, edgecolor="white",
                   lw=.8, zorder=3, label="especialistas transferidos (media)" if i == 0 else None)
        ax.scatter(c["dg"], i, s=70, marker="o", color=C_GEN, edgecolor="white",
                   lw=.8, zorder=4, label="política general (media)" if i == 0 else None)
    xmax = max(max(c["gen"] + c["spec"]) for c in cells)
    xmin = min(min(c["gen"] + c["spec"]) for c in cells)
    for i, c in enumerate(cells):
        ax.text(1.02, i, f"$\\Delta$ = {es(c['delta'], 3, True)}", va="center", fontsize=8,
                color=INK, transform=ax.get_yaxis_transform())
    ax.set_xlim(xmin - .02, xmax + .02)
    ax.set_yticks(range(len(cells)), [
        f"{c['cell'][0]}/{DET_ES.get(c['cell'][1], c['cell'][1])}  "
        f"({len(c['gen'])} vs {len(c['spec'])})" for c in cells], fontsize=8)
    ax.set_ylim(-.6, len(cells) - .4)
    ax.tick_params(axis="y", length=0)
    ax.spines["left"].set_visible(False)
    ax.set_xlabel("ganancia de HE sobre la baseline del destino")
    es_axis(ax, "x", nd=2, sign=True)
    grid(ax, "x")
    mean_d = float(np.mean([c["delta"] for c in cells]))
    wins = sum(c["delta"] > 0 for c in cells)
    h, l = ax.get_legend_handles_labels()
    ax.legend(h[::-1], l[::-1], frameon=False, loc="lower center", bbox_to_anchor=(.5, 1.0), ncol=2)
    fig.tight_layout()

    md += [f"\n## gen_vs_spec (τ={tau}, β no acotado)", "",
           f"Δ medio {mean_d:+.3f}; la general gana {wins}/{len(cells)}", "",
           "| destino | general | especialistas | Δ |", "|---|---|---|---|"]
    md += [f"| {c['cell'][0]}/{c['cell'][1]} | {c['dg']:+.3f} ({len(c['gen'])}) "
           f"| {c['ds_']:+.3f} ({len(c['spec'])}) | {c['delta']:+.3f} |" for c in cells]
    save(fig, "gen_vs_spec", md)


FIGURES = ["principal", "grilla", "grilla_sr", "curva", "transfer_det", "transfer_dataset",
           "gen_vs_spec"]
# Every figure is in the thesis since the appendix tables they draw were dropped
# (2026-10-21).
IN_THESIS = FIGURES


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--only", nargs="+", choices=FIGURES, default=IN_THESIS)
    args = p.parse_args()

    FIG_DIR.mkdir(parents=True, exist_ok=True)
    md = ["# Figuras del capítulo 6", "",
          "Generado por `analysis/figures/cap6_figures.py`. Cada sección lista los números "
          "detrás de una figura, para cotejarlos con su tabla.", ""]
    need_rows = {"principal", "grilla", "grilla_sr", "transfer_det"} & set(args.only)
    rows = pt.summarize(pt.load_cells()) if need_rows else None
    if "principal" in args.only:
        fig_principal(rows, md)
    if "grilla" in args.only:
        fig_grilla(rows, md)
    if "grilla_sr" in args.only:
        fig_grilla_sr(rows, md)
    if "curva" in args.only:
        fig_curva_ocultamiento(md)
    if "transfer_det" in args.only:
        fig_transfer_det(rows, md)
    if "transfer_dataset" in args.only:
        fig_transfer_dataset(md)
    if "gen_vs_spec" in args.only:
        fig_gen_vs_spec(md)
    OUT_MD.write_text("\n".join(md) + "\n")
    print(f"→ {OUT_MD.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
