"""
Transfer report — how a policy performs OFF the cell it was trained on.

Three transfer axes, one script. Every one of them reads the SAME evaluation
JSONs `experiments/test.py` already writes, so nothing has to be re-run to
change the view:

  detector   train on FastGreedy, test on Louvain / Walktrap / …  (dataset fixed)
  dataset    train on vote, test on words / football / …          (detector fixed)
  pooled     the generalist against the single-graph specialists on the SAME
             held-out cells — the only fair way to state "one policy transfers"

THE ONE RULE THIS SCRIPT EXISTS TO ENFORCE: a transfer number is meaningless on
its own. Raw HE on the destination measures the DESTINATION, not the transfer —
an agent scores HE 0.65 on words and 0.34 on vote while being the same policy,
because words is easier. So every cell is reported as LIFT over the destination
graph's own floors, and the floors come from the same JSON as the agent (test.py
replays the identical target sequence through the restricted-random and trivial
policies), which makes them the destination's floors by construction:

    lift = HE_agent − max(HE_random, HE_trivial)

max, not random: on sparse graphs the DEGENERATE "cut every intra-community
edge" strategy beats restricted random, and an agent that only clears the lower
of the two has not shown anything (see docs/PROJECT.md → "Two baselines, not one").

And the headline of a transfer matrix is RETENTION — the off-diagonal lift as a
fraction of the same policy's in-domain lift:

    retention = lift(train A → test B) / lift(train A → test A)

1.0 means the policy is as far above the floor away from home as at home. It is
scale-free across destinations of wildly different difficulty, which is exactly
the property a raw score lacks. Retention is undefined (and printed as "—")
where the in-domain lift is ≤ 0: nothing was learned at home, so there is no
transfer to measure.

Regimes are never mixed: unbounded cells (β = None) are scored on HE, budgeted
cells on SR. See docs/PROJECT.md → "The unbounded-budget metric".

Usage
-----
    python analysis/reports/transfer_report.py                       # every axis it can build
    python analysis/reports/transfer_report.py --axis detector --dataset vote
    python analysis/reports/transfer_report.py --tau 0.5 --beta none
Outputs → outputs/analysis/transfer_report.md + transfer_{axis}_*.png
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import argparse
import re
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[2]

from analysis.reports.testing_report import load_cells, summarize          # noqa: E402

OUT_DIR = ROOT / "outputs" / "analysis"
GENERALIST = "generalist"
# The generalist the thesis reports is the UNTAGGED one. Tagged retrains
# (`seed_0_single8k`, `seed_0_single32k`, …, TODO §19) are other training regimes;
# every generator matches model ids against this, never with a prefix test.
GENERALIST_MODEL = re.compile(r"generalist-seed_\d+")


def is_generalist(model: str) -> bool:
    return bool(GENERALIST_MODEL.fullmatch(model or ""))
TAB_DIR = ROOT / "latex" / "tesis_rollback" / "tables"
ALG_ES = {"greedy": "FastGreedy", "louvain": "Louvain",
          "walktrap": "Walktrap"}


# ── model identity ────────────────────────────────────────────────────────────

def parse_model(model_id: str):
    """'vote-greedy-seed_0_remfirst' → ('vote', 'greedy', 'seed_0_remfirst').

    The generalist has no single training cell — 'generalist-seed_0' →
    ('generalist', None, 'seed_0') — and is handled as its own row rather than
    being dropped, because comparing it against the specialists IS the point.
    """
    # Split on the FIRST "-seed_", then take the detector from the RIGHT of the
    # prefix: a dataset name may contain a hyphen ("fb-75"), and a plain
    # split("-") read 'fb-75-louvain-seed_0' as dataset 'fb', detector '75', so
    # the specialist trained ON fb-75 entered the doubly-neutral table as a
    # policy visiting fb-75 from elsewhere (2026-10-14). Run tags may contain
    # hyphens too ("enc-gcn"), which is why the split is on "-seed_".
    if model_id.startswith(GENERALIST + "-"):
        return GENERALIST, None, model_id[len(GENERALIST) + 1:]
    if "-seed_" not in model_id:
        return model_id, None, ""
    prefix, rest = model_id.split("-seed_", 1)
    if "-" not in prefix:
        return model_id, None, ""
    dataset, alg = prefix.rsplit("-", 1)
    return dataset, alg, "seed_" + rest


# Seed 90 is RESERVED for `run_all.sh --stages pilot`: a 1500-episode throwaway
# whose numbers are undertrained BY CONSTRUCTION ("read the shape, never the
# value", docs/PROJECT.md). It has no business in a results table — and it does not
# stay out on its own: before this filter it was reported as the BEST specialist
# on words/greedy, beating eight properly trained seeds, purely because a short
# run on an easy destination can get lucky.
PILOT_SEEDS = {90}


def is_pilot(run: str) -> bool:
    """seed_90 / seed_90_remfirst / seed_90_gated → True; seed_9 → False."""
    m = re.match(r"seed_(\d+)", run)
    return bool(m) and int(m.group(1)) in PILOT_SEEDS


def variant_of(run: str) -> str:
    """seed_0_remfirst → remfirst; seed_0 → single (the default arch).

    ANY tag becomes its own variant, not just the two architecture ones. This
    matters: `train.py` also emits `_beta1.0`, `_feat-*`, `_h64`, `_L1`,
    `_enc-gcn`, `_topk10`, `_obj-*`, `_heur-*` … and a tag it did not recognise
    used to fall through to the default architecture, which silently pooled a
    DIFFERENT training regime into the default rows.

    The untagged run is the SINGLE-head architecture (one actor, one critic, no
    mode gate) — that is what the thesis reports. `_gated` is the two-head
    ablation variant. This was the other way round before 2026-09-08.
    """
    m = re.fullmatch(r"seed_\d+(?:_(.+))?", run)
    tag = m.group(1) if m else None
    return tag if tag else "single"


# ── cell assembly ─────────────────────────────────────────────────────────────

def build_rows(tau=None, beta="any", variants=("single",),
               include_pilot=False):
    """One row per (model, test cell): agent score, both floors, and the lift.

    `beta`: 'none' keeps only the unbounded cells (scored on HE), a float keeps
    that budget (scored on SR), 'any' keeps both and tags each row's regime.
    """
    rows = []
    by_cell = defaultdict(dict)
    for r in summarize(load_cells()):
        key = (r["model"], r["dataset"], r["alg"], r["tau"], r["beta"])
        by_cell[key][r["method"]] = r

    for (model, ds, alg, t, b), methods in by_cell.items():
        if tau is not None and t != tau:
            continue
        if beta == "none" and b is not None:
            continue
        if beta not in ("any", "none") and b != float(beta):
            continue
        agent = methods.get("Agent")
        if agent is None:
            continue
        unbounded = b is None
        metric = "he" if unbounded else "sr"

        # The floors must come from THIS cell: they are the destination's
        # floors, measured on the destination's own target sequence.
        floors = {m: methods[m][metric] for m in ("Random", "Trivial") if m in methods}
        if not floors:
            continue
        floor = max(floors.values())

        tr_ds, tr_alg, run = parse_model(model)
        if not include_pilot and is_pilot(run):
            continue
        if tr_ds == GENERALIST and not re.fullmatch(r"seed_\d+", run):
            continue
        if variants and tr_ds != GENERALIST and variant_of(run) not in variants:
            continue
        rows.append({
            "model": model, "train_dataset": tr_ds, "train_alg": tr_alg,
            "run": run, "variant": variant_of(run),
            "test_dataset": ds, "test_alg": alg, "tau": t, "beta": b,
            "regime": "unbounded" if unbounded else "budgeted",
            "metric": metric, "score": agent[metric],
            "floor": floor, "floor_which": max(floors, key=floors.get),
            "floor_random": floors.get("Random", float("nan")),
            "floor_trivial": floors.get("Trivial", float("nan")),
            "lift": agent[metric] - floor,
            "n": agent["n"], "exact": agent.get("he_exact", True),
        })
    return rows


# ── matrices ──────────────────────────────────────────────────────────────────

def matrix(rows, train_key: str, test_key: str):
    """Mean lift per (train, test) with the seed spread, plus retention.

    Seeds of the same training cell are averaged: they are repetitions of one
    experiment, not separate conditions.
    """
    cells = defaultdict(list)
    for r in rows:
        cells[(r[train_key], r[test_key])].append(r["lift"])

    trains = sorted({k[0] for k in cells})
    tests = sorted({k[1] for k in cells})
    lift = np.full((len(trains), len(tests)), np.nan)
    sd = np.full_like(lift, np.nan)
    cnt = np.zeros_like(lift, dtype=int)
    for (tr, te), vals in cells.items():
        i, j = trains.index(tr), tests.index(te)
        lift[i, j] = float(np.mean(vals))
        sd[i, j] = float(np.std(vals, ddof=1)) if len(vals) > 1 else 0.0
        cnt[i, j] = len(vals)

    # retention = off-diagonal lift / this row's in-domain lift
    #
    # GUARD: retention divides by the in-domain lift, so it is only readable
    # when that denominator is itself solid. Measured on vote/louvain the
    # in-domain lift is +0.011 ± 0.015 -- indistinguishable from zero, because
    # Louvain is stochastic and its 0.12 spurious-success rate lifts the FLOORS
    # (random and trivial both cash in on detector noise), compressing the
    # measurable range. Dividing by that produced retentions of 212 % and 195 %,
    # which say nothing about transfer and everything about the home cell. Rows
    # whose in-domain lift is not at least 2 sd above zero are flagged, not
    # silently printed as spectacular transfer.
    ret = np.full_like(lift, np.nan)
    weak_home = np.zeros(len(trains), dtype=bool)
    for i, tr in enumerate(trains):
        if tr not in tests:
            continue
        j = tests.index(tr)
        home, home_sd = lift[i, j], sd[i, j]
        if np.isnan(home) or home <= 0:
            continue
        if cnt[i, j] > 1 and home < 2 * home_sd:
            weak_home[i] = True
        ret[i] = lift[i] / home
    return trains, tests, lift, sd, cnt, ret, weak_home


def render_matrix(title, trains, tests, lift, sd, cnt, ret, weak_home,
                  train_label, test_label):
    out = [f"### {title}", "",
           f"Lift over the destination floor (mean ± sd over seeds, n cells), "
           f"and **retention** vs the same policy in-domain.", "",
           f"| {train_label} ↓ / {test_label} → | " + " | ".join(tests) + " |",
           "|" + "---|" * (len(tests) + 1)]
    for i, tr in enumerate(trains):
        cells = []
        mark = " ⚠" if weak_home[i] else ""
        for j in range(len(tests)):
            if np.isnan(lift[i, j]):
                cells.append("—")
                continue
            txt = f"{lift[i, j]:+.3f}"
            if cnt[i, j] > 1:
                txt += f" ± {sd[i, j]:.3f}"
            if not np.isnan(ret[i, j]):
                txt += f"<br>*{ret[i, j]:.0%}*"
            if tr == tests[j]:
                txt = "**" + txt + "**"          # the in-domain reference
            cells.append(txt)
        out.append(f"| **{tr}**{mark} | " + " | ".join(cells) + " |")
    if weak_home.any():
        flagged = ", ".join(t for t, w in zip(trains, weak_home) if w)
        out += ["", f"> ⚠ **{flagged}**: the IN-DOMAIN lift is not 2 sd above "
                    f"zero, so the retention percentages on that row divide by "
                    f"noise and must not be read as transfer quality. The home "
                    f"cell is the problem, not the transfer — a stochastic "
                    f"detector with a high spurious-success rate raises the "
                    f"floors and compresses the range every method is measured "
                    f"in (see `experiments/diagnose.py`)."]
    out.append("")
    return out


def plot_matrix(path, title, trains, tests, ret, lift):
    fig, ax = plt.subplots(figsize=(1.5 * len(tests) + 3, 0.9 * len(trains) + 2.4))
    shown = np.where(np.isnan(ret), 0.0, ret)
    im = ax.imshow(shown, cmap="RdYlGn", vmin=0, vmax=1.2, aspect="auto")
    ax.set_xticks(range(len(tests)), tests, fontsize=8, rotation=30, ha="right")
    ax.set_yticks(range(len(trains)), trains, fontsize=8)
    ax.set_xlabel("evaluated on", fontsize=9)
    ax.set_ylabel("trained on", fontsize=9)
    ax.set_title(title + "\nretention = transfer lift / in-domain lift", fontsize=9)
    for i in range(len(trains)):
        for j in range(len(tests)):
            if np.isnan(lift[i, j]):
                continue
            lab = f"{lift[i, j]:+.3f}"
            if not np.isnan(ret[i, j]):
                lab += f"\n{ret[i, j]:.0%}"
            ax.text(j, i, lab, ha="center", va="center", fontsize=7.5,
                    color="#111111")
    fig.colorbar(im, ax=ax, shrink=0.85, label="retention")
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


# ── generalist vs specialists ─────────────────────────────────────────────────

def generalist_checkpoints():
    """The checkpoints whose pools define the generalist's in-domain cells: the
    UNTAGGED `seed_N` dirs only. Tagged retrains (`seed_0_single8k`, …) train on
    other pools and must not widen these sets (2026-10-17)."""
    import re
    return [ck for ck in sorted((ROOT / "outputs" / "training" / "gated_ppo" / GENERALIST).glob("seed_*/best.pth"))
            if re.fullmatch(r"seed_\d+", ck.parent.name)]


def generalist_seen_pool():
    """Every (graph, detector) the generalist SAW — training pool AND validation
    pool.

    The validation graphs are not held out in any useful sense: checkpoint
    selection maximises mean held-out SR over them, so the saved policy is the
    one that did best THERE. Counting `pow`/`p2p` as neutral ground overstates
    the generalist exactly where the comparison is supposed to be clean —
    measured: including them the generalist reads mean Δ = −0.006 over 7 cells;
    the honest subset is smaller and different.
    """
    seen = set()
    for ck in generalist_checkpoints():
        try:
            import torch
            cfg = torch.load(ck, map_location="cpu")["config"]
        except Exception:
            continue
        for key in ("train_pool", "val_pool"):
            for entry in cfg.get(key, []):
                ds, _, alg = entry.partition(":")
                seen.add((ds, alg))
    return seen


def generalist_train_pool():
    """The (graph, detector) pairs the generalist actually trained on.

    Needed because a shared evaluation cell is NOT automatically a fair
    comparison: the specialists' transfer destinations are, by construction, the
    small graphs the generalist pool is built from, so most shared cells are
    IN-DOMAIN for the generalist and TRANSFER for the specialist. A table that
    does not say which is which reads as a transfer result when it is a
    home-field result. Read from the checkpoints, never hardcoded.
    """
    pool = set()
    for ck in generalist_checkpoints():
        try:
            import torch
            cfg = torch.load(ck, map_location="cpu")["config"]
        except Exception:
            continue
        for entry in cfg.get("train_pool", []):
            ds, _, alg = entry.partition(":")
            pool.add((ds, alg))
    return pool


def doubly_neutral_cells(rows):
    """`tab:gen-vs-spec`'s cells: held out for the generalist (neither training
    nor validation pool), with the specialists trained ON the destination
    removed. [{cell, gen: [lifts], spec: [lifts]}], sorted like the table
    source. Shared with `cap6_figures.py`."""
    gen = [r for r in rows if r["train_dataset"] == GENERALIST]
    spec = [r for r in rows if r["train_dataset"] != GENERALIST]
    key = lambda r: (r["test_dataset"], r["test_alg"], r["tau"], r["beta"])
    shared = {key(r) for r in gen} & {key(r) for r in spec}
    # Only the TRAINING pool is excluded (2026-09-15). The validation graphs were
    # never trained on; the one link is that the checkpoint was chosen on them,
    # which the table flags (`val`) instead of hiding those destinations.
    train = generalist_train_pool()
    val = generalist_seen_pool() - train
    out = []
    for cell in sorted(shared, key=lambda c: (c[0], c[1] or "", c[2] or 0)):
        ds, alg = cell[0], cell[1]
        if (ds, alg) in train:
            continue
        g = [r["lift"] for r in gen if key(r) == cell]
        sl_t = [r["lift"] for r in spec if key(r) == cell
                and not (r["train_dataset"] == ds and r["train_alg"] == alg)]
        if sl_t:
            out.append({"cell": cell, "gen": g, "spec": sl_t, "val": (ds, alg) in val})
    return out


def generalist_table(rows):
    """Head-to-head on the cells BOTH were evaluated on.

    A generalist that only ever meets easy held-out graphs and a specialist that
    only meets its own are not comparable; restricting to the intersection is
    what makes the claim "one policy transfers" testable at all.
    """
    gen = [r for r in rows if r["train_dataset"] == GENERALIST]
    spec = [r for r in rows if r["train_dataset"] != GENERALIST]
    if not gen or not spec:
        return []
    shared = ({(r["test_dataset"], r["test_alg"], r["tau"], r["beta"]) for r in gen}
              & {(r["test_dataset"], r["test_alg"], r["tau"], r["beta"]) for r in spec})
    if not shared:
        return ["### Generalist vs specialists", "",
                "No evaluation cell was run for both — evaluate the generalist "
                "and at least one single-graph model on the same "
                "(dataset, detector, τ, β).", ""]

    out = ["### Generalist vs specialists (shared cells only)", "",
           "Both sides are the MEAN over their own seeds. Comparing the mean of "
           "2 generalist seeds against the BEST of 8 specialist seeds is not a "
           "comparison — the maximum of a larger sample is larger for free — so "
           "the best-specialist column is kept only as a reference and is never "
           "the basis of Δ.", "",
           "| test cell | generalist (n) | specialists (n) | Δ mean | best specialist |",
           "|---|---|---|---|---|"]
    pool = generalist_train_pool()
    seen = generalist_seen_pool()
    deltas, held_out, in_pool_cells = [], [], 0
    # DOUBLY neutral: held out for the generalist AND with the specialists that
    # were trained on THIS graph dropped. A cell held out for the generalist can
    # still be home turf for a specialist (`polblogs`, `celegans`), and then Δ is
    # a transfer result on one side and an in-domain result on the other.
    strict = [(f"{c['cell'][0]}/{c['cell'][1]}",
               float(np.mean(c["gen"])), float(np.std(c["gen"])), len(c["gen"]),
               float(np.mean(c["spec"])), float(np.std(c["spec"])), len(c["spec"]),
               float(np.mean(c["gen"]) - np.mean(c["spec"])))
              for c in doubly_neutral_cells(rows)]
    for cell in sorted(shared, key=lambda c: (c[0], c[1] or "", c[2] or 0)):
        ds, alg, t, b = cell
        gen_home = (ds, alg) in pool
        in_pool_cells += gen_home
        g = [r["lift"] for r in gen if (r["test_dataset"], r["test_alg"],
                                        r["tau"], r["beta"]) == cell]
        sp = [r for r in spec if (r["test_dataset"], r["test_alg"],
                                  r["tau"], r["beta"]) == cell]
        sl = [r["lift"] for r in sp]
        best = max(sp, key=lambda r: r["lift"])
        home = "in-domain" if (best["train_dataset"] == ds
                               and best["train_alg"] == alg) else "transferred"
        d = float(np.mean(g) - np.mean(sl))
        deltas.append(d)
        # Held out = the generalist saw it NEITHER in training NOR in
        # validation (checkpoints are selected on the validation pool).
        if (ds, alg) not in seen:
            held_out.append((f"{ds}/{alg}", d))
        out.append(f"| {ds}/{alg} τ={t} β={b}{' ⚠' if gen_home else ''} "
                   f"| {np.mean(g):+.3f} ± {np.std(g):.3f} ({len(g)}) "
                   f"| {np.mean(sl):+.3f} ± {np.std(sl):.3f} ({len(sl)}) "
                   f"| **{d:+.3f}** "
                   f"| {best['lift']:+.3f} ({best['model']}, {home}) |")
    out += ["",
            f"**Mean Δ over {len(deltas)} shared cells: {np.mean(deltas):+.3f}** "
            f"(generalist wins {sum(d > 0 for d in deltas)}/{len(deltas)}).", ""]
    # THE NUMBER THE TRANSFER CLAIM ACTUALLY NEEDS. The pooled mean above is
    # inflated by the cells in the generalist's own training pool, where beating
    # a transferred specialist is close to tautological. Report the subset that
    # is held out for the GENERALIST separately, and say so — the report used to
    # warn about the contamination in prose while still leading with the
    # contaminated mean, which is the number a reader quotes.
    if held_out:
        vals = [d for _, d in held_out]
        names = ", ".join(f"`{n}` {d:+.3f}" for n, d in held_out)
        out += [f"**Restricted to the {len(vals)} cells the generalist saw "
                f"NEITHER in training NOR in validation: mean Δ = "
                f"{np.mean(vals):+.3f}** (wins "
                f"{sum(d > 0 for d in vals)}/{len(vals)}) — {names}. "
                "This is the honest read of the generalist-vs-specialist "
                "question; the pooled mean above is not. Checkpoint selection "
                "maximises held-out SR over the VALIDATION pool, so those cells "
                "are not neutral ground either.", ""]
    if strict:
        vals = [t[-1] for t in strict]
        out += ["#### Neither family saw the destination", "",
                "The strictest version of the question, and the one the thesis "
                "table reports: the cells above, with the specialists trained "
                "on the destination graph itself removed from the specialist "
                "column. Both sides now reach the destination by transfer.", "",
                "| destination | generalist (n) | transferred specialists (n) "
                "| Δ mean |", "|---|---|---|---|"]
        for name, gm, gs, gn, sm, ss, sn, d in strict:
            out.append(f"| {name} | {gm:+.3f} ± {gs:.3f} ({gn}) "
                       f"| {sm:+.3f} ± {ss:.3f} ({sn}) | **{d:+.3f}** |")
        out += ["",
                f"**Mean Δ over {len(vals)} doubly-neutral cells: "
                f"{np.mean(vals):+.3f}** (generalist wins "
                f"{sum(v > 0 for v in vals)}/{len(vals)}).", ""]
    if in_pool_cells:
        out += [f"> ⚠ {in_pool_cells}/{len(deltas)} of these cells are IN the "
                "generalist's own training pool, while the specialists reach "
                "them by transfer. On those rows Δ measures the cost of "
                "specialising, NOT the generalist's transfer: a pooled policy "
                "beating single-graph policies on the pool it was trained on is "
                "close to tautological. The transfer claim needs cells NEITHER "
                "was trained on — evaluate both on a graph outside "
                "`train_pool` and outside the specialist's own dataset.", ""]
    return out



# ── the two thesis tables this report owns ───────────────────────────────────
#
# R20: a table of measured numbers is generated, never typed. Both of these
# were hand-typed against this script's Markdown until 2026-09-21, which is the
# arrangement that let `tab:overlapping-transfer` go stale next to its own
# generator. Nothing here recomputes anything: they are the same `rows` the
# report already printed, rendered as LaTeX.

def _es(x, nd=3, signed=False):
    v = f"{x:+.{nd}f}" if signed else f"{x:.{nd}f}"
    if signed and float(f"{x:.{nd}f}") == 0:      # "-0,000" is not a number
        v = f"{0.0:+.{nd}f}".replace("+", "")
    return v.replace(".", "{,}")


def _cell_name(ds, alg):
    return rf"\texttt{{{ds}}}/{ALG_ES.get(alg, alg)}"


# Destinations sec:transfer-dataset leaves out by design («todos los de la Tabla
# salvo fb-75, que analiza la Sección sec:res-singlefail»). The fb-75/FastGreedy
# unbounded cell (2026-10-16, tab:principal) is a vote-origin cell, so without this
# it entered the table and the rank correlations of fig:transfer-dataset.
TRANSFER_DATASET_EXCLUDED = {"fb-75"}


def tabla_transfer_dataset(rows, origin="vote"):
    """`tab:transfer-dataset` — one origin, every real-graph destination.

    The LFR destinations are left out on purpose: the table is about transfer
    to REAL graphs, the synthetic sweep is its own subsection, and mixing them
    would make the row count look like a grid that was never run.
    """
    sub = [r for r in rows
           if r["train_dataset"] == origin and r["test_alg"] == r["train_alg"]
           and not r["test_dataset"].startswith("lfr")
           and r["test_dataset"] not in TRANSFER_DATASET_EXCLUDED]
    if not sub:
        print("  skip tab:transfer-dataset: no cells for origin", origin)
        return False
    by_ds = defaultdict(list)
    for r in sub:
        by_ds[r["test_dataset"]].append(r)

    def stats(rs):
        lift = [r["lift"] for r in rs]
        return (float(np.mean([r["score"] for r in rs])),
                float(np.mean([r["floor"] for r in rs])),
                float(np.mean(lift)),
                float(np.std(lift, ddof=1)) if len(lift) > 1 else None,
                len(lift))

    home = by_ds.pop(origin, None)
    dests = sorted(by_ds.items(), key=lambda kv: -np.mean([r["lift"] for r in kv[1]]))
    worst = min((np.mean([r["lift"] for r in rs]) for _, rs in dests), default=None)

    def line(ds, rs, mark=""):
        he, floor, lift, sd, n = stats(rs)
        g = _es(lift, signed=True)
        if sd is not None:
            g += rf" \pm {_es(sd)}"
        if worst is not None and abs(lift - worst) < 1e-12:
            g = rf"\mathbf{{{g}}}"
        return (rf"\texttt{{{ds}}}{mark} & ${_es(he)}$ & ${_es(floor)}$ & "
                rf"${g}$ & {n} \\")

    body = []
    if home:
        body += [line(origin, home, r"\,$^\ast$"), r"\midrule"]
    body += [line(ds, rs) for ds, rs in dests]

    tex = "\n".join([
        r"% GENERATED by analysis/reports/transfer_report.py — do not edit by hand.",
        r"\begin{tabular}{lrrrr}", r"\toprule",
        r"Evaluado en & HE agente & Baseline (HE) & Ganancia de HE & Celdas \\",
        r"\midrule", *body, r"\bottomrule", r"\end{tabular}"]) + "\n"
    (TAB_DIR / "transfer_dataset.tex").write_text(tex)
    print(f"→ {(TAB_DIR / 'transfer_dataset.tex').relative_to(ROOT)}")
    return True


def tabla_gen_vs_spec(rows):
    """`tab:gen-vs-spec` — doubly neutral ground, generalist vs specialists."""
    cells = doubly_neutral_cells(rows)
    if not cells:
        print("  skip tab:gen-vs-spec: no doubly-neutral cell")
        return False
    recs = []
    for c in cells:
        g, sp = np.asarray(c["gen"], float), np.asarray(c["spec"], float)
        recs.append((c["cell"][0], c["cell"][1], c["val"], g.mean(), g.std(),
                     len(g), sp.mean(), sp.std(), len(sp),
                     float(g.mean() - sp.mean())))
    recs.sort(key=lambda t: -t[-1])

    def col(mean, sd, n):
        v = f"${_es(mean, signed=True)}"
        if n > 1:
            v += rf" \pm {_es(sd)}"
        return v + f"$ ({n})"

    body = []
    for ds, alg, val, gm, gs, gn, sm, ss, sn, d in recs:
        mark = r"$^{\ddagger}$" if val else ""
        body.append(f"{_cell_name(ds, alg)}{mark} & {col(gm, gs, gn)} & "
                    f"{col(sm, ss, sn)} & ${_es(d, signed=True)}$ \\\\")
    body += [r"\midrule",
             rf"Media & & & ${_es(float(np.mean([r[-1] for r in recs])), signed=True)}$ \\"]
    tex = "\n".join([
        r"% GENERATED by analysis/reports/transfer_report.py — do not edit by hand.",
        r"\begin{tabular}{lrrr}", r"\toprule",
        r" & \multicolumn{3}{c}{Ganancia de HE sobre la baseline} \\", r"\cmidrule(lr){2-4}",
        r"Destino & General & Especialistas & Diferencia \\",
        r"\midrule", *body, r"\bottomrule", r"\end{tabular}"]) + "\n"
    (TAB_DIR / "gen_vs_spec.tex").write_text(tex)
    print(f"→ {(TAB_DIR / 'gen_vs_spec.tex').relative_to(ROOT)}")
    return True


# ── main ──────────────────────────────────────────────────────────────────────

def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--axis", nargs="+", default=["detector", "dataset", "pooled"],
                   choices=["detector", "dataset", "pooled"])
    p.add_argument("--dataset", default=None,
                   help="detector axis: hold this test dataset fixed")
    p.add_argument("--alg", default=None,
                   help="dataset axis: hold this detector fixed")
    p.add_argument("--tau", type=float, default=0.5)
    p.add_argument("--beta", default="none",
                   help="'none' (unbounded → HE), a float (budgeted → SR), or 'any'")
    p.add_argument("--variants", nargs="+", default=["single"],
                   help="architecture variants to include; 'all' for every one")
    args = p.parse_args()

    variants = None if args.variants == ["all"] else tuple(args.variants)
    rows = build_rows(tau=args.tau, beta=args.beta, variants=variants)
    if not rows:
        print("No evaluation cells matched. Run experiments/test.py with "
              "--random-baseline (and ideally --trivial-baseline) first.")
        return

    metric = "HE" if args.beta == "none" else "SR"
    report = [f"# Transfer report", "",
              f"τ={args.tau} · β={args.beta} · metric **{metric}** · "
              f"variants {args.variants} · {len(rows)} evaluation cells", "",
              "Every number is **lift over the destination cell's own floor** "
              "(the higher of restricted-random and trivial), never a raw score: "
              "a raw score measures the destination, not the transfer. "
              "*Italic* percentages are retention against the same policy "
              "in-domain.", ""]
    if any(not r["exact"] for r in rows):
        report += ["> ⚠ Some cells were evaluated on the `log` goal-check "
                   "schedule, which inflates `steps` and so deflates HE. The "
                   "bias is shared by the floors, so the LIFT is comparable, "
                   "but absolute HE from those cells is a lower bound.", ""]

    if "detector" in args.axis:
        sub = [r for r in rows if r["train_alg"]]
        if args.dataset:
            sub = [r for r in sub if r["test_dataset"] == args.dataset]
        else:
            # Hold the dataset fixed at the in-domain one, so a detector-axis
            # cell varies the DETECTOR alone -- otherwise the matrix silently
            # mixes in the dataset shift as well.
            sub = [r for r in sub if r["test_dataset"] == r["train_dataset"]]
        if sub:
            ds_note = args.dataset or "in-domain dataset"
            tr, te, lift, sd, cnt, ret, weak = matrix(sub, "train_alg", "test_alg")
            report += render_matrix(
                f"Detector transfer ({ds_note})", tr, te, lift, sd, cnt, ret,
                weak, "trained", "tested")
            plot_matrix(OUT_DIR / "transfer_detector.png",
                        f"Detector transfer — {ds_note}", tr, te, ret, lift)

    if "dataset" in args.axis:
        sub = [r for r in rows if r["train_dataset"] != GENERALIST]
        if args.alg:
            sub = [r for r in sub if r["test_alg"] == args.alg]
        else:
            sub = [r for r in sub if r["test_alg"] == r["train_alg"]]
        if sub:
            alg_note = args.alg or "in-domain detector"
            tr, te, lift, sd, cnt, ret, weak = matrix(sub, "train_dataset", "test_dataset")
            report += render_matrix(
                f"Dataset transfer ({alg_note})", tr, te, lift, sd, cnt, ret,
                weak, "trained", "tested")
            plot_matrix(OUT_DIR / "transfer_dataset.png",
                        f"Dataset transfer — {alg_note}", tr, te, ret, lift)

    if "pooled" in args.axis:
        report += generalist_table(rows)

    text = "\n".join(report)
    print(text)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "transfer_report.md").write_text(text + "\n")
    print(f"\n→ {OUT_DIR / 'transfer_report.md'}")

    # The thesis tables, only from the canonical view they document: τ=0.5,
    # unbounded, `single`. Writing them from a --tau/--beta/--variants sweep
    # would silently replace a table with a different measurement.
    if (args.tau == 0.5 and args.beta == "none"
            and tuple(args.variants) == ("single",)):
        TAB_DIR.mkdir(parents=True, exist_ok=True)
        tabla_transfer_dataset(rows)
        tabla_gen_vs_spec(rows)
    else:
        print("  (tablas de la tesis no regeneradas: esta corrida no es "
              "τ=0,5 / sin presupuesto / single)")


if __name__ == "__main__":
    main()
