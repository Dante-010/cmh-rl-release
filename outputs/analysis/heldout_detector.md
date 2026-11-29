# Held-out detectors: general policy vs Louvain specialist

τ=0.5, unbounded budget, gain over max(random, trivial). Means over each side's seeds.

| graph/detector | general (n) | specialist (n) | Δ |
|---|---|---|---|
| celegans/eigenvector | -0.014 (2) | -0.277 (1) | +0.262 |
| celegans/infomap | +0.010 (2) | +0.061 (1) | -0.051 |
| email/infomap | +0.046 (2) | +0.000 (1) | +0.046 |
| football/eigenvector | +0.039 (1) | -- |  |
| football/infomap | +0.001 (2) | +0.017 (1) | -0.016 |
| polb/eigenvector | +0.140 (2) | +0.087 (1) | +0.053 |
| polb/infomap | +0.139 (2) | +0.123 (1) | +0.016 |
| polblogs/eigenvector | -0.087 (2) | -0.094 (1) | +0.008 |
| polblogs/infomap | +0.165 (2) | +0.280 (1) | -0.115 |
| vote/infomap | +0.050 (2) | +0.001 (8) | +0.050 |
| words/eigenvector | -0.009 (2) | -0.185 (1) | +0.176 |
| words/infomap | +0.183 (2) | -0.183 (1) | +0.367 |

**General:** mean gain +0.055, positive in 9 of 12 cells.
**Specialist:** mean gain -0.016, positive in 7 of 11 cells.

## Both unseen: general vs vote/Louvain specialists

| graph/detector | general (n) | vote specialists (n) | Δ |
|---|---|---|---|
| ca-grqc/infomap | +0.005 (2) | -0.012 (3) | +0.017 |
| email/infomap | +0.046 (2) | -0.040 (3) | +0.086 |
| p2p/infomap (val) | +0.010 (2) | -0.008 (3) | +0.017 |
| polblogs/eigenvector | -0.087 (2) | -0.065 (3) | -0.022 |
| polblogs/infomap | +0.165 (2) | +0.010 (3) | +0.155 |

**General** mean +0.028, positive in 4 of 5; **vote specialists** mean -0.023, positive in 1 of 5; general ahead in 4 of 5.
