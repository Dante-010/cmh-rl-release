# Encoder ablation

Best validation HE, FastGreedy, τ=0.5, unbounded. Δ = encoder − GATv2, paired by seed; p from a paired t test; 'peor' = seeds where it is below GATv2.

| encoder | vote HE | vote Δ | vote p | vote worse | polblogs HE | polblogs Δ | polblogs p | polblogs worse |
|---|---|---|---|---|---|---|---|---|
| GATv2 | 0.375 ± 0.035 (n=6) | — | — | — | 0.610 ± 0.022 (n=4) | — | — | — |
| GAT | 0.333 ± 0.042 (n=6) | -0.041 | 0.021 | 6/6 | 0.607 ± 0.017 (n=4) | -0.003 | 0.858 | 3/4 |
| GCN | 0.347 ± 0.030 (n=6) | -0.028 | 0.034 | 5/6 | 0.487 ± 0.084 (n=4) | -0.122 | 0.044 | 4/4 |

Seeds per cell — vote: 6, polblogs: 4.
