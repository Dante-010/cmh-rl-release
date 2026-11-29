# Training under a budget: does it cost anything?

Same graph, same detector, same seeds, same 400 degree-stratified
evaluation nodes. The only difference is the TRAINING budget; both are
evaluated UNBOUNDED, so the comparison isolates the training regime.

## vote/greedy — training budget 6 (β=1), 3 paired seeds

| stratum | n | unbounded-trained | budget-trained | Δ (per seed) |
|---|--:|--:|--:|--:|
| todos | 400 | 0.363 ± 0.018 | 0.379 ± 0.013 | **-0.016** (s0: -0.054, s1: +0.003, s2: +0.002) |
| deg_int <= 6 (cabe) | 298 | 0.292 ± 0.013 | 0.294 ± 0.007 | **-0.002** (s0: -0.027, s1: +0.017, s2: +0.005) |
| deg_int > 6 (cola) | 102 | 0.568 ± 0.032 | 0.626 ± 0.031 | **-0.058** (s0: -0.132, s1: -0.036, s2: -0.007) |

## vote/louvain — training budget 6 (β=1), 3 paired seeds

| stratum | n | unbounded-trained | budget-trained | Δ (per seed) |
|---|--:|--:|--:|--:|
| todos | 400 | 0.352 ± 0.027 | 0.350 ± 0.034 | **+0.001** (s0: +0.011, s1: +0.067, s2: -0.073) |
| deg_int <= 6 (cabe) | 298 | 0.289 ± 0.018 | 0.283 ± 0.026 | **+0.006** (s0: +0.012, s1: +0.056, s2: -0.050) |
| deg_int > 6 (cola) | 102 | 0.536 ± 0.062 | 0.547 ± 0.064 | **-0.011** (s0: +0.009, s1: +0.099, s2: -0.141) |
