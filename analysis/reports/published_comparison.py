"""
Our agent against the PUBLISHED external numbers, episode-paired.

Data-only. Reads what `experiments/published_replay.py` writes under
`outputs/evaluation/published/**` and emits the table Chapter 6 needs.

What makes this different from `analysis/reports/testing_report.py`'s external columns:
those come from a LOCAL RE-RUN of the vendored code, which the thesis has to
caveat (the original agent's published numbers could not be reproduced here, so
its local column sits below what its authors report). The numbers here are the
authors' OWN, taken from the result files their repositories ship, and our agent
was replayed on THEIR target nodes under THEIR budget convention (|E|/|V|). So
the comparison is paired episode by episode and does not depend on reproducing
anybody's training.

Two guards, because both failures are easy to make silently:

  * Every comparison is restricted to the episodes the two sides SHARE. The
    published files do not all use the same target list — in the original
    repository's `vote` cell the betweenness baseline ran on a different set of
    300 nodes than the other five methods — so pooling raw column means would
    compare different tasks. Each cell reports its own n.
  * A published method whose episodes we could not replay (target node in a
    singleton community under our detection run) is dropped from that pairing,
    not scored as a failure.

Usage
-----
    python analysis/reports/published_comparison.py
    python analysis/reports/published_comparison.py --tau 0.5 --sources nabla

Outputs
-------
    outputs/analysis/published_comparison.md
    latex/tesis_rollback/tables/publicados.tex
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
from analysis.tables.paper_tables import best_val_seed                     # noqa: E402
IN_ROOT = ROOT / "outputs" / "evaluation" / "published"
OUT_MD = ROOT / "outputs" / "analysis" / "published_comparison.md"
TAB = ROOT / "latex" / "tesis_rollback" / "tables" / "publicados.tex"

PILOT_SEEDS = {"90"}
DATASET_ORDER = ["kar", "words", "vote", "pow", "fb-75"]
STOCHASTIC = {"louvain"}
# Which stopping rule each published method uses (their code, 2026-10-21).
RULE_OF = {"DRL original": "full", "nabla-proj": "full", "nabla-CMH": "first"}
# On a stochastic detector each published method is compared with our agent under
# its own stopping rule. The table shows one row per cell: in the nabla
# repository ours under nabla-CMH's first-success rule, in the original
# repository under the DRL agent's whole-budget rule (author, 2026-10-27).
# The columns the thesis reports, in reading order. Everything else the
# published files carry (their own random / degree / betweenness / roam / dice)
# stays in the markdown, which is the checkable long form.
HEADLINE = ["DRL original", "nabla-CMH", "nabla-proj"]
TEX_NAME = {"DRL original": "DRL original", "nabla-CMH": r"$\nabla$-CMH",
            "nabla-proj": r"$\nabla$-proy."}


def num(x, nd=3):
    if x is None or not np.isfinite(x):
        return "n/d"
    return f"{x:.{nd}f}".replace(".", "{,}")


def is_default_variant(model: str) -> bool:
    """`vote-greedy-seed_0` yes; `vote-greedy-seed_0_gated` / `_beta1.0` no.

    Same rule as `transfer_report.variant_of`: only the untagged runs — the
    single-actor architecture the thesis ships — speak for the agent column.
    """
    m = re.search(r"-seed_(\d+)(?:_(.+))?$", model)
    return bool(m) and m.group(2) is None and m.group(1) not in PILOT_SEEDS


def load(sources, tau):
    """(source, ds, alg, beta) → {"ours": [{model, node→rec}], "published": {...}}"""
    cells = defaultdict(lambda: {"ours": [], "published": None, "env": None})
    for f in sorted(IN_ROOT.glob("*/*/*/*/*/*/replay*.json")):
        d = json.loads(f.read_text())
        env = d["env"]
        # Stopping rule (2026-10-21). The DRL agent and nabla-proj spend the
        # whole budget and check once; nabla-CMH stops at its first success, as
        # our agent does (checked in their code). Under a deterministic detector
        # the first-success stop is exact, so deterministic cells use it for
        # every method. Under Louvain a stop is one detection run and the score
        # another, so there each published method is paired with our agent
        # under ITS rule: two rows, never pooled (RULE_OF).
        rule = "full" if f.name == "replay_full.json" else "first"
        if rule == "full" and env["detection_alg"] not in STOCHASTIC:
            continue
        if env["source"] not in sources or abs(env["tau"] - tau) > 1e-9:
            continue
        if not is_default_variant(env["model"]):
            continue
        key = (env["source"], env["dataset"], env["detection_alg"], env["beta"], rule)
        cells[key]["ours"].append((env["model"], d["ours"]))
        if d.get("ours_baselines"):
            cells[key].setdefault("base", {})[env["model"]] = d["ours_baselines"]
        cells[key]["all_models"] = cells[key].get("all_models", set()) | {env["model"]}
        # The published side is identical across our seeds by construction.
        cells[key]["published"] = d["published"]
        cells[key]["env"] = env
    return cells


def pick_models(runs, dataset, alg):
    """Which of our policies speak for this cell, and whether it is home ground.

    Same rule as `paper_tables.pick_models`, and for the same reason: pooling a
    policy trained on THIS graph with one transferred from another averages two
    different quantities into a column headed "our agent". Measured on `vote`
    β=1, the transferred `words-louvain` policy scores 0.721 against ~0.80 for
    the two `vote` specialists — including it moves the headline number without
    the reader being able to see why.

    Home models when they exist; otherwise the generalist; otherwise whatever
    was run, and the caller says so.
    """
    home = [(m, r) for m, r in runs if m.startswith(f"{dataset}-{alg}-seed_")]
    if home:
        # One seed, chosen by validation HE, as in every comparison against the
        # previous methods (paper_tables.best_val_seed).
        keep = set(best_val_seed({m for m, _ in home}))
        return [(m, r) for m, r in home if m in keep], "propio"
    gen = [(m, r) for m, r in runs if re.fullmatch(r"generalist-seed_\d+", m)]
    if gen:
        return gen, "general"
    return runs, "transferido"


def paired(ours_runs, pub_rec, field="goal"):
    """Mean over the episodes both sides ran, plus a paired bootstrap CI on Δ.

    `ours_runs` is one dict per seed; the agent value for an episode is the mean
    over the seeds that replayed that node, so the pairing is one published
    episode ↔ one agent number, and seed variance does not inflate n.
    """
    xs, ys = [], []
    for node, val in zip(pub_rec["target_node"], pub_rec[field]):
        mine = [r[str(node)][field] for _, r in ours_runs if str(node) in r]
        if not mine:
            continue
        xs.append(float(np.mean(mine)))
        ys.append(float(val))
    if not xs:
        return None
    x, y = np.array(xs), np.array(ys)
    d = x - y
    rng = np.random.default_rng(0)
    boot = np.array([d[rng.integers(0, len(d), len(d))].mean() for _ in range(2000)])
    return {"n": len(d), "ours": x.mean(), "theirs": y.mean(),
            "delta": d.mean(), "lo": float(np.percentile(boot, 2.5)),
            "hi": float(np.percentile(boot, 97.5)),
            "wins": int((d > 0).sum()), "ties": int((d == 0).sum())}


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--sources", nargs="+", default=["original", "nabla"])
    p.add_argument("--tau", type=float, default=0.5)
    p.add_argument("--paper", action="store_true",
                   help="write the English paper table with our trivial and random baselines "
                        "replayed on the same published episodes (latex/papers/now/tables/), "
                        "instead of the thesis table; needs published_replay.py --baselines-only")
    args = p.parse_args()

    cells = load(args.sources, args.tau)
    if not cells:
        sys.exit("No replays under outputs/evaluation/published/. Run experiments/published_replay.py.")

    md = ["# Our agent vs the PUBLISHED external numbers", "",
          f"τ = {args.tau}. Our agent replayed on the authors' own target nodes, "
          "under EXACTLY the budget (in edits) their result files record for that cell — "
          "their β is in their halved |E|/|V| convention, so their β=2 ≈ our β=1 — scored with our "
          "`eval_goal`. Every row is restricted to the episodes both sides ran; "
          "`n` is that intersection. `Δ` is the paired mean difference with a "
          "2000-resample bootstrap 95 % CI.", ""]
    raw_rows = []

    # Their beta=0.5 is our true beta=0.25 (their convention is halved, see the
    # module docstring): too small a budget to carry a meaningful comparison, so
    # it never appears in the thesis table. Their beta=2.0 (our true beta=1) is
    # kept — it is the single best-covered point, since it is the widest budget
    # every repository published and it lands exactly on one of our own grid
    # points once translated.
    order = sorted((k for k in cells if abs(k[3] - 0.5) > 1e-9),
                   key=lambda k: (k[0],
                                  DATASET_ORDER.index(k[1]) if k[1] in DATASET_ORDER else 99,
                                  k[2], k[3], k[4] != "full"))
    for key in order:
        source, ds, alg, beta, rule = key
        stochastic = alg in STOCHASTIC
        c = cells[key]
        env = c["env"]
        chosen, provenance = pick_models(c["ours"], ds, alg)
        md += [f"## `{ds}` / {alg} / β = {beta} — {source} repository"
               + (f" — our rule: {'whole budget' if rule == 'full' else 'first success'}"
                  if stochastic else ""), "",
               f"Budget {env['edge_budget']} edits, read from their result file (their β, halved |E|/|V| convention). "
               f"Our policies: {len(chosen)} [{provenance}] "
               f"({', '.join(sorted(m for m, _ in chosen))}); "
               f"{len(c['ours'])} replayed this cell in total. "
               f"{env['n_replayed']}/{env['n_published_nodes']} published targets "
               f"replayable ({env['n_skipped_singleton']} in a singleton community "
               f"under our detection run).", "",
               "| método publicado | n | SR nuestro | SR publicado | Δ | IC 95 % | "
               "gana/empata | NMI nuestro | NMI publicado |",
               "|---|---|---|---|---|---|---|---|---|"]
        headline = {}
        for method, rec in sorted(c["published"].items()):
            r = paired(chosen, rec, "goal")
            if r is None:
                continue
            nm = paired(chosen, rec, "nmi") if rec.get("nmi") else None
            md.append(f"| {method} | {r['n']} | {r['ours']:.3f} | {r['theirs']:.3f} "
                      f"| **{r['delta']:+.3f}** | [{r['lo']:+.3f}, {r['hi']:+.3f}] "
                      f"| {r['wins']}/{r['ties']} "
                      f"| {nm['ours']:.3f} | {nm['theirs']:.3f} |"
                      if nm else
                      f"| {method} | {r['n']} | {r['ours']:.3f} | {r['theirs']:.3f} "
                      f"| **{r['delta']:+.3f}** | [{r['lo']:+.3f}, {r['hi']:+.3f}] "
                      f"| {r['wins']}/{r['ties']} | --- | --- |")
            if method in HEADLINE and (not stochastic or RULE_OF[method] == rule):
                headline[method] = r
        md.append("")
        # Our two baselines on the same published episodes (paper only).
        base_sr = {}
        bases = c.get("base", {})
        ref = next((c["published"][m] for m in HEADLINE if m in c["published"]), None)
        for bname in ("Trivial", "Random"):
            runs = [(m, bases[m][bname]) for m, _ in chosen if m in bases and bases[m].get(bname)]
            if runs and ref is not None:
                vals = [np.mean([r[str(nd)]["goal"] for _, r in runs if str(nd) in r])
                        for nd in ref["target_node"] if any(str(nd) in r for _, r in runs)]
                base_sr[bname] = float(np.mean(vals)) if vals else None
        if headline:
            raw_rows.append(dict(source=source, ds=ds, beta=beta, rule=rule,
                                 stochastic=stochastic, budget=int(env["edge_budget"]),
                                 ours=np.mean([r["ours"] for r in headline.values()]),
                                 theirs={m: r["theirs"] for m, r in headline.items()},
                                 present=[m for m in HEADLINE if m in c["published"]],
                                 base=base_sr,
                                 n=max(r["n"] for r in headline.values())))

    # Merge the two stopping-rule rows of a stochastic cell into one.
    merged = []
    for r in raw_rows:
        twin = next((m for m in merged if (m["source"], m["ds"], m["beta"])
                     == (r["source"], r["ds"], r["beta"])), None)
        if twin is None:
            merged.append(dict(r, theirs=dict(r["theirs"])))
            continue
        full, first = (twin, r) if twin["rule"] == "full" else (r, twin)
        keep = first if r["source"] == "nabla" else full
        twin.update(rule=keep["rule"], ours=keep["ours"], n=max(full["n"], first["n"]),
                    base=keep["base"], theirs={**first["theirs"], **full["theirs"]})
    tex_rows = []
    for r in merged:
        best = max([r["ours"]] + list(r["theirs"].values()))
        fmt = lambda v: rf"\textbf{{{num(v)}}}" if abs(v - best) < 1e-9 else num(v)
        ours = fmt(r["ours"])
        cols = [fmt(r["theirs"][m]) if m in r["theirs"] else
                ("" if m in r["present"] else "n/d") for m in HEADLINE]
        tex_rows.append((r["source"], r["ds"], r["beta"], r["budget"], ours, *cols, str(r["n"])))

    if args.paper:
        write_paper_table(merged)
        return

    # ── the LaTeX table ───────────────────────────────────────────────────────
    REPO = {"nabla": r"$\nabla$-CMH", "original": "DRL"}
    body, last = [], None
    for source, ds, beta, budget, ours, a, b, cc, n in tex_rows:
        if last is not None and last != (source, ds):
            body.append(r"\midrule")
        head = (rf"\texttt{{{ds}}} & {REPO.get(source, source)}"
                if last != (source, ds) else " & ")
        # No beta column: theirs is in a convention half of ours, and the
        # budget in edits is what makes the comparison (Esteban, 2026-10-21).
        body.append(f"{head} & {budget} & {n} & {ours} & {a} & {b} & {cc} \\\\")
        last = (source, ds)
    tex = "\n".join([
        r"% GENERATED by analysis/reports/published_comparison.py — do not edit by hand.",
        r"\begin{tabular}{llrrrrrr}", r"\toprule",
        r" & & & & \multicolumn{4}{c}{Tasa de éxito (SR)} \\", r"\cmidrule(lr){5-8}",
        r" & Repo- & Presup. & & & DRL & & \\",
        r"Grafo & sitorio & (modif.) & $n$ & Agente & original & $\nabla$-CMH & $\nabla$-proy. \\",
        r"\midrule", *body, r"\bottomrule", r"\end{tabular}"])
    tex += "\n"
    TAB.parent.mkdir(parents=True, exist_ok=True)
    TAB.write_text(tex)

    md += ["", "## Nota de lectura", "",
           "Las columnas externas son los valores que **publicaron sus autores**, "
           "leídos de los archivos de resultados que acompañan a cada repositorio; "
           "no son reejecuciones locales. Nuestra columna es la misma política "
           "evaluada sobre **esos mismos episodios**, con el presupuesto de ellos. "
           "Es la comparación que la advertencia de replicación de la "
           "Sección `sec:res-agent` no podía hacer.", ""]
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(md))
    print(f"→ {OUT_MD.relative_to(ROOT)}")
    print(f"→ {TAB.relative_to(ROOT)}")


PAPER_TAB = ROOT / "latex" / "papers" / "now" / "tables" / "published_replay.tex"
PAPER_MD = ROOT / "outputs" / "analysis" / "published_comparison_paper.md"


def write_paper_table(merged):
    """English, decimal point, with our trivial and random replayed on the same published
    episodes. Bold marks the best LEARNED or optimised method; the baselines are reported
    beside them, never bolded (they are measuring instruments)."""
    en = lambda x: "n/a" if x is None or not np.isfinite(x) else f"{x:.3f}"
    REPO = {"nabla": r"$\nabla$-CMH", "original": "DRL"}
    body, last, md = [], None, ["| graph | repository | budget | n | ours | DRL | nabla-CMH | nabla-proj | trivial | random |",
                                "|---|---|---|---|---|---|---|---|---|---|"]
    for r in merged:
        best = max([r["ours"]] + list(r["theirs"].values()))
        fmt = lambda v: rf"\textbf{{{en(v)}}}" if abs(v - best) < 1e-9 else en(v)
        ours = fmt(r["ours"])
        cols = [fmt(r["theirs"][m]) if m in r["theirs"] else
                ("" if m in r["present"] else "n/a") for m in HEADLINE]
        b = r.get("base") or {}
        if last is not None and last != (r["source"], r["ds"]):
            body.append(r"\midrule")
        head = (rf"\texttt{{{r['ds']}}} & {REPO.get(r['source'], r['source'])}"
                if last != (r["source"], r["ds"]) else " & ")
        body.append(f"{head} & {r['budget']} & {r['n']} & {ours} & {' & '.join(cols)} "
                    f"& {en(b.get('Trivial'))} & {en(b.get('Random'))} \\\\")
        md.append(f"| {r['ds']} | {r['source']} | {r['budget']} | {r['n']} | {r['ours']:.3f} | "
                  + " | ".join(en(r['theirs'].get(m)) for m in HEADLINE)
                  + f" | {en(b.get('Trivial'))} | {en(b.get('Random'))} |")
        last = (r["source"], r["ds"])
    tex = "\n".join([
        r"% GENERATED by analysis/reports/published_comparison.py --paper — do not edit by hand.",
        r"\begin{tabular}{llrrrrrrrr}", r"\toprule",
        r" & & & & \multicolumn{6}{c}{Success rate} \\", r"\cmidrule(lr){5-10}",
        r" & & Budget & & & DRL & & & & \\",
        r"Graph & Repository & (edits) & $n$ & Ours & original & $\nabla$-CMH & $\nabla$-proj. & Trivial & Random \\",
        r"\midrule", *body, r"\bottomrule", r"\end{tabular}"])
    PAPER_TAB.parent.mkdir(parents=True, exist_ok=True)
    PAPER_TAB.write_text(tex + "\n")
    PAPER_MD.write_text("# Published-episode replay with our baselines (paper)\n\n"
                        "Generated by `analysis/reports/published_comparison.py --paper`. Published columns are the "
                        "authors' numbers; ours, trivial and random are replayed on the same target nodes "
                        "with the budget read from their files.\n\n" + "\n".join(md) + "\n")
    print(f"→ {PAPER_TAB.relative_to(ROOT)}\n→ {PAPER_MD.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
