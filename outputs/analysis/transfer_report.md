# Transfer report

τ=0.5 · β=none · metric **HE** · variants ['single'] · 344 evaluation cells

Every number is **lift over the destination cell's own floor** (the higher of restricted-random and trivial), never a raw score: a raw score measures the destination, not the transfer. *Italic* percentages are retention against the same policy in-domain.

### Detector transfer (in-domain dataset)

Lift over the destination floor (mean ± sd over seeds, n cells), and **retention** vs the same policy in-domain.

| trained ↓ / tested → | demon | greedy | louvain | slpa | walktrap |
|---|---|---|---|---|---|
| **demon** | **+0.119 ± 0.041<br>*100%*** | — | — | — | — |
| **greedy** ⚠ | -0.247 ± 0.032<br>*-220%* | **+0.112 ± 0.106<br>*100%*** | -0.048 ± 0.103<br>*-43%* | — | -0.005 ± 0.074<br>*-4%* |
| **louvain** ⚠ | — | +0.027 ± 0.047<br>*89%* | **+0.030 ± 0.074<br>*100%*** | — | +0.026 ± 0.053<br>*86%* |
| **slpa** ⚠ | — | — | — | **+0.002 ± 0.019<br>*100%*** | — |

> ⚠ **greedy, louvain, slpa**: the IN-DOMAIN lift is not 2 sd above zero, so the retention percentages on that row divide by noise and must not be read as transfer quality. The home cell is the problem, not the transfer — a stochastic detector with a high spurious-success rate raises the floors and compresses the range every method is measured in (see `experiments/diagnose.py`).

### Dataset transfer (in-domain detector)

Lift over the destination floor (mean ± sd over seeds, n cells), and **retention** vs the same policy in-domain.

| trained ↓ / tested → | ca-grqc | celegans | email | fb-75 | fb-ego | football | kar | lfr-mu0.1 | lfr-mu0.2 | lfr-mu0.3 | lfr-mu0.4 | lfr-mu0.5 | lfr-mu0.6 | lfr-mu0.7 | lfr-n100 | lfr-n1000 | lfr-n2000 | lfr-n250 | lfr-n500 | p2p | polb | polblogs | pow | vote | words |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **celegans** | — | **+0.072<br>*100%*** | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| **email** | — | — | **+0.001<br>*100%*** | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| **fb-75** | — | — | — | **-0.042** | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| **football** ⚠ | — | — | — | — | — | **+0.095 ± 0.075<br>*100%*** | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| **kar** | — | — | — | — | — | — | **+0.130 ± 0.034<br>*100%*** | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| **polb** ⚠ | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | **+0.223 ± 0.142<br>*100%*** | — | — | — | — |
| **polblogs** | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | **+0.242<br>*100%*** | — | — | — |
| **pow** | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | **+0.073 ± 0.020<br>*100%*** | — | — |
| **vote** ⚠ | +0.039 ± 0.025<br>*105%* | +0.010 ± 0.021<br>*26%* | -0.031 ± 0.043<br>*-83%* | +0.004<br>*10%* | +0.049<br>*134%* | -0.119 ± 0.089<br>*-324%* | -0.029 ± 0.087<br>*-79%* | -0.028 ± 0.062<br>*-77%* | -0.080 ± 0.089<br>*-219%* | -0.070 ± 0.076<br>*-191%* | -0.036 ± 0.054<br>*-98%* | -0.014 ± 0.026<br>*-38%* | -0.007 ± 0.012<br>*-19%* | -0.002 ± 0.016<br>*-6%* | -0.018 ± 0.079<br>*-49%* | -0.101 ± 0.093<br>*-275%* | -0.113 ± 0.103<br>*-307%* | -0.095 ± 0.097<br>*-258%* | -0.083 ± 0.080<br>*-226%* | -0.002 ± 0.003<br>*-7%* | -0.008 ± 0.041<br>*-22%* | +0.056 ± 0.055<br>*154%* | -0.003 ± 0.042<br>*-9%* | **+0.037 ± 0.030<br>*100%*** | -0.023 ± 0.037<br>*-61%* |
| **words** | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | **-0.013 ± 0.053** |

> ⚠ **football, polb, vote**: the IN-DOMAIN lift is not 2 sd above zero, so the retention percentages on that row divide by noise and must not be read as transfer quality. The home cell is the problem, not the transfer — a stochastic detector with a high spurious-success rate raises the floors and compresses the range every method is measured in (see `experiments/diagnose.py`).

### Generalist vs specialists (shared cells only)

Both sides are the MEAN over their own seeds. Comparing the mean of 2 generalist seeds against the BEST of 8 specialist seeds is not a comparison — the maximum of a larger sample is larger for free — so the best-specialist column is kept only as a reference and is never the basis of Δ.

| test cell | generalist (n) | specialists (n) | Δ mean | best specialist |
|---|---|---|---|---|
| ca-grqc/louvain τ=0.5 β=None | +0.036 ± 0.004 (2) | +0.026 ± 0.029 (11) | **+0.010** | +0.074 (vote-louvain-seed_3, transferred) |
| celegans/louvain τ=0.5 β=None ⚠ | +0.008 ± 0.023 (2) | +0.005 ± 0.040 (12) | **+0.003** | +0.072 (celegans-louvain-seed_0, in-domain) |
| email/louvain τ=0.5 β=None | -0.019 ± 0.003 (2) | -0.029 ± 0.045 (12) | **+0.010** | +0.021 (vote-greedy-seed_1, transferred) |
| fb-75/louvain τ=0.5 β=None | +0.016 ± 0.000 (1) | -0.013 ± 0.019 (4) | **+0.029** | +0.012 (vote-greedy-seed_2, transferred) |
| fb-ego/louvain τ=0.5 β=None | -0.002 ± 0.000 (1) | +0.049 ± 0.000 (1) | **-0.051** | +0.049 (vote-louvain-seed_0, transferred) |
| football/louvain τ=0.5 β=None ⚠ | +0.025 ± 0.007 (2) | -0.120 ± 0.095 (15) | **+0.145** | +0.026 (vote-greedy-seed_1, transferred) |
| kar/greedy τ=0.5 β=None | -0.089 ± 0.000 (1) | +0.050 ± 0.096 (6) | **-0.140** | +0.169 (kar-greedy-seed_0, in-domain) |
| p2p/louvain τ=0.5 β=None | -0.002 ± 0.007 (2) | -0.001 ± 0.003 (11) | **-0.000** | +0.004 (vote-greedy-seed_1, transferred) |
| polb/louvain τ=0.5 β=None ⚠ | +0.100 ± 0.007 (2) | +0.006 ± 0.046 (15) | **+0.094** | +0.116 (polb-louvain-seed_0, in-domain) |
| polblogs/louvain τ=0.5 β=None | +0.157 ± 0.021 (2) | +0.073 ± 0.072 (12) | **+0.084** | +0.242 (polblogs-louvain-seed_0, in-domain) |
| pow/greedy τ=0.5 β=None | +0.031 ± 0.000 (1) | +0.035 ± 0.047 (6) | **-0.004** | +0.086 (pow-greedy-seed_2, in-domain) |
| vote/louvain τ=0.5 β=None ⚠ | +0.019 ± 0.001 (2) | +0.014 ± 0.020 (11) | **+0.005** | +0.056 (vote-louvain-seed_0, in-domain) |
| words/greedy τ=0.5 β=None ⚠ | +0.010 ± 0.000 (1) | +0.004 ± 0.041 (3) | **+0.006** | +0.037 (words-greedy-seed_1, in-domain) |
| words/louvain τ=0.5 β=None ⚠ | +0.057 ± 0.014 (2) | -0.031 ± 0.040 (12) | **+0.088** | +0.010 (vote-greedy-seed_1, transferred) |

**Mean Δ over 14 shared cells: +0.020** (generalist wins 10/14).

**Restricted to the 6 cells the generalist saw NEITHER in training NOR in validation: mean Δ = -0.010** (wins 4/6) — `ca-grqc/louvain` +0.010, `email/louvain` +0.010, `fb-75/louvain` +0.029, `fb-ego/louvain` -0.051, `kar/greedy` -0.140, `polblogs/louvain` +0.084. This is the honest read of the generalist-vs-specialist question; the pooled mean above is not. Checkpoint selection maximises held-out SR over the VALIDATION pool, so those cells are not neutral ground either.

#### Neither family saw the destination

The strictest version of the question, and the one the thesis table reports: the cells above, with the specialists trained on the destination graph itself removed from the specialist column. Both sides now reach the destination by transfer.

| destination | generalist (n) | transferred specialists (n) | Δ mean |
|---|---|---|---|
| ca-grqc/louvain | +0.036 ± 0.004 (2) | +0.026 ± 0.029 (11) | **+0.010** |
| email/louvain | -0.019 ± 0.003 (2) | -0.032 ± 0.046 (11) | **+0.012** |
| fb-75/louvain | +0.016 ± 0.000 (1) | -0.003 ± 0.011 (3) | **+0.019** |
| fb-ego/louvain | -0.002 ± 0.000 (1) | +0.049 ± 0.000 (1) | **-0.051** |
| kar/greedy | -0.089 ± 0.000 (1) | -0.029 ± 0.071 (3) | **-0.060** |
| p2p/louvain | -0.002 ± 0.007 (2) | -0.001 ± 0.003 (11) | **-0.000** |
| polblogs/louvain | +0.157 ± 0.021 (2) | +0.058 ± 0.053 (11) | **+0.099** |
| pow/greedy | +0.031 ± 0.000 (1) | -0.003 ± 0.034 (3) | **+0.034** |

**Mean Δ over 8 doubly-neutral cells: +0.008** (generalist wins 5/8).

> ⚠ 6/14 of these cells are IN the generalist's own training pool, while the specialists reach them by transfer. On those rows Δ measures the cost of specialising, NOT the generalist's transfer: a pooled policy beating single-graph policies on the pool it was trained on is close to tautological. The transfer claim needs cells NEITHER was trained on — evaluate both on a graph outside `train_pool` and outside the specialist's own dataset.

