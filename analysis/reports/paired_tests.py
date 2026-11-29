"""Paired tests, agent vs the trivial baseline, per `tab:principal` block.

`tab:principal` compares means. Every policy in a block was evaluated on the
SAME target sequence (`test.py` and `external.py` replay it from `--seed`), so a
difference of 0.03 SR between two policies is a difference on the same 300
nodes, and a paired test says whether it is more than the episode-to-episode
noise. This script asks that question three ways:

  * SR under the table's budget (β = 1 by default): per target, the agent's
    success minus the trivial's. With one seed the difference is in {-1, 0, 1}
    and the test is the exact McNemar test on the discordant pairs; with several
    seeds each side is first averaged over its seeds and the test is the
    sign-flip permutation test, which is McNemar's generalisation.
  * HE without a budget (`beta_none` evaluations, per-step goal checks): per
    target, `max(0, 1 - c/deg)` (0 on failure), same sign-flip test.
  * edits without a budget (`cost_to_hide.py`, the data of `tab:costo-crudo`):
    per node hidden by BOTH policies in every seed, agent edits minus trivial
    edits, Wilcoxon signed-rank (ties dropped, counted separately).

Also the previous methods against the trivial, SR, wherever their re-run is
episode-paired (same `target_node` list), which is what backs «the trivial
strategy already beats the previous methods».

Holm's correction is applied within each family (one family per question). The
SR the script recomputes for each block is asserted equal to the one
`paper_tables.principal_blocks` reports, so it cannot test a different
population than the table shows.

Outputs
-------
    outputs/analysis/paired_tests.json    every block, every test
    outputs/analysis/paired_tests.md      the same, readable

Usage
-----
    python analysis/reports/paired_tests.py [--tau 0.5] [--beta 1.0] [--perm 100000]
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import argparse
import json
from collections import defaultdict

import numpy as np
from scipy import stats

ROOT = Path(__file__).resolve().parents[2]

from analysis.tables.paper_tables import (EXTERNAL, OVERLAPPING_ALGS, principal_blocks,  # noqa: E402
                          select_cell)
from analysis.reports.signature_check import cells as cost_cells                          # noqa: E402
from analysis.reports.testing_report import load_cells, summarize                         # noqa: E402

OUT_JSON = ROOT / "outputs" / "analysis" / "paired_tests.json"
OUT_MD = ROOT / "outputs" / "analysis" / "paired_tests.md"


def evaluations():
    """{(model, ds, alg, tau, beta, n, he_exact): data}, the same key
    `select_cell` chooses on, so the chosen row maps back to one JSON."""
    out = {}
    for env, data in load_cells():
        n = len(data.get("Agent", next((v for k, v in data.items()
                                         if k != "env" and isinstance(v, dict)), {}))
                .get("goal", []))
        key = (env.get("model"), env.get("dataset"), env.get("detection_alg"),
               env.get("tau"), env.get("beta"), n,
               str(env.get("goal_check")) in ("1", "None"))
        out[key] = data
    return out


def per_node_he(m):
    g = np.asarray(m["goal"], dtype=float)
    st = np.asarray(m["steps"], dtype=float)
    dg = np.asarray(m["degree"], dtype=float).clip(min=1.0)
    return np.where(g > 0, np.clip(1.0 - st / dg, 0.0, 1.0), 0.0)


def sign_flip(d, n_perm, rng):
    """Two-sided paired test of mean(d) = 0. Exact McNemar when d ∈ {-1,0,1}."""
    d = np.asarray(d, dtype=float)
    nz = d[d != 0]
    if nz.size == 0:
        return 1.0, "exacta"
    if np.all(np.isin(nz, (-1.0, 1.0))):
        k = int((nz > 0).sum())
        return float(stats.binomtest(k, nz.size, 0.5).pvalue), "McNemar exacta"
    obs = abs(nz.sum())
    hits, done = 0, 0
    while done < n_perm:              # in chunks: n_perm x 300 floats is ~0.5 GB
        k = min(20000, n_perm - done)
        signs = rng.choice((-1.0, 1.0), size=(k, nz.size))
        hits += int(np.sum(np.abs(signs @ nz) >= obs - 1e-12))
        done += k
    return float((1 + hits) / (n_perm + 1)), "permutación de signos"


def bootstrap_ci(d, rng, n_boot=20000):
    d = np.asarray(d, dtype=float)
    idx = rng.integers(0, d.size, size=(n_boot, d.size))
    means = d[idx].mean(axis=1)
    return float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5))


def holm(ps):
    """Holm-adjusted p-values, same order as `ps`."""
    ps = np.asarray(ps, dtype=float)
    order = np.argsort(ps)
    adj = np.empty_like(ps)
    run = 0.0
    for rank, i in enumerate(order):
        run = max(run, (len(ps) - rank) * ps[i])
        adj[i] = min(1.0, run)
    return adj.tolist()


def chosen_data(rows, evals, ds, alg, tau, beta):
    """The per-model JSONs `select_cell` picks for one cell, plus provenance."""
    cell = [r for r in rows if r["dataset"] == ds and r["alg"] == alg
            and r["tau"] == tau and r["beta"] == beta]
    sel, at_home, _ = select_cell(cell, ds, alg, beta)
    ours = [r for r in sel if r["method"] == "Agent"
            and not r["model"].startswith("external-")]
    datas = [evals[(r["model"], ds, alg, tau, beta, r["n"], r["he_exact"])]
             for r in ours]
    ext = {}
    for r in sel:
        if r["model"] in EXTERNAL and r["method"] not in ("Random", "Trivial"):
            key = (r["model"], ds, alg, tau, beta, r["n"], r["he_exact"])
            if key in evals:
                ext[r["model"]] = evals[key][r["method"]]
    return datas, at_home, [r["model"] for r in ours], ext


def paired(datas, who_a, who_b, field):
    """Per-target values of two policies, each averaged over seeds."""
    targets = datas[0][who_a]["target_node"]
    for d in datas:
        assert d[who_a]["target_node"] == targets == d[who_b]["target_node"], \
            "target sequences differ: the episodes are not paired"
    f = (lambda m: np.asarray(m["goal"], dtype=float)) if field == "sr" else per_node_he
    a = np.mean([f(d[who_a]) for d in datas], axis=0)
    b = np.mean([f(d[who_b]) for d in datas], axis=0)
    return a, b, targets


def test_block(a, b, n_perm, rng):
    d = a - b
    p, kind = sign_flip(d, n_perm, rng)
    lo, hi = bootstrap_ci(d, rng)
    return {"a": float(a.mean()), "b": float(b.mean()), "diff": float(d.mean()),
            "ci": [lo, hi], "p": p, "test": kind, "n": int(d.size),
            "a_only": int((d > 0).sum()), "b_only": int((d < 0).sum())}


def edits_tests():
    """Wilcoxon on unbounded edits, agent vs trivial, per cost_to_hide cell."""
    by_cell = defaultdict(list)
    for model, env, d in cost_cells(0.5):
        by_cell[(env["dataset"], env["detection_alg"])].append(d)
    out = []
    for (ds, alg), ds_ in sorted(by_cell.items()):
        nodes = ds_[0]["nodes"]
        if any(d["nodes"] != nodes for d in ds_):
            continue
        both = np.ones(len(nodes), dtype=bool)
        ca, ct = [], []
        for d in ds_:
            both &= np.asarray(d["Agent"]["hidden"], bool) & np.asarray(d["Trivial"]["hidden"], bool)
            ca.append(np.asarray(d["Agent"]["cost"], float))
            ct.append(np.asarray(d["Trivial"]["cost"], float))
        a = np.mean(ca, axis=0)[both]
        t = np.mean(ct, axis=0)[both]
        diff = a - t
        nz = diff[diff != 0]
        p = float(stats.wilcoxon(nz).pvalue) if nz.size else 1.0
        out.append({"cell": f"{ds}/{alg}", "seeds": len(ds_), "n": int(both.sum()),
                    "agent": float(a.mean()), "trivial": float(t.mean()),
                    "cheaper": int((diff < 0).sum()), "equal": int((diff == 0).sum()),
                    "dearer": int((diff > 0).sum()), "p": p})
    return out


def compute(rows=None, tau=0.5, beta=1.0, n_perm=100000):
    """Every family of tests, as a dict. `paper_tables.py` and `cap6_figures.py`
    call this for their significance marks, so a mark cannot disagree with
    `paired_tests.json`."""
    rng = np.random.default_rng(0)
    rows = rows if rows is not None else summarize(load_cells())
    evals = evaluations()
    res = {"sr": [], "he_none": [], "ext_vs_trivial": [], "edits": edits_tests()}

    for ds, alg, at_home, lines, _ in principal_blocks(rows, tau, beta):
        datas, _, models, ext = chosen_data(rows, evals, ds, alg, tau, beta)
        a, t, targets = paired(datas, "Agent", "Trivial", "sr")
        table_sr = {m: sr for m, sr, *_ in lines}
        # The table averages per-model SRs; equal n per model makes that the
        # mean over the seed-averaged targets, so the two must coincide.
        assert abs(a.mean() - table_sr["Agent"]) < 1e-9, (ds, alg)
        assert abs(t.mean() - table_sr["Trivial"]) < 1e-9, (ds, alg)
        r = test_block(a, t, n_perm, rng)
        r.update(block=f"{ds}/{alg}", home=at_home, seeds=len(datas), models=models)
        res["sr"].append(r)

        for key, m in ext.items():
            if m["target_node"] != targets:
                continue
            e = np.asarray(m["goal"], dtype=float)
            q = test_block(t, e, n_perm, rng)
            q.update(block=f"{ds}/{alg}", method=key, home=at_home)
            res["ext_vs_trivial"].append(q)

        none_rows = [x for x in rows if x["dataset"] == ds and x["alg"] == alg
                     and x["tau"] == tau and x["beta"] is None
                     and x["alg"] not in OVERLAPPING_ALGS]
        if not any(x["method"] == "Agent" for x in none_rows):
            continue
        dn, home_n, models_n, _ = chosen_data(rows, evals, ds, alg, tau, None)
        if not dn or "Trivial" not in dn[0]:
            continue
        a, t, _ = paired(dn, "Agent", "Trivial", "he")
        h = test_block(a, t, n_perm, rng)
        h.update(block=f"{ds}/{alg}", home=home_n, seeds=len(dn), models=models_n)
        res["he_none"].append(h)

    for fam in ("sr", "he_none", "ext_vs_trivial", "edits"):
        for r, pa in zip(res[fam], holm([r["p"] for r in res[fam]])):
            r["p_holm"] = pa
    return res


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tau", type=float, default=0.5)
    ap.add_argument("--beta", type=float, default=1.0)
    ap.add_argument("--perm", type=int, default=100000)
    args = ap.parse_args()
    res = compute(tau=args.tau, beta=args.beta, n_perm=args.perm)

    OUT_JSON.write_text(json.dumps(res, indent=1))

    md = ["# Paired tests, agent vs trivial (`analysis/reports/paired_tests.py`)", "",
          f"τ = {args.tau}; SR at β = {args.beta}; HE and edits without a budget. "
          "Holm within each family.", ""]

    def fmt(r, a_lbl, b_lbl):
        return (f"| {r['block']} | {'propio' if r['home'] else 'transferido'} | "
                f"{r.get('seeds', 1)} | {r['n']} | {r['a']:.3f} | {r['b']:.3f} | "
                f"{r['diff']:+.3f} [{r['ci'][0]:+.3f}, {r['ci'][1]:+.3f}] | "
                f"{r['a_only']}/{r['b_only']} | {r['p']:.4f} | {r['p_holm']:.4f} | {r['test']} |")

    for fam, title, a_lbl, b_lbl in (("sr", f"SR (β = {args.beta})", "agent", "trivial"),
                                     ("he_none", "HE without a budget", "agent", "trivial")):
        md += [f"## {title}", "",
               f"| block | origin | seeds | n | {a_lbl} | {b_lbl} | diff [95% CI] | "
               f"{a_lbl} only/{b_lbl} only | p | p Holm | test |",
               "|" + "---|" * 11]
        md += [fmt(r, a_lbl, b_lbl) for r in res[fam]]
        md.append("")
    md += ["## Trivial vs previous methods (SR)", "",
           "| block | origin | method | n | trivial | method | diff [95% CI] | "
           "trivial only/method only | p | p Holm | test |", "|" + "---|" * 11]
    for r in res["ext_vs_trivial"]:
        md.append(f"| {r['block']} | {'propio' if r['home'] else 'transferido'} | "
                  f"{r['method']} | {r['n']} | {r['a']:.3f} | {r['b']:.3f} | "
                  f"{r['diff']:+.3f} [{r['ci'][0]:+.3f}, {r['ci'][1]:+.3f}] | "
                  f"{r['a_only']}/{r['b_only']} | {r['p']:.4f} | {r['p_holm']:.4f} | {r['test']} |")
    md += ["", "## Edits without a budget (nodes both hide in every seed)", "",
           "| cell | seeds | n | agent | trivial | cheaper/equal/dearer | p Wilcoxon | p Holm |",
           "|" + "---|" * 8]
    for r in res["edits"]:
        md.append(f"| {r['cell']} | {r['seeds']} | {r['n']} | {r['agent']:.2f} | "
                  f"{r['trivial']:.2f} | {r['cheaper']}/{r['equal']}/{r['dearer']} | "
                  f"{r['p']:.2e} | {r['p_holm']:.2e} |")
    OUT_MD.write_text("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
