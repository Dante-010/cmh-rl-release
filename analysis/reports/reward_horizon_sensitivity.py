"""Summarize the reward and unbounded-horizon sensitivity experiments.

Reads, without rerunning anything:

* ``outputs/training/gated_ppo/**/seed_*_sens-reward-*/training_results.json``
* ``archives/fixed_reward_20260831/outputs/training/gated_ppo/**/seed_*_sens-reward-*/training_results.json``
* ``outputs/evaluation/sensitivity/horizon_cap/**/*.json``

Writes ``outputs/analysis/reward_horizon_sensitivity.{md,json}``.
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import json
import re
from collections import defaultdict

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
LOG_ROOT = ROOT / "outputs" / "training" / "gated_ppo"
ARCHIVE_LOG_ROOT = (ROOT / "archives" / "fixed_reward_20260831" /
                    "logs" / "gated_ppo")
CAP_ROOT = ROOT / "outputs" / "evaluation" / "sensitivity" / "horizon_cap"
OUT_ROOT = ROOT / "outputs" / "analysis"


def fmt(value, digits=3):
    return "-" if value is None else f"{value:.{digits}f}"


def best_validation(log):
    rows = log.get("val", [])
    if not rows:
        return {}
    return max(rows, key=lambda row: (
        row.get("hiding_efficiency", -1.0),
        -row.get("mean_sim", float("inf")),
    ))


def collect_reward_runs():
    runs = []
    pattern = "*/*/seed_*_sens-reward-*/training_results.json"
    paths = [path for root in (LOG_ROOT, ARCHIVE_LOG_ROOT) if root.exists()
             for path in root.glob(pattern)]
    for path in sorted(paths):
        log = json.loads(path.read_text())
        cfg = log.get("config", {})
        reward = log.get("reward_scheme") or cfg.get("reward_scheme")
        if reward not in ("fixed", "normalized"):
            continue
        match = re.match(r"seed_(\d+)_", path.parent.name)
        if not match:
            continue
        best = best_validation(log)
        runs.append({
            "dataset": path.parents[2].name,
            "alg": path.parents[1].name,
            "seed": int(match.group(1)),
            "reward": reward,
            "cap": cfg.get("budget_cap"),
            "episodes": cfg.get("total_episodes"),
            "he": best.get("hiding_efficiency"),
            "coverage": best.get("coverage", best.get("sr")),
            "mean_cost": best.get("mean_cost"),
            "best_episode": best.get("episode"),
            "wallclock_s": log.get("wallclock_s"),
            "path": str(path.relative_to(ROOT)),
        })
    return runs


def pair_reward_runs(runs):
    grouped = defaultdict(dict)
    for run in runs:
        key = (run["dataset"], run["alg"], run["cap"],
               run["episodes"], run["seed"])
        grouped[key][run["reward"]] = run

    pairs = []
    for key, variants in sorted(grouped.items()):
        if not {"fixed", "normalized"} <= variants.keys():
            continue
        fixed, normalized = variants["fixed"], variants["normalized"]
        pairs.append({
            "dataset": key[0], "alg": key[1], "cap": key[2],
            "episodes": key[3], "seed": key[4],
            "fixed": fixed, "normalized": normalized,
            "delta_he": normalized["he"] - fixed["he"],
            "delta_coverage": normalized["coverage"] - fixed["coverage"],
            "delta_mean_cost": normalized["mean_cost"] - fixed["mean_cost"],
        })
    return pairs


def reward_screen(pairs):
    if not pairs:
        return "not run"
    dhe = np.asarray([pair["delta_he"] for pair in pairs])
    dcov = np.asarray([pair["delta_coverage"] for pair in pairs])
    consistent = np.all(dhe >= 0) or np.all(dhe <= 0)
    if consistent and (abs(dhe.mean()) >= 0.05 or abs(dcov.mean()) >= 0.10):
        return "VERY RELEVANT screening effect"
    if abs(dhe.mean()) >= 0.015 or abs(dcov.mean()) >= 0.03:
        return "slightly relevant; extend seeds/episodes"
    if not consistent and np.max(np.abs(dhe)) >= 0.03:
        return "inconclusive seed interaction; extend seeds"
    return "small in this screening run"


def collect_cap_runs():
    runs = []
    if not CAP_ROOT.exists():
        return runs
    for path in sorted(CAP_ROOT.glob("**/*.json")):
        data = json.loads(path.read_text())
        cfg = data["config"]
        low, high = min(cfg["caps"]), max(cfg["caps"])
        row = {
            "path": str(path.relative_to(ROOT)),
            "config": cfg,
            "low_cap": low,
            "high_cap": high,
            "policies": {},
        }
        for policy, paired in data.get("paired", {}).items():
            tail_fraction = cfg["tail_nodes_total"] / cfg["eligible_nodes"]
            fully = cfg.get("tail_fully_enumerated", False)
            row["policies"][policy] = {
                **paired,
                "low": data["caps"][str(low)][policy]["summary"],
                "high": data["caps"][str(high)][policy]["summary"],
                "tail_fraction": tail_fraction,
                "delta_he_population": (
                    paired["delta_he_tail"] * tail_fraction if fully else None),
                "delta_coverage_population": (
                    paired["delta_coverage"] * tail_fraction
                    if fully and cfg["min_degree"] <= 101 else None),
            }
        runs.append(row)
    return runs


def cap_screen(cap_runs):
    agent = [run["policies"].get("Agent") for run in cap_runs]
    agent = [row for row in agent if row]
    if not agent:
        return "not run"
    pop_he = [abs(row["delta_he_population"]) for row in agent
              if row["delta_he_population"] is not None]
    pop_cov = [abs(row["delta_coverage_population"]) for row in agent
               if row["delta_coverage_population"] is not None]
    if (pop_he and max(pop_he) >= 0.03) or (pop_cov and max(pop_cov) >= 0.05):
        return "VERY RELEVANT population effect"
    if any(abs(row["delta_he_tail"]) >= 0.05
           or abs(row["delta_coverage"]) >= 0.10 for row in agent):
        return "relevant on hubs; check population weighting and key claims"
    if any(row["changed_costs"] for row in agent):
        return "small but nonzero tail sensitivity"
    return "no observed cap sensitivity on the audited nodes"


def render(reward_runs, pairs, cap_runs):
    lines = [
        "# Reward and horizon sensitivity",
        "",
        "Screening commands:",
        "",
        "```bash",
        "python experiments/reward_sensitivity.py",
        "python experiments/horizon_cap_sensitivity.py",
        "python analysis/reports/reward_horizon_sensitivity.py",
        "```",
        "",
        "These are paired diagnostics, not replacements for the thesis grid. ",
        "The labels below use pragmatic escalation thresholds stated in this ",
        "script; they are not significance tests.",
        "",
        "## Reward sensitivity",
        "",
        f"Screening verdict: **{reward_screen(pairs)}**.",
        "",
    ]
    if not reward_runs:
        lines += ["No reward-sensitivity runs found.", ""]
    else:
        lines += [
            "| dataset/alg | seed | reward | cap | episodes | best HE | coverage | mean cost | best ep |",
            "|---|---:|---|---:|---:|---:|---:|---:|---:|",
        ]
        for run in reward_runs:
            lines.append(
                f"| {run['dataset']}/{run['alg']} | {run['seed']} | "
                f"{run['reward']} | {run['cap']} | {run['episodes']} | "
                f"{fmt(run['he'])} | {fmt(run['coverage'])} | "
                f"{fmt(run['mean_cost'], 2)} | {run['best_episode']} |")
        lines += ["", "Paired change (`normalized − fixed`):", "",
                  "| dataset/alg | seed | ΔHE | Δcoverage | Δmean cost |",
                  "|---|---:|---:|---:|---:|"]
        for pair in pairs:
            lines.append(
                f"| {pair['dataset']}/{pair['alg']} | {pair['seed']} | "
                f"{pair['delta_he']:+.3f} | {pair['delta_coverage']:+.3f} | "
                f"{pair['delta_mean_cost']:+.2f} |")
        if pairs:
            lines.append(
                f"| **mean** | {len(pairs)} pairs | "
                f"**{np.mean([p['delta_he'] for p in pairs]):+.3f}** | "
                f"**{np.mean([p['delta_coverage'] for p in pairs]):+.3f}** | "
                f"**{np.mean([p['delta_mean_cost'] for p in pairs]):+.2f}** |")
        lines.append("")

    lines += ["## Horizon-cap sensitivity", "",
              f"Screening verdict: **{cap_screen(cap_runs)}**.", ""]
    if not cap_runs:
        lines += ["No horizon-cap audits found.", ""]
    else:
        lines += [
            "| model → cell | policy | caps | tail n/eligible | coverage low→high | tail HE low→high | new successes | projected population ΔHE |",
            "|---|---|---:|---:|---:|---:|---:|---:|",
        ]
        for run in cap_runs:
            cfg = run["config"]
            for policy, row in run["policies"].items():
                pop = row["delta_he_population"]
                pop_text = "-" if pop is None else f"{pop:+.4f}"
                lines.append(
                    f"| {cfg['model_id']} → {cfg['dataset']}/{cfg['alg']} | "
                    f"{policy} | {run['low_cap']}→{run['high_cap']} | "
                    f"{cfg['tail_nodes_total']}/{cfg['eligible_nodes']} | "
                    f"{row['low']['coverage']:.3f}→{row['high']['coverage']:.3f} | "
                    f"{row['low']['he_tail']:.3f}→{row['high']['he_tail']:.3f} | "
                    f"{row['new_successes']} | {pop_text} |")
        lines += [
            "",
            "`projected population ΔHE` is reported only when the complete tail was ",
            "enumerated. It weights the observed tail change by the tail's true ",
            "eligible-node fraction; a top-hub subsample is deliberately not ",
            "extrapolated.",
            "",
        ]

    if pairs:
        mean_delta_he = np.mean([pair["delta_he"] for pair in pairs])
        mean_delta_coverage = np.mean(
            [pair["delta_coverage"] for pair in pairs])
        lines += [
            "## Thesis-section options (drafts only; not inserted)",
            "",
            "### Unbounded cap: short paragraph",
            "",
            "El horizonte no acotado conserva una cota operativa para limitar "
            "el costo de las llamadas repetidas al algoritmo de detección. La cota histórica "
            "de 200 era un resguardo computacional, no una cantidad derivada de "
            "la definición del problema ni el resultado de un barrido de "
            "hiperparámetros. Una auditoría posterior de los 44 grafos mostró "
            "que podía truncar algunos hubs: en los nueve nodos de `polblogs` "
            "con grado mayor que 200, elevarla a 800 recuperó dos éxitos del "
            "agente (cobertura 0.778→1.000). Sin embargo, al ponderar esos "
            "nodos por su frecuencia en esa celda, el cambio proyectado en HE "
            "fue sólo +0.0005; además, todos los éxitos recuperados ocurrieron "
            "antes del paso 221 (283 para el piso trivial). Por eso la grilla "
            "nueva usa 400 como compromiso conservador entre cobertura del "
            "extremo y cómputo. Sigue siendo una cota de seguridad: las "
            "afirmaciones específicas sobre nodos de grado mayor que 400 "
            "requieren una auditoría propia.",
            "",
            "### Reward: three sizes",
            "",
            "**A — One paragraph (too weak for the observed screen).** State "
            "only that `−0.05` was a pragmatic heuristic favouring short "
            "solutions and that a normalized alternative was screened. This "
            "would hide the size of the measured effect, so it is not "
            "recommended.",
            "",
            "**B — Compact sensitivity subsection (recommended pending "
            "confirmation).** Suggested text:",
            "",
            "El costo fijo de `−0.05` por paso fue una heurística pragmática "
            "para favorecer soluciones cortas; no fue seleccionado mediante "
            "un barrido y no impone una preferencia lexicográfica por el éxito. "
            "Como control, ensayamos un costo `−1/H(u)` por paso no terminal, "
            "que mantiene positivo todo retorno exitoso y normaliza la "
            "penalización por el horizonte del nodo. En dos semillas de una "
            "prueba deliberadamente exigente (`polblogs`/FastGreedy, 1.200 "
            "episodios), la alternativa aumentó HE en promedio "
            f"{mean_delta_he:+.3f} y la cobertura {mean_delta_coverage:+.3f}. "
            "El efecto es grande, pero preliminar: la celda fue elegida por "
            "contener trayectorias largas y el entrenamiento fue más corto "
            "que el protocolo principal. Por ello lo tratamos como análisis "
            "de sensibilidad y no como reemplazo retroactivo del modelo; antes "
            "de modificar toda la grilla corresponde confirmarlo a 8.000 "
            "episodios, con una semilla adicional y una celda de trayectorias "
            "cortas.",
            "",
            "Add the four-row paired table above if space permits. This is "
            "roughly half a page with the table, or two paragraphs without it.",
            "",
            "**C — Full subsection and complete rerun.** Use only if the "
            "confirmation gate preserves the effect. Then motivate the "
            "success-first reward formally, report the confirmation, rerun the "
            "full experimental grid, and replace rather than mix headline "
            "results.",
            "",
            "The fixed reward is not curriculum learning because neither the "
            "reward nor task distribution changes during training. A future "
            "fixed-to-normalized fine-tuning schedule could be described as "
            "curriculum-like, but it has not been tested.",
            "",
        ]

    lines += [
        "## Escalation rule",
        "",
        "- A consistent paired reward change of at least 0.05 HE, or 0.10 coverage, is a rerun-level signal.",
        "- A population-weighted cap change of at least 0.03 HE, or 0.05 coverage, is a rerun-level signal.",
        "- Smaller consistent effects justify a short thesis sensitivity paragraph, not replacement of the full grid.",
        "- Mixed signs across two seeds are inconclusive; add seeds before changing the model.",
        "",
    ]
    return "\n".join(lines)


def main():
    reward_runs = collect_reward_runs()
    pairs = pair_reward_runs(reward_runs)
    cap_runs = collect_cap_runs()
    report = render(reward_runs, pairs, cap_runs)

    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    md_path = OUT_ROOT / "reward_horizon_sensitivity.md"
    json_path = OUT_ROOT / "reward_horizon_sensitivity.json"
    md_path.write_text(report)
    json_path.write_text(json.dumps({
        "reward_runs": reward_runs,
        "reward_pairs": pairs,
        "reward_screen": reward_screen(pairs),
        "cap_runs": cap_runs,
        "cap_screen": cap_screen(cap_runs),
    }, indent=2))
    print(report)
    print(f"→ {md_path.relative_to(ROOT)}")
    print(f"→ {json_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
