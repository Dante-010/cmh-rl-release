"""
Statistical testing for community-hiding experiments.

Provides publication-quality statistical analysis:
  - Bootstrap 95% confidence intervals (BCa method) for SR, NMI, F1
  - Wilcoxon signed-rank test: agent vs each baseline (paired per episode)
  - Friedman test: global difference across all algorithms
  - Nemenyi post-hoc: pairwise comparisons after significant Friedman
  - Summary tables in Markdown and LaTeX

Usage
-----
    # Analyse all results under the default test directory
    python experiments/statistical_testing.py

    # Analyse a specific tau/beta combination
    python experiments/statistical_testing.py --tau 0.5 --beta 1

    # Specify a custom results root
    python experiments/statistical_testing.py --results-dir path/to/test/jaiio_model

Outputs
-------
  outputs/evaluation/stats/<dataset>/<alg>/tau_<t>/beta_<b>/stats_report.md
  outputs/evaluation/stats/<dataset>/<alg>/tau_<t>/beta_<b>/stats_report.tex
  outputs/evaluation/stats/<dataset>/<alg>/tau_<t>/beta_<b>/ci_plot.png
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import argparse
import json
import re
import warnings
from typing import Dict, List, Tuple

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ── optional heavy stats deps ─────────────────────────────────────────────────
try:
    from scipy import stats as scipy_stats
    HAS_SCIPY = True
except ImportError:
    HAS_SCIPY = False
    warnings.warn("scipy not found — Wilcoxon and Friedman tests will be skipped.")

try:
    from scikit_posthocs import posthoc_nemenyi_friedman
    HAS_POSTHOC = True
except ImportError:
    HAS_POSTHOC = False

ROOT = Path(__file__).resolve().parents[2]
import os; os.chdir(ROOT)

# ── constants ────────────────────────────────────────────────────────────────
N_BOOTSTRAP  = 2000
CI_LEVEL     = 0.95
ALPHA        = 0.05
METRICS      = ["goal", "nmi"]   # "steps" and "time" are secondary
STATS_DIR    = Path("outputs/evaluation/stats")


# ── bootstrap CI (BCa) ───────────────────────────────────────────────────────

def bootstrap_ci(data: np.ndarray, stat_fn=np.mean,
                 n_boot: int = N_BOOTSTRAP, ci: float = CI_LEVEL,
                 seed: int = 0) -> Tuple[float, float, float]:
    """
    Returns (estimate, lower, upper) using the bias-corrected and accelerated
    (BCa) bootstrap.  Falls back to percentile bootstrap if acceleration fails.
    """
    rng = np.random.default_rng(seed)
    data = data[~np.isnan(data)]
    n    = len(data)
    if n == 0:
        return float("nan"), float("nan"), float("nan")

    theta_hat = stat_fn(data)
    boots = np.array([stat_fn(rng.choice(data, size=n, replace=True))
                      for _ in range(n_boot)])

    # DEGENERATE STATISTIC. Under the unbounded budget SR saturates: every
    # episode succeeds, so every bootstrap resample returns the same value.
    # Then `mean(boots < theta_hat)` is 0, z0 is -inf, and the BCa endpoints
    # come out NaN -- which np.percentile rejects outright. The honest interval
    # for a constant is the point itself; there is no sampling variability to
    # estimate. (This crashed the whole statistical-testing stage on the first
    # saturated cell it met.)
    if boots.max() == boots.min():
        return float(theta_hat), float(theta_hat), float(theta_hat)

    # Bias correction
    z0 = scipy_stats.norm.ppf(np.mean(boots < theta_hat)) if HAS_SCIPY else 0.0

    # Acceleration (jackknife)
    jk = np.array([stat_fn(np.delete(data, i)) for i in range(n)])
    jk_mean = jk.mean()
    num = np.sum((jk_mean - jk) ** 3)
    den = 6.0 * (np.sum((jk_mean - jk) ** 2) ** 1.5)
    a   = num / den if den != 0 else 0.0

    # z0 is still non-finite when NO resample falls below (or all fall below)
    # the point estimate -- a near-degenerate statistic. Fall back to the plain
    # percentile interval rather than propagating NaN into np.percentile.
    if not np.isfinite(z0):
        z0 = 0.0
    if not np.isfinite(a):
        a = 0.0

    if HAS_SCIPY and (z0 != 0.0 or a != 0.0):
        alpha_lo = (1 - ci) / 2
        alpha_hi = 1 - alpha_lo
        z_lo = scipy_stats.norm.ppf(alpha_lo)
        z_hi = scipy_stats.norm.ppf(alpha_hi)
        p_lo = scipy_stats.norm.cdf(z0 + (z0 + z_lo) / (1 - a * (z0 + z_lo)))
        p_hi = scipy_stats.norm.cdf(z0 + (z0 + z_hi) / (1 - a * (z0 + z_hi)))
        p_lo = float(np.clip(p_lo, 0, 1))
        p_hi = float(np.clip(p_hi, 0, 1))
    else:
        p_lo = (1 - ci) / 2
        p_hi = 1 - p_lo

    lo = float(np.percentile(boots, p_lo * 100))
    hi = float(np.percentile(boots, p_hi * 100))
    return float(theta_hat), lo, hi


# ── statistical tests ─────────────────────────────────────────────────────────

def wilcoxon_vs_baseline(agent: np.ndarray, baseline: np.ndarray
                         ) -> Tuple[float, float]:
    """Wilcoxon signed-rank test (paired). Returns (statistic, p-value)."""
    if not HAS_SCIPY:
        return float("nan"), float("nan")
    diff = agent - baseline
    diff = diff[diff != 0]
    if len(diff) < 5:
        return float("nan"), float("nan")
    stat, p = scipy_stats.wilcoxon(diff, alternative="greater")
    return float(stat), float(p)


def friedman_test(data: Dict[str, np.ndarray]) -> Tuple[float, float]:
    """Friedman test across all algorithms. data: {alg_name: array_of_scores}."""
    if not HAS_SCIPY:
        return float("nan"), float("nan")
    algs   = list(data.keys())
    arrays = [data[a] for a in algs]
    n      = min(len(a) for a in arrays)
    # Friedman needs >= 3 GROUPS as well as >= 3 observations. The guard only
    # checked observations, so any cell evaluated with just Agent + Random (two
    # groups -- the common case before --trivial-baseline was added) raised
    # instead of being skipped. Two methods is a Wilcoxon question, not a
    # Friedman one, and that test is already reported separately.
    if n < 3 or len(algs) < 3:
        return float("nan"), float("nan")
    trimmed = [a[:n] for a in arrays]
    stat, p  = scipy_stats.friedmanchisquare(*trimmed)
    return float(stat), float(p)


def nemenyi_posthoc(data: Dict[str, np.ndarray]) -> "pd.DataFrame | None":
    if not HAS_POSTHOC:
        return None
    import pandas as pd
    algs   = list(data.keys())
    n      = min(len(data[a]) for a in algs)
    matrix = np.column_stack([data[a][:n] for a in algs])
    df     = pd.DataFrame(matrix, columns=algs)
    return posthoc_nemenyi_friedman(df)


# ── loading results ───────────────────────────────────────────────────────────

def load_result(path: Path) -> dict:
    with open(path) as f:
        return json.load(f)


def find_result_files(root: Path, tau: float = None, beta: float = None,
                      include_pilot: bool = False) -> List[Path]:
    """Evaluation JSONs under `root`, filtered by operating point.

    Seed 90 is `run_all.sh`'s 1500-episode pilot slice — undertrained BY
    CONSTRUCTION — and is excluded by default, as in every other report. This
    script analyses one file at a time and never pools, so a pilot file cannot
    contaminate another cell; it would just add a meaningless row to the output.
    """
    pattern = "evaluation_node_hiding.json"
    files   = list(root.rglob(pattern))
    if not include_pilot:
        files = [f for f in files if not re.search(r"seed_90(?:_|/|$)", str(f))]
    if tau is not None:
        files = [f for f in files if f"tau_{tau}" in str(f)]
    if beta is not None:
        files = [f for f in files if f"beta_{beta}" in str(f)]
    return sorted(files)


# ── reporting ─────────────────────────────────────────────────────────────────

def _fmt_ci(est, lo, hi, pct=False) -> str:
    scale = 100 if pct else 1
    if any(np.isnan(v) for v in [est, lo, hi]):
        return "N/A"
    return f"{est*scale:.2f} [{lo*scale:.2f}, {hi*scale:.2f}]"


def _pval_str(p: float) -> str:
    if np.isnan(p):
        return "N/A"
    if p < 0.001:
        return "< 0.001***"
    if p < 0.01:
        return f"{p:.3f}**"
    if p < 0.05:
        return f"{p:.3f}*"
    return f"{p:.3f}"


def analyse_result_file(path: Path) -> dict:
    """Full analysis for one evaluation JSON file."""
    data = load_result(path)
    env  = data.get("env", {})
    algs = [k for k in data if k != "env"]
    if not algs:
        return {}

    results = {}
    for metric in METRICS:
        metric_data = {}
        for alg in algs:
            arr = np.array(data[alg].get(metric, []), dtype=float)
            metric_data[alg] = arr
        results[metric] = metric_data

    # Bootstrap CI per algorithm per metric
    ci_table = {}
    for metric, mdata in results.items():
        ci_table[metric] = {}
        for alg, arr in mdata.items():
            ci_table[metric][alg] = bootstrap_ci(arr)

    # F1 = harmonic mean of SR and NMI-based score
    # SR is "goal" (1/0). NMI is in [0,1], lower = more different = better.
    # We define F1_score = 2 * SR * (1-NMI) / (SR + (1-NMI) + eps)
    f1_data = {}
    if "goal" in results and "nmi" in results:
        for alg in algs:
            sr  = results["goal"][alg]
            nmi = results["nmi"][alg]
            n   = min(len(sr), len(nmi))
            if n > 0:
                inv_nmi = 1.0 - nmi[:n]
                f1      = 2 * sr[:n] * inv_nmi / (sr[:n] + inv_nmi + 1e-9)
                f1_data[alg] = f1
        ci_table["f1"] = {alg: bootstrap_ci(arr) for alg, arr in f1_data.items()}

    # Wilcoxon: agent vs every baseline on SR
    wilcoxon = {}
    if "Agent" in results.get("goal", {}):
        agent_sr = results["goal"]["Agent"]
        for baseline in algs:
            if baseline == "Agent":
                continue
            base_sr = results["goal"][baseline]
            n = min(len(agent_sr), len(base_sr))
            if n > 0:
                wilcoxon[baseline] = wilcoxon_vs_baseline(agent_sr[:n], base_sr[:n])

    # Friedman across all algorithms on SR
    fr_stat, fr_p = friedman_test(results.get("goal", {}))

    return {
        "env":       env,
        "ci_table":  ci_table,
        "wilcoxon":  wilcoxon,
        "friedman":  {"stat": fr_stat, "p": fr_p},
        "f1_data":   f1_data,
        "algs":      algs,
        "raw":       results,
    }


def render_markdown(analysis: dict) -> str:
    env      = analysis["env"]
    ci_table = analysis["ci_table"]
    wilcoxon = analysis["wilcoxon"]
    friedman = analysis["friedman"]
    algs     = analysis["algs"]

    lines = []
    lines.append(f"# Statistical Report")
    lines.append(f"\n**Dataset:** {env.get('dataset','?')}  |  "
                 f"**Algorithm:** {env.get('detection_alg','?')}  |  "
                 f"**τ:** {env.get('tau','?')}  |  **β:** {env.get('beta','?')}")

    lines.append(f"\n*Bootstrap BCa CI, n={N_BOOTSTRAP}, α={CI_LEVEL}*")

    for metric in ["goal", "nmi", "f1"]:
        if metric not in ci_table:
            continue
        pct = metric == "goal"
        unit = "%" if pct else ""
        lines.append(f"\n## {metric.upper()}{unit}")
        lines.append("| Algorithm | Mean [95% CI] |")
        lines.append("|-----------|---------------|")
        for alg in algs + (["(f1 derived)"] if metric == "f1" else []):
            if alg not in ci_table[metric] and metric == "f1":
                continue
            if alg == "(f1 derived)":
                continue
            est, lo, hi = ci_table[metric].get(alg, (float("nan"),)*3)
            lines.append(f"| {alg} | {_fmt_ci(est, lo, hi, pct=pct)}{unit} |")

    if wilcoxon:
        lines.append("\n## Wilcoxon Signed-Rank Test (Agent > Baseline, SR)")
        lines.append("| Baseline | p-value |")
        lines.append("|----------|---------|")
        for bl, (stat, p) in wilcoxon.items():
            lines.append(f"| {bl} | {_pval_str(p)} |")

    lines.append(f"\n## Friedman Test (SR, all algorithms)")
    lines.append(f"χ² = {friedman['stat']:.3f},  p = {_pval_str(friedman['p'])}")

    lines.append("\n---\n*\\*\\*\\* p<0.001,  \\*\\* p<0.01,  \\* p<0.05*")
    return "\n".join(lines)


def render_latex(analysis: dict) -> str:
    """Compact LaTeX table suitable for inclusion in a paper."""
    env      = analysis["env"]
    ci_table = analysis["ci_table"]
    algs     = analysis["algs"]

    lines = []
    lines.append(r"\begin{table}[ht]")
    lines.append(r"\centering")
    lines.append(r"\begin{tabular}{lcc}")
    lines.append(r"\toprule")
    lines.append(r"Algorithm & SR (\%) [95\% CI] & NMI [95\% CI] \\")
    lines.append(r"\midrule")

    for alg in algs:
        sr_row  = ci_table.get("goal", {}).get(alg, (float("nan"),)*3)
        nmi_row = ci_table.get("nmi",  {}).get(alg, (float("nan"),)*3)
        sr_str  = _fmt_ci(*sr_row, pct=True)
        nmi_str = _fmt_ci(*nmi_row)
        lines.append(f"  {alg} & {sr_str} & {nmi_str} \\\\")

    ds   = env.get("dataset","?")
    alg  = env.get("detection_alg","?")
    tau  = env.get("tau","?")
    beta = env.get("beta","?")

    lines.append(r"\bottomrule")
    lines.append(r"\end{tabular}")
    lines.append(f"\\caption{{Results on {ds} with {alg}, $\\tau={tau}$, $\\beta={beta}$.}}")
    lines.append(r"\end{table}")
    return "\n".join(lines)


def save_ci_plot(analysis: dict, out_path: Path):
    """Bar chart with error bars showing 95% CI."""
    ci_table = analysis["ci_table"]
    algs     = analysis["algs"]
    metric   = "goal"
    if metric not in ci_table:
        return

    ests, los, his = [], [], []
    for alg in algs:
        e, lo, hi = ci_table[metric].get(alg, (0, 0, 0))
        ests.append(e * 100)
        los.append((e - lo) * 100)
        his.append((hi - e) * 100)

    fig, ax = plt.subplots(figsize=(8, 4))
    x = np.arange(len(algs))
    ax.bar(x, ests, yerr=[los, his], capsize=5, color="steelblue", alpha=0.8)
    ax.set_xticks(x)
    ax.set_xticklabels(algs, rotation=20, ha="right")
    ax.set_ylabel("Success Rate (%)")
    env = analysis["env"]
    ax.set_title(f"{env.get('dataset','?')} | {env.get('detection_alg','?')} "
                 f"| τ={env.get('tau','?')} β={env.get('beta','?')}")
    ax.set_ylim(0, 115)
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()


# ── main ──────────────────────────────────────────────────────────────────────

def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument("--results-dir", default="outputs/evaluation/jaiio_model")
    p.add_argument("--tau",  type=float, default=None)
    p.add_argument("--beta", type=float, default=None)
    p.add_argument("--include-pilot", action="store_true",
                   help="also analyse the seed_90 pilot runs (excluded by default)")
    return p.parse_args()


def main():
    args  = parse_args()
    root  = Path(args.results_dir)
    files = find_result_files(root, args.tau, args.beta, args.include_pilot)
    print(f"Found {len(files)} result file(s).")

    for fpath in files:
        print(f"  Analysing: {fpath}")
        analysis = analyse_result_file(fpath)
        if not analysis:
            print("    (empty — skipped)")
            continue

        # Mirror output under STATS_DIR
        rel  = fpath.relative_to(root)
        dest = STATS_DIR / rel.parent
        dest.mkdir(parents=True, exist_ok=True)

        md_text  = render_markdown(analysis)
        tex_text = render_latex(analysis)

        (dest / "stats_report.md").write_text(md_text)
        (dest / "stats_report.tex").write_text(tex_text)
        save_ci_plot(analysis, dest / "ci_plot.png")

        print(f"    → {dest}/stats_report.md")

    print("Done.")


if __name__ == "__main__":
    main()
