# Global statistics vs the trivial's HE

τ=0.5, unbounded budget. Spearman ρ (p).

## real graphs (21 cells)

| statistic | ρ vs trivial HE | ρ vs agent gain |
|---|---|---|
| mixing | +0.85 (1.0e-06) | -0.70 (3.7e-04) |
| Q | -0.54 (1.2e-02) | +0.16 (4.9e-01) |
| meandeg | +0.05 (8.3e-01) | -0.30 (1.9e-01) |
| logN | -0.09 (6.9e-01) | -0.22 (3.3e-01) |

## LFR (24 cells)

| statistic | ρ vs trivial HE | ρ vs agent gain |
|---|---|---|
| mixing | +0.74 (3.8e-05) | +0.05 (8.0e-01) |
| Q | -0.84 (2.5e-07) | -0.42 (3.9e-02) |
| meandeg | +0.70 (1.3e-04) | +0.28 (1.8e-01) |
| logN | +0.14 (5.3e-01) | -0.15 (4.8e-01) |

## Cells

| cell | mixing | Q | trivial HE | gain |
|---|---|---|---|---|
| pow/greedy | 0.023 | 0.933 | 0.146 | +0.034 |
| fb-ego/louvain | 0.041 | 0.835 | 0.055 | +0.024 |
| polblogs/louvain | 0.069 | 0.427 | 0.089 | +0.096 |
| ca-grqc/louvain | 0.080 | 0.847 | 0.177 | +0.027 |
| polb/greedy | 0.091 | 0.502 | 0.217 | +0.223 |
| polb/walktrap | 0.094 | 0.507 | 0.278 | +0.107 |
| polb/louvain | 0.097 | 0.527 | 0.225 | +0.017 |
| vote/greedy | 0.123 | 0.521 | 0.331 | +0.039 |
| vote/louvain | 0.133 | 0.578 | 0.192 | +0.017 |
| lfr-mu0.1/louvain | 0.152 | 0.747 | 0.212 | -0.053 |
| lfr-mu0.1/greedy | 0.157 | 0.742 | 0.242 | +0.038 |
| vote/walktrap | 0.169 | 0.561 | 0.334 | +0.004 |
| kar/greedy | 0.194 | 0.381 | 0.323 | +0.031 |
| fb-75/greedy | 0.218 | 0.380 | 0.409 | +0.004 |
| football/greedy | 0.269 | 0.550 | 0.497 | +0.080 |
| email/louvain | 0.286 | 0.410 | 0.225 | -0.027 |
| lfr-mu0.2/greedy | 0.292 | 0.553 | 0.568 | -0.007 |
| football/louvain | 0.293 | 0.605 | 0.322 | -0.103 |
| football/walktrap | 0.296 | 0.603 | 0.374 | -0.078 |
| lfr-mu0.2/louvain | 0.298 | 0.616 | 0.346 | -0.108 |
| celegans/louvain | 0.311 | 0.388 | 0.323 | +0.005 |
| p2p/louvain | 0.321 | 0.466 | 0.548 | -0.001 |
| fb-75/louvain | 0.334 | 0.423 | 0.361 | -0.007 |
| lfr-n100/louvain | 0.357 | 0.345 | 0.424 | +0.003 |
| lfr-mu0.3/greedy | 0.365 | 0.431 | 0.620 | +0.001 |
| lfr-n500/greedy | 0.365 | 0.431 | 0.620 | +0.001 |
| lfr-n1000/greedy | 0.377 | 0.479 | 0.786 | -0.025 |
| lfr-n1000/louvain | 0.387 | 0.559 | 0.419 | -0.129 |
| lfr-n250/louvain | 0.391 | 0.460 | 0.421 | -0.104 |
| lfr-mu0.3/louvain | 0.394 | 0.503 | 0.425 | -0.097 |
| lfr-n500/louvain | 0.394 | 0.503 | 0.422 | -0.114 |
| lfr-n100/greedy | 0.398 | 0.341 | 0.613 | -0.075 |
| lfr-n2000/greedy | 0.399 | 0.492 | 0.809 | -0.018 |
| lfr-n2000/louvain | 0.402 | 0.573 | 0.443 | -0.148 |
| lfr-n250/greedy | 0.405 | 0.428 | 0.555 | -0.070 |
| words/louvain | 0.421 | 0.285 | 0.542 | -0.018 |
| words/greedy | 0.426 | 0.293 | 0.640 | +0.006 |
| lfr-mu0.4/greedy | 0.488 | 0.316 | 0.816 | -0.026 |
| lfr-mu0.5/greedy | 0.507 | 0.286 | 0.826 | -0.021 |
| lfr-mu0.7/greedy | 0.508 | 0.269 | 0.859 | -0.014 |
| lfr-mu0.6/greedy | 0.530 | 0.270 | 0.852 | -0.003 |
| lfr-mu0.4/louvain | 0.531 | 0.368 | 0.584 | -0.040 |
| lfr-mu0.5/louvain | 0.532 | 0.319 | 0.759 | -0.011 |
| lfr-mu0.6/louvain | 0.566 | 0.281 | 0.858 | -0.007 |
| lfr-mu0.7/louvain | 0.568 | 0.276 | 0.867 | +0.004 |
