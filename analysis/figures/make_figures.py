"""
Figure generation for the thesis — reads ONLY results already on disk
(outputs/evaluation/gated/**, outputs/analysis/**) and writes PDFs to latex/figures/.

Each function is one figure and is independent: a missing input skips that
figure with a message instead of killing the run. Re-running is idempotent.

    python analysis/figures/make_figures.py            # all available figures
    python analysis/figures/make_figures.py --only hardness
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import argparse, collections, json, os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
FIGS = ROOT / "latex" / "figures"
TEST = ROOT / "outputs" / "evaluation" / "gated"
OUT  = ROOT / "outputs" / "analysis"
FIGS.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.size": 9, "axes.titlesize": 10, "axes.labelsize": 9,
    "legend.fontsize": 8, "figure.dpi": 150, "savefig.bbox": "tight",
})
# The random baseline was "#999999", too light to separate from the grid on a
# printed page (the author flagged it 2026-09-17). Darkened; agent and trivial
# keep their hues so no figure changes meaning.
C_AGENT, C_RAND, C_TRIV = "#1f5fa9", "#6b7480", "#c2472a"


def _save(fig, name):
    from analysis.figlang import maybe_english
    en = maybe_english(fig, name)
    if en is not None:                      # CMH_LANG=en: English copy only, Spanish untouched
        fig.savefig(en, bbox_inches="tight"); plt.close(fig); print(f"→ {en.relative_to(ROOT)}")
        return
    p = FIGS / f"{name}.pdf"
    # bbox_inches="tight" is not cosmetic here: several figures place a
    # suptitle above the axes (y > 1), and without it the title is CLIPPED in
    # the PDF -- which is what shipped in side_effects_objectives.pdf.
    fig.savefig(p, bbox_inches="tight")
    plt.close(fig)
    print(f"  → {p.relative_to(ROOT)}")


def _es_ticks(ax, axis="both", nd=2):
    """Spanish decimal comma on the tick labels.

    UBA does not accept English in a thesis figure, and "0.8" is English
    notation -- the same rule the ES{} label dict enforces for words, applied to
    numbers. `analysis/tables/paper_tables.py` already does this for the figures it
    draws; this is the shared-figure half.
    """
    from matplotlib.ticker import FuncFormatter

    def _f(v, _):
        t = f"{v:.{nd}f}"
        # Strip trailing zeros ONLY when there is a decimal point to strip them
        # after: "100" with nd=0 would otherwise rstrip("0") down to "1".
        if "." in t:
            t = t.rstrip("0").rstrip(".")
        return (t or "0").replace(".", ",")

    fmt = FuncFormatter(_f)
    if axis in ("both", "x"):
        ax.xaxis.set_major_formatter(fmt)
    if axis in ("both", "y"):
        ax.yaxis.set_major_formatter(fmt)


def _cost_json(model, ds, alg, tau="0.5"):
    p = TEST / model / ds / alg / "cost" / f"tau_{tau}" / "cost_to_hide.json"
    return json.loads(p.read_text()) if p.exists() else None


# ── 1. hardness: what makes a node hard ──────────────────────────────────────
def fig_hardness():
    d = _cost_json("vote-greedy-seed_0", "vote", "greedy")
    if d is None:
        print("  skip hardness: no cost_to_hide.json"); return
    emb = np.asarray(d["embeddedness"], float)
    deg = np.asarray(d["degree"], float)
    cost = np.asarray([np.nan if c is None else c for c in d["Agent"]["cost"]], float)
    rel = cost / np.maximum(deg, 1)
    ok = np.isfinite(rel)

    fig, ax = plt.subplots(1, 3, figsize=(10.5, 3.1))

    # (a) CDF of c(u) = SR under any budget rule
    for lbl, key, col in (("Agente", "Agent", C_AGENT), ("Aleatoria", "Random", C_RAND),
                          ("Trivial", "Trivial", C_TRIV)):
        if key not in d: continue
        c = np.asarray([np.inf if x is None else x for x in d[key]["cost"]], float)
        xs = np.arange(0, 31)
        ax[0].step(xs, [(c <= b).mean() for b in xs], where="post", label=lbl, color=col)
    ax[0].set_xlabel(r"presupuesto $\beta$ (aristas)")
    ax[0].set_ylabel(r"$\Pr[c(u)\leq\beta]$")
    ax[0].set_title("(a) $c(u)$ acumulada $=$ SR")
    ax[0].legend(frameon=False); ax[0].set_ylim(0, 1.02); ax[0].grid(alpha=.25)

    # (b) embeddedness vs relative cost — the 216/216 result
    ax[1].scatter(emb[ok], rel[ok], s=13, alpha=.5, color=C_AGENT, edgecolors="none")
    if ok.sum() > 2:
        r = np.corrcoef(emb[ok], rel[ok])[0, 1]
        z = np.polyfit(emb[ok], rel[ok], 1)
        xs = np.linspace(emb[ok].min(), emb[ok].max(), 50)
        ax[1].plot(xs, np.polyval(z, xs), color=C_TRIV, lw=1.6,
                   label=fr"$r={r:+.2f}$")
        ax[1].legend(frameon=False)
    ax[1].set_xlabel("embeddedness  $\\deg_{int}(u)/\\deg(u)$")
    ax[1].set_ylabel(r"costo relativo  $\hat{c}(u)$")
    ax[1].set_ylim(bottom=0)
    ax[1].set_title("(b) la variable que predice"); ax[1].grid(alpha=.25)

    # (c) degree vs relative cost — the opposite sign
    ax[2].scatter(deg[ok], rel[ok], s=13, alpha=.5, color="#5a7d3a", edgecolors="none")
    if ok.sum() > 2:
        r = np.corrcoef(deg[ok], rel[ok])[0, 1]
        ax[2].plot([], [], " ", label=fr"$r={r:+.2f}$"); ax[2].legend(frameon=False)
    ax[2].set_xscale("log")
    ax[2].set_xlabel(r"grado $\deg(u)$")
    ax[2].set_ylabel(r"costo relativo  $\hat{c}(u)$")
    ax[2].set_ylim(bottom=0)
    ax[2].set_title("(c) el grado, en cambio, no"); ax[2].grid(alpha=.25)

    fig.tight_layout(); _save(fig, "hardness_vote_greedy")


# ── 2. heuristics: the accuracy/time trade-off ───────────────────────────────
def _parse_md(path):
    if not path.exists(): return None
    rows, hdr = [], None
    for line in path.read_text().splitlines():
        if not line.strip().startswith("|"): continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if set("".join(cells)) <= set("-: "): continue
        if hdr is None: hdr = cells
        else: rows.append(dict(zip(hdr, cells)))
    return rows


def fig_heuristics():
    gc = _parse_md(OUT / "goal_check_impact.md")
    tk = _parse_md(OUT / "topk_impact.md")
    if not gc and not tk:
        print("  skip heuristics: no inputs"); return
    fig, ax = plt.subplots(1, 2, figsize=(8.4, 3.2))

    if gc:
        t = [float(r["s_per_episode"]) * 1000 for r in gc]
        sr = [float(r["sr"]) for r in gc]
        ep = [float(r["epr"]) * 1000 for r in gc]
        lab = [r["schedule"] for r in gc]
        sc = ax[0].scatter(t, sr, c=ep, cmap="autumn_r", s=70, zorder=3,
                           edgecolors="k", linewidths=.5)
        for x, y, l in zip(t, sr, lab):
            ax[0].annotate(l, (x, y), textcoords="offset points", xytext=(6, 5), fontsize=8)
        ax[0].set_ylim(0.5, 1.0)          # the POINT is that SR is flat; a zoomed
        ax[0].axhline(np.mean(sr), color="#bbbbbb", ls="--", lw=.8, zorder=1)
        ax[0].set_xlabel("ms por episodio"); ax[0].set_ylabel("SR")
        ax[0].set_title("(a) calendario de verificación")
        ax[0].grid(alpha=.25)
        cb = fig.colorbar(sc, ax=ax[0]); cb.set_label(r"EPR $\times 10^{3}$", fontsize=8)

    if tk:
        k = [float(r["top_k"]) for r in tk]
        ax[1].plot(k, [float(r["sr_global"]) for r in tk], "o-", color=C_AGENT,
                   label=r"$\mathrm{SR}_{global}$ (verdad)")
        ax[1].plot(k, [float(r["agreement"]) for r in tk], "s-", color="#5a7d3a",
                   label="acuerdo local/global")
        ax[1].plot(k, [float(r["trivially_hidden"]) for r in tk], "^--", color=C_TRIV,
                   label="trivialmente oculto")
        ax[1].axvline(20, color="k", ls=":", lw=1)
        ax[1].annotate("$K=20$", (20, .95), fontsize=8, ha="right")
        ax[1].set_xscale("log"); ax[1].set_xticks(k); ax[1].set_xticklabels([int(x) for x in k])
        ax[1].set_xlabel("número de anclas $K$"); ax[1].set_ylim(0, 1.05)
        ax[1].set_title("(b) subgrafo por anclas")
        ax[1].legend(frameon=False, loc="lower left", fontsize=7.5,
                     bbox_to_anchor=(0.02, 0.02)); ax[1].grid(alpha=.25)

    fig.tight_layout(); _save(fig, "heuristics_tradeoff")


# ── 3. side effects by training objective ────────────────────────────────────
def fig_side_effects():
    objs = ["sr", "budget", "f1", "side_effects"]
    # "objetivo: …" because a bare "SR" or "$F_1$" under a bar reads as a
    # metric, and the panels already have metric titles (2026-10-16).
    names = {"sr": "objetivo: SR", "budget": "objetivo: presupuesto",
             "f1": "objetivo: $F_1$", "side_effects": "objetivo: efectos sec."}
    # Find the cell rather than hardcode it. The hardcoded path was
    # `beta_none/gc_1/`, and `run_all.sh`'s `side_effects` stage runs
    # `--goal-check final` with the default beta, which lands in
    # `beta_1.0/gc_final/`. The two NEVER agreed, so this figure silently
    # skipped on every full run and the shipped PDF was a stale hand-made one.
    # Preference order = the protocol docs/PROJECT.md documents as "matching how the
    # agents are trained" first, then whatever else is on disk; every objective
    # must come from the SAME cell or the bars are not comparable.
    prefer = [("beta_none", "gc_1"), ("beta_1.0", "gc_final")]
    # FastGreedy first: the ranking between objectives is a difference of a few
    # hundredths, and Louvain's per-call randomness is that large (the same
    # reason every other fine comparison in the thesis uses a deterministic
    # detector). Falls back to Louvain when the greedy cell is missing.
    alg = next((a for a in ("greedy", "louvain")
                if (TEST / f"vote-{a}-seed_0_obj-sr" / "vote" / a
                    / "side_effects" / "tau_0.5").exists()), "louvain")
    base = lambda o: (TEST / f"vote-{alg}-seed_0_obj-{o}" / "vote" / alg
                      / "side_effects" / "tau_0.5")
    cells = prefer + sorted(
        {(b.name, g.name) for o in objs if base(o).exists()
         for b in base(o).iterdir() if b.is_dir()
         for g in b.iterdir() if g.is_dir()} - set(prefer))
    got, cell = {}, None
    for beta, gc in cells:
        cand = {}
        for o in objs:
            f = base(o) / beta / gc / "side_effects.json"
            if f.exists():
                cand[o] = json.loads(f.read_text())
        if len(cand) == len(objs):        # all four, same protocol
            got, cell = cand, (beta, gc)
            break
        if cand and not got:              # partial, keep as fallback
            got, cell = cand, (beta, gc)
    if not got:
        print("  skip side_effects: no inputs"); return
    print(f"  side_effects: {len(got)}/{len(objs)} objectives from "
          f"vote/{alg} {cell[0]}/{cell[1]}")

    metrics = [("nmi", "NMI $\\uparrow$"), ("cdf", "CDF $\\downarrow$"),
               ("ncp", "NCP $\\downarrow$"), ("epr", r"EPR $\times 10^{3}$ $\downarrow$")]
    # EPR is ~1e-3 on vote; scaled on the axis instead of "1,8e-3" on the bars.
    scale = {"epr": 1e3}
    # R26: four panels in one row leave each ~1,5 pulgadas de ancho impreso una
    # vez que la figura entera se escala a \textwidth, con las etiquetas del eje
    # x rotadas encima. Grilla 2x2 y figsize mayor (2026-09-21).
    ncols = 2 if len(metrics) >= 3 else len(metrics)
    nrows = -(-len(metrics) // ncols)
    fig, axes_grid = plt.subplots(nrows, ncols, figsize=(4.6 * ncols, 3.5 * nrows),
                                  squeeze=False)
    axes = axes_grid.ravel()
    for spare in axes[len(metrics):]:
        spare.set_visible(False)
    for ax, (key, title) in zip(axes, metrics):
        vals, labs = [], []
        for o in objs:
            if o not in got: continue
            d = got[o]
            v = d.get("Agent", d).get(key)
            if isinstance(v, list):
                xs = [x for x in v if x is not None]
                v = float(np.mean(xs)) if xs else None
            if v is None: continue
            vals.append(float(v) * scale.get(key, 1.0)); labs.append(names[o])
        if not vals: continue
        cols = [C_TRIV if l == names["side_effects"] else C_AGENT for l in labs]
        bars = ax.bar(range(len(vals)), vals, color=cols)
        for b, v in zip(bars, vals):      # zero-based axis is honest but compresses
            # EPR on a large graph is ~1e-3, and "{:.3f}" printed 0.001 on
            # all four bars -- a panel where every annotation is identical
            # conveys nothing. Scale to significant digits instead.
            txt = f"{v:.2f}"
            ax.annotate(txt.replace(".", ","),
                        (b.get_x() + b.get_width() / 2, v), ha="center",
                        va="bottom", fontsize=7, xytext=(0, 1),
                        textcoords="offset points")
        ax.margins(y=.16)
        ax.set_xticks(range(len(labs))); ax.set_xticklabels(labs, rotation=30, ha="right")
        ax.set_title(title); ax.grid(alpha=.25, axis="y")
        _es_ticks(ax, axis="y", nd=4)
    fig.suptitle("Efectos secundarios según el objetivo de entrenamiento")
    fig.tight_layout(rect=(0, 0, 1, 0.96)); _save(fig, "side_effects_objectives")


FIGURES = {"hardness": fig_hardness, "heuristics": fig_heuristics,
           "side_effects": fig_side_effects}



# ── 4. the problem, on a real graph, with a real agent trajectory ────────────
def fig_problem():
    """kar + the vote-trained agent: the target's community before and after."""
    import torch, networkx as nx
    from src.environment.full import GraphEnvironmentV2
    from src.problems.crisp_hiding_v3 import CrispHidingProblemV3
    from src.agent.gated_ppo_trainer import GatedPPOTrainer

    ckpt_path = ROOT / "outputs/training/gated_ppo/vote/greedy/seed_1/best.pth"
    if not ckpt_path.exists():
        print("  skip problem: no checkpoint"); return
    cfg = torch.load(ckpt_path, map_location="cpu")["config"]
    env = GraphEnvironmentV2(graph_path=str(ROOT / "dataset/data/kar.gml"),
                             community_detection_algorithm="greedy",
                             beta=None, tau=0.5, problem=CrispHidingProblemV3(),
                             original_budget=False)
    tr = GatedPPOTrainer(env, hidden_size=cfg["hidden_size"], num_layers=cfg["num_layers"],
                         heads=cfg["heads"], mode_order=cfg.get("mode_order", "free"),
                         arch=cfg.get("arch", "gated-dual"), encoder=cfg.get("encoder", "gatv2"))
    tr.load_checkpoint(str(ckpt_path))

    # pick a target the agent hides in a small, drawable number of edits
    best = None
    for node in range(env.original_graph.vcount()):
        env.change_target_node(node=node)
        if len(env.community_target) < 5:
            continue
        e0 = set(map(tuple, map(sorted, env.original_graph.get_edgelist())))
        tr.test(str(ckpt_path))
        e1 = set(map(tuple, map(sorted, env.graph.get_edgelist())))
        goal, _ = env.problem.eval_goal(env)
        n_edits = len(e0 ^ e1)
        if goal and 2 <= n_edits <= 4:
            best = (node, e0, e1, env.community_target[:],
                    env.original_community_structure, env.new_community_structure)
            break
    if best is None:
        print("  skip problem: no suitable target"); return
    node, e0, e1, comm0, cs0, cs1 = best

    def memb(cs):
        m = {}
        for i, c in enumerate(cs.communities if hasattr(cs, "communities") else cs):
            for v in c: m[v] = i
        return m
    m0, m1 = memb(cs0), memb(cs1)

    # Community indices from two independent detector runs are arbitrary, so
    # colouring them directly makes the "after" panel look far more disturbed
    # than it is. Align by maximum overlap first — the same alignment the CDF
    # metric applies before comparing labels.
    import collections
    overlap = collections.Counter((m1[v], m0[v]) for v in m1 if v in m0)
    taken, relabel = set(), {}
    for (b, a), _ in overlap.most_common():
        if b in relabel or a in taken: continue
        relabel[b], _ = a, taken.add(a)
    nxt = max(list(m0.values()) + [0]) + 1
    for b in set(m1.values()) - set(relabel):
        relabel[b] = nxt; nxt += 1
    m1 = {v: relabel[c] for v, c in m1.items()}

    G = nx.Graph(); G.add_nodes_from(range(env.original_graph.vcount())); G.add_edges_from(e0)
    pos = nx.spring_layout(G, seed=7, k=.55)
    removed, added = e0 - e1, e1 - e0
    palette = plt.get_cmap("Set3").colors
    orig_comm = set(comm0)

    fig, ax = plt.subplots(1, 2, figsize=(10, 4.3))
    for k, (axis, edges, memb_k, title) in enumerate((
            (ax[0], e0, m0, f"(a) antes: el nodo {node} está en su comunidad"),
            (ax[1], e1, m1, f"(b) después de {len(removed)+len(added)} modificaciones: quedó afuera"))):
        H = nx.Graph(); H.add_nodes_from(G.nodes()); H.add_edges_from(edges)
        cols = [palette[memb_k.get(v, 0) % len(palette)] for v in H.nodes()]
        sizes = [320 if v == node else (130 if v in orig_comm else 80) for v in H.nodes()]
        edgec = ["#c2472a" if v == node else ("#1f5fa9" if v in orig_comm else "#777777")
                 for v in H.nodes()]
        widths = [3.0 if v == node else (1.8 if v in orig_comm else .5) for v in H.nodes()]
        nx.draw_networkx_edges(H, pos, ax=axis, edge_color="#cccccc", width=.7)
        if k == 0 and removed:
            nx.draw_networkx_edges(H, pos, edgelist=[e for e in removed if e in edges],
                                   ax=axis, edge_color="#c2472a", width=2.2, style="dashed")
        if k == 1 and added:
            nx.draw_networkx_edges(H, pos, edgelist=[e for e in added if e in edges],
                                   ax=axis, edge_color="#2a7d2a", width=2.2)
        nx.draw_networkx_nodes(H, pos, ax=axis, node_color=cols, node_size=sizes,
                               edgecolors=edgec, linewidths=widths)
        nx.draw_networkx_labels(H, pos, ax=axis, font_size=6)
        axis.set_title(title, fontsize=9); axis.axis("off")
    from matplotlib.lines import Line2D
    ax[0].legend(handles=[
        Line2D([], [], marker="o", ls="", mfc="w", mec="#c2472a", mew=2.5, ms=9,
               label="nodo objetivo $u$"),
        Line2D([], [], marker="o", ls="", mfc="w", mec="#1f5fa9", mew=1.8, ms=7,
               label="su comunidad inicial $C_i$"),
        Line2D([], [], color="#c2472a", ls="--", lw=2, label="arista eliminada"),
    ], loc="lower left", frameon=False, fontsize=7.5)
    fig.tight_layout(); _save(fig, "problem_kar")
    print(f"     target={node}  removed={sorted(removed)}  added={sorted(added)}")


FIGURES["problem"] = fig_problem


# ── 5. the two floors, per cell ──────────────────────────────────────────────
# Thesis names, not code names or abbreviations (R25, 2026-10-05).
_ABBR = {"louvain": "Louvain", "walktrap": "Walktrap", "greedy": "FastGreedy", "demon": "DEMON"}


def floor_cells(include_overlapping=False):
    """The two floors per (dataset, detector), DERIVED from the evaluation JSONs.

    This used to be a hard-coded list, with a comment promising that keeping it
    here meant "the figure and the table cannot drift apart". They drifted
    anyway — the literal values were one regeneration behind the JSONs. A figure
    that claims to report a measurement has to read the measurement.

    Scope: unbounded budget (the regime where a floor is a floor), τ=0.5,
    per-step goal checks, the default single-head runs only, pilot excluded.
    `football/demon` is the overlapping cell and is off by default — its NMI and
    its goal predicate are not on the crisp scale, so it does not belong in a
    table of crisp cells (it follows the same pattern; see sec:overlapping).
    """
    agg = collections.defaultdict(lambda: collections.defaultdict(list))
    pat = "*/*/*/node_hiding/tau_0.5/beta_none/gc_1/evaluation_node_hiding.json"
    for f in TEST.glob(pat):
        model, ds, alg = Path(f).relative_to(TEST).parts[:3]
        if "seed_90" in model or model.startswith("external-"):
            continue
        # The LFR sweeps are a side study of sec:transfer-dataset (size and
        # structure moved one at a time) and are summarised there. Pooling them
        # into the crisp cell list changes what "X of Y cells" counts.
        if ds.startswith("lfr-"):
            continue
        if not include_overlapping and alg in ("slpa", "demon", "bigclam"):
            continue
        d = json.loads(Path(f).read_text())
        for who in ("Random", "Trivial"):
            blk = d.get(who)
            if not isinstance(blk, dict):
                continue
            g = np.asarray(blk["goal"], float)
            s = np.asarray(blk["steps"], float)
            deg = np.asarray(blk["degree"], float)
            agg[(ds, alg)][who].append(
                float(np.mean(np.where(g > 0, np.clip(1 - s / np.maximum(deg, 1), 0, 1), 0.0))))

    cells = []
    for (ds, alg), v in agg.items():
        if "Random" not in v or "Trivial" not in v:
            continue
        cells.append((f"{ds}/{_ABBR.get(alg, alg)}",
                      float(np.mean(v["Random"])), float(np.mean(v["Trivial"]))))
    return cells


def fig_floors():
    """Restricted-random vs trivial floor, one row per measured cell."""
    cells = floor_cells()
    if not cells:
        print("  skip floors: no unbounded evaluations"); return
    cells.sort(key=lambda r: r[2] - r[1])
    labs = [c[0] for c in cells]
    rnd = np.array([c[1] for c in cells]); tri = np.array([c[2] for c in cells])
    y = np.arange(len(cells))
    n_triv = int((tri > rnd).sum())

    fig, ax = plt.subplots(figsize=(7.4, 4.4))
    for i, (r, t) in enumerate(zip(rnd, tri)):
        ax.plot([r, t], [i, i], color="#cccccc", lw=2, zorder=1)
    ax.scatter(rnd, y, s=46, color=C_RAND, zorder=3, label="aleatoria restringida",
               edgecolors="k", linewidths=.4)
    ax.scatter(tri, y, s=46, color=C_TRIV, zorder=3, label="trivial (cortar intra)",
               edgecolors="k", linewidths=.4)
    ax.set_yticks(y); ax.set_yticklabels(labs, fontsize=8)
    ax.set_xlabel("eficiencia de ocultamiento (HE)")
    _es_ticks(ax, axis="x", nd=1)
    # "piso" was retired in favour of "baseline" in the prose (TERMINOLOGIA.md);
    # the figure kept the old word and read as a different concept.
    ax.set_title(f"La baseline más exigente es la trivial, en {n_triv} de "
                 f"{len(cells)} celdas",
                 fontsize=10)
    # Legend BELOW the axes and the annotation to the RIGHT of its point: the
    # directors flagged both sitting on top of the x axis (2026-10-02).
    ax.set_ylim(-0.8, len(cells) - 0.2)
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.13),
              ncol=2, fontsize=8.5)
    ax.grid(alpha=.25, axis="x")
    losers = [i for i, (r, t) in enumerate(zip(rnd, tri)) if t <= r]
    if len(losers) == 1:
        i = losers[0]
        ax.annotate("única excepción", (max(tri[i], rnd[i]), i),
                    textcoords="offset points", xytext=(28, 2), fontsize=8,
                    va="center", color=C_TRIV,
                    arrowprops=dict(arrowstyle="->", color=C_TRIV, lw=.8))
    fig.tight_layout(); _save(fig, "floors")
    if os.environ.get("CMH_LANG", "").lower() == "en":
        return                      # English figure only: never rewrite the thesis table
    # the LaTeX body of tab:floors, so the table cannot drift from the figure
    tex = _floors_tex(cells)
    (ROOT / "outputs/analysis/floors_table.tex").write_text(tex, encoding="utf-8")
    # AND into the defended thesis. Emitting it only to outputs/analysis/ meant
    # `latex/tesis_rollback/tables/floors.tex` was a hand-made snapshot that never
    # updated: the FIGURE regenerated and the TABLE did not, which is exactly how
    # the figure came to say "18 de 20 celdas" while the table said 13 of 14.
    tab = ROOT / "latex" / "tesis_rollback" / "tables" / "floors.tex"
    tab.parent.mkdir(parents=True, exist_ok=True)
    tab.write_text(tex, encoding="utf-8")
    print(f"     {len(cells)} cells, trivial binds in {n_triv}"
          f"  → outputs/analysis/floors_table.tex + {tab.relative_to(ROOT)}")


def _floors_tex(cells) -> str:
    """Two-column LaTeX body for tab:floors, ordered like the thesis table."""
    def num(x):
        return f"{x:.3f}".replace(".", "{,}")
    rows = sorted(cells, key=lambda r: -(r[2] - r[1]))
    half = (len(rows) + 1) // 2
    left, right = rows[:half], rows[half:]
    out = ["% GENERATED by analysis/figures/make_figures.py (fig_floors) — do not edit by hand.",
           r"\begin{tabular}{lrr@{\qquad}lrr}", r"\toprule",
           r"Celda & Aleat. & Trivial & Celda & Aleat. & Trivial \\", r"\midrule"]
    for i in range(half):
        def fmt(c):
            if c is None:
                return " & & "
            lab = c[0].replace("_", r"\_")
            hi, lo = (r"\mathbf{%s}", "%s")
            t = (r"$\mathbf{%s}$" % num(c[2])) if c[2] > c[1] else f"${num(c[2])}$"
            r_ = (r"$\mathbf{%s}$" % num(c[1])) if c[1] >= c[2] else f"${num(c[1])}$"
            return f"\\texttt{{{lab}}} & {r_} & {t}"
        a = fmt(left[i])
        b = fmt(right[i]) if i < len(right) else " & & "
        out.append(f"{a} & {b} \\\\")
    out += [r"\bottomrule", r"\end{tabular}"]
    return "\n".join(out) + "\n"


FIGURES["floors"] = fig_floors


# ── 6. what community structure looks like (matched pair) ────────────────────
def fig_communities():
    """football (Q=.61) vs words (Q=.29): same size, opposite structure."""
    import networkx as nx, igraph as ig, random
    for name, ds in (("football", "football"), ("words", "words")):
        if not (ROOT / f"dataset/data/{ds}.gml").exists():
            print("  skip communities: missing graph"); return
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 4.4))
    palette = plt.get_cmap("Set3").colors
    for axis, ds, tag in ((ax[0], "football", "(a)"), (ax[1], "words", "(b)")):
        g = ig.Graph.Read_GML(str(ROOT / f"dataset/data/{ds}.gml"))
        g.simplify(); g.to_undirected()
        random.seed(0)  # Louvain is stochastic; seed 0 gives the Q and k in the caption
        vc = g.community_multilevel()
        Q = g.modularity(vc.membership)
        G = nx.Graph(); G.add_nodes_from(range(g.vcount())); G.add_edges_from(g.get_edgelist())
        pos = nx.spring_layout(G, seed=3, k=.30, iterations=120)
        cols = [palette[vc.membership[v] % len(palette)] for v in G.nodes()]
        nx.draw_networkx_edges(G, pos, ax=axis, edge_color="#d5d5d5", width=.45)
        nx.draw_networkx_nodes(G, pos, ax=axis, node_color=cols, node_size=42,
                               edgecolors="#666666", linewidths=.4)
        # Coma decimal: la figura va en un documento en español y sus ejes y
        # leyendas usan coma (ver la nota de plot_budget._es_num). Dentro de $...$
        # va como `{,}`: mathtext deja un espacio tras una coma pelada ("0, 60").
        q_es = f"{Q:.2f}".replace(".", "{,}")
        axis.set_title(f"{tag} {ds}: $N={g.vcount()}$, {len(vc)} comunidades, $Q={q_es}$",
                       fontsize=9)
        axis.axis("off")
    fig.tight_layout(); _save(fig, "communities_pair")


# ── 7. the SR / NMI trade-off, over every evaluated cell ─────────────────────
def fig_sr_nmi():
    import glob, collections
    pts = collections.defaultdict(list)
    for f in glob.glob(str(TEST / "*/*/*/node_hiding/tau_*/beta_*/evaluation_node_hiding.json")):
        mid = Path(f).relative_to(TEST).parts[0]
        if "seed_90" in mid: continue
        d = json.loads(Path(f).read_text())
        for key, blk in d.items():
            if key == "env" or not isinstance(blk, dict) or "goal" not in blk: continue
            g, n = blk.get("goal"), blk.get("nmi")
            if not g or not n: continue
            who = ("Aleatoria" if key == "Random" else
                   ("Externos" if mid.startswith("external-") else "Agente"))
            pts[who].append((float(np.mean(g)), float(np.mean(n))))
    if not pts:
        print("  skip sr_nmi: no evaluations"); return
    fig, ax = plt.subplots(figsize=(5.6, 4.2))
    style = {"Agente": (C_AGENT, "o", 34), "Aleatoria": (C_RAND, "s", 26),
             "Externos": (C_TRIV, "^", 30)}
    for who, v in pts.items():
        a = np.array(v); c, m, sz = style.get(who, ("k", "x", 24))
        ax.scatter(a[:, 0], a[:, 1], s=sz, c=c, marker=m, alpha=.65,
                   edgecolors="none", label=f"{who} ($n={len(v)}$)")
    ax.set_xlabel("SR  (éxito del ocultamiento) $\\rightarrow$")
    ax.set_ylabel("NMI  (partición global preservada) $\\rightarrow$")
    allp = np.array([q for v in pts.values() for q in v])
    r = np.corrcoef(allp[:, 0], allp[:, 1])[0, 1]
    ax.set_title(f"SR contra NMI sobre todas las celdas evaluadas  ($r={r:+.2f}$)",
                 fontsize=10)
    ax.legend(frameon=False, loc="lower left", fontsize=8); ax.grid(alpha=.25)
    fig.tight_layout(); _save(fig, "sr_nmi")


FIGURES["communities"] = fig_communities
FIGURES["sr_nmi"] = fig_sr_nmi


# ── 8. training/validation curves: SR saturates, HE does not ─────────────────
def _runs(ds, alg, pat):
    """training_results.json for every seed dir matching `pat` (pilot excluded)."""
    import re
    root = ROOT / "outputs" / "training" / "gated_ppo" / ds / alg
    out = {}
    for d in sorted(root.glob("seed_*")):
        m = re.fullmatch(r"seed_(\d+)" + pat, d.name)
        if not m or m.group(1) == "90":          # seed 90 is the pilot slice
            continue
        f = d / "training_results.json"
        if f.exists():
            out[int(m.group(1))] = json.loads(f.read_text())
    return out


def fig_curves():
    ds, alg = "vote", "greedy"
    # SINCE 2026-09-08 the UNTAGGED run is `single` — one actor, one critic, no
    # gate — and it is the shipped agent. `_gated` is the ablation variant.
    # This read `_runs(ds, alg, "")` and called it "compuerta aprendida", so
    # after the swap it plotted the single-head ADD fraction under a legend
    # claiming it was the learned gate, while the `_single` tag it looked for no
    # longer existed and that band silently vanished.
    agent = _runs(ds, alg, "")            # single — the shipped agent
    if not agent:
        print("  skip curves: no training_results.json"); return
    gated = _runs(ds, alg, "_gated")      # two heads + gate (ablation)
    remf  = _runs(ds, alg, "_remfirst")   # gated net, forced REMOVE order

    fig, ax = plt.subplots(1, 2, figsize=(10.0, 3.3))

    # (a) validation HE per seed + the two floors, with SR overlaid
    a = ax[0]
    he_last = []
    for i, (s, d) in enumerate(sorted(agent.items())):
        ep = [v["episode"] for v in d["val"]]
        he = [v["hiding_efficiency"] for v in d["val"]]
        sr = [v["sr"] for v in d["val"]]
        a.plot(ep, he, color=C_AGENT, alpha=.35, lw=.9)
        a.plot(ep, sr, color="#7a7a7a", alpha=.30, lw=.9)
        he_last.append(he)
    n = min(len(h) for h in he_last)
    ep = [v["episode"] for v in sorted(agent.items())[0][1]["val"]][:n]
    a.plot(ep, np.mean([h[:n] for h in he_last], axis=0), color=C_AGENT, lw=2.2,
           label="HE de validación (agente)", zorder=5)
    rnd = float(np.mean([d["random_baseline_val"]["hiding_efficiency"] for d in agent.values()]))
    trv = float(np.mean([d["trivial_baseline_val"]["hiding_efficiency"] for d in agent.values()]))
    a.axhline(trv, color=C_TRIV, ls="--", lw=1.4,
              label=f"baseline trivial ({trv:.3f})".replace(".", ","))
    a.axhline(rnd, color=C_RAND, ls=":",  lw=1.4,
              label=f"baseline aleatoria ({rnd:.3f})".replace(".", ","))
    a.text(ep[-1], 1.0, "SR (saturada)", ha="right", va="bottom", fontsize=8, color="#7a7a7a")
    a.set_xlabel("episodios"); a.set_ylabel("HE  /  SR de validación")
    a.set_ylim(0, 1.05); a.set_title("(a) la métrica que discrimina y la que no")
    a.legend(frameon=False, loc="center left", fontsize=7.5); a.grid(alpha=.25)
    _es_ticks(a, axis="y", nd=1)

    # (b) ADD fraction: what the gate actually decides
    b = ax[1]
    def _band(runs, col, lbl, ls="-"):
        if not runs: return
        n = min(len(d["add_ratio"]) for d in runs.values())
        x = np.asarray(sorted(runs.items())[0][1]["episodes"][:n], float)
        Y = np.asarray([d["add_ratio"][:n] for d in runs.values()], float)
        k = max(1, n // 60)                      # light smoothing, purely visual
        # 'valid' (not 'same'): 'same' zero-pads the ends and invents a dip there
        sm = np.asarray([np.convolve(y, np.ones(k) / k, mode="valid") for y in Y])
        xs = x[k - 1:]
        b.plot(xs, sm.mean(0), color=col, lw=1.9, ls=ls, label=lbl)
        b.fill_between(xs, sm.min(0), sm.max(0), color=col, alpha=.15, lw=0)
    _band(agent, C_AGENT, "final-agent (una cabeza)")
    _band(gated, "#2e8b57", "dual con selector")
    _band(remf,  C_TRIV,   "eliminar primero", ls="--")
    b.set_xlabel("episodios"); b.set_ylabel("fracción de acciones ADD")
    b.set_ylim(-0.03, 1.0)
    # NOT "qué decide la compuerta": the shipped agent has no gate at all.
    b.set_title("(b) qué fracción de las acciones es ADD")
    b.legend(frameon=False, loc="upper right", fontsize=7.5); b.grid(alpha=.25)
    _es_ticks(b, axis="y", nd=1)

    fig.tight_layout(); _save(fig, "curves_vote_greedy")


FIGURES["curves"] = fig_curves


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="+", choices=sorted(FIGURES))
    a = ap.parse_args()
    for name in (a.only or sorted(FIGURES)):
        print(f"[{name}]")
        try:
            FIGURES[name]()
        except Exception as e:
            print(f"  FAILED: {type(e).__name__}: {e}")
