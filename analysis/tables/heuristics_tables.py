"""The two heuristics tables of `sec:heuristics`, generated (`tab:gc`, `tab:topk`,
`tab:topk-amz`).

WHY THIS EXISTS (R20). The three tables were typed by hand, which is the defect
this repository hit six times: the grid gets re-run, the prose moves, the table
does not, and nothing warns you. Their numbers already live on disk, in the
Markdown each study writes when it runs:

    analysis/goal_check_impact[_{ds}_{alg}].md   ← analysis/diagnostics/goal_check_impact.py
    analysis/topk_impact[_{ds}_{alg}_{anchors}].md ← analysis/diagnostics/topk_impact.py

so this script needs NO new compute: it reads those run artifacts and writes
the `tabular` the chapter `\\input`s. Re-running either study overwrites its
Markdown, and re-running this script propagates it into the thesis.

The Markdown, not a JSON, is the input for one reason: it is what those two
scripts already emit, and both are expensive to re-run (the `amz` sweep holds
~8 GB of VRAM on one full-graph forward, and the `fb-75` cell costs minutes per
schedule). A new JSON would only cover runs measured after adding it, i.e. it
would be empty for every number the thesis prints today. `make_figures.py`
reads the same two files the same way for `fig:heuristics-tradeoff`, so figure
and table cannot drift apart either.

Usage
-----
    python analysis/tables/heuristics_tables.py
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import re

ROOT = Path(__file__).resolve().parents[2]

OUT = ROOT / "outputs" / "analysis"
TAB = ROOT / "latex" / "tesis_rollback" / "tables"

# `tab:gc`: one block of three columns per graph, in this order.
GC_CELLS = [
    ("goal_check_impact.md", r"\texttt{vote}/FastGreedy"),
    ("goal_check_impact_polblogs_louvain.md", r"\texttt{polblogs}/Louvain"),
    ("goal_check_impact_fb-75_louvain.md", r"\texttt{fb-75}/Louvain"),
]
# Rows in reading order, not in the order a study happened to sweep them:
# per-step first, then the logarithmic schedule, then the fixed periods, then
# the one that only checks at the end.
GC_ROWS = [("1", r"$1$ (por paso)"), ("log", r"\texttt{log}"), ("2", r"$2$"),
           ("4", r"$4$"), ("8", r"$8$"), ("final", r"\texttt{final}")]

TOPK_DEFAULT = 20          # the K the thesis recommends; bolded in tab:topk


def es(x, nd=3):
    """A measured number, Spanish decimal comma, for a LaTeX math cell."""
    return f"{x:.{nd}f}".replace(".", "{,}")


def secs(x):
    """Seconds: three decimals below a second, two above.

    A single fixed precision either prints `0{,}03` for a 32 ms episode (losing
    the digit that separates two schedules) or `6{,}260` for a 6-second one
    (three digits of noise on a 15-episode mean)."""
    return es(x, 3 if x < 1 else 2)


def per_node(x):
    """Seconds per node, same idea one order of magnitude up."""
    return es(x, 2 if x < 1 else 1)


def read_md(name):
    """The rows of the one Markdown table in `outputs/analysis/<name>`.

    Returns `(rows, header_line)`, each row a dict keyed by the column names the
    study wrote. Missing file → `(None, None)`, so a partial set of studies on
    disk produces `n/d` cells instead of a wrong table.
    """
    path = OUT / name
    if not path.exists():
        return None, None
    lines = [l.strip() for l in path.read_text().splitlines()]
    head = next((l for l in lines if l.startswith("|")), None)
    if head is None:
        return None, None
    cols = [c.strip() for c in head.strip("|").split("|")]
    rows = []
    for l in lines[lines.index(head) + 2:]:
        if not l.startswith("|"):
            continue
        vals = [c.strip() for c in l.strip("|").split("|")]
        if len(vals) != len(cols):
            continue
        row = {}
        for c, v in zip(cols, vals):
            try:
                row[c] = float(v)
            except ValueError:
                row[c] = v
        rows.append(row)
    ctx = next((l for l in lines if l.startswith("`")), "")
    return rows, ctx


def tabla_gc():
    """`tab:gc` — one policy, six stop-check schedules, three graphs."""
    data = {}
    for fn, label in GC_CELLS:
        rows, _ = read_md(fn)
        data[label] = {str(r["schedule"]).rstrip("0").rstrip(".")
                       if isinstance(r["schedule"], float) else str(r["schedule"]): r
                       for r in (rows or [])}
    if not any(data.values()):
        print("  skip tab:gc: no goal_check_impact md on disk")
        return False

    # Bold the cheapest schedule of each graph: the whole point of the heuristic
    # is the time column, and which schedule wins is not the same in all three.
    best = {lab: min((r["s_per_episode"] for r in d.values()), default=None)
            for lab, d in data.items()}

    body = []
    for key, label in GC_ROWS:
        cells = []
        for _, lab in GC_CELLS:
            r = data[lab].get(key)
            if r is None:
                cells += ["n/d"] * 3      # schedule not swept on that graph
                continue
            s = secs(r["s_per_episode"])
            if best[lab] is not None and abs(r["s_per_episode"] - best[lab]) < 1e-12:
                s = rf"\mathbf{{{s}}}"
            cells += [f"${es(r['sr'])}$", f"${es(r['mean_steps'], 1)}$", f"${s}$"]
        body.append(f"{label} & " + " & ".join(cells) + r" \\")

    tex = "\n".join([
        r"% GENERATED by analysis/tables/heuristics_tables.py — do not edit by hand.",
        r"\begin{tabular}{lrrrrrrrrr}", r"\toprule",
        " & " + " & ".join(rf"\multicolumn{{3}}{{c}}{{{lab}}}"
                           for _, lab in GC_CELLS) + r" \\",
        r"\cmidrule(lr){2-4}\cmidrule(lr){5-7}\cmidrule(lr){8-10}",
        r"Estrategia & SR & Modif. & seg/ep. & SR & Modif. & seg/ep. & SR & "
        r"Modif. & seg/ep. \\",
        r"\midrule", *body, r"\bottomrule", r"\end{tabular}"]) + "\n"
    (TAB / "gc.tex").write_text(tex)
    print(f"→ {(TAB / 'gc.tex').relative_to(ROOT)}")
    return True


def _topk_rows(rows, bold):
    """Body lines of a top-K block. `bold` is a set of (column, K) to embolden."""
    out = []
    for r in rows:
        k = int(r["top_k"])
        cells = [(rf"$\mathbf{{{k}}}$" if ("top_k", k) in bold else f"${k}$")]
        for col, fmt in (("sr_global", es), ("agreement", es),
                         ("trivially_hidden", es), ("s_per_node", per_node)):
            v = fmt(r[col])
            cells.append(rf"$\mathbf{{{v}}}$" if (col, k) in bold else f"${v}$")
        out.append(" & ".join(cells) + r" \\")
    return out


def _topk_tex(body):
    return "\n".join([
        r"% GENERATED by analysis/tables/heuristics_tables.py — do not edit by hand.",
        r"\begin{tabular}{lrrrr}", r"\toprule",
        r"$K$ & SR global & Acuerdo & Trivialmente oculto & seg/nodo \\",
        r"\midrule", *body, r"\bottomrule", r"\end{tabular}"]) + "\n"


def tabla_topk():
    """`tab:topk` — fidelity against the number of top-K nodes, on `vote`."""
    rows, _ = read_md("topk_impact.md")
    if not rows:
        print("  skip tab:topk: no topk_impact.md on disk")
        return False
    # Bold marks the RECOMMENDED K, not the best cell: K=40 has marginally
    # higher agreement and the thesis still recommends 20, because fidelity
    # saturates there and the extra anchors only cost time.
    bold = {(c, TOPK_DEFAULT) for c in ("top_k", "sr_global", "agreement")}
    (TAB / "topk.tex").write_text(_topk_tex(_topk_rows(rows, bold)))
    print(f"→ {(TAB / 'topk.tex').relative_to(ROOT)}")
    return True


def tabla_topk_amz():
    """`tab:topk-amz` — the same sweep on `amz`, policy anchors vs random."""
    pol, _ = read_md("topk_impact_amz_louvain_policy.md")
    rnd, _ = read_md("topk_impact_amz_louvain_random.md")
    if not pol:
        print("  skip tab:topk-amz: no amz sweep on disk")
        return False
    # Here bold marks the BEST cell of the policy block: on `amz` fidelity has
    # not saturated inside the swept range, so there is no recommended K to
    # mark and what the reader needs is where each column peaks.
    bold = {(c, int(max(pol, key=lambda r: r[c])["top_k"]))
            for c in ("sr_global", "agreement")}
    body = [r"\multicolumn{5}{l}{\emph{Nodos elegidos por la política}} \\"]
    body += _topk_rows(pol, bold)
    if rnd:
        body += [r"\midrule",
                 r"\multicolumn{5}{l}{\emph{Nodos al azar (control)}} \\"]
        body += _topk_rows(rnd, set())
    (TAB / "topk_amz.tex").write_text(_topk_tex(body))
    print(f"→ {(TAB / 'topk_amz.tex').relative_to(ROOT)}")
    return True


def main():
    TAB.mkdir(parents=True, exist_ok=True)
    ok = [tabla_gc(), tabla_topk(), tabla_topk_amz()]
    if not all(ok):
        print("\nAlguna tabla no se generó: falta su estudio en "
              "outputs/analysis/. Una tabla ausente es un dato faltante, no un "
              "problema de formato.")


if __name__ == "__main__":
    main()
