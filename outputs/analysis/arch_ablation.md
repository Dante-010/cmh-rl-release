# Architecture vs gate — paired ablation

Paired within (dataset, detector, seed). Statistic: best validation HE (what checkpoint selection uses). Under the unbounded default SR saturates at 1.000 and separates nothing.

### ARCHITECTURE: two heads + gate vs one softmax

| cell | n | mean ΔHE | t | p | 95% CI | wins |
|---|---|---|---|---|---|---|
| **pooled** | 22 | **-0.0144** | -1.94 | 0.066 | [-0.030, +0.001] | 6/22 |
| football/greedy | 3 | **-0.0624** | -1.73 | 0.225 | [-0.217, +0.093] | 0/3 |
| polb/greedy | 3 | **-0.0161** | -4.77 | 0.041 | [-0.031, -0.002] | 0/3 |
| vote/greedy | 8 | **+0.0048** | 0.47 | 0.654 | [-0.020, +0.029] | 5/8 |
| vote/louvain | 8 | **-0.0149** | -2.71 | 0.030 | [-0.028, -0.002] | 1/8 |

### GATE: free mode choice vs forced remove-first

| cell | n | mean ΔHE | t | p | 95% CI | wins |
|---|---|---|---|---|---|---|
| **pooled** | 22 | **+0.0685** | 3.08 | 0.006 | [+0.022, +0.115] | 20/22 |
| football/greedy | 3 | **+0.0635** | 3.16 | 0.087 | [-0.023, +0.150] | 3/3 |
| polb/greedy | 3 | **+0.3182** | 51.40 | 0.000 | [+0.292, +0.345] | 3/3 |
| vote/greedy | 8 | **+0.0329** | 4.74 | 0.002 | [+0.016, +0.049] | 7/8 |
| vote/louvain | 8 | **+0.0125** | 3.11 | 0.017 | [+0.003, +0.022] | 7/8 |

### Mechanism — fraction of actions that are ADD (last 20 updates)

| cell | gated-dual | single | remove-first |
|---|---|---|---|
| celegans/louvain | — | 1.00 | — |
| email/louvain | — | 0.24 | — |
| fb-75/louvain | — | 0.95 | — |
| football/demon | — | 0.00 | — |
| football/greedy | 0.42 | 0.60 | 0.01 |
| football/louvain | — | 0.00 | — |
| football/slpa | — | 0.00 | — |
| kar/greedy | — | 0.45 | — |
| polb/demon | — | 0.01 | — |
| polb/greedy | 0.66 | 0.71 | 0.00 |
| polb/louvain | — | 0.75 | — |
| polb/slpa | — | 0.16 | — |
| polblogs/greedy | — | 0.93 | — |
| polblogs/louvain | — | 0.99 | — |
| pow/greedy | — | 0.69 | — |
| vote/greedy | 0.29 | 0.54 | 0.00 |
| vote/louvain | 0.17 | 0.74 | 0.01 |
| words/greedy | — | 0.60 | — |
| words/louvain | — | 0.68 | — |

### What the extra head COSTS — parameters (clean) and wall-clock (CONFOUNDED)

**Do not quote the ms/episode columns.** They are kept only to show why they cannot be used. `run_all.sh` trains three runs at a time in a job pool, so a run's total wall-clock is dominated by which other runs shared the machine, and by community detection (one call per step — the real bottleneck), not by the policy network. Measured this way the 2026-09-08 grid reported the GATED network as *faster*, which is impossible: it is the single-head network plus a second actor and a gate on the same encoder and critic.

The clean measurement is `analysis/arch_timing.py`, an isolated micro-benchmark of both networks on the same fixed input with no environment and no detection: **+17.8 % forward on `polb`, +18.9 % on `vote`, +6.2 % on `polblogs`, +0.6 % on `fb-75`** — the cost of the gate is a SMALL-GRAPH phenomenon and amortizes away as the shared encoder comes to dominate. The parameter columns below are structural and stand as they are.

Paired within (dataset, detector, seed), same episode count, same machine. ms/episode is total run time / episodes.

| cell | n | params single | params gated | Δ params | ms/ep single | ms/ep gated | Δ ms/ep | gated / single |
|---|---|---|---|---|---|---|---|---|
| **pooled** | 22 | 102,786 | 152,581 | +49,795 | 117 | 99 | -18 | 0.845× |
| football/greedy | 3 | 102,786 | 152,581 | +49,795 | 32 | 40 | +7 | 1.229× |
| polb/greedy | 3 | 102,786 | 152,581 | +49,795 | 30 | 34 | +4 | 1.129× |
| vote/greedy | 8 | 102,786 | 152,581 | +49,795 | 177 | 133 | -44 | 0.753× |
| vote/louvain | 8 | 102,786 | 152,581 | +49,795 | 121 | 111 | -10 | 0.917× |

Paired t-test on Δ ms/episode over 22 cells: mean -18.1 ms/ep, t = -2.98, p = 0.0071.


### Absolute level vs the floors (single = the shipped agent, mean ± sd over seeds)

| cell | agent HE | random floor | trivial floor | lift over the higher floor |
|---|---|---|---|---|
| celegans/louvain | 0.695 ± 0.000 | 0.512 | 0.601 | **+0.094** |
| email/louvain | 0.504 ± 0.000 | 0.364 | 0.478 | **+0.026** |
| fb-75/louvain | 0.721 ± 0.000 | 0.630 | 0.729 | **-0.007** |
| football/demon | 0.534 ± 0.031 | 0.034 | 0.431 | **+0.104** |
| football/greedy | 0.669 ± 0.031 | 0.291 | 0.472 | **+0.197** |
| football/louvain | 0.383 ± 0.000 | 0.060 | 0.366 | **+0.017** |
| football/slpa | 0.538 ± 0.000 | 0.372 | 0.437 | **+0.101** |
| kar/greedy | 0.431 ± 0.121 | 0.268 | 0.278 | **+0.153** |
| polb/demon | 0.534 ± 0.019 | 0.019 | 0.317 | **+0.217** |
| polb/greedy | 0.573 ± 0.031 | 0.127 | 0.187 | **+0.386** |
| polb/louvain | 0.542 ± 0.000 | 0.219 | 0.223 | **+0.319** |
| polb/slpa | 0.158 ± 0.000 | 0.097 | 0.124 | **+0.034** |
| polblogs/greedy | 0.618 ± 0.030 | 0.230 | 0.132 | **+0.387** |
| polblogs/louvain | 0.556 ± 0.000 | 0.306 | 0.136 | **+0.250** |
| pow/greedy | 0.239 ± 0.014 | 0.125 | 0.128 | **+0.111** |
| vote/greedy | 0.379 ± 0.029 | 0.230 | 0.294 | **+0.085** |
| vote/louvain | 0.381 ± 0.034 | 0.246 | 0.291 | **+0.089** |
| words/greedy | 0.665 ± 0.044 | 0.467 | 0.639 | **+0.027** |
| words/louvain | 0.747 ± 0.000 | 0.709 | 0.711 | **+0.035** |
