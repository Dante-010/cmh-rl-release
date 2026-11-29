# What the second actor head costs in time

Isolated micro-benchmark: `cuda`, 100 timed calls after 10 warm-up calls, both architectures on the SAME fixed input, no environment and no community detection anywhere in the loop.

**Read this instead of any wall-clock number from the training logs.** `run_all.sh` trains three runs at a time, so a run's total wall-clock is dominated by which other runs shared the machine, and by community detection (one call per step, the real bottleneck) — not by the policy network. Paired that way, the grid reported the gated network as *faster*, which is impossible: it is the single-head network plus a second actor and a gate on the same encoder and critic.

| grafo | N | fwd `single` | fwd `gated` | Δ fwd | fwd+bwd `single` | fwd+bwd `gated` | Δ fwd+bwd |
|---|---|---|---|---|---|---|---|
| polb | 105 | 1.31 ms | 1.58 ms | **+20.4 %** | 2.84 ms | 3.37 ms | **+18.8 %** |
| vote | 889 | 1.33 ms | 1.59 ms | **+19.2 %** | 3.23 ms | 3.72 ms | **+15.2 %** |
| polblogs | 1222 | 3.41 ms | 3.60 ms | **+5.6 %** | 7.87 ms | 8.33 ms | **+5.8 %** |
| fb-75 | 6370 | 39.01 ms | 39.22 ms | **+0.5 %** | 87.02 ms | 87.89 ms | **+1.0 %** |

Parameters: `single` 102,786 · `gated-dual` 152,581 (+49,795, +48.4 %). Parameter count does not depend on the graph.

### What this does and does not say

It measures NETWORK cost, which is the right quantity for the architecture claim and the wrong one for "how long does training take". Training is detection-bound (see `tab:costo-deteccion`): a slower forward pass on a component that is a few percent of the step does not slow the experiment by the same factor. State which one you mean.
