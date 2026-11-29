# Base-feature ablation

Δ = best validation HE with the feature(s) zeroed − base run, same graph and seed (FastGreedy, τ=0.5, unbounded). Negative = the policy needs it.

| feature (thesis numbering) | vote | polb | football | mean Δ | p | worse |
|---|---|---|---|---|---|---|
| 1. Es el objetivo | +0.002 (3) | +0.006 (3) | -0.038 (3) | -0.010 | 0.421 | 7/9 |
| 2. Vecino original | -0.016 (3) | -0.018 (3) | -0.009 (3) | -0.014 | 0.085 | 6/9 |
| 3. En la comunidad objetivo | -0.001 (3) | -0.057 (3) | -0.007 (3) | -0.022 | 0.156 | 7/9 |
| 4. Percentil de grado | -0.014 (3) | -0.201 (3) | -0.118 (3) | -0.111 | 0.010 | 8/9 |
| 5. Vecino actual | -0.011 (3) | -0.028 (3) | +0.014 (3) | -0.009 | 0.394 | 6/9 |
| 6. Vecinos comunes | +0.016 (3) | +0.016 (3) | -0.060 (3) | -0.010 | 0.667 | 6/9 |
| 7. Jaccard | +0.010 (3) | -0.002 (3) | +0.007 (3) | +0.005 | 0.658 | 4/9 |
| 8. Densidad externa | -0.017 (3) | -0.033 (3) | +0.011 (3) | -0.013 | 0.220 | 5/9 |
| 2 y 5 juntas | -0.007 (3) | -0.023 (3) | -0.006 (3) | -0.012 | 0.102 | 6/9 |
| 5 y 6 y 7 y 8 juntas | -0.015 (3) | -0.022 (3) | -0.012 (3) | -0.016 | 0.096 | 7/9 |
| 6 y 7 juntas | -0.009 (3) | +0.000 (3) | -0.017 (3) | -0.009 | 0.424 | 7/9 |
