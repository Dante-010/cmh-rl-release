"""
The partial-information probe as one table.

Reads `outputs/evaluation/partial_info/**/partial_info.json` (written by
`experiments/partial_info.py`) and emits the Chapter 6 table plus the checkable
markdown long form.

The number the table is FOR is the drop from the `detector` cell (the oracle
every other result in the thesis assumes) to each rule that never calls the
detection algorithm. That cell is normalised to 1 in the "retención" column.

Status: WIP, reduced-scope version (2026-09-18) — the visibility axis and the
partial-detector-query rules (`detector:r`, `detlim:m`) this report used to
carry were retired with them (see `sec:futuro`). No run of the reduced probe
exists yet on this machine; this script is otherwise unchanged and will pick
one up once `experiments/partial_info.py` has been run.

Usage
-----
    python analysis/reports/partial_info_report.py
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

ROOT = Path(__file__).resolve().parents[2]
IN_ROOT = ROOT / "outputs" / "evaluation" / "partial_info"
OUT_MD = ROOT / "outputs" / "analysis" / "partial_info.md"
TAB = ROOT / "latex" / "tesis_rollback" / "tables" / "partial_info.tex"
TAB_STOP = ROOT / "latex" / "tesis_rollback" / "tables" / "stop_confirm.tex"

# run_all.sh's pilot slice is 1500 episodes and UNDERTRAINED BY CONSTRUCTION.
# Every other report in this codebase excludes it by default, for a measured
# reason (docs/methods/README.md §20: left in, seed 90 does not merely add noise — it
# WINS cells). This report has to do the same.
PILOT_SEEDS = {"90"}

RULE_ES = {"detector": "algoritmo de detección (oráculo)", "critic": "crítico",
           "degcap:0.5": r"hasta $\deg(u)/2$", "fixed:1": "1 arista fija"}


def _is_pilot(model: str) -> bool:
    """'vote-greedy-seed_90' / 'vote-greedy-seed_90_gated' → True; 'seed_9' → False."""
    m = re.search(r"-seed_(\d+)(?:_.*)?$", model)
    return bool(m) and m.group(1) in PILOT_SEEDS


def _is_retired_schema(d: dict) -> bool:
    """A JSON left over from the WIDE version of this probe (pre-2026-09-18).

    Those runs crossed a VISIBILITY axis with the stopping rules and key their
    cells `"{visibility}|{rule}"`; the reduced probe keys them by the rule
    alone. Their HE is not the same quantity — a `hop1` row measures a policy
    that could not see the graph — and even their `full|...` rows come from a
    different node sample (`max_nodes` 40/60/100 against the reduced probe's
    200). Pooling them would widen this table's population silently, which is
    the defect `docs/PROJECT.md` warns about; skip them and say so.
    """
    return ("visibility" in d.get("env", {})
            or any("|" in k for k in d.get("cells", {})))


def num(x, nd=3):
    if x is None or not np.isfinite(x):
        return "---"
    return f"{x:.{nd}f}".replace(".", "{,}")


def paired_cost(cs, base_cs):
    """Mean edits of a rule, and of the ORACLE on the very same nodes.

    `mean_cost` in the JSON is conditioned on each rule's OWN successes, so
    putting two of them side by side compares two node populations: a rule that
    gives up on the hard nodes averages only the easy ones and looks cheap.
    Here the comparison is node by node — the nodes the rule hides, and what
    the oracle spent on exactly those — which is the only reading that says
    whether the rule overshoots. Returns (n, cost_rule, cost_oracle).
    """
    n = tot = ora = 0
    for c, b in zip(cs, base_cs):
        base = {e["node"]: e for e in b["episodes"]}
        for e in c["episodes"]:
            o = base.get(e["node"])
            if not e["hidden"] or o is None or not o["hidden"]:
                continue
            n += 1
            tot += e["stopped_at"]
            ora += o["stopped_at"]
    if not n:
        return 0, float("nan"), float("nan")
    return n, tot / n, ora / n


def stop_confirm(tau: float) -> list:
    """The `detector:r` side study → tables/stop_confirm.tex (sec:res-heuristics).

    Separate question from the rest of this file: how many AGREEING detection
    runs the agent waits for before it stops, with the detection algorithm
    still available — robustness to a stochastic one, not doing without one.
    Written by `partial_info.py --out-tag stopk`, in its own file so it cannot
    overwrite the main grid's cell.
    """
    files = sorted(IN_ROOT.glob("*/*/*/partial_info_stopk.json"))
    files = [f for f in files if not _is_pilot(f.parts[-4])]
    if not files:
        return []
    md = ["", "## Parar con r corridas de acuerdo (detector:r)", "",
          "Las modificaciones se promedian sobre los nodos que esa fila y la fila "
          "`r = 1` ocultan ambas (`n`), para que las dos columnas de costo hablen "
          "de los mismos nodos.", "",
          "| celda | r | HE | cobertura | n | modif. | modif. con r=1 |",
          "|---|---|---|---|---|---|---|"]
    body = []
    for f in files:
        d = json.loads(f.read_text())
        env = d["env"]
        if abs(env["tau"] - tau) > 1e-9:
            continue
        cell = f"{env['dataset']}/{env['detection_alg']}"
        one = next((c for c in d["cells"].values() if c["stopping"] == "detector"), None)
        rows = []
        for rule, c in sorted(d["cells"].items()):
            if not c["stopping"].startswith("detector"):
                continue
            r = 1 if c["stopping"] == "detector" else int(c["stopping"].split(":")[1])
            n, cost, cost_one = paired_cost([c], [one]) if one else (0, np.nan, np.nan)
            rows.append((r, c["he"], c["coverage"], n, cost, cost_one))
        if not rows:
            continue
        if body:
            body.append(r"\midrule")
        for i, (r, he, cov, n, cost, cost_one) in enumerate(sorted(rows)):
            alg_name = {"greedy": "FastGreedy", "louvain": "Louvain", "walktrap": "Walktrap"}.get(
                env["detection_alg"], env["detection_alg"])
            label = rf"\texttt{{{env['dataset']}}}/{alg_name}" if i == 0 else ""
            body.append(rf"{label} & ${r}$ & ${num(he)}$ & ${num(cov)}$ & ${n}$ & "
                        rf"${num(cost, 1)}$ & ${num(cost_one, 1)}$ \\")
            md.append(f"| {cell} | {r} | {he:.3f} | {cov:.3f} | {n} | {cost:.2f} "
                      f"| {cost_one:.2f} |")
    if not body:
        return []
    tex = "\n".join([
        r"% GENERATED by analysis/reports/partial_info_report.py — do not edit by hand.",
        r"\begin{tabular}{lrrrrrr}", r"\toprule",
        r"Celda & $r$ & $\mathrm{HE}$ & SR & $n$ & Modif. & "
        r"Modif. con $r = 1$ \\",
        r"\midrule", *body, r"\bottomrule", r"\end{tabular}"]) + "\n"
    TAB_STOP.parent.mkdir(parents=True, exist_ok=True)
    TAB_STOP.write_text(tex)
    print(f"→ {TAB_STOP.relative_to(ROOT)}")
    return md


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--tau", type=float, default=0.5)
    args = p.parse_args()

    files = sorted(IN_ROOT.glob("*/*/*/partial_info.json"))
    files = [f for f in files if not _is_pilot(f.parts[-4])]
    if not files:
        sys.exit("No non-pilot runs under outputs/evaluation/partial_info/. "
                 "Run experiments/partial_info.py.")

    # (ds, alg, training origin) → rule → list over seeds
    #
    # The origin is part of the key, not averaged away: this stage evaluates a
    # vote-trained and a polb-trained policy on the SAME cell, and those are an
    # in-domain policy and a zero-shot transfer. Their HE is not the same
    # quantity, and pooling them would report a mean over two populations under
    # one label. Each origin gets its own block so the stopping rules are compared
    # within one policy.
    cells = defaultdict(lambda: defaultdict(list))
    meta = {}
    retired = 0
    for f in files:
        d = json.loads(f.read_text())
        if _is_retired_schema(d):
            retired += 1
            continue
        env = d["env"]
        if abs(env["tau"] - args.tau) > 1e-9:
            continue
        # model_id is "{ds}-{alg}-seed_N[_tag]"; the dataset may itself carry a
        # hyphen (ca-grqc), the detection algorithm never does, so strip the
        # seed suffix first and split the algorithm off the end.
        origin = re.split(r"-seed_\d+", f.parts[-4])[0].rsplit("-", 1)[0]
        k = (env["dataset"], env["detection_alg"], origin)
        meta[k] = env
        for rule, c in d["cells"].items():
            cells[k][rule].append(c)

    if retired:
        print(f"skipped {retired} run(s) from the retired visibility-axis design "
              f"(pre-2026-09-18); they do not measure this table's quantity")
    if not cells:
        sys.exit("Every run under outputs/evaluation/partial_info/ is from the retired design. "
                 "Run experiments/partial_info.py.")

    md = ["# Información parcial — ¿se puede atacar sin el algoritmo de detección?", "",
          "Cada fila es una política YA ENTRENADA evaluada sin acceso al algoritmo de "
          "detección para decidir cuándo parar; el grafo completo se mantiene visible en "
          "todas las filas. La fila `algoritmo de detección (oráculo)` es el supuesto que "
          "usa el resto de la tesis y sirve de referencia.", ""]
    tex_rows = []

    # in-domain block first, then the transferred policies
    order = sorted(cells, key=lambda k: (k[0] != "vote", k[0], k[1], k[2] != k[0], k[2]))
    for key in order:
        ds, alg, origin = key
        rules = cells[key]
        env = meta[key]
        base = rules.get("detector")
        base_he = float(np.mean([c["he"] for c in base])) if base else float("nan")
        origin_es = ("entrenada en el mismo grafo" if origin == ds
                     else f"entrenada en `{origin}` (transferida)")
        md += [f"## `{ds}` / {alg} — política {origin_es}", "",
               f"{env['n_nodes']} nodos, τ = {env['tau']}, presupuesto no acotado, "
               f"{len(next(iter(rules.values())))} semilla(s). Referencia "
               f"`algoritmo de detección`: HE = {base_he:.3f}.", "",
               "| regla de parada | HE | cobertura | costo medio | retención |",
               "|---|---|---|---|---|"]
        md[-1] = ("| regla de parada | HE | cobertura | n | modif. | "
                  "modif. del oráculo en esos n | retención |")
        md.append("|---|---|---|---|---|---|---|")
        for rule in sorted(rules, key=lambda r: r != "detector"):
            cs = rules[rule]
            he = float(np.mean([c["he"] for c in cs]))
            cov = float(np.mean([c["coverage"] for c in cs]))
            n, cost, cost_ora = paired_cost(cs, base) if base else (0, np.nan, np.nan)
            ret = he / base_he if np.isfinite(base_he) and base_he > 0 else float("nan")
            md.append(f"| {RULE_ES.get(rule, rule)} | "
                      f"{he:.3f} | {cov:.3f} | {n} | {cost:.2f} | {cost_ora:.2f} "
                      f"| {ret:.2f} |")
            tex_rows.append((ds, alg, origin, rule, he, cov, n, cost, cost_ora, ret))
        md.append("")

    # ── LaTeX ─────────────────────────────────────────────────────────────────
    # The cell and the policy's origin go in a spanning header row, not in a
    # first column: carrying them per row makes the line overfull once the
    # origin is spelled out, and they are constant within a block anyway.
    body, last = [], None
    alg_es = {"greedy": "FastGreedy", "louvain": "Louvain", "walktrap": "Walktrap"}
    for ds, alg, origin, rule, he, cov, n, cost, cost_ora, ret in tex_rows:
        key = (ds, alg, origin)
        if last != key:
            if last is not None:
                body.append(r"\midrule")
            a = alg_es.get(alg, alg)
            where = (rf"\texttt{{{ds}}}/{a}, política entrenada en el mismo grafo"
                     if origin == ds else
                     rf"\texttt{{{ds}}}/{a}, política entrenada en \texttt{{{origin}}}")
            body.append(rf"\multicolumn{{5}}{{l}}{{\emph{{{where}}}}} \\")
        body.append(f"{RULE_ES.get(rule, rule)} & "
                    f"{num(he)} & {num(cov)} & ${n}$ & {num(cost, 1)} \\\\")
        last = key
    tex = "\n".join([
        r"% GENERATED by analysis/reports/partial_info_report.py — do not edit by hand.",
        r"\begin{tabular}{lrrrr}", r"\toprule",
        r"Parada & HE & SR & $n$ & Modif. \\",
        r"\midrule", *body, r"\bottomrule", r"\end{tabular}"]) + "\n"
    TAB.parent.mkdir(parents=True, exist_ok=True)
    TAB.write_text(tex)
    md += stop_confirm(args.tau)
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(md))
    print(f"→ {OUT_MD.relative_to(ROOT)}")
    print(f"→ {TAB.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
