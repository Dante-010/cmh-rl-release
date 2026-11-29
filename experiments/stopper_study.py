"""
Stopper study (2026-11-19). Offline comparison of stopping rules on the trajectories of
experiments/stopper_data.py. No detector is queried at test time by any rule except the
oracles.

Payoff of stopping at step t >= 1:  y_t * (1 - t/d),  y_t = share of R detector seeds in
which u is hidden (expected HE over detector runs). A trajectory that is never stopped
stops at its last step. Stopping at t = 0 (no edit) is not allowed.

Rules
  oracle_first : first step the reference detector run says hidden (per-step queries)
  hindsight    : best step in hindsight (upper bound, not achievable)
  degcap_a     : stop after round(a * d) edits, a = 0.5, and a tuned on the training split
  thr_<model>  : stop at the first step with p_hat >= theta (theta tuned on training split)
  lsm_<model>  : Longstaff-Schwartz-style: stop when p_hat*(1-t/d) >= C_hat(x_t), where C_hat
                 predicts the payoff obtained by continuing under the current rule (3 rounds)
  hazard       : GRU hazard network trained on expected HE (Stopper-Traj of the paper)
Models for p_hat: logistic regression, gradient-boosted trees (HGB).

Feature groups: base (no community at all), +proxy (attacker's local community),
+surrogate (attacker's own Louvain partition of the unedited graph).

Splits: within each cell (users halved), pooled (all cells, users halved), leave one
detector out, leave one graph out. Modes 'known' and 'proxy' are kept separate.

Output: analysis/output/stopper_study_<tag>.json and .md
"""

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy import stats
from sklearn.ensemble import HistGradientBoostingClassifier, HistGradientBoostingRegressor
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
DATA = ROOT / "analysis" / "output" / "stopper_data"

GROUPS = {
    "base": ["t_over_d", "he_if_hidden", "cuts_over_d", "adds_over_d", "inv_d", "log_d", "t",
             "orig_share_now", "jaccard_orig", "add_ratio", "tri_frac_now", "tri_drop", "clust_now",
             "add_cohesion", "critic_v"],
    "proxy": ["share_in_P", "kept_P_edges", "share_in_P_drop", "Pnow_dice", "Pnow_hidden"],
    "surrogate": ["sur_share_own", "sur_dq_margin", "sur_moved", "sur_n_comms", "sur_entropy", "sur_max_other"],
    "own": [f"own_{a}" for a in ("greedy", "louvain", "walktrap", "infomap", "label_propagation")]
           + [f"own_{a}_hid" for a in ("greedy", "louvain", "walktrap", "infomap", "label_propagation")],
}
# own_excl: the attacker's own copy of the PLATFORM's algorithm is masked (NaN) in every row,
# i.e. the attacker runs the other standard algorithms but does not know which one the platform uses.
FSETS = {"base": ["base"], "base+proxy": ["base", "proxy"], "all": ["base", "proxy", "surrogate"],
         "all+own_excl": ["base", "proxy", "surrogate", "own"], "all+own": ["base", "proxy", "surrogate", "own"]}


def load_all():
    cells = {}
    for f in sorted(DATA.glob("*.npz")):
        meta = json.loads(f.with_suffix(".json").read_text())
        D = dict(np.load(f))
        D["meta"] = meta
        cells[f"{meta['ds']}/{meta['alg']}"] = D
    return cells


def trajectories(D, cols, mode, mask_cols=()):
    """List of dicts: X [T+1, F], ysoft [T+1], yref [T+1], d, u, seed."""
    if mask_cols:
        D = dict(D); D["X"] = D["X"].copy(); D["X"][:, list(mask_cols)] = np.nan
    sel = D["mode"] == mode
    out = []
    idx = np.where(sel)[0]
    if len(idx) == 0:
        return out
    traj = D["traj"][idx]
    R = D["meta"]["R"]
    for tid in np.unique(traj):
        ii = idx[traj == tid]
        ii = ii[np.argsort(D["t"][ii])]
        y = D["y"][ii][:, :R].astype(float)
        out.append({"X": D["X"][ii][:, cols], "ys": y.mean(1), "yr": y[:, 0], "d": int(D["d"][ii][0]),
                    "u": int(D["u"][ii][0]), "seed": int(D["seed"][ii][0]), "T": len(ii) - 1})
    return out


def payoff(tr, t):
    return tr["ys"][t] * max(0.0, 1 - t / tr["d"])


def rule_first(tr, cond):
    for t in range(1, tr["T"] + 1):
        if cond(t):
            return t
    return max(1, tr["T"])


def evaluate(trs, stop_fn):
    pays, ts = [], []
    for tr in trs:
        if tr["T"] < 1:
            pays.append(0.0); ts.append(0); continue
        t = stop_fn(tr)
        pays.append(payoff(tr, t)); ts.append(t / tr["d"])
    return np.array(pays), np.array(ts)


def rows_of(trs):
    X, y, w = [], [], []
    for tr in trs:
        for t in range(1, tr["T"] + 1):
            X.append(tr["X"][t]); y.append(tr["ys"][t])
    return np.array(X), np.array(y)


class _DropConst:
    """HGB binning in this sklearn/numpy build fails on a column with fewer than two distinct
    non-NaN values (e.g. the masked own copy of a held-out algorithm). Drop such columns."""
    def __init__(self, model):
        self.model = model

    def fit(self, X, y, **kw):
        X = np.asarray(X, dtype=float)
        self.keep = np.array([len(np.unique(c[~np.isnan(c)])) >= 2 for c in X.T])
        self.model.fit(X[:, self.keep], y, **kw)
        return self

    def predict_proba(self, X):
        return self.model.predict_proba(np.asarray(X, dtype=float)[:, self.keep])

    def predict(self, X):
        return self.model.predict(np.asarray(X, dtype=float)[:, self.keep])


def fit_classifier(kind, X, ys):
    # soft labels via duplicated rows with weights
    X2 = np.concatenate([X, X]); y2 = np.concatenate([np.ones(len(X)), np.zeros(len(X))])
    w2 = np.concatenate([ys, 1 - ys]) + 1e-6
    if kind == "logreg":
        from sklearn.impute import SimpleImputer
        m = make_pipeline(SimpleImputer(), StandardScaler(), LogisticRegression(max_iter=2000, C=1.0))
        m.fit(X2, y2, logisticregression__sample_weight=w2)
    else:
        m = _DropConst(HistGradientBoostingClassifier(max_iter=300, learning_rate=0.05, max_leaf_nodes=31,
                                                      min_samples_leaf=40, l2_regularization=1.0, random_state=0))
        m.fit(X2, y2, sample_weight=w2)
    return m


def attach_p(trs, model):
    for tr in trs:
        tr["p"] = model.predict_proba(tr["X"])[:, 1] if len(tr["X"]) else np.zeros(0)


def tune_threshold(trs):
    best, bt = -1, 0.5
    for th in np.linspace(0.05, 0.95, 37):
        v = evaluate(trs, lambda tr: rule_first(tr, lambda t: tr["p"][t] >= th))[0].mean()
        if v > best:
            best, bt = v, th
    return bt


def tune_degcap(trs):
    best, ba = -1, 0.5
    for a in np.linspace(0.05, 0.95, 19):
        v = evaluate(trs, lambda tr: min(max(1, tr["T"]), max(1, int(round(a * tr["d"])))))[0].mean()
        if v > best:
            best, ba = v, a
    return ba


def fit_lsm(trs, th0, rounds=3):
    """Continuation-value regression under the current stopping rule; returns C model."""
    cur = lambda tr, t: tr["p"][t] >= th0
    C = None
    for _ in range(rounds):
        X, Y = [], []
        for tr in trs:
            # realised payoff when continuing from t under the current rule
            T = tr["T"]
            stop_after = [None] * (T + 2)
            nxt = T
            for t in range(T, 0, -1):
                stop_after[t] = nxt
                if cur(tr, t):
                    nxt = t
            for t in range(1, T):
                X.append(np.append(tr["X"][t], tr["p"][t])); Y.append(payoff(tr, stop_after[t]))
        if not X:
            break
        C = _DropConst(HistGradientBoostingRegressor(max_iter=200, learning_rate=0.05, min_samples_leaf=40, random_state=0))
        C.fit(np.array(X), np.array(Y))
        for tr in trs:
            tr["c"] = C.predict(np.column_stack([tr["X"], tr["p"]])) if len(tr["X"]) else np.zeros(0)
        cur = lambda tr, t: (t == tr["T"]) or tr["p"][t] * max(0.0, 1 - t / tr["d"]) >= tr["c"][t]
    return C


def lsm_stop(tr):
    return rule_first(tr, lambda t: t == tr["T"] or tr["p"][t] * max(0.0, 1 - t / tr["d"]) >= tr["c"][t])


def fit_hazard(trs, epochs=60):
    import torch
    from experiments.detector_free_study import train_hazard_stop_net
    data = []
    for tr in trs:
        if tr["T"] < 1:
            continue
        steps = [{"struct": tr["X"][t].astype(np.float32), "emb": np.zeros(1, np.float32),
                  "he_t": payoff(tr, t), "hek_t": payoff(tr, t), "hidden": tr["ys"][t]} for t in range(1, tr["T"] + 1)]
        data.append({"steps": steps})
    return train_hazard_stop_net(data, use_emb=False, epochs=epochs, seed=0)


def hazard_stop(model):
    import torch

    def f(tr):
        if tr["T"] < 1:
            return 1
        with torch.no_grad():
            h = model.forward_trajectory(torch.tensor(tr["X"][1:], dtype=torch.float32), None).numpy()
        surv = 1.0
        for i, hi in enumerate(h):
            surv *= 1 - float(hi)
            if hi >= 0.5 or surv <= 0.5:
                return i + 1
        return tr["T"]
    return f


def run_split(train, test, with_hazard):
    res = {}
    res["oracle_first"] = evaluate(test, lambda tr: rule_first(tr, lambda t: tr["yr"][t] >= 0.5))
    res["hindsight"] = evaluate(test, lambda tr: 1 + int(np.argmax([payoff(tr, t) for t in range(1, tr["T"] + 1)])) if tr["T"] >= 1 else 1)
    res["degcap_0.5"] = evaluate(test, lambda tr: min(max(1, tr["T"]), max(1, int(round(0.5 * tr["d"])))))
    a = tune_degcap(train)
    res["degcap_tuned"] = evaluate(test, lambda tr: min(max(1, tr["T"]), max(1, int(round(a * tr["d"])))))
    extra = {"degcap_alpha": a}
    X, ys = rows_of(train)
    for kind in ("logreg", "hgb"):
        m = fit_classifier(kind, X, ys)
        attach_p(train, m); attach_p(test, m)
        th = tune_threshold(train)
        res[f"thr_{kind}"] = evaluate(test, lambda tr: rule_first(tr, lambda t: tr["p"][t] >= th))
        extra[f"thr_{kind}"] = th
        if kind == "hgb":
            C = fit_lsm(train, th)
            if C is not None:
                for tr in test:
                    tr["c"] = C.predict(np.column_stack([tr["X"], tr["p"]]))
                res["lsm_hgb"] = evaluate(test, lsm_stop)
    if with_hazard:
        mean = np.nanmean(X, 0); sd = np.nanstd(X, 0) + 1e-6
        mean = np.nan_to_num(mean); sd = np.nan_to_num(sd, nan=1.0)
        def norm(trs):
            return [dict(tr, X=np.nan_to_num((tr["X"] - mean) / sd)) for tr in trs]
        hz = fit_hazard(norm(train))
        res["hazard"] = evaluate(norm(test), hazard_stop(hz))
    return res, extra


def summarise(res, ref="degcap_0.5"):
    out = {}
    o = res["oracle_first"][0].mean()
    for k, (p, t) in res.items():
        d = p - res[ref][0]
        pw = stats.wilcoxon(d).pvalue if np.any(d) else 1.0
        out[k] = {"he": float(p.mean()), "pct_oracle": float(100 * p.mean() / max(1e-9, o)),
                  "edits_over_d": float(t.mean()), "diff_vs_ref": float(d.mean()), "p_vs_ref": float(pw), "n": int(len(p))}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", default="v1")
    ap.add_argument("--fsets", nargs="+", default=list(FSETS))
    ap.add_argument("--splits", nargs="+", default=["cell", "pooled", "lodo", "logo"])
    ap.add_argument("--hazard", action="store_true")
    ap.add_argument("--hazard-splits", nargs="+", default=["cell", "pooled", "lodo", "logo"])
    a = ap.parse_args()
    cells = load_all()
    names = next(iter(cells.values()))["meta"]["features"]
    rng = np.random.RandomState(0)
    results = {}
    for fs in a.fsets:
        cols = [names.index(c) for g in FSETS[fs] for c in GROUPS[g]]
        for mode, mname in ((0, "known"), (1, "proxy")):
            def masked(c):
                if fs != "all+own_excl":
                    return ()
                alg = c.split("/")[1]
                names_sel = [names[i] for i in cols]
                return [names_sel.index(n) for n in (f"own_{alg}", f"own_{alg}_hid")]
            T = {c: trajectories(D, cols, mode, masked(c)) for c, D in cells.items()}
            if not any(T.values()):
                continue
            # user halves fixed per graph so that the same user is test in every detector
            test_users = {}
            for c in T:
                ds = c.split("/")[0]
                if ds not in test_users:
                    us = sorted({tr["u"] for tr in T[c]})
                    r = np.random.RandomState(abs(hash(ds)) % 2**31)
                    test_users[ds] = set(r.choice(us, len(us) // 2, replace=False).tolist())
            is_test = lambda c, tr: tr["u"] in test_users[c.split("/")[0]]
            tr_of = {c: [t for t in v if not is_test(c, t)] for c, v in T.items()}
            te_of = {c: [t for t in v if is_test(c, t)] for c, v in T.items()}
            key = f"{fs}|{mname}"
            results[key] = {}
            if "cell" in a.splits:
                for c in T:
                    if len(tr_of[c]) < 20:
                        continue
                    r, e = run_split(tr_of[c], te_of[c], a.hazard and "cell" in a.hazard_splits)
                    results[key][f"cell:{c}"] = {"summary": summarise(r), "extra": e}
                    print(key, "cell", c, {k: round(v["he"], 3) for k, v in results[key][f"cell:{c}"]["summary"].items()}, flush=True)
            if "pooled" in a.splits:
                tr_all = [t for c in T for t in tr_of[c]]
                r, e = run_split(tr_all, [t for c in T for t in te_of[c]], a.hazard and "pooled" in a.hazard_splits)
                results[key]["pooled"] = {"summary": summarise(r), "extra": e}
                # per-cell breakdown of the pooled model
                print(key, "pooled", {k: round(v["he"], 3) for k, v in results[key]["pooled"]["summary"].items()}, flush=True)
            for split, keyf in (("lodo", lambda c: c.split("/")[1]), ("logo", lambda c: c.split("/")[0])):
                if split not in a.splits:
                    continue
                for held in sorted({keyf(c) for c in T}):
                    tr_all = [t for c in T if keyf(c) != held for t in tr_of[c]]
                    te_all = [t for c in T if keyf(c) == held for t in te_of[c]]
                    if not te_all:
                        continue
                    r, e = run_split(tr_all, te_all, a.hazard and split in a.hazard_splits)
                    results[key][f"{split}:{held}"] = {"summary": summarise(r), "extra": e}
                    print(key, split, held, {k: round(v["he"], 3) for k, v in results[key][f"{split}:{held}"]["summary"].items()}, flush=True)
    out = ROOT / "analysis" / "output" / f"stopper_study_{a.tag}.json"
    out.write_text(json.dumps(results, indent=1))
    md = ["# Stopper study", ""]
    for key, R in results.items():
        md.append(f"## {key}")
        rules = list(next(iter(R.values()))["summary"])
        md.append("| split | " + " | ".join(rules) + " |")
        md.append("|---|" + "---:|" * len(rules))
        for sp, v in R.items():
            md.append(f"| {sp} | " + " | ".join(f"{v['summary'][r]['he']:.3f}" + ("*" if v['summary'][r]['p_vs_ref'] < 0.05 and r != 'degcap_0.5' else "") for r in rules) + " |")
        md.append("")
    out.with_suffix(".md").write_text("\n".join(md))
    print("saved", out.name)


if __name__ == "__main__":
    main()
