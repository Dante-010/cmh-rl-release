"""
Network-size / capacity appendix (sec:ap-netsize).

Reads outputs/training/gated_ppo/<ds>/<alg>/seed_<s>[_<tag>]/training_results.json for the
one-axis sweeps off the default (gatv2 / L2 / h128) and reports, per variant,
the best VALIDATION HE — the statistic checkpoint selection actually uses, and
the same one analysis/reports/arch_ablation.py reports, so the two are comparable.
Paired within seed: every variant sees the same validation split, so seed
variance cancels.

    python analysis/reports/netsize_report.py [--dataset vote --alg greedy]
→ outputs/analysis/netsize_report.md  (+ a LaTeX table for the appendix)
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import argparse, json, re
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
LOGS = ROOT / "outputs" / "training" / "gated_ppo"
OUT = ROOT / "outputs" / "analysis"
# The DEFENDED thesis is `latex/tesis_rollback/`. This used to write into
# `archives/tesis_es_frozen_20260928/` (ex `latex/tesis_es/`), which is a FROZEN ARCHIVE that is never rebuilt — so the
# copy the defended thesis actually \input{}s never regenerated and drifted
# from the prose. That is the root cause of the "generated table disagrees
# with the text, and must not be fixed by hand" problem (PROGRESS.md §4).
TABLES = ROOT / "latex" / "tesis_rollback" / "tables"
PILOT = {90}

# tag → (axis, human label). "" is the default configuration.
VARIANTS = [
    ("",          "",            r"GATv2, $L=2$, $H=128$ \textit{(por defecto)}"),
    ("h64",       "ancho",       r"$H=64$"),
    ("h256",      "ancho",       r"$H=256$"),
    ("L1",        "profundidad", r"$L=1$"),
    ("L3",        "profundidad", r"$L=3$"),
    ("enc-gcn",   "codificador", r"GCN"),
    ("enc-sage",  "codificador", r"GraphSAGE"),
]


def best_val_he(run: Path):
    f = run / "training_results.json"
    if not f.exists():
        return None
    d = json.loads(f.read_text())
    vals = [v.get("hiding_efficiency") for v in d.get("val", [])
            if v.get("hiding_efficiency") is not None]
    if not vals:
        return None
    cfg = d.get("config", {})
    return {"he": max(vals), "wallclock": d.get("wallclock_s"),
            "params": cfg.get("n_parameters"),
            "random": (d.get("random_baseline_val") or {}).get("hiding_efficiency"),
            "trivial": (d.get("trivial_baseline_val") or {}).get("hiding_efficiency")}


def collect(ds, alg):
    base = LOGS / ds / alg
    rows, floors = {}, {"random": [], "trivial": []}
    for tag, axis, label in VARIANTS:
        got = {}
        for run in sorted(base.glob("seed_*")):
            m = re.fullmatch(r"seed_(\d+)" + (f"_{re.escape(tag)}" if tag else ""), run.name)
            if not m or int(m.group(1)) in PILOT:
                continue
            r = best_val_he(run)
            if r:
                got[int(m.group(1))] = r
                for k in floors:
                    if r[k] is not None:
                        floors[k].append(r[k])
        if got:
            rows[tag] = (axis, label, got)
    return rows, {k: (np.mean(v) if v else None) for k, v in floors.items()}


def main(ds, alg):
    rows, floors = collect(ds, alg)
    if not rows:
        print("no runs found"); return
    # pair against the default on the seeds both have
    base = rows.get("", (None, None, {}))[2]
    lines = [f"# Network size — {ds}/{alg}", "",
             f"Floors (val): random HE {floors['random']:.3f} · "
             f"trivial HE {floors['trivial']:.3f}" if floors["random"] else "", "",
             "| variante | eje | semillas | HE val (mejor) | Δ vs def. (misma semilla) | params | s |",
             "|---|---|---|---|---|---|---|"]
    tex = []
    for tag, (axis, label, got) in rows.items():
        he = np.array([g["he"] for g in got.values()])
        shared = sorted(set(got) & set(base))
        d = (np.mean([got[s]["he"] - base[s]["he"] for s in shared])
             if shared and tag else None)
        params = next((g["params"] for g in got.values() if g["params"]), None)
        secs = np.mean([g["wallclock"] for g in got.values() if g["wallclock"]])
        dtxt = "" if d is None else f"{d:+.3f}"
        lines.append(f"| {label} | {axis} | {len(got)} | {he.mean():.3f} ± {he.std():.3f} "
                     f"| {dtxt} | {params or '?'} | {secs:.0f} |")
        tex.append((label, axis, len(got), he.mean(), he.std(), dtxt, params, secs))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "netsize_report.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))

    TABLES.mkdir(parents=True, exist_ok=True)
    body = [r"\begin{tabular}{llrrrr}", r"\toprule",
            r"Configuración & Eje & Sem. & HE val. & $\Delta$ vs.\ def. & Params \\",
            r"\midrule"]
    for label, axis, n, m, sd, dtxt, params, secs in tex:
        f = lambda x: f"{x:.3f}".replace(".", "{,}")
        dd = dtxt if dtxt == "" else "$" + dtxt.replace(".", "{,}") + "$"
        # NB: apply the thousands separator ONLY to the parameter count — running it
        # over the whole row would turn every decimal "{,}" into "{\,}".
        ptxt = f"${params:,}$".replace(",", "\\,") if params else "n/d"
        body.append(f"{label} & {axis} & ${n}$ & ${f(m)} \\pm {f(sd)}$ & {dd} & {ptxt}" + r" \\")
    body += [r"\bottomrule", r"\end{tabular}"]
    (TABLES / "netsize.tex").write_text(
        "% generated by analysis/reports/netsize_report.py — do not edit by hand\n"
        "\\begin{table}[htbp]\n\\centering\\footnotesize\n"
        "\\caption[Tamaño de la red]{Barridos de un eje por vez a partir de la "
        "configuración por defecto, sobre \\texttt{" + ds + "}/" + alg + ". El estadístico "
        "es la mejor HE de validación (la que usa la selección de \\emph{checkpoint}), "
        "y $\\Delta$ compara cada semilla con la misma semilla de la configuración "
        "por defecto, de modo que la varianza entre semillas se cancela.}\n"
        "\\label{tab:netsize}\n" + "\n".join(body) + "\n\\end{table}\n")
    print(f"\n→ {(TABLES / 'netsize.tex').relative_to(ROOT)}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", default="vote"); ap.add_argument("--alg", default="greedy")
    a = ap.parse_args(); main(a.dataset, a.alg)
