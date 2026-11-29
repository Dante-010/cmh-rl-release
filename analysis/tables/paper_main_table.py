"""
The paper's main comparison table (paper task X2, WSDM reviews R2 #4-5, R3 #2, R4 #3).

The reviewers asked for numbers, not scatter plots: per graph and budget, success rate and NMI
with 95 % intervals and per-episode time, for every method on the same episodes, with the
budget in edits. This reads the per-episode evaluation files directly:

    outputs/evaluation/gated/{model}/{ds}/{alg}/node_hiding/tau_{t}/beta_{b}/evaluation_node_hiding.json

Agent: one policy per graph, `paper_tables.pick_models(select=True)` (the seed with the best
validation HE, as in every comparison with previous methods). Restricted random and trivial:
the same evaluation file as the agent, same targets. External methods: their re-run files. All
methods are restricted to the common prefix of the target sequence (all evaluations draw targets
with the same seed; the prefix is checked, a mismatch drops the method from the row).

Intervals: 95 % bootstrap over episodes (2000 resamples). Time: mean milliseconds per episode,
same machine; the agent's timer includes the environment reset and the final full-graph
detection and the external methods' timer does not (see analysis/reports/training_cost.py), so the
agent's time is if anything overstated.

    python analysis/tables/paper_main_table.py
    python analysis/tables/paper_main_table.py --betas 1.0

Outputs: latex/papers/now/tables/main_results.tex, outputs/analysis/paper_main_table.md
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import argparse
import json

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
from analysis.tables.paper_tables import pick_models, graph_size                      # noqa: E402

TAB = ROOT / "latex" / "papers" / "now" / "tables" / "main_results.tex"
MD = ROOT / "outputs" / "analysis" / "paper_main_table.md"
EXTERNAL = {"external-drl-agent": "Original DRL", "external-nabla-cmh": r"$\nabla$-CMH",
            "external-nabla-cmh-proj": r"$\nabla$-proj."}
PILOT = {"90"}


def evals(model, ds, alg, tau, beta):
    f = (ROOT / "outputs" / "evaluation" / "gated" / model / ds / alg / "node_hiding" / f"tau_{tau}"
         / f"beta_{beta}" / "evaluation_node_hiding.json")
    return json.loads(f.read_text()) if f.exists() else None


def boot(x, rng, n=2000):
    x = np.asarray(x, float)
    if not len(x):
        return float("nan"), float("nan"), float("nan")
    b = x[rng.integers(0, len(x), (n, len(x)))].mean(1)
    return float(x.mean()), float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5))


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--datasets", nargs="+", default=["kar", "words", "vote", "pow"])
    p.add_argument("--alg", default="greedy")
    p.add_argument("--tau", type=float, default=0.5)
    p.add_argument("--betas", nargs="+", type=float, default=[0.5, 1.0])
    args = p.parse_args()
    rng = np.random.default_rng(0)

    gated = ROOT / "outputs" / "evaluation" / "gated"
    rows = []
    for ds in args.datasets:
        candidates = {d.name for d in gated.iterdir()
                      if "-seed_" in d.name and d.name.split("-seed_")[1] not in PILOT
                      and "_" not in d.name.split("-seed_")[1]}
        for beta in args.betas:
            have = {m for m in candidates if evals(m, ds, args.alg, args.tau, beta)}
            chosen, home = pick_models(have, ds, args.alg, select=True)
            if not chosen:
                print(f"  {ds} beta={beta}: no agent evaluation"); continue
            ag = evals(chosen[0], ds, args.alg, args.tau, beta)
            T = ag["Agent"]["target_node"]
            methods = {"Ours": ag["Agent"]}
            for k, lbl in EXTERNAL.items():
                e = evals(k, ds, args.alg, args.tau, beta)
                if e:
                    m = next(v for kk, v in e.items() if kk != "env" and isinstance(v, dict))
                    methods[lbl] = m
            methods["Trivial"] = ag.get("Trivial")
            methods["Random"] = ag.get("Random")
            n = min(len(m["target_node"]) for m in methods.values() if m)
            row = {"dataset": ds, "beta": beta, "home": home, "model": chosen[0], "n": n,
                   "budget": max(1, int(beta * 2 * graph_size(ds)[1] / graph_size(ds)[0]))}
            for lbl, m in methods.items():
                if not m or m["target_node"][:n] != T[:n]:
                    print(f"  {ds} beta={beta}: {lbl} target sequence differs, dropped")
                    continue
                row[lbl] = {"sr": boot(m["goal"][:n], rng), "nmi": boot(m["nmi"][:n], rng),
                            "ms": float(np.mean(m["time"][:n]) * 1000) if m.get("time") else float("nan")}
            rows.append(row)

    order = ["Ours", *EXTERNAL.values(), "Trivial", "Random"]
    learned = ["Ours", *EXTERNAL.values()]
    f3 = lambda x: "n/a" if not np.isfinite(x) else f"{x:.3f}"
    body, md = [], ["| graph | beta | budget | n | method | SR [95% CI] | NMI [95% CI] | ms/episode |",
                    "|---|---|---|---|---|---|---|---|"]
    for r in rows:
        best = max(r[k]["sr"][0] for k in learned if k in r)
        for i, k in enumerate(order):
            if k not in r:
                continue
            sr, nmi, ms = r[k]["sr"], r[k]["nmi"], r[k]["ms"]
            srt = f"{f3(sr[0])} [{f3(sr[1])}, {f3(sr[2])}]"
            if k in learned and abs(sr[0] - best) < 1e-12:
                srt = rf"\textbf{{{f3(sr[0])}}} [{f3(sr[1])}, {f3(sr[2])}]"
            mark = "" if r["home"] else r"$^\dagger$"
            lead = (rf"\texttt{{{r['dataset']}}}{mark} & {r['budget']} & {r['n']}"
                    if k == "Ours" else " & & ")
            body.append(f"{lead} & {k} & {srt} & {f3(nmi[0])} [{f3(nmi[1])}, {f3(nmi[2])}] & "
                        f"{ms:.1f} \\\\")
            md.append(f"| {r['dataset']} | {r['beta']} | {r['budget']} | {r['n']} | {k} | {srt} | "
                      f"{f3(nmi[0])} [{f3(nmi[1])}, {f3(nmi[2])}] | {ms:.1f} |")
        body.append(r"\midrule")
    if body and body[-1] == r"\midrule":
        body.pop()
    tex = "\n".join([r"% GENERATED by analysis/tables/paper_main_table.py — do not edit by hand.",
                     r"\begin{tabular}{lrrlccr}", r"\toprule",
                     r"Graph & Budget & $n$ & Method & SR [95\% CI] & NMI [95\% CI] & ms/ep. \\",
                     r"\midrule", *body, r"\bottomrule", r"\end{tabular}"]) + "\n"
    TAB.parent.mkdir(parents=True, exist_ok=True)
    TAB.write_text(tex)
    MD.write_text(f"# Main comparison (paper), {args.alg}, tau = {args.tau}\n\n"
                  "Generated by `analysis/tables/paper_main_table.py`. Bootstrap 95 % CIs over episodes. "
                  "Bold: best learned or optimised method (baselines never bold).\n\n"
                  + "\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
