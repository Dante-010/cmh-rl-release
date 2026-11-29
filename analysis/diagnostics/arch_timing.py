"""
What the second actor head actually costs in TIME — an isolated micro-benchmark.

Why this exists rather than reading `wallclock_s` out of the training logs
--------------------------------------------------------------------------
`analysis/reports/arch_ablation.py` pairs each run's total wall-clock, and on the
2026-09-08 grid that comparison came back saying the GATED network was 15 %
FASTER than the single-head one (−18 ms/episode, p = 0.007) — which cannot be
true: `gated-dual` is `single` plus a second `ActorNetwork` and a gate MLP on
the same encoder and critic, so it runs strictly more compute per forward pass.

The number is confounded, and the confound is obvious once named. `run_all.sh`
trains three runs at a time in a job pool, so a run's wall-clock is dominated by
WHICH OTHER RUNS SHARED THE MACHINE, not by its architecture. Total wall-clock
also includes community detection (the actual bottleneck — one call per step)
and the validation passes, whose cost depends on the sampled validation nodes.
The architecture's contribution is a small term inside a much larger, noisier
one.

So the training logs cannot answer this, and the honest fix is to measure the
thing directly: N forward passes and N forward+backward passes of both networks,
on the SAME fixed batch, with no environment, no detection and no data loading
anywhere in the loop.

What to conclude from it
------------------------
This measures NETWORK COST, which is the right quantity for the architecture
claim and the WRONG one for "how long does training take" — training is
detection-bound, and `tab:costo-deteccion` is where that lives. A 20 % slower
forward pass on a component that is a few percent of the step is not a 20 %
slower experiment. Say which one you mean.

Usage
-----
    python analysis/diagnostics/arch_timing.py
    python analysis/diagnostics/arch_timing.py --sizes 889 6386 --repeats 200 --device cpu
"""

# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import argparse
import json
import time

import numpy as np
import torch

ROOT = Path(__file__).resolve().parents[2]

from src.agent.actor_critic.gated_dual_actor_critic import GatedDualActorCritic  # noqa: E402
from src.environment.base import FEATURE_DIM                                # noqa: E402

OUT_MD = ROOT / "outputs" / "analysis" / "arch_timing.md"
OUT_JSON = ROOT / "outputs" / "analysis" / "arch_timing.json"

# (label, N, mean degree) — the graphs the thesis actually reports on, so the
# sizes are the ones a reader can place.
DEFAULT_SIZES = [("polb", 105, 8.4), ("vote", 889, 6.6),
                 ("polblogs", 1222, 27.4), ("fb-75", 6370, 68.3)]


def make_batch(n, mean_deg, device, seed=0):
    """A fixed random graph of the right shape. Structure is irrelevant here —
    only the tensor sizes drive the cost — but it is seeded so two architectures
    are timed on literally the same input."""
    g = torch.Generator().manual_seed(seed)
    m = max(1, int(n * mean_deg / 2))
    src = torch.randint(0, n, (m,), generator=g)
    dst = torch.randint(0, n, (m,), generator=g)
    edge_index = torch.cat([torch.stack([src, dst]),
                            torch.stack([dst, src])], dim=1).to(device)
    x = torch.randn(n, FEATURE_DIM, generator=g).to(device)
    context = torch.zeros(3, device=device)
    return x, edge_index, context


def time_it(fn, repeats, warmup=10, device="cpu"):
    for _ in range(warmup):
        fn()
    if device != "cpu":
        torch.cuda.synchronize()
    ts = []
    for _ in range(repeats):
        t0 = time.perf_counter()
        fn()
        if device != "cpu":
            torch.cuda.synchronize()
        ts.append(time.perf_counter() - t0)
    a = np.array(ts) * 1000.0                      # ms
    return {"mean_ms": float(a.mean()), "sd_ms": float(a.std(ddof=1)),
            "median_ms": float(np.median(a)), "n": int(len(a))}


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--sizes", nargs="+", type=int, default=None,
                   help="node counts; default = the thesis's own graphs")
    p.add_argument("--mean-degree", type=float, default=None)
    p.add_argument("--repeats", type=int, default=100)
    p.add_argument("--device", default=None, help="cpu | cuda (default: auto)")
    args = p.parse_args()

    device = args.device or ("cuda" if torch.cuda.is_available() else "cpu")
    sizes = ([(f"N={n}", n, args.mean_degree or 10.0) for n in args.sizes]
             if args.sizes else DEFAULT_SIZES)

    torch.manual_seed(0)
    rows, payload = [], {"device": device, "repeats": args.repeats, "cells": []}
    for label, n, deg in sizes:
        x, ei, ctx = make_batch(n, deg, device)
        nets = {}
        for arch in ("single", "gated-dual"):
            torch.manual_seed(0)          # identical encoder/critic init
            nets[arch] = GatedDualActorCritic(
                state_dim=FEATURE_DIM, hidden_size=128, num_layers=2, heads=4,
                arch=arch).to(device)

        cell = {"graph": label, "n": n, "mean_degree": deg}
        for arch, net in nets.items():
            net.eval()

            def fwd(net=net):
                with torch.no_grad():
                    net(x, ei, 0, ctx)

            def fwd_bwd(net=net):
                net.zero_grad(set_to_none=True)
                _, add, rem, val = net(x, ei, 0, ctx)
                (add.sum() + rem.sum() + val.sum()).backward()

            cell[arch] = {
                "params": net.num_parameters(),
                "forward": time_it(fwd, args.repeats, device=device),
                "forward_backward": time_it(fwd_bwd, max(20, args.repeats // 4),
                                            device=device),
            }
        payload["cells"].append(cell)

        s, g = cell["single"], cell["gated-dual"]
        rows.append((label, n,
                     s["forward"]["mean_ms"], g["forward"]["mean_ms"],
                     s["forward_backward"]["mean_ms"], g["forward_backward"]["mean_ms"]))

    md = ["# What the second actor head costs in time", "",
          f"Isolated micro-benchmark: `{device}`, {args.repeats} timed calls "
          "after 10 warm-up calls, both architectures on the SAME fixed input, "
          "no environment and no community detection anywhere in the loop.", "",
          "**Read this instead of any wall-clock number from the training logs.** "
          "`run_all.sh` trains three runs at a time, so a run's total wall-clock "
          "is dominated by which other runs shared the machine, and by community "
          "detection (one call per step, the real bottleneck) — not by the "
          "policy network. Paired that way, the grid reported the gated network "
          "as *faster*, which is impossible: it is the single-head network plus "
          "a second actor and a gate on the same encoder and critic.", "",
          "| grafo | N | fwd `single` | fwd `gated` | Δ fwd | fwd+bwd `single` "
          "| fwd+bwd `gated` | Δ fwd+bwd |", "|---|---|---|---|---|---|---|---|"]
    for label, n, sf, gf, sb, gb in rows:
        md.append(f"| {label} | {n} | {sf:.2f} ms | {gf:.2f} ms | "
                  f"**{100*(gf/sf-1):+.1f} %** | {sb:.2f} ms | {gb:.2f} ms | "
                  f"**{100*(gb/sb-1):+.1f} %** |")
    md += ["",
           f"Parameters: `single` {rows and payload['cells'][0]['single']['params']:,} · "
           f"`gated-dual` {payload['cells'][0]['gated-dual']['params']:,} "
           f"(+{payload['cells'][0]['gated-dual']['params'] - payload['cells'][0]['single']['params']:,}, "
           f"+{100*(payload['cells'][0]['gated-dual']['params']/payload['cells'][0]['single']['params']-1):.1f} %). "
           "Parameter count does not depend on the graph.", "",
           "### What this does and does not say", "",
           "It measures NETWORK cost, which is the right quantity for the "
           "architecture claim and the wrong one for \"how long does training "
           "take\". Training is detection-bound (see `tab:costo-deteccion`): a "
           "slower forward pass on a component that is a few percent of the step "
           "does not slow the experiment by the same factor. State which one you "
           "mean.", ""]
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(md))
    OUT_JSON.write_text(json.dumps(payload, indent=2))
    print("\n".join(md))
    print(f"→ {OUT_MD.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
