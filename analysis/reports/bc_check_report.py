"""
fb-75: the cloned trivial against the trivial, and the PPO agent against it
(`sec:res-singlefail`). Read-only.

Inputs: `experiments/bc_trivial.py` + its test.py run (`outputs/evaluation/bc_check/`), and the
canonical fb-75/Louvain run (`outputs/evaluation/gated/fb-75-louvain-seed_0/`). Both use the
same 100 targets (test.py seed 42, asserted), unbounded budget, goal checked
every step. HE per target is max(0, 1 - c/deg), 0 on failure; the gap to the
trivial is paired by target with a bootstrap 95 % interval. Each policy is
compared with the trivial replayed IN ITS OWN RUN, because under Louvain the
baselines move from run to run.

Usage
-----
    python analysis/reports/bc_check_report.py
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import json

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
TAIL = Path("fb-75") / "louvain" / "node_hiding" / "tau_0.5" / "beta_none" / "gc_1" \
    / "evaluation_node_hiding.json"
RUNS = {"clonada": ROOT / "outputs" / "evaluation" / "bc_check" / "fb-75-louvain-bc" / TAIL,
        "PPO": ROOT / "outputs" / "evaluation" / "gated" / "fb-75-louvain-seed_0" / TAIL}
BC_LOG = ROOT / "outputs" / "training" / "bc_check" / "fb-75-louvain-bc.json"
OUT = ROOT / "outputs" / "analysis" / "bc_check.md"


def he(r):
    return np.array([max(0.0, 1 - c / k) if ok else 0.0
                     for c, k, ok in zip(r["steps"], r["degree"], r["goal"])])


def main(n_boot=5000):
    if not all(f.exists() for f in RUNS.values()):
        sys.exit("missing run; see experiments/bc_trivial.py")
    targets = None
    md = ["# fb-75/Louvain: política clonada de la trivial y agente PPO", "",
          "| política | HE agente | HE trivial | HE aleatoria | brecha | IC 95 % |",
          "|---|---|---|---|---|---|"]
    rng = np.random.default_rng(0)
    for name, f in RUNS.items():
        d = json.loads(f.read_text())
        if targets is None:
            targets = d["Agent"]["target_node"]
        assert d["Agent"]["target_node"] == targets, "different targets"
        a, t, r = he(d["Agent"]), he(d["Trivial"]), he(d["Random"])
        diff = a - t
        bs = rng.choice(diff, (n_boot, len(diff))).mean(1)
        lo, hi = np.percentile(bs, [2.5, 97.5])
        md.append(f"| {name} | {a.mean():.3f} | {t.mean():.3f} | {r.mean():.3f} | "
                  f"{diff.mean():+.3f} | [{lo:+.3f}; {hi:+.3f}] |")
    if BC_LOG.exists():
        p = json.loads(BC_LOG.read_text())["held_out_p_remove"]
        md += ["", f"P(REMOVE) en nodos no vistos: {p[0]:.4f} sin entrenar, "
                   f"{p[-1]:.4f} después de clonar."]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
