# Fixed-step versus success-first reward

The archived model uses `−0.05` per unsuccessful step and cap 200. The production rerun uses `−1/H(u)` and cap 400. Rows below are paired by dataset, detector, seed and run tag. The separate controlled screen holds cap 800 fixed and therefore isolates the reward.

## Full-grid paired rerun

Matched headline-policy runs: **22**. Mean ΔHE (normalized − fixed): **-0.002** (paired bootstrap 95% CI [-0.015, +0.010]); median +0.004; 15/22 positive; Wilcoxon p=0.5661.
Headline = free action order, same architecture on both sides (gated-dual: the only one the archived grid has). Remove-first pairs are listed below but not pooled.

| headline cell | n | mean ΔHE | positive |
|---|---:|---:|---:|
| football/greedy | 3 | -0.029 | 1/3 |
| polb/greedy | 3 | -0.012 | 1/3 |
| vote/greedy | 8 | -0.001 | 5/8 |
| vote/louvain | 8 | +0.012 | 8/8 |

As a robustness view, all **44** matched main-grid runs (including single and remove-first controls) have mean ΔHE **-0.002**; 23/44 are positive.

| run | variant | fixed HE | normalized HE | ΔHE | Δcoverage | Δmean cost |
|---|---|---:|---:|---:|---:|---:|
| `football/greedy/seed_0_gated` | free | 0.590 | 0.625 | +0.035 | +0.000 | -0.39 |
| `football/greedy/seed_0_remfirst` | remove-first | 0.528 | 0.525 | -0.004 | +0.000 | -0.52 |
| `football/greedy/seed_1_gated` | free | 0.645 | 0.618 | -0.027 | +0.000 | +0.26 |
| `football/greedy/seed_1_remfirst` | remove-first | 0.569 | 0.559 | -0.010 | +0.000 | +0.09 |
| `football/greedy/seed_2_gated` | free | 0.671 | 0.576 | -0.095 | +0.000 | +0.96 |
| `football/greedy/seed_2_remfirst` | remove-first | 0.553 | 0.545 | -0.008 | +0.000 | +0.09 |
| `polb/greedy/seed_0_gated` | free | 0.567 | 0.567 | +0.001 | +0.000 | -0.10 |
| `polb/greedy/seed_0_remfirst` | remove-first | 0.244 | 0.257 | +0.013 | +0.000 | -0.19 |
| `polb/greedy/seed_1_gated` | free | 0.537 | 0.520 | -0.017 | +0.000 | +0.05 |
| `polb/greedy/seed_1_remfirst` | remove-first | 0.212 | 0.206 | -0.006 | +0.000 | +0.14 |
| `polb/greedy/seed_2_gated` | free | 0.603 | 0.583 | -0.020 | +0.000 | +0.29 |
| `polb/greedy/seed_2_remfirst` | remove-first | 0.270 | 0.253 | -0.018 | +0.000 | +0.24 |
| `vote/greedy/seed_0_gated` | free | 0.390 | 0.398 | +0.008 | +0.000 | -0.07 |
| `vote/greedy/seed_0_remfirst` | remove-first | 0.357 | 0.357 | +0.001 | +0.000 | -0.06 |
| `vote/greedy/seed_1_gated` | free | 0.349 | 0.346 | -0.003 | +0.000 | +0.24 |
| `vote/greedy/seed_1_remfirst` | remove-first | 0.309 | 0.298 | -0.011 | +0.000 | +0.11 |
| `vote/greedy/seed_2_gated` | free | 0.392 | 0.395 | +0.003 | +0.000 | -0.04 |
| `vote/greedy/seed_2_remfirst` | remove-first | 0.353 | 0.351 | -0.002 | +0.000 | +0.07 |
| `vote/greedy/seed_3_gated` | free | 0.361 | 0.375 | +0.014 | +0.006 | -0.20 |
| `vote/greedy/seed_3_remfirst` | remove-first | 0.318 | 0.318 | -0.000 | +0.000 | +0.02 |
| `vote/greedy/seed_4_gated` | free | 0.401 | 0.430 | +0.029 | +0.000 | -0.08 |
| `vote/greedy/seed_4_remfirst` | remove-first | 0.401 | 0.397 | -0.004 | +0.000 | +0.01 |
| `vote/greedy/seed_5_gated` | free | 0.380 | 0.349 | -0.031 | +0.000 | +0.24 |
| `vote/greedy/seed_5_remfirst` | remove-first | 0.332 | 0.331 | -0.001 | +0.000 | +0.04 |
| `vote/greedy/seed_6_gated` | free | 0.442 | 0.380 | -0.062 | +0.000 | +0.32 |
| `vote/greedy/seed_6_remfirst` | remove-first | 0.377 | 0.385 | +0.007 | +0.000 | -0.20 |
| `vote/greedy/seed_7_gated` | free | 0.363 | 0.395 | +0.032 | +0.000 | +0.03 |
| `vote/greedy/seed_7_remfirst` | remove-first | 0.360 | 0.366 | +0.006 | +0.000 | -0.08 |
| `vote/louvain/seed_0_gated` | free | 0.352 | 0.382 | +0.030 | +0.000 | +0.15 |
| `vote/louvain/seed_0_remfirst` | remove-first | 0.355 | 0.353 | -0.002 | +0.000 | +0.25 |
| `vote/louvain/seed_1_gated` | free | 0.328 | 0.345 | +0.017 | +0.000 | -0.04 |
| `vote/louvain/seed_1_remfirst` | remove-first | 0.329 | 0.330 | +0.001 | +0.000 | -0.15 |
| `vote/louvain/seed_2_gated` | free | 0.336 | 0.339 | +0.002 | +0.000 | -0.17 |
| `vote/louvain/seed_2_remfirst` | remove-first | 0.329 | 0.327 | -0.002 | +0.000 | +0.04 |
| `vote/louvain/seed_3_gated` | free | 0.293 | 0.310 | +0.017 | +0.000 | -0.03 |
| `vote/louvain/seed_3_remfirst` | remove-first | 0.306 | 0.285 | -0.021 | +0.000 | +0.27 |
| `vote/louvain/seed_4_gated` | free | 0.414 | 0.418 | +0.003 | +0.000 | +0.04 |
| `vote/louvain/seed_4_remfirst` | remove-first | 0.409 | 0.424 | +0.015 | +0.000 | -0.16 |
| `vote/louvain/seed_5_gated` | free | 0.359 | 0.365 | +0.007 | +0.000 | -0.08 |
| `vote/louvain/seed_5_remfirst` | remove-first | 0.350 | 0.352 | +0.001 | -0.006 | -0.05 |
| `vote/louvain/seed_6_gated` | free | 0.410 | 0.414 | +0.004 | +0.000 | -0.04 |
| `vote/louvain/seed_6_remfirst` | remove-first | 0.406 | 0.413 | +0.006 | +0.000 | -0.21 |
| `vote/louvain/seed_7_gated` | free | 0.340 | 0.353 | +0.013 | +0.000 | -0.30 |
| `vote/louvain/seed_7_remfirst` | remove-first | 0.355 | 0.342 | -0.013 | +0.000 | +0.01 |

## Controlled hard-cell screen

Both variants used `polblogs`/FastGreedy, cap 800, 1,200 episodes and identical validation nodes within each seed.

| seed | fixed HE | normalized HE | ΔHE | fixed coverage | normalized coverage |
|---:|---:|---:|---:|---:|---:|
| 70 | 0.354 | 0.564 | +0.211 | 0.700 | 1.000 |
| 71 | 0.382 | 0.541 | +0.159 | 0.863 | 1.000 |

Mean controlled ΔHE: **+0.185**.

## Interpretation guard

The controlled screen identifies a reward effect. The complete rerun estimates whether it generalizes across the thesis grid, but its old/new difference also includes the cap increase. Do not attribute a hub-cell difference solely to reward without consulting the cap audit.
