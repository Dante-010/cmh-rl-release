"""
How much of a trace does each policy leave on the target? (`sec:pisos`, `tab:firma`)

The claim this replaces was WRONG (found 2026-09-19, by the author). It said the
trivial strategy leaves the target with zero edges into its community "by
construction", and that a defender could catch it by scanning the FINAL graph for
a node with no neighbours inside its own community, needing no history.

Two things are wrong with that. First, after a successful hide the target is in a
DIFFERENT community, and a node sits in a community because it has neighbours
there: "no neighbours in its own community" is close to vacuous on the final
graph, and describes an isolated node, which is trivially visible anyway. The
test only means anything against the ORIGINAL partition, which is history. Second,
and worse for the number: the trivial policy STOPS AT THE FIRST SUCCESS like every
other policy here, so it usually stops well before it has cut all
`deg_int(u)` edges. "Zero intra edges" is the worst case, not the measured one.

Since 2026-10-20 the numbers come from `experiments/ties_cut.py`, which plays
both policies again on each cell's node sample and reads the edit off the final
graph, so the agent's count is exact instead of a lower bound. The same
measurement carries the other half of the story (Esteban, 2026-10-20): every
edit of the trivial strategy deletes one of the user's ties to its own
community, which is what a user hiding a membership wants to keep. The table
reports, over the nodes both policies hide, the ties each one cuts, the share
it keeps, and the share of ADDs among its edits.

Usage
-----
    python analysis/reports/signature_check.py
    python analysis/reports/signature_check.py --tau 0.5
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import argparse
import json
import re

import numpy as np

ROOT = Path(__file__).resolve().parents[2]

IN_ROOT = ROOT / "outputs" / "evaluation" / "gated"
OUT_MD = ROOT / "outputs" / "analysis" / "signature_check.md"
TAB = ROOT / "latex" / "tesis_rollback" / "tables" / "firma.tex"

# Overlapping detectors answer a different goal and never share a crisp table.
OVERLAPPING_ALGS = {"demon", "slpa", "bigclam"}
PILOT_SEEDS = {"90"}


def num(x, nd=3):
    if x is None or not np.isfinite(x):
        return "---"
    return f"{x:.{nd}f}".replace(".", "{,}")


def canonical(model: str) -> bool:
    """Untagged, non-pilot runs only: `{ds}-{alg}-seed_N` and nothing more.

    A run tag means a different training regime (`_gated`, `_beta1.0`,
    `_ovall`, `_feat-*`, ...), and pooling those into a row headed "the agent"
    is the defect docs/PROJECT.md documents twice over.
    """
    m = re.fullmatch(r".+-seed_(\d+)", model)
    return bool(m) and m.group(1) not in PILOT_SEEDS


def cells(tau: float):
    for f in sorted(IN_ROOT.glob("*/*/*/cost/tau_*/cost_to_hide.json")):
        model = f.parts[-6]
        if not canonical(model):
            continue
        d = json.loads(f.read_text())
        env = d.get("env", {})
        if abs(env.get("tau", -1) - tau) > 1e-9:
            continue
        if str(env.get("detection_alg", "")).lower() in OVERLAPPING_ALGS:
            continue
        if not {"Agent", "Trivial"} <= set(d):
            continue
        yield model, env, d


def ties(f: Path):
    """Per-cell summary from `ties_cut.json`, over the nodes BOTH policies hide.

    Returns None when the replay is missing. `fail_*`: the trivial strategy's
    failures, where it has cut every tie it had and still sits in C_i.
    """
    t = f.parent / "ties_cut.json"
    if not t.exists():
        return None
    d = json.loads(t.read_text())
    intra = np.asarray(d["intra_degree"], dtype=float)
    A, T = d["Agent"], d["Trivial"]
    hid_a = np.array([c is not None for c in A["cost"]])
    hid_t = np.array([c is not None for c in T["cost"]])
    both = hid_a & hid_t & (intra > 0)
    if not both.any():
        return None
    out = {"n": int(both.sum()), "nodes": len(intra),
           "trivial_fail": float(np.mean(~hid_t)), "agent_fail": float(np.mean(~hid_a))}
    for who, r in (("Agent", A), ("Trivial", T)):
        cut = np.asarray(r["ties_cut"], dtype=float)[both]
        add = np.asarray(r["added"], dtype=float)[both]
        edits = cut + add
        out[who] = {"cut": float(cut.mean()),
                    "keep": float(np.mean(1 - cut / intra[both])),
                    "left": float(np.mean(cut < intra[both])),
                    "add": float(add.sum() / edits.sum()) if edits.sum() else 0.0}
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--tau", type=float, default=0.5)
    args = p.parse_args()

    rows = []
    for model, env, d in cells(args.tau):
        f = (IN_ROOT / model / env["dataset"] / env["detection_alg"] / "cost"
             / f"tau_{args.tau}" / "cost_to_hide.json")
        r = ties(f)
        if r is not None:
            rows.append((f"{env['dataset']}/{env['detection_alg']}", model, r))
    if not rows:
        sys.exit("No ties_cut.json next to the canonical cost cells. "
                 "Run experiments/ties_cut.py first.")

    md = ["# Cuántos lazos con su comunidad corta cada política", "",
          "Sobre los nodos que las dos políticas ocultan (`experiments/ties_cut.py`, "
          "una corrida nueva sobre la muestra de cada celda). Cortados: aristas de u "
          "hacia C_i eliminadas. Conserva: fracción de deg_int(u) que queda. "
          "Deja >=1: fracción de nodos con al menos una. ADD: fracción de las "
          "modificaciones que son agregados.", "",
          "| celda | modelo | n | ag cortados | triv cortados | ag conserva | "
          "triv conserva | ag deja>=1 | triv deja>=1 | ADD ag | fracasos triv |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for cell, model, r in sorted(rows):
        a, t = r["Agent"], r["Trivial"]
        md.append(f"| {cell} | {model} | {r['n']} | {a['cut']:.2f} | {t['cut']:.2f} | "
                  f"{a['keep']:.3f} | {t['keep']:.3f} | {a['left']:.3f} | {t['left']:.3f} | "
                  f"{a['add']:.3f} | {r['trivial_fail']:.3f} |")

    def mean(who, k):
        return float(np.mean([r[who][k] for _, _, r in rows]))

    ratio = [r["Trivial"]["cut"] / r["Agent"]["cut"] for _, _, r in rows
             if r["Agent"]["cut"] > 0]
    fewer = sum(r["Agent"]["cut"] < r["Trivial"]["cut"] for _, _, r in rows)
    md += ["", f"**{len(rows)} celdas.** Lazos cortados por ocultamiento: agente "
               f"{mean('Agent', 'cut'):.2f}, trivial {mean('Trivial', 'cut'):.2f}; "
               f"conserva {mean('Agent', 'keep'):.1%} contra {mean('Trivial', 'keep'):.1%}. "
               f"El agente corta menos en {fewer} de {len(rows)} celdas; razón "
               f"trivial/agente, mediana {np.median(ratio):.1f}, rango "
               f"{min(ratio):.1f} a {max(ratio):.1f}.", ""]

    def block(get):
        return [
            rf"Baseline trivial & ${num(get('Trivial', 'cut'), 1)}$ & "
            rf"${num(get('Trivial', 'keep'))}$ & ${num(get('Trivial', 'left'))}$ & $0$ \\",
            rf"Agente & ${num(get('Agent', 'cut'), 1)}$ & ${num(get('Agent', 'keep'))}$ & "
            rf"${num(get('Agent', 'left'))}$ & ${num(get('Agent', 'add'))}$ \\",
        ]

    # fb-75 has no cost cell; `ties_cut.py --eval-files` writes its replay next
    # to the unbounded per-step evaluation instead (the runs behind tab:fb75).
    dense = []
    for t in sorted(IN_ROOT.glob(f"*/*/*/node_hiding/tau_{args.tau}/beta_none/gc_1/ties_cut.json")):
        model = t.parts[-8]
        if canonical(model):
            r = ties(t)
            if r is not None:
                dense.append((f"{t.parts[-7]}/{t.parts[-6]}", model, r))
    for cell, model, r in dense:
        a, t = r["Agent"], r["Trivial"]
        md.append(f"Aparte, {cell} ({model}, n={r['n']}): cortados agente {a['cut']:.2f}, "
                  f"trivial {t['cut']:.2f}; conserva {a['keep']:.3f} contra {t['keep']:.3f}; "
                  f"ADD agente {a['add']:.3f}.")
    ALG = {"louvain": "Louvain", "greedy": "FastGreedy"}
    body = []
    if dense:
        body += [rf"\multicolumn{{5}}{{@{{}}l}}{{\emph{{Las {len(rows)} corridas canónicas}}}} \\",
                 r"\cmidrule(l){1-5}"]
    body += block(mean)
    for cell, model, r in dense:
        ds, alg = cell.split("/")
        body += [r"\midrule",
                 rf"\multicolumn{{5}}{{@{{}}l}}{{\emph{{\texttt{{{ds}}}, {ALG.get(alg, alg)}}}}} \\",
                 r"\cmidrule(l){1-5}"]
        body += block(lambda who, k, r=r: r[who][k])
    tex = "\n".join([
        r"% GENERATED by analysis/reports/signature_check.py — do not edit by hand.",
        r"\begin{tabular}{lcccc}", r"\toprule",
        r" & Internas cortadas & Fracción conservada & Conserva $\ge 1$ & "
        r"Acciones \textsc{add} \\",
        r"\midrule", *body, r"\bottomrule", r"\end{tabular}"]) + "\n"
    TAB.parent.mkdir(parents=True, exist_ok=True)
    TAB.write_text(tex)
    from analysis.plotdata import dump
    dump("firma", {"canonical": [{"cell": c, "model": m, **r} for c, m, r in rows],
                   "dense": [{"cell": c, "model": m, **r} for c, m, r in dense]})
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(md))
    print("\n".join(md[-2:]))
    print(f"→ {OUT_MD.relative_to(ROOT)}")
    print(f"→ {TAB.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
