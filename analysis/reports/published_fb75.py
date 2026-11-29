"""
fb-75 against the published numbers, under both stopping rules. Read-only.

Why this script exists
----------------------
`tab:publicados` replays our agent on the published fb-75 episodes, but on that
cell three things differ from the authors' runs (2026-10-21): (1) the policy was
the vote-trained one, transferred; (2) ours stops at the first detection run
that says "hidden" and is scored by another, while theirs spend the whole
budget and check once, and under Louvain on fb-75 nearly every failure of ours
is such an unconfirmed stop; (3) the two repositories disagree with each other
on the same cell (their DRL agent 0.560 vs 0.291, their random 0.487 vs 0.273).
`published_replay.py --full-budget --baselines` re-measures the cell with THEIR
rule and with our own random and trivial on the same nodes in the same run.
This script pairs every published episode with our value for its target node
(mean over our runs of that node) and reports SR with a bootstrap 95 % CI on
the paired difference.

Output: outputs/analysis/published_fb75.md
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import json

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
IN_ROOT = ROOT / "outputs" / "evaluation" / "published"
OUT = ROOT / "outputs" / "analysis" / "published_fb75.md"
HEAD = ["DRL original", "nabla-CMH", "nabla-proj", "Aleatoria (suya)"]


def paired(ours: dict, pub: dict, n_boot=2000):
    xs, ys = [], []
    for node, g in zip(pub["target_node"], pub["goal"]):
        if str(node) in ours:
            xs.append(ours[str(node)]["goal"])
            ys.append(g)
    x, y = np.array(xs, float), np.array(ys, float)
    d = x - y
    rng = np.random.default_rng(0)
    b = rng.choice(d, (n_boot, len(d))).mean(1)
    return len(d), x.mean(), y.mean(), d.mean(), *np.percentile(b, [2.5, 97.5])


def main():
    md = ["# fb-75 / Louvain contra lo publicado, con las dos reglas de parada", "",
          "SR por episodio publicado, emparejado por nodo objetivo. «nuestra regla»: "
          "para en la primera detección que declara oculto; «su regla»: gasta todo "
          "el presupuesto y verifica una vez al final. Aleatoria y trivial: las "
          "nuestras, mismos nodos y misma corrida que el agente.", ""]
    for source in ("original", "nabla"):
        for fname, rule in (("replay.json", "nuestra regla"),
                            ("replay_full.json", "su regla")):
            for model in ("fb-75-louvain-seed_0", "vote-greedy-seed_0"):
                f = IN_ROOT / model / source / "fb-75" / "louvain" / "tau_0.5" / "beta_1" / fname
                if not f.exists():
                    continue
                d = json.loads(f.read_text())
                pub = d["published"]
                md += [f"## {source}, {rule}, agente {model} "
                       f"(presupuesto {d['env']['edge_budget']})", "",
                       "| comparación | n | nuestro | publicado | Δ | IC 95 % |",
                       "|---|---|---|---|---|---|"]
                refs = {"agente": d["ours"], **{k.lower(): v for k, v in
                                                d.get("ours_baselines", {}).items()}}
                ref_ep = pub["DRL original"]          # every published file has it
                for name, ours in refs.items():
                    x = np.mean([ours[str(n)]["goal"] for n in ref_ep["target_node"]
                                 if str(n) in ours])
                    md.append(f"| SR {name} (sobre sus episodios) | {len(ref_ep['target_node'])} "
                              f"| {x:.3f} | | | |")
                for m in HEAD:
                    if m not in pub:
                        continue
                    n, a, b, dd, lo, hi = paired(d["ours"], pub[m])
                    md.append(f"| agente − {m} | {n} | {a:.3f} | {b:.3f} | {dd:+.3f} "
                              f"| [{lo:+.3f}; {hi:+.3f}] |")
                md.append("")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(md))
    print("\n".join(md))


if __name__ == "__main__":
    main()
