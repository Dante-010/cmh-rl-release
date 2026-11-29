"""
Paper tables — the old-frame result tables, honestly.

Data-only. Reads the evaluation JSONs `experiments/test.py` already writes under
`outputs/evaluation/gated/**` and emits the tables and figures that Chapter 6 of
`latex/tesis_rollback/` needs. Nothing is trained, nothing is re-evaluated and
no file outside `outputs/analysis/` and `latex/tesis_rollback/tables/` (plus
`latex/figures/`) is touched.

Why this script exists at all: the two papers report a success rate per
(dataset, detector) at one operating point, and a τ×β grid against the original
agent. Both tables are the frame of reference the thesis returns to. What they
never carried is a floor, so every number in them was read against nothing. This
script rebuilds exactly those tables and adds the two floors and the hiding
efficiency column beside them.

Outputs
-------
    latex/tesis_rollback/tables/principal.tex     SR/NMI/F1/HE × dataset × detector
    latex/tesis_rollback/tables/grilla.tex        the 9-cell τ×β table
    latex/tesis_rollback/tables/grilla_grafos.tex the same grid per graph, agent vs trivial
    latex/tesis_rollback/tables/vs_externos.tex   SR vs the three external methods
    latex/tesis_rollback/tables/transfer_det.tex  detector transfer matrix
    latex/tesis_rollback/tables/gen_vs_home.tex   generalist vs the HOME specialist
    latex/tesis_rollback/tables/overlapping.tex   DEMON vs the crisp reference
    latex/tesis_rollback/tables/fb75.tex          transfer to fb-75, per policy
    latex/tesis_rollback/tables/tiempos.tex       ms/episode vs the previous methods
    outputs/analysis/paper_tables.md               every number, checkable

Usage
-----
    python analysis/tables/paper_tables.py
    python analysis/tables/paper_tables.py --tau 0.5 --beta 1.0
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

ROOT = Path(__file__).resolve().parents[2]

from analysis.reports.testing_report import load_cells, summarize          # noqa: E402
from analysis.reports.transfer_report import is_generalist, variant_of     # noqa: E402

OUT_MD = ROOT / "outputs" / "analysis" / "paper_tables.md"
TAB_DIR = ROOT / "latex" / "tesis_rollback" / "tables"
FIG_DIR = ROOT / "latex" / "figures"

# Spanish labels for everything that reaches a canvas or a LaTeX table. The JSON
# keys stay English; the mapping happens here, on the way out.
ES = {"Agent": "Agente", "Random": "Aleatoria", "Trivial": "Trivial"}
EXTERNAL = {
    "external-drl-agent":      "DRL original",
    "external-nabla-cmh":      r"$\nabla$-CMH",
    "external-nabla-cmh-proj": r"$\nabla$-proy.",
}

# Reading order for the dataset column: the papers' five first, then the graphs
# the thesis added. Anything unlisted is appended alphabetically.
DATASET_ORDER = ["kar", "words", "vote", "pow", "fb-75",
                 "polb", "football", "celegans", "email", "polblogs", "ca-grqc"]
ALG_ORDER = ["greedy", "louvain", "walktrap"]
# Overlapping detectors belong to sec:overlapping only: a different goal and a
# different NMI estimator (LFK), so no crisp table may pool them.
OVERLAPPING_ALGS = {"bigclam", "slpa", "demon"}


def num(x, nd=3):
    """0.8804 → '0{,}880'. LaTeX-safe Spanish decimal comma."""
    if x is None or (isinstance(x, float) and not np.isfinite(x)):
        return "n/d"
    return f"{x:.{nd}f}".replace(".", "{,}")


def sort_key(seq, value):
    return (seq.index(value) if value in seq else len(seq), value)


# ── which models speak for a cell ─────────────────────────────────────────────

def best_val_seed(models):
    """The one model, among seeds of the same (dataset, alg) run, with the highest
    validation HE recorded during training: the rule that already picks each
    run's checkpoint, applied one level up. Used only where the thesis compares
    against the previous methods (author and directors, 2026-10-22): those report
    one run per instance, and averaging seeds there let a seed that collapsed in
    validation (pow, seed 0, only adds edges) speak for the agent. Never reads a
    test number."""
    def val_he(m):
        ds, alg, seed = m.split("-seed_", 1)[0].rsplit("-", 1) + [m.split("-seed_", 1)[1]]
        log = ROOT / "outputs" / "training" / "gated_ppo" / ds / alg / f"seed_{seed}" / "training_results.json"
        try:
            val = json.loads(log.read_text())["val"]
        except (OSError, KeyError, ValueError):
            return float("-inf")
        return max(v.get("hiding_efficiency", float("-inf")) for v in val)
    return [max(sorted(models), key=val_he)] if models else []


def pick_models(models, dataset, alg, select=False):
    """The models whose numbers we report for (dataset, alg), and whether they
    were trained there.

    A cell is spoken for by its OWN agents when they exist. When they do not
    (`kar`, `pow` and `fb-75` were never training graphs), the cell is a
    TRANSFER cell and we say so rather than quietly averaging a foreign policy
    into a column headed "our agent".
    """
    home = sorted(m for m in models if m.startswith(f"{dataset}-{alg}-seed_"))
    if home:
        return (best_val_seed(home) if select else home), True
    gen = sorted(m for m in models if is_generalist(m))
    if gen:
        return gen, False
    trained_elsewhere = sorted(
        m for m in models
        if not m.startswith("external-") and m.endswith(tuple("0123456789")))
    return trained_elsewhere, False


def canonical(rows):
    """Default-architecture, non-pilot runs only.

    `variant_of` keys on the run tag explicitly. Pooling `_beta1.0`, `_gated`,
    `_h64` … into a row headed "our agent" would average different training
    regimes, which is the defect `plot_budget.py` was carrying when it was
    found: guard (2) there, and the same rule here.
    """
    out = []
    for r in rows:
        model = r["model"]
        if model.startswith("external-"):
            out.append(r)
            continue
        # Split on the FIRST "-seed_", not the last "-": a tag that contains a
        # hyphen ("enc-gcn", "feat-base") turns rsplit into "gcn"/"base", which
        # `variant_of` does not recognise and therefore maps to the default
        # architecture — silently pooling encoder and feature ablations into the
        # rows headed "our agent". That is the same defect `variant_of` was
        # written to prevent, reintroduced one level up.
        if "-seed_" not in model:
            continue
        run = "seed_" + model.split("-seed_", 1)[1]
        if variant_of(run) == "single":
            out.append(r)
    return out


def agg(rows, field):
    vals = [r[field] for r in rows if np.isfinite(r.get(field, np.nan))]
    if not vals:
        return float("nan"), float("nan")
    return float(np.mean(vals)), (float(np.std(vals, ddof=1)) if len(vals) > 1 else 0.0)


def select_cell(cell_rows, dataset, alg, beta, select=False):
    """The rows that speak for one (dataset, alg, τ, β) cell, shared by
    `tab:principal` and the supplementary tables so the appendix cannot report
    a different number for the same cell.

    Returns (rows, at_home, per_step). Two rules:
      * WHICH models: `pick_models` (the cell's own models, else the generalist,
        else whatever transferred policy exists). The appendix used to pool every
        model evaluated on a cell — on `kar`/greedy three vote-trained policies
        plus the generalist, SR 0.767 ± 0.177, against the generalist's 0.580 in
        `tab:principal`. 42 of 100 cells were affected.
      * WHICH evaluation per model: ONE, the one with most episodes. A tie goes
        to the protocol of the regime — the default schedule under a budget (what
        every `tab:principal` row uses), per-step checks when unbounded (what the
        transfer tables use, since only per-step HE is exact). Pooling them
        averaged a 15-episode smoke run of the generalist on fb-75/louvain with
        its 100-episode run, and Trivial came from the second only; that flipped
        the row's HE verdict against trivial (−0.062 → +0.018). 15 cells pooled
        two schedules.
    """
    cell = canonical(cell_rows)
    models = {r["model"] for r in cell if not r["model"].startswith("external-")}
    chosen, at_home = pick_models(models, dataset, alg, select)
    ext = [r for r in cell if r["model"].startswith("external-")]
    cell = [r for r in cell if r["model"] in chosen]

    def key(r):
        prefer = r["he_exact"] if beta is None else not r["he_exact"]
        return (r["n"], prefer)

    best = {}
    for r in cell:
        if r["method"] == "Agent":
            best[r["model"]] = max(best.get(r["model"], key(r)), key(r))
    cell = [r for r in cell if r["model"] not in best or key(r) == best[r["model"]]]
    per_step = beta is not None and any(r["he_exact"] for r in cell if r["method"] == "Agent")
    return cell + ext, at_home, per_step


# ── tabla principal ───────────────────────────────────────────────────────────

def principal_blocks(rows, tau, beta):
    """The (dataset, alg, at_home, lines, per_step) blocks of `tab:principal`,
    in table order; `lines` = [(method, sr, sd, nmi, f1, he, n)]; `per_step` is
    True when the agent's evaluation used per-step goal checks instead of the
    default schedule (flagged ‡ in the table). Shared with `cap6_figures.py` so
    the figure cannot drift from the table."""
    sel = [r for r in rows if r["tau"] == tau and r["beta"] == beta
           and r["alg"] not in OVERLAPPING_ALGS]
    by_cell = defaultdict(list)
    for r in sel:
        by_cell[(r["dataset"], r["alg"])].append(r)

    blocks = []
    for ds, alg in sorted(by_cell, key=lambda k: (sort_key(DATASET_ORDER, k[0]),
                                                  sort_key(ALG_ORDER, k[1]))):
        cell, at_home, per_step = select_cell(by_cell[(ds, alg)], ds, alg, beta)
        ext = [r for r in cell if r["model"].startswith("external-")
               and r["method"] not in ("Random", "Trivial")]
        cell = [r for r in cell if not r["model"].startswith("external-")]
        if not cell:
            continue
        lines = []
        for method in ("Agent", "Random", "Trivial"):
            mr = [r for r in cell if r["method"] == method]
            if not mr:
                continue
            sr, sd = agg(mr, "sr")
            nmi, _ = agg(mr, "nmi")
            f1, _ = agg(mr, "f1")
            he, _ = agg(mr, "he")
            lines.append((method, sr, sd, nmi, f1, he, len(mr)))
        # The previous methods, ONLY where their re-run is episode-paired with
        # the baselines: `external.py` with the same --seed/--eval-steps replays
        # the same target sequence, so equal n is the pairing test (fb-75/louvain
        # has a 15-episode DRL run against our 100 and is left out). HE is NaN on
        # purpose: external.py logs `steps` as the NET change in edge count, not
        # the number of edits, so an HE computed from it is not ours.
        n_agent = next((r["n"] for r in cell if r["method"] == "Agent"), None)
        for key in EXTERNAL:
            er = [r for r in ext if r["model"] == key and r["n"] == n_agent]
            if er:
                lines.append((key, agg(er, "sr")[0], 0.0, agg(er, "nmi")[0],
                              agg(er, "f1")[0], float("nan"), len(er)))
        if lines:
            blocks.append((ds, alg, at_home, lines, per_step))
    return blocks


def he_unbounded(rows, ds, alg, tau):
    """{method: HE} from the cell's budget-free evaluations, chosen by the same
    `select_cell` rule (per-step checks preferred), or {} if there are none.
    This is the headline HE; the HE of a β = 1 evaluation is not: a policy
    trained without a budget that needs one step more than β allows scores 0."""
    cell = [r for r in rows if r["dataset"] == ds and r["alg"] == alg
            and r["tau"] == tau and r["beta"] is None]
    if not cell:
        return {}
    sel, _, _ = select_cell(cell, ds, alg, None)
    out = {}
    for method in ("Agent", "Random", "Trivial"):
        v = [r["he"] for r in sel if r["method"] == method
             and not r["model"].startswith("external-") and np.isfinite(r["he"])]
        if v:
            out[method] = float(np.mean(v))
    return out


def significant(tau, beta, rows):
    """{(block, family): True} where agent and trivial differ after Holm, from
    `paired_tests.compute` (imported lazily: it imports this module)."""
    from analysis.reports import paired_tests
    res = paired_tests.compute(rows, tau, beta)
    return {(r["block"], fam): r["p_holm"] < 0.05
            for fam in ("sr", "he_none") for r in res[fam]}


def tabla_principal(rows, tau, beta, md):
    """SR / NMI / F1 per (dataset, detector) at the budget, and HE without one.

    Two panels, policies trained on the graph first and transferred ones after,
    because the transferred blocks carry the largest losses and pooling them
    hid where those come from. No bold (see the comment in the loop). An asterisk on the agent marks a difference with the
    trivial baseline that survives Holm's correction (`paired_tests.py`)."""
    body, md_rows = [], []
    lbl = {**ES, **EXTERNAL}
    sig = significant(tau, beta, rows)
    blocks = principal_blocks(rows, tau, beta)
    panels = [("Políticas entrenadas en ese grafo", [b for b in blocks if b[2]]),
              ("Políticas transferidas, sin reentrenar", [b for b in blocks if not b[2]])]
    for title, sub in panels:
        if not sub:
            continue
        body += [rf"\multicolumn{{7}}{{@{{}}l}}{{\emph{{{title}}}}} \\*", r"\midrule"]
        for ds, alg, at_home, lines, per_step in sub:
            he0 = he_unbounded(rows, ds, alg, tau)
            key = f"{ds}/{alg}"
            for method, sr, sd, nmi, f1, he, n in lines:
                md_rows.append([ds, alg, lbl[method], num(sr), num(sd), num(nmi),
                                num(f1), num(he0.get(method)) if method in he0 else "n/d",
                                str(n), "propio" if at_home else "transferido"])
            name = (rf"\texttt{{{ds}}}" + (r"$^{\ddagger}$" if per_step else ""))
            for i, (method, sr, sd, nmi, f1, he, n) in enumerate(lines):
                head = (rf"\multirow{{{len(lines)}}}{{*}}{{{name}}} & "
                        rf"\multirow{{{len(lines)}}}{{*}}{{{alg}}}") if i == 0 else " & "
                # No bold: only vote/greedy has more than one method, so a
                # best-method bold marked one cell in the whole table and read
                # as a highlight (Gabriel, 2026-10-20). tab:vs-externos ranks
                # the methods; here the asterisk is the comparison.
                srtxt = num(sr)
                hetxt = num(he0[method]) if method in he0 else "n/d"
                if method == "Agent":
                    if sig.get((key, "sr")):
                        srtxt += r"$^{*}$"
                    if method in he0 and sig.get((key, "he_none")):
                        hetxt += r"$^{*}$"
                # `\\*` forbids a page break inside a block: a \multirow split
                # across pages draws its label over the next page's header.
                end = r"\\" if i == len(lines) - 1 else r"\\*"
                body.append(f"{head} & {lbl[method]} & {srtxt} & {num(nmi)} & "
                            f"{num(f1)} & {hetxt} {end}")
            body.append(r"\midrule")
    if body and body[-1] == r"\midrule":
        body.pop()

    hdr = [r" & & & \multicolumn{3}{c}{Con presupuesto, $\beta = 1$} & \shortstack{Presupuesto\\no acotado} \\",
           r"\cmidrule(lr){4-6}\cmidrule(l){7-7}",
           r"Grafo & Algoritmo & Método & SR & NMI & $F_1$ & HE \\"]
    tex = "\n".join([
        r"% GENERATED by analysis/tables/paper_tables.py — do not edit by hand.",
        r"\begin{longtable}{llllrrr}",
        r"\toprule", *hdr, r"\midrule", r"\endfirsthead",
        r"\toprule", *hdr, r"\midrule", r"\endhead",
        r"\endfoot",
        r"\bottomrule",
        r"\endlastfoot",
        *body, r"\end{longtable}",
    ]) + "\n"
    (TAB_DIR / "principal.tex").write_text(tex)

    md.append(f"\n## Tabla principal (τ={tau}, β={beta}; HE sin presupuesto)\n")
    md.append("| dataset | alg | método | SR | sd | NMI | F1 | HE sin presupuesto | n | origen |")
    md.append("|" + "---|" * 10)
    md += ["| " + " | ".join(r) + " |" for r in md_rows]
    return md_rows


# ── la grilla τ×β ─────────────────────────────────────────────────────────────

GRILLA_TAUS, GRILLA_BETAS = [0.3, 0.5, 0.8], [0.5, 1.0, 2.0]
GRILLA_COLS = ["Agent", "Random", "Trivial", "external-drl-agent",
               "external-nabla-cmh", "external-nabla-cmh-proj"]


def grilla_score(rows, datasets, alg, tau, beta, who):
    """Mean SR of `who` over `datasets` at (τ, β); NaN if ANY dataset lacks it."""
    sel = [r for r in rows if r["alg"] == alg and r["dataset"] in datasets]
    acc = []
    for ds in datasets:
        cell = [r for r in sel if r["dataset"] == ds
                and r["tau"] == tau and r["beta"] == beta]
        if who in EXTERNAL:
            # An external JSON stores its policy under its own method key
            # ('drl-agent', 'nabla-cmh', …), not under 'Agent'.
            vals = [r["sr"] for r in cell
                    if r["model"] == who
                    and r["method"] not in ("Random", "Trivial")]
        else:
            cell, _, _ = select_cell(cell, ds, alg, beta, select=True)
            vals = [r["sr"] for r in cell
                    if r["method"] == who and not r["model"].startswith("external-")]
        if not vals:
            # A column that averages a SUBSET of the datasets is not
            # comparable with one that averages all of them, and inside a
            # single row that difference is invisible. Missing anywhere ⇒
            # missing here.
            return float("nan")
        acc.append(float(np.mean(vals)))
    return float(np.mean(acc)) if acc else float("nan")


def tabla_grilla(rows, datasets, alg, md):
    """The papers' 9-cell table, with both floors and the external agent."""
    taus, betas = GRILLA_TAUS, GRILLA_BETAS

    def score(tau, beta, who):
        return grilla_score(rows, datasets, alg, tau, beta, who)

    cols = GRILLA_COLS
    head = ["Agente", "Aleatoria", "Trivial"] + [EXTERNAL[c] for c in cols[3:]]

    body = []
    md.append(f"\n## Grilla τ×β ({alg}, datasets: {', '.join(datasets)})\n")
    md.append("| beta | tau | " + " | ".join(head) + " |")
    md.append("|" + "---|" * (len(head) + 2))
    for beta in betas:
        for i, tau in enumerate(taus):
            vals = [score(tau, beta, c) for c in cols]
            # Bold = best METHOD; the two baselines (columns 1-2) never are.
            finite = [v for c, v in zip(cols, vals)
                      if np.isfinite(v) and c not in ("Random", "Trivial")]
            best = max(finite) if len(finite) > 1 else None
            cells = [rf"\textbf{{{num(v)}}}" if best is not None and v == best
                     and c not in ("Random", "Trivial") else num(v)
                     for c, v in zip(cols, vals)]
            lead = (rf"\multirow{{{len(taus)}}}{{*}}{{{num(beta,1)}}}"
                    if i == 0 else "")
            body.append(f"{lead} & {num(tau,1)} & " + " & ".join(cells) + r" \\")
            md.append(f"| {beta} | {tau} | " + " | ".join(num(v) for v in vals) + " |")
        body.append(r"\midrule")
    if body and body[-1] == r"\midrule":
        body.pop()

    tex = "\n".join([
        r"% GENERATED by analysis/tables/paper_tables.py — do not edit by hand.",
        r"\begin{tabular}{ll" + "r" * len(cols) + "}",
        r"\toprule",
        rf" & & \multicolumn{{{len(cols)}}}{{c}}{{Tasa de éxito (SR)}} \\",
        rf"\cmidrule(lr){{3-{2 + len(cols)}}}",
        r" & & & \multicolumn{2}{c}{Referencias} & \multicolumn{3}{c}{Métodos previos} \\",
        r"\cmidrule(lr){4-5}\cmidrule(l){6-8}",
        r"$\beta$ & $\tau$ & " + " & ".join(head) + r" \\",
        r"\midrule", *body, r"\bottomrule", r"\end{tabular}",
    ]) + "\n"
    (TAB_DIR / "grilla.tex").write_text(tex)


def tabla_grilla_por_grafo(rows, datasets, alg, md):
    """`tab:grilla-grafos`: the τ×β grid one graph at a time, agent vs trivial.

    `tab:grilla` averages the graphs, and an average hides WHERE the trivial
    baseline wins: a small graph and a large one weigh the same in it. Same
    numbers, same `grilla_score`, one dataset per call."""
    taus, betas = GRILLA_TAUS, GRILLA_BETAS
    body = []
    md.append(f"\n## Grilla τ×β por grafo ({alg}): Agente / Trivial\n")
    md.append("| beta | tau | " + " | ".join(f"{d} ag | {d} triv" for d in datasets) + " |")
    md.append("|" + "---|" * (2 * len(datasets) + 2))
    for beta in betas:
        for i, tau in enumerate(taus):
            cells, mdc = [], []
            for ds in datasets:
                a = grilla_score(rows, [ds], alg, tau, beta, "Agent")
                t = grilla_score(rows, [ds], alg, tau, beta, "Trivial")
                # No bold: the trivial is a reference, not a competitor, and the
                # difference itself is what fig:grilla-lineas draws.
                cells += [num(a), num(t)]
                mdc += [num(a), num(t)]
            lead = (rf"\multirow{{{len(taus)}}}{{*}}{{{num(beta,1)}}}"
                    if i == 0 else "")
            body.append(f"{lead} & {num(tau,1)} & " + " & ".join(cells) + r" \\")
            md.append(f"| {beta} | {tau} | " + " | ".join(mdc) + " |")
        body.append(r"\midrule")
    if body and body[-1] == r"\midrule":
        body.pop()

    tops = " & ".join(rf"\multicolumn{{2}}{{c}}{{\texttt{{{d}}}}}" for d in datasets)
    rules = " ".join(rf"\cmidrule(lr){{{3 + 2*k}-{4 + 2*k}}}" for k in range(len(datasets)))
    tex = "\n".join([
        r"% GENERATED by analysis/tables/paper_tables.py — do not edit by hand.",
        r"\begin{tabular}{ll" + "rr" * len(datasets) + "}",
        r"\toprule",
        rf" & & \multicolumn{{{2*len(datasets)}}}{{c}}{{Tasa de éxito (SR)}} \\",
        rf"\cmidrule(lr){{3-{2 + 2*len(datasets)}}}",
        rf" & & {tops} \\",
        rules,
        r"$\beta$ & $\tau$ & " + " & ".join(["Ag.", "Triv."] * len(datasets)) + r" \\",
        r"\midrule", *body, r"\bottomrule", r"\end{tabular}",
    ]) + "\n"
    (TAB_DIR / "grilla_grafos.tex").write_text(tex)


# ── comparación con los métodos externos ──────────────────────────────────────

SEED_SPREAD = 0.2   # max − min SR over seeds that earns a footnote in tab:vs-externos


def seed_spread(can, chosen, ds, alg, beta):
    """Footnote text when the agent's seeds disagree by more than SEED_SPREAD.

    The agent cell is a mean over seeds, and a mean of 0.14, 0.45 and 0.48 (pow,
    β = 0.5, one edit) says nothing about any of them (author, 2026-10-21). The
    note gives each seed's SR and its ADD share from the training log, which is
    what explains the gap there."""
    per = {}
    for r in can:
        if r["method"] == "Agent" and r["model"] in chosen:
            per.setdefault(r["model"], []).append(r["sr"])
    if len(per) < 2:
        return None
    sr = {m: float(np.mean(v)) for m, v in per.items()}
    if max(sr.values()) - min(sr.values()) <= SEED_SPREAD:
        return None
    from src.environment.base import load_graph
    g = load_graph(str(ROOT / "dataset" / "data" / f"{ds}.gml"))
    budget = int(beta * 2 * g.number_of_edges() / g.number_of_nodes())

    def add_share(model):
        seed = model.rsplit("-seed_", 1)[1]
        f = ROOT / "outputs" / "training" / "gated_ppo" / ds / alg / f"seed_{seed}" / "training_results.json"
        ar = json.loads(f.read_text()).get("add_ratio") if f.exists() else None
        return float(np.mean(ar[-20:])) if ar else float("nan")

    ranked = sorted(sr.items(), key=lambda kv: kv[1])
    parts = [f"{num(v)} ({num(100 * add_share(m), 0)}\\,\\% de agregados)"
             for m, v in ranked]
    why = (" La que solo agrega aristas casi no oculta a nadie, porque con tan pocas "
           "modificaciones un agregado casi nunca alcanza y un corte sí."
           if add_share(ranked[0][0]) > 0.95 else "")
    unit = "modificación" if budget == 1 else "modificaciones"
    return (rf"\texttt{{{ds}}}, $\beta = {num(beta, 1)}$: presupuesto de ${budget}$ {unit}. "
            rf"Media de {len(sr)} semillas muy distintas entre sí: "
            + ", ".join(parts[:-1]) + " y " + parts[-1]
            + "." + why)


def tabla_vs_externos(rows, md, datasets=("kar", "words", "vote", "pow"),
                      alg="greedy", tau=0.5, betas=(0.5, 1.0)):
    """`tab:vs-externos`: SR per (graph, β) against the three external methods.

    This table was HAND-TYPED into `cap6_experimentos.tex` for most of the
    project's life and went stale every time the grid was re-run — the fifth
    instance of that defect and the last one left. It is generated now.

    Two things it does that the hand-typed version did not:
      * a **Trivial** column. The whole argument of `ch:floors` is that the
        degenerate strategy is the bar to beat, and a comparison table without
        it is the exact reading the thesis warns against.
      * a provenance mark on the agent column, because on `kar`, `words` and
        `pow` no agent was ever trained and the number is a TRANSFERRED policy.
    """
    body, seen_transfer, notes, plot_rows = [], False, [], []
    md.append(f"\n## vs. externos ({alg}, τ={tau})\n")
    md.append("| grafo | beta | agente | n | DRL original | nabla-CMH | nabla-proy | aleatoria | trivial |")
    md.append("|" + "---|" * 9)
    for ds in datasets:
        first = True
        for beta in betas:
            cell = [r for r in rows if r["dataset"] == ds and r["alg"] == alg
                    and r["tau"] == tau and r["beta"] == beta]
            can = canonical(cell)
            models = {r["model"] for r in can
                      if not r["model"].startswith("external-")}
            chosen, home = pick_models(models, ds, alg, select=True) if models else ([], True)
            if not home and chosen:
                seen_transfer = True

            def ours(meth):
                v = [r["sr"] for r in can
                     if r["method"] == meth and r["model"] in chosen]
                return float(np.mean(v)) if v else float("nan")

            vals = {"Agente": ours("Agent")}
            spread = seed_spread(can, chosen, ds, alg, beta)
            for k, lbl in EXTERNAL.items():
                v = [r["sr"] for r in cell if r["model"] == k
                     and r["method"] not in ("Random", "Trivial")]
                vals[lbl] = float(np.mean(v)) if v else float("nan")
            vals["Aleatoria"] = ours("Random")
            vals["Trivial"] = ours("Trivial")

            order = ["Agente", *EXTERNAL.values(), "Aleatoria", "Trivial"]
            # Bold = best METHOD. The baselines are references (sec:baselines)
            # and are never bold, even where they score higher.
            meth = ["Agente", *EXTERNAL.values()]
            finite = [vals[k] for k in meth if np.isfinite(vals[k])]
            best = max(finite) if finite else None
            cells = []
            for k in order:
                v = vals[k]
                txt = num(v)
                if best is not None and k in meth and np.isfinite(v) and v == best:
                    txt = rf"\textbf{{{txt}}}"
                if k == "Agente" and spread:
                    txt += r"$^{*}$"
                cells.append(txt)
            if spread:
                notes.append(spread)
            mark = "" if home else r"$^{\dagger}$"
            lead = (rf"\multirow{{{len(betas)}}}{{*}}{{\texttt{{{ds}}}{mark}}}"
                    if first else "")
            # The budget in edits beside beta (Esteban, 2026-10-21: compare at
            # equal budget, not at equal beta). Same rule as the env:
            # max(1, floor(beta * 2M/N)).
            n_, m_ = graph_size(ds)
            budget = max(1, int(beta * 2 * m_ / n_))
            body.append(f"{lead} & {num(beta,1)} & {budget} & " + " & ".join(cells) + r" \\")
            plot_rows.append({"dataset": ds, "beta": beta, "budget": budget,
                              "home": home, **vals})
            md.append(f"| {ds} | {beta} | {num(vals['Agente'])} | "
                      f"{len([r for r in can if r['method']=='Agent' and r['model'] in chosen])} | "
                      + " | ".join(num(vals[k]) for k in order[1:]) + " |")
            first = False
        body.append(r"\midrule")
    if body and body[-1] == r"\midrule":
        body.pop()

    # The two footer rows: mean NMI over the same cells, and wall-clock on the
    # one cell every method covers at the canonical operating point.
    def mean_nmi(who):
        acc = []
        for ds in datasets:
            for beta in betas:
                cell = [r for r in rows if r["dataset"] == ds and r["alg"] == alg
                        and r["tau"] == tau and r["beta"] == beta]
                if who in EXTERNAL:
                    v = [r["nmi"] for r in cell if r["model"] == who
                         and r["method"] not in ("Random", "Trivial")]
                else:
                    can = canonical(cell)
                    models = {r["model"] for r in can
                              if not r["model"].startswith("external-")}
                    chosen, _ = pick_models(models, ds, alg, select=True) if models else ([], True)
                    v = [r["nmi"] for r in can
                         if r["method"] == who and r["model"] in chosen]
                if v:
                    acc.append(float(np.mean(v)))
        return float(np.mean(acc)) if acc else float("nan")

    # Mean NMI over the same cells, as a footer row. Wall-clock moved to its
    # own table (`tabla_tiempos`), which covers fb-75 too. Never bold: the mean
    # runs over failures too, which barely edit the graph, so a method that fails
    # more scores higher and "best NMI" is not a ranking (the baselines lead it).
    keys = ["Agent", *EXTERNAL.keys(), "Random", "Trivial"]
    nmis = [mean_nmi(k) for k in keys]
    body += [r"\midrule",
             r"\multicolumn{9}{@{}l}{\textit{NMI, media de las celdas}} \\",
             r"\cmidrule(l){1-9}",
             r"\multicolumn{3}{l}{} & " + " & ".join(num(v) for v in nmis) + r" \\"]

    ncol = 7
    tex = "\n".join([
        r"% GENERATED by analysis/tables/paper_tables.py — do not edit by hand.",
        r"\begin{tabular}{ll" + "r" * ncol + "}",
        r"\toprule",
        r" & & & \multicolumn{4}{c}{Métodos} & \multicolumn{2}{c}{Referencias} \\",
        r"\cmidrule(lr){4-7}\cmidrule(l){8-9}",
        r" & & Presup. & & DRL & & & & \\",
        r"Grafo & $\beta$ & (modif.) & Agente & original & $\nabla$-CMH & $\nabla$-proy. "
        r"& Aleatoria & Trivial \\",
        r"\midrule",
        # Name the metric in the table itself, not only in the caption (R42).
        r"\multicolumn{9}{@{}l}{\textit{Tasa de éxito (SR)}} \\",
        r"\cmidrule(l){1-9}",
        *body, r"\bottomrule", r"\end{tabular}",
    ]) + "\n"
    for note in notes:
        tex += "\n\\smallskip\n{\\footnotesize $^{*}$ " + note + "}\n"
    if seen_transfer:
        tex += ("\n\\smallskip\n{\\footnotesize $^{\\dagger}$ Ningún agente fue "
                "entrenado en ese grafo: la columna \\emph{Agente} es una "
                "política transferida, sin reentrenar.}\n")
    (TAB_DIR / "vs_externos.tex").write_text(tex)
    from analysis.plotdata import dump
    dump("vs_externos", plot_rows)
    return True


# ── transferencia entre detectores ────────────────────────────────────────────

def transfer_det_grid(rows, dataset, tau=0.5):
    """{(train, test): (mean gain, sd, n seeds)} plus the detector order, or
    (None, algs) when there is nothing to cross."""
    algs = [a for a in ALG_ORDER
            if any(r["dataset"] == dataset and r["alg"] == a for r in rows)]
    # τ MUST be pinned. Filtering on `beta is None` alone pools τ = 0,3 / 0,5 /
    # 0,8 into one cell, which is three different problems averaged together —
    # the same silent-population-widening defect the analysis layer has been
    # bitten by before.
    # Only per-step detection. A cell measured on the logarithmic schedule
    # reports an episode that succeeded at step 3 as costing 4, so its HE is a
    # LOWER BOUND; pooling the two schedules for the same (model, detector) mixes
    # two different measurements of the same quantity.
    sel = [r for r in rows if r["dataset"] == dataset and r["beta"] is None
           and r["tau"] == tau and r["he_exact"]]
    if not sel or len(algs) < 2:
        return None, algs

    grid = {}
    for train in algs:
        for test in algs:
            cell = canonical([r for r in sel if r["alg"] == test
                              and r["model"].startswith(f"{dataset}-{train}-seed_")])
            if not cell:
                continue
            # Pair the gain WITHIN each seed: agent and both floors ran on the
            # same target sequence, so the per-seed difference cancels the seed
            # variance. Averaging the three columns separately would not.
            by_seed = defaultdict(dict)
            for r in cell:
                by_seed[r["model"]][r["method"]] = r["he"]
            gains = [v["Agent"] - max(v["Random"], v["Trivial"])
                     for v in by_seed.values()
                     if {"Agent", "Random", "Trivial"} <= set(v)]
            if not gains:
                continue
            sd = float(np.std(gains, ddof=1)) if len(gains) > 1 else 0.0
            grid[(train, test)] = (float(np.mean(gains)), sd, len(gains))
    return (grid or None), algs


def tabla_transfer_det(rows, datasets, md, tau=0.5):
    """Train on one detector, evaluate on another, one block per SOURCE graph.

    Reported as a gain over the destination's own floor, never as a raw score:
    a raw off-diagonal number measures the DESTINATION, not the transfer.
    Since 2026-09-17 the matrix is built for every source graph that has crossed
    cells (vote, and polb/football from `test_detector_transfer_small`), so the
    claim is not a single-graph one. Graphs with no crossed cell are skipped.
    """
    if isinstance(datasets, str):
        datasets = [datasets]
    grids = []
    for ds in datasets:
        grid, algs = transfer_det_grid(rows, ds, tau)
        if grid:
            grids.append((ds, grid, algs))
    if not grids:
        return False
    # Rows are the detectors we TRAINED on; columns are every detector we
    # EVALUATED on. They are not the same set — nothing was trained on
    # walktrap, and dropping it from the columns would throw away the only
    # genuinely unseen detector in the matrix.
    present = [a for a in ALG_ORDER
               if any(k[1] == a for _, g, _ in grids for k in g)]
    multi = len(grids) > 1
    body = []
    for i, (ds, grid, algs) in enumerate(grids):
        rows_ = [a for a in algs if any(k[0] == a for k in grid)]
        md.append(f"\n## Transferencia entre algoritmos de detección ({ds}, β no acotado)\n")
        md.append("| entrena \\ evalúa | " + " | ".join(present) + " |")
        md.append("|" + "---|" * (len(present) + 1))
        if multi and i:
            body.append(r"\midrule")
        for j, train in enumerate(rows_):
            cells, mdc = [], []
            for test in present:
                if (train, test) not in grid:
                    cells.append("n/d"); mdc.append("n/d"); continue
                gain, sd, n = grid[(train, test)]
                txt = rf"${num(gain)} \pm {num(sd)}$" if n > 1 else rf"${num(gain)}$"
                cells.append(rf"\mathbf{{{txt}}}".replace(r"\mathbf{$", r"$\mathbf{").replace("$}", "}$")
                             if train == test else txt)
                mdc.append(f"{gain:+.3f} ± {sd:.3f} (n={n})")
            lead = ([rf"\texttt{{{ds}}}" if j == 0 else ""] if multi else [])
            body.append(" & ".join(lead + [rf"\texttt{{{train}}}"] + cells) + r" \\")
            md.append(f"| {train} | " + " | ".join(mdc) + " |")

    lead_cols = "ll" if multi else "l"
    head_lead = "Grafo & Entrenado con" if multi else "Entrenado con"
    skip = 2 if multi else 1
    tex = "\n".join([
        r"% GENERATED by analysis/tables/paper_tables.py — do not edit by hand.",
        r"\begin{tabular}{" + lead_cols + "r" * len(present) + "}",
        r"\toprule",
        (" & " * skip) + r"\multicolumn{" + str(len(present)) + r"}{c}{Ganancia de HE, evaluado con} \\",
        r"\cmidrule(lr){" + str(skip + 1) + "-" + str(len(present) + skip) + "}",
        head_lead + " & " + " & ".join(rf"\texttt{{{a}}}" for a in present) + r" \\",
        r"\midrule", *body, r"\bottomrule", r"\end{tabular}",
    ]) + "\n"
    (TAB_DIR / "transfer_det.tex").write_text(tex)
    return True


# ── general contra el especialista del grafo ─────────────────────────────────

def tabla_gen_vs_home(rows, md, tau=0.5):
    """tab:gen-vs-home — the generalist against the specialist TRAINED ON the
    destination, on that destination.

    The other comparison (tab:gen-vs-spec, transfer_report's doubly-neutral
    table) removes the home specialist so both sides arrive by transfer; that
    answers "does pooling transfer better?" but never asks the question a reader
    asks first: is one policy over many graphs as good AT HOME as the agent that
    only ever saw that graph? Here the specialist plays at home, and whether the
    GENERALIST also trained on that graph is flagged, because it splits the table
    into two different questions.

    Same gain as everywhere else (HE minus the destination's best floor, paired
    within each policy), means over each side's own seeds.
    """
    import re
    from analysis.reports.transfer_report import generalist_train_pool
    pool = {ds for ds, _ in generalist_train_pool()}
    cells = defaultdict(lambda: defaultdict(dict))
    for r in rows:
        if r["beta"] is None and r["tau"] == tau and r["he_exact"]:
            cells[(r["dataset"], r["alg"])][r["model"]][r["method"]] = r["he"]

    sgn = lambda x: ("+" if x >= 0 else "") + num(x)

    def gains(models, mods):
        out = []
        for m in models:
            v = mods[m]
            if {"Agent", "Random", "Trivial"} <= set(v):
                out.append(v["Agent"] - max(v["Random"], v["Trivial"]))
        return out

    body, md_rows = [], []
    for (ds, alg), mods in sorted(cells.items()):
        gen = gains([m for m in mods if is_generalist(m)], mods)
        home = gains([m for m in mods
                      if re.fullmatch(rf"{re.escape(ds)}-{alg}-seed_\d+", m)], mods)
        if not gen or not home:
            continue
        d = float(np.mean(gen) - np.mean(home))
        md_rows.append((ds, alg, np.mean(gen), len(gen), np.mean(home), len(home), d,
                        ds in pool))
    if not md_rows:
        return False
    # the graphs the generalist also trained on first, then the ones it visits
    md_rows.sort(key=lambda r: (not r[7], -r[6]))
    md.append(f"\n## General contra el especialista del grafo (τ={tau}, β no acotado)\n")
    md.append("| destino | general (n) | especialista del grafo (n) | Δ | destino en el pool |")
    md.append("|---|---|---|---|---|")
    prev = None
    for ds, alg, g, ng, h, nh, d, in_pool in md_rows:
        if prev is not None and prev != in_pool:
            body.append(r"\midrule")
        prev = in_pool
        mark = "" if in_pool else r"$^{\dagger}$"
        body.append(rf"\texttt{{{ds}}}/{alg}{mark} & ${sgn(g)}$ ({ng}) & "
                    rf"${sgn(h)}$ ({nh}) & ${sgn(d)}$ \\")
        md.append(f"| {ds}/{alg} | {g:+.3f} ({ng}) | {h:+.3f} ({nh}) | {d:+.3f} | "
                  f"{'sí' if in_pool else 'no'} |")
    mean = float(np.mean([r[6] for r in md_rows]))
    md.append(f"\n**Δ medio sobre {len(md_rows)} celdas: {mean:+.3f}**")
    tex = "\n".join([
        r"% GENERATED by analysis/tables/paper_tables.py — do not edit by hand.",
        r"\begin{tabular}{lrrr}", r"\toprule",
        r" & \multicolumn{3}{c}{Ganancia de HE sobre la baseline} \\", r"\cmidrule(lr){2-4}",
        r"Destino & General & Especialista & Diferencia \\",
        r"\midrule", *body,
        r"\midrule",
        rf"Media & & & ${sgn(mean)}$ \\",
        r"\bottomrule", r"\end{tabular}"]) + "\n"
    (TAB_DIR / "gen_vs_home.tex").write_text(tex)
    from analysis.plotdata import dump
    dump("gen_vs_home", [dict(zip(("dataset", "alg", "gen", "n_gen", "home", "n_home",
                                   "diff", "in_pool"), r)) for r in md_rows])
    return True


def tabla_overlapping_transfer(md, graph="football", detector="demon", crisp="greedy",
                               tau=0.5):
    """tab:overlapping-transfer — crisp-trained agents evaluated under DEMON.

    Hand-typed until 2026-09-17, when its rows turned out to match no run on
    disk. Reads the evaluation cells `test.py --algs demon` writes: agents
    trained with the crisp detector (transferred) against agents trained under
    DEMON, on the same target sequence, with both floors replayed there.
    """
    from analysis.reports.testing_report import load_cells, summarize
    import re
    rows = [r for r in summarize(load_cells(dataset_filter=[graph],
                                            alg_filter=[detector]))
            if r["tau"] == tau and r["beta"] is None and r["he_exact"]]
    if not rows:
        return False
    by_model = defaultdict(dict)
    for r in rows:
        by_model[r["model"]][r["method"]] = r
    floors = [max(v["Random"]["he"], v["Trivial"]["he"])
              for v in by_model.values() if {"Random", "Trivial"} <= set(v)]
    if not floors:
        return False
    body, md_rows = [], []
    for origin, label in ((crisp, f"{crisp}"), (detector, f"{detector}")):
        block = []
        for m in sorted(by_model):
            if not re.fullmatch(rf"{re.escape(graph)}-{re.escape(origin)}-seed_\d+", m):
                continue
            v = by_model[m]
            if not {"Agent", "Random", "Trivial"} <= set(v):
                continue
            a = v["Agent"]
            gain = a["he"] - max(v["Random"]["he"], v["Trivial"]["he"])
            block.append((m.rsplit("_", 1)[1], a["sr"], a["he"], a["steps"], gain))
        if not block:
            continue
        name = "FastGreedy" if origin == "greedy" else origin.upper()
        if body:
            body.append(r"\midrule")
        for seed, sr, he, st, g in block:
            body.append(rf"{name}, sem.\ {seed} & ${num(sr)}$ & ${num(he)}$ & "
                        rf"${num(st, 1)}$ & ${'+' if g >= 0 else ''}{num(g)}$ \\")
        arr = np.array([b[1:] for b in block], dtype=float)
        body.append(rf"\textbf{{media}} & ${num(arr[:, 0].mean())}$ & "
                    rf"$\mathbf{{{num(arr[:, 1].mean())}}}$ & "
                    rf"$\mathbf{{{num(arr[:, 2].mean(), 1)}}}$ & "
                    rf"$\mathbf{{{'+' if arr[:, 3].mean() >= 0 else ''}{num(arr[:, 3].mean())}}}$ \\")
        md_rows.append((name, len(block), arr[:, 1].mean(), arr[:, 3].mean()))
    if len(md_rows) < 2:
        return False
    md.append(f"\n## Transferencia a comunidades superpuestas ({graph}, {detector}, τ={tau})\n")
    md.append("| entrenado bajo | políticas | HE media | ganancia media |")
    md.append("|---|---|---|---|")
    for name, n, he, g in md_rows:
        md.append(f"| {name} | {n} | {he:.3f} | {g:+.3f} |")
    tex = "\n".join([
        r"% GENERATED by analysis/tables/paper_tables.py — do not edit by hand.",
        r"\begin{tabular}{lrrrr}", r"\toprule",
        r"Entrenado bajo & SR & $\mathrm{HE}$ & Modificaciones & Ganancia de HE \\",
        r"\midrule", *body, r"\bottomrule", r"\end{tabular}"]) + "\n"
    (TAB_DIR / "overlapping_transfer.tex").write_text(tex)
    return True


# ── transferencia a LFR ──────────────────────────────────────────────────────

def resumen_general_validacion(md):
    """The generalist on its HELD-OUT graphs (`sec:res-2x2`): SR and HE lift per
    (graph, detector, seed) at the SELECTED checkpoint, from the training logs.

    These numbers lived only in prose for a month and went stale (+0.081 / +0.333
    were from an archived run; 2026-10-16). Selection is the base trainer's rule,
    best validation HE (ties: lower mean similarity), so the row picked here is
    the one `best.pth` was saved from."""
    import json
    rows = []
    for f in sorted((ROOT / "outputs" / "training" / "gated_ppo" / "generalist").glob("seed_*/training_results.json")):
        if f.parent.name == "seed_90" or not f.parent.name[5:].isdigit():
            continue                          # pilot, or a tagged retrain
        val = json.loads(f.read_text()).get("val") or []
        if not val:
            continue
        v = max(val, key=lambda v: (v.get("hiding_efficiency", -1), -v.get("mean_sim", 0)))
        for e in v["per_env"]:
            rows.append((f.parent.name, e["graph"], e["alg"], e["sr"],
                         e["hiding_efficiency"] - e["floor_he"], e["n"], v["episode"]))
    if not rows:
        return False
    lift = np.array([r[4] for r in rows])
    md += ["\n## Política general sobre sus grafos de validación (checkpoint elegido)\n",
           f"{len(rows)} celdas; SR = 1 en {sum(r[3] == 1 for r in rows)}; "
           f"ganancia de HE media {lift.mean():+.3f}, mín {lift.min():+.3f}, máx {lift.max():+.3f}", "",
           "| semilla | episodio | grafo | alg | n | SR | ganancia HE |", "|---|---|---|---|---|---|---|"]
    md += [f"| {s_} | {ep} | {g} | {a} | {n} | {sr:.3f} | {l:+.3f} |"
           for s_, g, a, sr, l, n, ep in rows]
    return True


def resumen_lfr(rows, md, tau=0.5):
    """Gain of the vote-trained specialists on the LFR sweeps (sec:transfer-dataset).

    In real graphs destination size and baseline strength move together; the mu
    sweep (N=500) moves structure alone and the size sweep (mu=0.3) moves size
    alone. Markdown only: the thesis quotes these in prose. Same gain as every
    transfer number, paired within each policy: HE - max(random, trivial).
    """
    import re
    sel = [r for r in rows if r["dataset"].startswith("lfr-") and r["beta"] is None
           and r["tau"] == tau and r["he_exact"]
           and re.fullmatch(r"vote-(greedy|louvain)-seed_\d+", r["model"])]
    if not sel:
        return False
    cells = defaultdict(lambda: defaultdict(dict))
    for r in sel:
        cells[(r["alg"], r["dataset"])][r["model"]][r["method"]] = r["he"]
    md.append(f"\n## Transferencia desde vote a grafos LFR (τ={tau}, β no acotado, gc 1)\n")
    md.append("| algoritmo de detección | grafo | políticas | baseline (HE) | ganancia media | sd |")
    md.append("|---|---|---|---|---|---|")
    order = lambda ds: (ds.split("-")[1].rstrip("0123456789."), float(re.sub(r"[a-z-]", "", ds)))
    for (alg, ds) in sorted(cells, key=lambda k: (k[0], order(k[1]))):
        v = [x for x in cells[(alg, ds)].values() if {"Agent", "Random", "Trivial"} <= set(x)]
        if not v:
            continue
        gains = [x["Agent"] - max(x["Random"], x["Trivial"]) for x in v]
        base = [max(x["Random"], x["Trivial"]) for x in v]
        sd = float(np.std(gains, ddof=1)) if len(gains) > 1 else 0.0
        md.append(f"| {alg} | {ds} | {len(v)} | {np.mean(base):.3f} | {np.mean(gains):+.3f} | {sd:.3f} |")
    return True


# ── comunidades superpuestas ─────────────────────────────────────────────────

def tabla_overlapping(md, graphs=("football", "polb"), detector="demon"):
    """tab:overlapping, from the training logs (the table was hand-typed until
    2026-09-17 and quoted a seed that no longer existed).

    Per run: the validation pass with the best HE (what checkpoint selection
    uses), its SR, and the trivial baseline measured on the same validation
    nodes at the start of training. Gain = agent HE minus trivial HE, averaged
    over seeds.

    ONE row per (graph, PROBLEM VERSION), and no crisp row. Two things this
    table deliberately does NOT do:

    * It does not carry a FastGreedy reference row. Until 2026-09-19 it did,
      "as a reference", which put a partition number and an overlapping number
      in one table under one gain column — two different goals, and under
      overlap a different NMI estimator. An agent trained with an overlapping
      detector is evaluated with an overlapping one, full stop; the crisp
      -> overlap question has its own subsection (`sec:overlapping-transfer`).
    * It does not pool the two overlapping PROBLEMS. `one` (escape the
      targeted community C_i, the untagged runs) and `all` (escape every
      membership, the `ovall` runs) differ in goal predicate AND in REMOVE
      support, and each is scored against the degenerate strategy that matches
      it -- which the trainer produces automatically, since its trivial policy
      cuts whatever `env.inside_set` holds.
    """
    import json
    logs = ROOT / "outputs" / "training" / "gated_ppo"

    def cell(ds, alg, tag=""):
        runs = []
        pattern = f"seed_[0-9]_{tag}" if tag else "seed_[0-9]"
        for d in sorted((logs / ds / alg).glob(pattern)):
            if d.name.startswith("seed_90"):
                continue
            f = d / "training_results.json"
            if not f.exists():
                continue
            res = json.loads(f.read_text())
            val = [v for v in res.get("val", []) if v.get("hiding_efficiency") is not None]
            triv = res.get("trivial_baseline_val") or {}
            if not val or triv.get("hiding_efficiency") is None:
                continue
            best = max(val, key=lambda v: v["hiding_efficiency"])
            runs.append((best["sr"], best["hiding_efficiency"], triv["sr"],
                         triv["hiding_efficiency"], best.get("n"), d.name))
        return runs

    VERSIONS = (("", "una pertenencia"), ("ovall", "total"))
    body, found, plot_rows = [], False, []
    md.append("\n## Comunidades superpuestas (validación)\n")
    md.append("| grafo | problema | semillas | SR ag. | HE ag. | SR triv. | HE triv. | ganancia |")
    md.append("|" + "---|" * 8)
    for i, ds in enumerate(graphs):
        if i and body:
            body.append(r"\midrule")
        for tag, label in VERSIONS:
            runs = cell(ds, detector, tag)
            if not runs:
                continue
            found = True
            a = np.array([r[:4] for r in runs], dtype=float)
            gain = a[:, 1] - a[:, 3]
            plot_rows += [dict(dataset=ds, problem=tag or "one", seed=r[5], sr=r[0], he=r[1],
                               triv_sr=r[2], triv_he=r[3], n=r[4]) for r in runs]
            sd = rf" \pm {num(float(np.std(gain, ddof=1)))}" if len(runs) > 1 else ""
            body.append(rf"\texttt{{{ds}}} & {label} & ${len(runs)}$ & ${num(a[:, 0].mean())}$ & "
                        rf"${num(a[:, 1].mean())}$ & ${num(a[:, 2].mean())}$ & "
                        rf"${num(a[:, 3].mean())}$ & ${num(float(gain.mean()))}{sd}$ \\")
            md.append(f"| {ds} | {label} | {len(runs)} | {a[:,0].mean():.3f} | {a[:,1].mean():.3f} | "
                      f"{a[:,2].mean():.3f} | {a[:,3].mean():.3f} | {gain.mean():+.3f} |")
    if not found:
        return False
    tex = "\n".join([
        r"% GENERATED by analysis/tables/paper_tables.py — do not edit by hand.",
        r"\begin{tabular}{llrrrrrr}",
        r"\toprule",
        r" & & & \multicolumn{2}{c}{Agente} & \multicolumn{2}{c}{Trivial} & \\",
        r"\cmidrule(lr){4-5}\cmidrule(lr){6-7}",
        r"Grafo & Problema & Semillas & SR & $\mathrm{HE}$ & SR & $\mathrm{HE}$ & Ganancia de HE \\",
        r"\midrule", *body, r"\bottomrule", r"\end{tabular}",
    ]) + "\n"
    (TAB_DIR / "overlapping.tex").write_text(tex)
    from analysis.plotdata import dump
    dump("superpuestas", plot_rows)
    return True


# ── figura: F1 contra tiempo ──────────────────────────────────────────────────

def graph_size(dataset):
    """(N, M) after `load_graph`'s LCC rule, the numbers every table uses."""
    from src.environment.base import load_graph
    g = load_graph(str(ROOT / "dataset" / "data" / f"{dataset}.gml"))
    return g.number_of_nodes(), g.number_of_edges()


def tabla_tiempos(md, datasets=("kar", "words", "vote", "pow", "fb-75"), tau=0.5, beta=1.0):
    """`tab:tiempos`: ms per episode, our agent against the previous methods,
    EPISODE-PAIRED with the original DRL agent's re-run.

    The original agent's run defines the target list of each graph (300
    episodes, except fb-75: 15, under Louvain, the only external run there).
    Our agent is timed on exactly those episodes: the policies `pick_models`
    chooses for the cell (its own, else the generalist), on evaluations whose
    target sequence starts with the external one, averaged over the shared
    prefix. This table used to be typed by hand, and its fb-75 row averaged two
    transferred 15-episode runs while the other rows used one policy; on fb-75
    the cell's own policy now exists and is used, as everywhere else.
    """
    from analysis.reports.testing_report import is_pilot_model
    by = defaultdict(list)                    # (ds, alg) -> [(env, data)]
    for env, data in load_cells(dataset_filter=set(datasets)):
        if env.get("tau") == tau and env.get("beta") == beta:
            by[(env["dataset"], env["detection_alg"])].append((env, data))

    rows_out, md_rows = [], []
    for ds in datasets:
        alg = next((a for a in ("greedy", "louvain")
                    if any(e["model"] == "external-drl-agent" for e, _ in by[(ds, a)])), None)
        if alg is None:
            continue
        ext = {}
        for env, data in by[(ds, alg)]:
            if env["model"] in EXTERNAL:
                m = next(v for k, v in data.items() if k != "env" and isinstance(v, dict))
                ext[env["model"]] = m
        T = ext["external-drl-agent"]["target_node"]
        n = len(T)
        cand = defaultdict(list)              # model -> [Agent dict]
        for env, data in by[(ds, alg)]:
            model = env["model"]
            if model.startswith("external-") or "-seed_" not in model:
                continue
            run = "seed_" + model.split("-seed_", 1)[1]
            if variant_of(run) != "single" or is_pilot_model(model) or "Agent" not in data:
                continue
            if data["Agent"]["target_node"][:n] == T:
                cand[model].append(data)
        chosen, _ = pick_models(set(cand), ds, alg)
        if not chosen:
            continue
        per_model, base = [], defaultdict(list)
        for model in chosen:
            d = max(cand[model], key=lambda x: len(x["Agent"]["goal"]))
            m = d["Agent"]
            per_model.append((float(np.mean(m["time"][:n])), float(np.mean(m["steps"][:n]))))
            # The baselines ran in the same evaluation, on the same targets
            # (author, 2026-10-28: they are competitors and go on fig:tiempos).
            for b in ("Random", "Trivial"):
                if b in d and d[b].get("target_node", [])[:n] == T and "time" in d[b]:
                    base[b].append(float(np.mean(d[b]["time"][:n])))
        t_ag = float(np.mean([t for t, _ in per_model])) * 1000
        st_ag = float(np.mean([s_ for _, s_ in per_model]))
        t_ra = float(np.mean(base["Random"])) * 1000 if base["Random"] else float("nan")
        t_tr = float(np.mean(base["Trivial"])) * 1000 if base["Trivial"] else float("nan")
        t_drl = float(np.mean(ext["external-drl-agent"]["time"])) * 1000
        st_drl = float(np.mean(ext["external-drl-agent"]["steps"]))
        cmh = ext.get("external-nabla-cmh")
        t_cmh = (float(np.mean(cmh["time"])) * 1000
                 if cmh is not None and cmh["target_node"] == T else float("nan"))
        N, M = graph_size(ds)
        rows_out.append((ds, alg, n, N, M, t_ag, t_drl, t_cmh, t_ra, t_tr))
        md_rows.append(f"| {ds} | {alg} | {n} | {', '.join(chosen)} | {N} | {M} | "
                       f"{t_ag:.1f} | {t_drl:.1f} | {t_cmh:.1f} | {t_drl / t_ag:.1f} | "
                       f"{t_cmh / t_ag:.1f} | {st_ag:.1f} | {st_drl:.1f} |")
    if not rows_out:
        return False

    def ms(v):
        if not np.isfinite(v):
            return "n/d"
        nd = 0 if v >= 1000 else 1
        return "$" + f"{v:,.{nd}f}".replace(",", "X").replace(".", "{,}").replace("X", "{.}") + "$"

    def fac(v):
        return "n/d" if not np.isfinite(v) else f"${v:.1f}".replace(".", "{,}") + r"\times$"

    def thousands(v):
        return "$" + f"{v:,d}".replace(",", "{.}") + "$"

    def ms_best(v, row):
        # Bold the fastest method of the row (Gabriel, 2026-10-20), like the
        # best-method bold of tab:publicados.
        t = ms(v)
        return r"$\mathbf{" + t[1:-1] + "}$" if np.isfinite(v) and v == min(row) else t

    body = []
    for ds, alg, n, N, M, t_ag, t_drl, t_cmh, _, _ in rows_out:
        row = [x for x in (t_ag, t_drl, t_cmh) if np.isfinite(x)]
        body.append(rf"\texttt{{{ds}}} & {thousands(N)} & {thousands(M)} & "
                    rf"${n}$ & {ms_best(t_ag, row)} & {ms_best(t_drl, row)} & {ms_best(t_cmh, row)} & "
                    rf"{fac(t_drl / t_ag)} & {fac(t_cmh / t_ag)} \\")
    tex = "\n".join([
        r"% GENERATED by analysis/tables/paper_tables.py — do not edit by hand.",
        r"\begin{tabular}{lrrrrrrrr}",
        r"\toprule",
        r" & & & & \multicolumn{3}{c}{Milisegundos por episodio} & "
        r"\multicolumn{2}{c}{Factor sobre el agente} \\",
        r"\cmidrule(lr){5-7}\cmidrule(l){8-9}",
        r"Grafo & $N$ & $M$ & Episodios & Agente & DRL original & $\nabla$-CMH "
        r"& DRL original & $\nabla$-CMH \\",
        r"\midrule", *body, r"\bottomrule", r"\end{tabular}",
    ]) + "\n"
    (TAB_DIR / "tiempos.tex").write_text(tex)
    from analysis.plotdata import dump
    dump("tiempos", [dict(zip(("dataset", "alg", "episodes", "N", "M", "agent_ms",
                               "drl_ms", "cmh_ms", "random_ms", "trivial_ms"), r))
                     for r in rows_out])
    md += [f"\n## Tiempo por episodio (τ={tau}, β={beta}), pareado con el DRL original\n",
           "| grafo | alg | episodios | políticas | N | M | agente ms | DRL ms | ∇-CMH ms "
           "| DRL/agente | ∇-CMH/agente | modif. agente | modif. DRL |",
           "|" + "---|" * 13, *md_rows]
    return True



# ── transferencia a fb-75 ─────────────────────────────────────────────────────

def tabla_fb75(md, dataset="fb-75", alg="louvain", tau=0.5, n_boot=5000):
    """`tab:fb75`: every non-pilot, default-architecture policy evaluated on
    fb-75/louvain, unbounded, per-step goal checks (`beta_none/gc_1`).

    One row per KIND of policy (trained on fb-75, transferred specialists of one
    source cell, the generalist), averaged over its seeds, and each row carries
    the two baselines replayed IN THE SAME RUNS as its agent. Until 2026-10-20 the
    table had one row per seed and gave the baselines as a min-max range over all
    runs: Louvain is stochastic, so the baselines move from run to run on the same
    targets (trivial is deterministic and still spans ~0.29 to ~0.45 HE), and a
    range detached from its row hid which baseline each agent had to beat.

    The gain is HE(agent) − max(HE random, HE trivial), per seed, averaged over
    the row's seeds. Its CI is a paired bootstrap over target nodes: every run
    uses the same target sequence, so one draw of node indices is applied to the
    agent and both baselines of every seed in the row.
    """
    import json
    from analysis.reports.testing_report import TEST_ROOT, is_pilot_model

    def per_node(m):
        g = np.asarray(m["goal"], float)
        st = np.asarray(m["steps"], float)
        dg = np.maximum(np.asarray(m["degree"], float), 1)
        return np.where(g > 0, np.maximum(0.0, 1 - st / dg), 0.0), g

    runs = []
    for f in sorted(TEST_ROOT.glob(f"*/{dataset}/{alg}/node_hiding/tau_{tau}/"
                                   "beta_none/gc_1/evaluation_node_hiding.json")):
        d = json.loads(f.read_text())
        model = d["env"]["model"]
        if model.startswith("external-") or is_pilot_model(model):
            continue
        if model.startswith("generalist") and not is_generalist(model):
            continue
        if "-seed_" not in model or variant_of(
                "seed_" + model.split("-seed_", 1)[1]) != "single":
            continue
        if not {"Agent", "Random", "Trivial"} <= set(d):
            continue
        # The bootstrap pairs episodes by index: refuse a run whose three
        # methods did not see the same target sequence.
        tn = [d[k].get("target_node") for k in ("Agent", "Random", "Trivial")]
        if tn[0] is not None and not (tn[0] == tn[1] == tn[2]):
            print(f"  fb75: {model} skipped, methods saw different targets")
            continue
        runs.append((model, {k: per_node(d[k]) for k in ("Agent", "Random", "Trivial")}))
    if not runs:
        return False
    n = {len(m["Agent"][0]) for _, m in runs}
    if len(n) != 1:
        print(f"  fb75: runs have different episode counts {n}, not pairable")
        return False
    n = n.pop()

    home = f"{dataset}-{alg}-seed_"
    alg_es = {"greedy": "FastGreedy", "louvain": "Louvain", "walktrap": "Walktrap"}

    def kind(model):
        if model.startswith(home):
            return (0, rf"\texttt{{{dataset}}}, {alg_es.get(alg, alg)}")
        if model.startswith("generalist-"):
            return (2, "varios grafos (general)")
        src = model.split("-seed_", 1)[0]
        sds, salg = src.rsplit("-", 1)
        return (1, rf"\texttt{{{sds}}}, {alg_es.get(salg, salg)}")

    groups = defaultdict(list)
    for model, m in runs:
        groups[kind(model)].append((model, m))

    rng = np.random.default_rng(0)
    idx = rng.integers(0, n, (n_boot, n))         # shared by every row: same targets

    def gain_of(ms, ix=None):
        out = []
        for m in ms:
            v = {k: (m[k][0] if ix is None else m[k][0][ix]).mean(-1) for k in m}
            out.append(v["Agent"] - np.maximum(v["Random"], v["Trivial"]))
        return np.mean(out, axis=0)

    body, rows_md = [], []
    for (order, name), members in sorted(groups.items()):
        ms = [m for _, m in members]
        he = {k: float(np.mean([m[k][0].mean() for m in ms])) for k in ("Agent", "Random", "Trivial")}
        sr = {k: float(np.mean([m[k][1].mean() for m in ms])) for k in ("Agent", "Trivial")}
        g = float(gain_of(ms))
        boot = gain_of(ms, idx)
        lo, hi = np.percentile(boot, [2.5, 97.5])
        gtxt = lambda x: f"{x:+.3f}".replace(".", "{,}")
        ctxt = lambda x: f"{x:.3f}".replace(".", "{,}")   # no "+" inside the CI: width
        # Only the CI of the gain goes in the table, as a range (author, 2026-10-28);
        # the mean stays in the .md.
        body.append(rf"{name} & ${len(ms)}$ & ${num(he['Agent'])}$ & ${num(he['Random'])}$ & "
                    rf"${num(he['Trivial'])}$ & $[{ctxt(lo)};\,{ctxt(hi)}]$ & "
                    rf"${num(sr['Agent'], 2)}$ & ${num(sr['Trivial'], 2)}$ \\")
        rows_md.append((name, members, he, sr, g, lo, hi))
        if order == 0:
            body.append(r"\midrule")     # trained here, above; transferred, below

    tex = "\n".join([
        r"% GENERATED by analysis/tables/paper_tables.py — do not edit by hand.",
        r"\begin{tabular}{lrrrrcrr}", r"\toprule",
        r"\multicolumn{8}{c}{Políticas ejecutadas sobre \texttt{fb-75}: Louvain, $\tau = 0{,}5$,} \\",
        r"\multicolumn{8}{c}{presupuesto no acotado, verificación en cada paso} \\",
        r"\midrule",
        r" & & \multicolumn{3}{c}{$\mathrm{HE}$} & $\Delta\mathrm{HE}$ & \multicolumn{2}{c}{SR} \\",
        r"\cmidrule(lr){3-5}\cmidrule(l){7-8}",
        r"Entrenada en & Sem. & Agente & Aleatoria & Trivial & IC $95\%$ & Agente & Trivial \\",
        r"\midrule", *body, r"\bottomrule", r"\end{tabular}",
    ]) + "\n"
    (TAB_DIR / "fb75.tex").write_text(tex)

    md.append(f"\n## Transferencia a {dataset}/{alg} (τ={tau}, β no acotado, gc_1, n={n})\n")
    md.append("| fila | modelos | HE agente | HE aleatoria | HE trivial | ganancia | IC95 | SR agente | SR trivial |")
    md.append("|" + "---|" * 9)
    for name, members, he, sr, g, lo, hi in rows_md:
        md.append(f"| {name} | {', '.join(m for m, _ in members)} | {he['Agent']:.3f} | "
                  f"{he['Random']:.3f} | {he['Trivial']:.3f} | {g:+.3f} | [{lo:+.3f}; {hi:+.3f}] | "
                  f"{sr['Agent']:.3f} | {sr['Trivial']:.3f} |")
    md.append("\nPer run (the baselines move between runs because Louvain is stochastic):\n")
    md.append("| modelo | HE agente | HE aleatoria | HE trivial |")
    md.append("|---|---|---|---|")
    for model, m in runs:
        md.append(f"| {model} | {m['Agent'][0].mean():.3f} | {m['Random'][0].mean():.3f} | "
                  f"{m['Trivial'][0].mean():.3f} |")
    return True


# ── régimen de entrenamiento, juzgado con las métricas viejas ────────────────

def tabla_regimen(rows, tau, beta, md):
    """Unbounded-trained vs budget-trained, scored with SR / NMI / F1.

    The point of the table is narrow and has to stay narrow: our agents train
    without a budget, and the obvious objection is that this optimises
    something other than what the field measures. So we evaluate both training
    regimes under the field's own metric, at the field's own operating point,
    on the same target sequence. Paired by seed, because the seed variance is
    of the same order as the effect.
    """
    import re
    sel = [r for r in rows if r["tau"] == tau and r["beta"] == beta
           and r["method"] == "Agent"]
    g = {}
    for r in sel:
        m = re.fullmatch(r"(.+)-(greedy|louvain)-seed_(\d+)(_beta1\.0)?", r["model"])
        if not m or r["dataset"] != m.group(1):
            continue
        g[(m.group(1), m.group(2), int(m.group(3)), bool(m.group(4)))] = r

    body, plot_rows = [], []
    md.append(f"\n## Régimen de entrenamiento (τ={tau}, β={beta}, apareado por semilla)\n")
    md.append("| dataset | alg | semillas | métrica | sin presupuesto | con presupuesto | Δ |")
    md.append("|" + "---|" * 7)
    for ds, alg in sorted({(d, a) for d, a, _, _ in g}):
        seeds = sorted({s for d, a, s, b in g if (d, a) == (ds, alg) and b} &
                       {s for d, a, s, b in g if (d, a) == (ds, alg) and not b})
        if not seeds:
            continue
        cells = []
        for metric in ("sr", "nmi", "f1"):
            u = float(np.mean([g[(ds, alg, s, False)][metric] for s in seeds]))
            b = float(np.mean([g[(ds, alg, s, True)][metric] for s in seeds]))
            d = u - b                      # signed, with a real minus sign
            cells += [num(u), num(b), "$" + ("+" if d >= 0 else "-") + num(abs(d)) + "$"]
            md.append(f"| {ds} | {alg} | {len(seeds)} | {metric} | "
                      f"{u:.3f} | {b:.3f} | {u-b:+.3f} |")
        body.append(rf"\texttt{{{ds}}}/{alg} & {len(seeds)} & " + " & ".join(cells) + r" \\")
        plot_rows.append({"dataset": ds, "alg": alg, "seeds": len(seeds),
                          **{m: [g[(ds, alg, s, False)][m] - g[(ds, alg, s, True)][m]
                                 for s in seeds] for m in ("sr", "nmi", "f1")}})

    if not body:
        return False
    tex = "\n".join([
        r"% GENERATED by analysis/tables/paper_tables.py — do not edit by hand.",
        r"\setlength{\tabcolsep}{4pt}",
        r"\begin{tabular}{lrrrrrrrrrr}",
        r"\toprule",
        r"& & \multicolumn{3}{c}{SR} & \multicolumn{3}{c}{NMI} & \multicolumn{3}{c}{$F_1$} \\",
        r"\cmidrule(lr){3-5}\cmidrule(lr){6-8}\cmidrule(lr){9-11}",
        r"Celda & sem. & sin & con & $\Delta$ & sin & con & $\Delta$ & sin & con & $\Delta$ \\",
        r"\midrule", *body, r"\bottomrule", r"\end{tabular}",
    ]) + "\n"
    (TAB_DIR / "regimen.tex").write_text(tex)
    from analysis.plotdata import dump
    dump("regimen", plot_rows)
    return True



# ── tablas suplementarias ────────────────────────────────────────────────────

def tablas_suplementarias(rows, md):
    """Every evaluated cell, SR and NMI, one row per (graph, detector, tau, beta).

    Written here rather than reused from the older `make_supp_tables.py` because
    that script folds any method that is neither "Random" nor an external one
    into the Agent column — which since the trivial baseline was added means its
    Agent column is a mean of the agent AND the trivial policy. It only ever drove
    `tesis_es` and was archived with it on 2026-09-28
    (`archives/tesis_es_frozen_20260928/`); this function drives the defended thesis.
    """
    rows = [r for r in rows if not r["dataset"].startswith("lfr-")]
    names = {"Agent": "Agente", "Random": "Aleat.", "Trivial": "Trivial",
             "external-drl-agent": "DRL orig.",
             "external-nabla-cmh": r"$\nabla$-CMH",
             "external-nabla-cmh-proj": r"$\nabla$-proy."}
    order = ["Agent", "Random", "Trivial", "external-drl-agent",
             "external-nabla-cmh", "external-nabla-cmh-proj"]

    raw = defaultdict(list)
    for r in rows:
        raw[(r["dataset"], r["alg"], r["tau"], r["beta"])].append(r)
    by = defaultdict(lambda: defaultdict(list))
    marks = {}
    for key, cell_rows in raw.items():
        cell, at_home, per_step = select_cell(cell_rows, key[0], key[1], key[3])
        if not any(r["method"] == "Agent" and not r["model"].startswith("external-")
                   for r in cell) and not any(r["model"] in names for r in cell):
            continue
        marks[key] = ("" if at_home else r"$^{\dagger}$") + (r"$^{\ddagger}$" if per_step else "")
        for r in cell:
            model = r["model"]
            if model in names:                       # an external policy
                # fb-75: the external runs are 15-episode timing runs for
                # `tab:tiempos` (the original DRL agent takes ~5 min/episode),
                # too few to report a success rate next to the agent's 100.
                if key[0] == "fb-75":
                    continue
                if r["method"] not in ("Random", "Trivial"):
                    by[key][model].append((r["sr"], r["nmi"]))
            elif r["method"] in ("Agent", "Random", "Trivial"):
                by[key][r["method"]].append((r["sr"], r["nmi"]))

    def emit(idx, path, caption, label):
        metric = "Tasa de éxito (SR)" if idx == 0 else "NMI"
        head = (rf" & & & & \multicolumn{{{len(order)}}}{{c}}{{{metric}}} \\"
                + "\n" + rf"\cmidrule(lr){{5-{4 + len(order)}}}" + "\n"
                + r"Grafo & Algoritmo & $\tau$ & $\beta$ & "
                + " & ".join(names[w] for w in order) + r" \\")
        ncol = 4 + len(order)
        lines = []
        keys = sorted(by, key=lambda k: (sort_key(DATASET_ORDER, k[0]),
                                         sort_key(ALG_ORDER, k[1]), k[2],
                                         k[3] is not None, k[3] or 0.0))
        for k in keys:
            vals = []
            for w in order:
                v = [x[idx] for x in by[k].get(w, []) if np.isfinite(x[idx])]
                if not v:
                    vals.append("n/d"); continue
                txt = num(float(np.mean(v)))
                if len(v) > 1:
                    txt += r"\,{\scriptstyle \pm " + num(float(np.std(v, ddof=1))) + "}"
                vals.append(f"${txt}$")
            b = "no ac." if k[3] is None else "$" + num(k[3], 1) + "$"
            lines.append(rf"\texttt{{{k[0]}}}{marks.get(k, '')} & {k[1]} & ${num(k[2],1)}$ & {b} & "
                         + " & ".join(vals) + r" \\")
        # A LONGTABLE, not a float: ~100 rows do not fit one page, and as a
        # `table` float they ran 384pt (SR) / 360pt (NMI) past the bottom margin
        # ("Float too large for page"). Ten columns still need the small font
        # and tight padding to stay inside the text block.
        path.write_text(
            "% GENERATED by analysis/tables/paper_tables.py — do not edit by hand.\n"
            "\\begingroup\n\\scriptsize\n\\setlength{\\tabcolsep}{3.5pt}\n"
            "\\begin{longtable}{llll" + "r" * len(order) + "}\n"
            f"\\caption[{caption[0]}]{{{caption[1]}}}\\label{{{label}}}\\\\\n"
            "\\toprule\n" + head + "\n\\midrule\n\\endfirsthead\n"
            "\\toprule\n" + head + "\n\\midrule\n\\endhead\n"
            "\\endfoot\n\\bottomrule\n\\endlastfoot\n"
            + "\n".join(lines) + "\n\\end{longtable}\n\\endgroup\n")
        return len(keys)

    n = emit(0, TAB_DIR / "supp_sr.tex",
             ("SR completo",
              "Tasa de éxito en todas las celdas evaluadas, con desvío sobre semillas "
              "donde hay más de una. Cada celda usa las mismas políticas que la "
              "Tabla~\\ref{tab:principal}: las entrenadas en ese grafo y algoritmo de "
              "detección, y si "
              "no hay, una política transferida ($^{\\dagger}$), con una evaluación por "
              "política. $^{\\ddagger}$: celda con presupuesto verificada en cada paso. "
              "``no ac.'' $=$ presupuesto no acotado. ``n/d'' "
              "indica que el método no corre en esa celda: los métodos previos solo "
              "admiten los grafos de su enumeración vendorizada, y $\\nabla$-CMH solo "
              "las celdas para las que sus autores publican hiperparámetros. En "
              "\\texttt{fb-75} los métodos previos solo se reejecutaron sobre $15$ "
              "episodios, para medir tiempos (Figura~\\ref{fig:tiempos}), y su tasa de "
              "éxito no se reporta."),
             "tab:supp-sr")
    emit(1, TAB_DIR / "supp_nmi.tex",
         ("NMI completo",
          "Información mutua normalizada ($\\uparrow$ mejor: $1$ significa partición "
          "global intacta) en las mismas celdas de la Tabla~\\ref{tab:supp-sr} y sobre "
          "las mismas secuencias de objetivos."),
         "tab:supp-nmi")
    md.append(f"\n## Tablas suplementarias\n\n{n} celdas.")
    return n



# ── figura: recompensa normalizada contra costo fijo ─────────────────────────

def figura_recompensa(md):
    """Redraw of the reward comparison with the thesis's own vocabulary.

    `analysis/reports/reward_comparison.py` already produced this figure and the JSON
    behind it, but its legend uses the older names ("dual con compuerta",
    "actor único"), which the terminology contract of `latex/tesis_rollback/`
    replaces. Rather than edit that script — it still drives
    `archives/tesis_es_frozen_20260928/` (ex `latex/tesis_es/`) — we redraw from its JSON under a separate filename.
    """
    src = ROOT / "outputs" / "analysis" / "reward_comparison.json"
    if not src.exists():
        return False
    import json
    d = json.loads(src.read_text())

    # Only the headline pairs: free action order, SAME architecture before and
    # after (reward_comparison.compare pairs by configuration). Plotting the
    # remove-first controls next to them invited the reader to compare variants,
    # which is not what this figure is about.
    # One panel. The controlled polblogs pair used to be panel (b): two bars for
    # two seeds, which the text states as numbers anyway (§16.3 of the TODO).
    fig, ax1 = plt.subplots(1, 1, figsize=(4.4, 3.6))
    pts = [(p["old"]["he"], p["new"]["he"]) for p in d["pairs"] if p.get("headline")]
    x, y = zip(*pts)
    lo, hi = min(min(x), min(y)), max(max(x), max(y))
    ax1.scatter(x, y, s=30, alpha=.85, color="#1B4F8A")
    pad = 0.03
    ax1.plot([lo - pad, hi + pad], [lo - pad, hi + pad], lw=.8, color="#9CA3AF", zorder=0)
    ax1.set_xlabel("HE con recompensa fija")
    ax1.set_ylabel("HE con recompensa normalizada")
    ax1.grid(alpha=.2)
    ctrl = d.get("controlled", [])

    from matplotlib.ticker import FuncFormatter
    es = FuncFormatter(lambda v, _: f"{v:.2f}".replace(".", ","))
    for axis in (ax1.xaxis, ax1.yaxis):
        axis.set_major_formatter(es)
    fig.tight_layout()
    for ext in ("pdf", "png"):
        fig.savefig(FIG_DIR / f"reward_comparison_rb.{ext}", dpi=160)
    plt.close(fig)
    md.append(f"\n## Figura recompensa normalizada vs fija\n\n"
              f"{len(d['pairs'])} pares, {len(ctrl)} semillas en el control.")
    return True



# ── figuras heredadas, con la terminología de este documento ─────────────────

def figuras_relabeladas(md):
    """Redraw two of `analysis/figures/make_figures.py`'s figures under `_rb` names.

    Both carry labels the terminology contract of `latex/tesis_rollback/`
    retires ("compuerta", "actor único", "anclas", "calendario"). The original
    reason not to fix them in place was that `latex/figures/` was shared with
    `tesis_es`, which had to keep the figures it was written against; that ended
    when `tesis_es` was archived (2026-09-28). The `_rb` split is kept because
    collapsing it is a refactor with no reader-visible payoff, not because it is
    still load-bearing. So we import that script's helpers, redraw with the
    current vocabulary, and write to a separate filename.
    """
    import importlib
    try:
        mf = importlib.import_module("make_figures")
    except Exception as exc:                       # noqa: BLE001
        md.append(f"\n(figuras relabeladas: {type(exc).__name__})")
        return False
    np_ = np
    out = []

    # ── heuristics ───────────────────────────────────────────────────────────
    gc = mf._parse_md(mf.OUT / "goal_check_impact.md")
    tk = mf._parse_md(mf.OUT / "topk_impact.md")
    if gc or tk:
        fig, ax = plt.subplots(1, 2, figsize=(8.4, 3.2))
        if gc:
            t = [float(r["s_per_episode"]) * 1000 for r in gc]
            sr = [float(r["sr"]) for r in gc]
            ep = [float(r["epr"]) * 1000 for r in gc]
            sc = ax[0].scatter(t, sr, c=ep, cmap="autumn_r", s=70, zorder=3,
                               edgecolors="k", linewidths=.5)
            for x, y, l in zip(t, sr, [r["schedule"] for r in gc]):
                ax[0].annotate(l, (x, y), textcoords="offset points",
                               xytext=(6, 5), fontsize=8)
            ax[0].set_ylim(0.5, 1.0)
            # The rightmost point's label ("final") sits 6 pt to its right and
            # was CLIPPED to "fina" by the axes edge. Pad the x range so every
            # annotation fits inside the panel.
            ax[0].margins(x=0.16)
            ax[0].axhline(np_.mean(sr), color="#bbbbbb", ls="--", lw=.8, zorder=1)
            ax[0].set_xlabel("ms por episodio"); ax[0].set_ylabel("SR")
            ax[0].set_title("(a) estrategia de chequeo de éxito")
            ax[0].grid(alpha=.25)
            cb = fig.colorbar(sc, ax=ax[0])
            cb.set_label(r"EPR $\times 10^{3}$", fontsize=8)
        if tk:
            k = [float(r["top_k"]) for r in tk]
            ax[1].plot(k, [float(r["sr_global"]) for r in tk], "o-",
                       color=mf.C_AGENT, label=r"$\mathrm{SR}_{global}$ (verdad)")
            ax[1].plot(k, [float(r["agreement"]) for r in tk], "s-",
                       color="#5a7d3a", label="acuerdo local/global")
            ax[1].plot(k, [float(r["trivially_hidden"]) for r in tk], "^--",
                       color=mf.C_TRIV, label="trivialmente oculto")
            ax[1].axvline(20, color="k", ls=":", lw=1)
            ax[1].annotate("$K=20$", (20, .95), fontsize=8, ha="right")
            ax[1].set_xscale("log"); ax[1].set_xticks(k)
            ax[1].set_xticklabels([int(x) for x in k])
            ax[1].set_xlabel("cantidad de nodos top-$K$"); ax[1].set_ylim(0, 1.05)
            ax[1].set_title("(b) subgrafo derivado de la política")
            ax[1].legend(frameon=False, loc="lower left", fontsize=7.5,
                         bbox_to_anchor=(0.02, 0.02)); ax[1].grid(alpha=.25)
        fig.tight_layout()
        fig.savefig(FIG_DIR / "heuristics_tradeoff_rb.pdf",
                    bbox_inches="tight"); plt.close(fig)
        out.append("heuristics_tradeoff_rb.pdf")

    # ── training curves ──────────────────────────────────────────────────────
    # Untagged = `single` since 2026-09-08 (see make_figures.fig_curves for the
    # same fix): this block called the untagged runs "selector de acción" and
    # looked for a `_single` tag that no longer exists.
    agent = mf._runs("vote", "greedy", "")          # single — the shipped agent
    if agent:
        gated = mf._runs("vote", "greedy", "_gated")
        remf = mf._runs("vote", "greedy", "_remfirst")
        # Two files (2026-10-16): panel (a) is the "SR saturates" evidence of
        # sec:res-principal, panel (b) the ADD fraction of sec:abl-gate.
        fig, a = plt.subplots(1, 1, figsize=(5.6, 3.4))
        he_last = []
        for _, d in sorted(agent.items()):
            epi = [v["episode"] for v in d["val"]]
            he = [v["hiding_efficiency"] for v in d["val"]]
            a.plot(epi, he, color=mf.C_AGENT, alpha=.35, lw=.9)
            a.plot(epi, [v["sr"] for v in d["val"]], color="#7a7a7a", alpha=.30, lw=.9)
            he_last.append(he)
        n = min(len(h) for h in he_last)
        epi = [v["episode"] for v in sorted(agent.items())[0][1]["val"]][:n]
        a.plot(epi, np_.mean([h[:n] for h in he_last], axis=0), color=mf.C_AGENT,
               lw=2.2, label="HE de validación (agente)", zorder=5)
        rnd = float(np_.mean([d["random_baseline_val"]["hiding_efficiency"]
                              for d in agent.values()]))
        trv = float(np_.mean([d["trivial_baseline_val"]["hiding_efficiency"]
                              for d in agent.values()]))
        a.axhline(trv, color=mf.C_TRIV, ls="--", lw=1.4,
                  label=f"baseline trivial ({trv:.3f})".replace(".", ","))
        a.axhline(rnd, color=mf.C_RAND, ls=":", lw=1.4,
                  label=f"baseline aleatoria ({rnd:.3f})".replace(".", ","))
        a.text(epi[-1], 1.0, "SR (saturada)", ha="right", va="bottom",
               fontsize=8, color="#7a7a7a")
        a.set_xlabel("episodios"); a.set_ylabel("HE  /  SR de validación")
        a.set_ylim(0, 1.05)
        a.legend(frameon=False, loc="center left", fontsize=7.5); a.grid(alpha=.25)
        mf._es_ticks(a, axis="y", nd=1)
        fig.tight_layout()
        fig.savefig(FIG_DIR / "curves_vote_greedy_rb.pdf", bbox_inches="tight")
        plt.close(fig)
        out.append("curves_vote_greedy_rb.pdf")

        fig, b = plt.subplots(1, 1, figsize=(5.6, 3.2))
        def band(runs, col, lbl, ls="-"):
            if not runs:
                return
            m = min(len(d["add_ratio"]) for d in runs.values())
            x = np_.asarray(sorted(runs.items())[0][1]["episodes"][:m], float)
            Y = np_.asarray([d["add_ratio"][:m] for d in runs.values()], float)
            kk = max(1, m // 60)
            sm = np_.asarray([np_.convolve(y, np_.ones(kk) / kk, mode="valid")
                              for y in Y])
            xs = x[kk - 1:]
            # Median and interquartile band: the min-max band was dominated by
            # one or two seeds (ADD fraction spans 0.001 to 1.000 across seeds).
            q1, q2, q3 = np_.percentile(sm, [25, 50, 75], axis=0)
            b.plot(xs, q2, color=col, lw=1.9, ls=ls, label=lbl)
            b.fill_between(xs, q1, q3, color=col, alpha=.15, lw=0)
        band(agent, mf.C_AGENT, "final-agent (una cabeza)")
        band(gated, "#2e8b57", "dual con selector")
        band(remf, mf.C_TRIV, "eliminar primero", ls="--")
        b.set_xlabel("episodios"); b.set_ylabel("fracción de acciones ADD")
        b.set_ylim(-0.03, 1.0)
        b.legend(frameon=False, loc="upper right", fontsize=7.5); b.grid(alpha=.25)
        mf._es_ticks(b, axis="y", nd=1)
        fig.tight_layout()
        fig.savefig(FIG_DIR / "add_fraction_vote_greedy.pdf", bbox_inches="tight")
        plt.close(fig)
        out.append("add_fraction_vote_greedy.pdf")

    md.append("\n## Figuras relabeladas\n\n" + ", ".join(out))
    return bool(out)


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--tau", type=float, default=0.5)
    p.add_argument("--beta", type=float, default=1.0)
    # The comparison grid is built over the graphs EVERY column can cover. The
    # vendored external stack knows only {fb-75, kar, pow, vote, words}, so
    # `polb` and `football` cannot appear in a table that also has an external
    # column — and averaging our agent over five graphs against an external
    # averaged over three would not be the same measurement.
    p.add_argument("--grid-datasets", nargs="+",
                   default=["kar", "words", "vote", "pow"])
    p.add_argument("--grid-alg", default="greedy")
    p.add_argument("--transfer-datasets", nargs="+", default=["vote", "polb", "football"])
    args = p.parse_args()

    TAB_DIR.mkdir(parents=True, exist_ok=True)
    rows = [r for r in summarize(load_cells()) if r["alg"] not in OVERLAPPING_ALGS]
    md = ["# Paper tables",
          "",
          "Generated by `analysis/tables/paper_tables.py`. Every number here is the",
          "source of a cell in the tables of Chapter 6. Pilot seed 90 is",
          "excluded; only default-architecture runs are pooled.",
          f"",
          f"Cells read: {len(rows)}"]

    tabla_principal(rows, args.tau, args.beta, md)
    tabla_grilla(rows, args.grid_datasets, args.grid_alg, md)
    tabla_grilla_por_grafo(rows, args.grid_datasets, args.grid_alg, md)
    ok_v = tabla_vs_externos(rows, md, tuple(args.grid_datasets),
                             args.grid_alg, tau=args.tau)
    ok_r = tabla_regimen(rows, args.tau, args.beta, md)
    ok_fb = tabla_fb75(md)
    ok_ov = tabla_overlapping(md)
    ok_ot = tabla_overlapping_transfer(md)
    resumen_lfr(rows, md, tau=args.tau)
    resumen_general_validacion(md)
    ok_gh = tabla_gen_vs_home(rows, md, tau=args.tau)
    ok_t = tabla_transfer_det(rows, args.transfer_datasets, md, tau=args.tau)
    ok_f = tabla_tiempos(md, tau=args.tau, beta=args.beta)
    n_supp = tablas_suplementarias(rows, md)
    ok_rc = figura_recompensa(md)
    figuras_relabeladas(md)

    OUT_MD.write_text("\n".join(md) + "\n")
    print(f"→ {OUT_MD.relative_to(ROOT)}")
    print(f"→ {(TAB_DIR / 'principal.tex').relative_to(ROOT)}")
    print(f"→ {(TAB_DIR / 'grilla.tex').relative_to(ROOT)} + grilla_grafos.tex")
    print(f"→ {(TAB_DIR / 'vs_externos.tex').relative_to(ROOT)}"
          if ok_v else "  (vs_externos: no external cells)")
    print(f"→ {(TAB_DIR / 'regimen.tex').relative_to(ROOT)}"
          if ok_r else "  (regimen: no paired budget-trained runs)")
    print(f"→ {(TAB_DIR / 'fb75.tex').relative_to(ROOT)}"
          if ok_fb else "  (fb75: no per-step unbounded fb-75 evaluations)")
    print(f"→ {(TAB_DIR / 'transfer_det.tex').relative_to(ROOT)}"
          if ok_t else "  (transfer_det: not enough crossed detector cells yet)")
    print(f"→ {(TAB_DIR / 'supp_sr.tex').relative_to(ROOT)} + supp_nmi.tex "
          f"({n_supp} celdas)")
    print(f"→ {(FIG_DIR / 'reward_comparison_rb.pdf').relative_to(ROOT)}"
          if ok_rc else "  (reward figure: no reward_comparison.json)")
    print(f"→ {(TAB_DIR / 'tiempos.tex').relative_to(ROOT)}"
          if ok_f else "  (tiempos: no paired external timing)")


if __name__ == "__main__":
    main()
