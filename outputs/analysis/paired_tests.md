# Paired tests, agent vs trivial (`analysis/paired_tests.py`)

τ = 0.5; SR at β = 1.0; HE and edits without a budget. Holm within each family.

## SR (β = 1.0)

| block | origin | seeds | n | agent | trivial | diff [95% CI] | agent only/trivial only | p | p Holm | test |
|---|---|---|---|---|---|---|---|---|---|---|
| kar/greedy | propio | 3 | 300 | 0.950 | 0.877 | +0.073 [+0.038, +0.111] | 30/24 | 0.0001 | 0.0016 | permutación de signos |
| words/greedy | propio | 8 | 300 | 0.994 | 0.980 | +0.014 [+0.001, +0.029] | 6/7 | 0.0576 | 0.5765 | permutación de signos |
| words/louvain | propio | 1 | 300 | 0.843 | 0.823 | +0.020 [-0.040, +0.077] | 43/37 | 0.5764 | 1.0000 | McNemar exacta |
| vote/greedy | propio | 8 | 300 | 0.867 | 0.840 | +0.027 [-0.003, +0.059] | 33/42 | 0.0932 | 0.8384 | permutación de signos |
| vote/louvain | propio | 8 | 300 | 0.681 | 0.694 | -0.013 [-0.038, +0.012] | 98/113 | 0.3344 | 1.0000 | permutación de signos |
| pow/greedy | propio | 6 | 300 | 0.928 | 0.747 | +0.181 [+0.141, +0.222] | 67/9 | 0.0000 | 0.0001 | permutación de signos |
| fb-75/greedy | transferido | 1 | 100 | 0.760 | 0.770 | -0.010 [-0.030, +0.000] | 0/1 | 1.0000 | 1.0000 | McNemar exacta |
| fb-75/louvain | propio | 1 | 100 | 0.450 | 0.500 | -0.050 [-0.170, +0.080] | 18/23 | 0.5327 | 1.0000 | McNemar exacta |
| polb/greedy | propio | 3 | 300 | 0.951 | 0.760 | +0.191 [+0.146, +0.238] | 72/7 | 0.0000 | 0.0001 | permutación de signos |
| polb/louvain | propio | 1 | 300 | 0.680 | 0.713 | -0.033 [-0.090, +0.023] | 34/44 | 0.3082 | 1.0000 | McNemar exacta |
| football/greedy | propio | 3 | 300 | 0.968 | 0.903 | +0.064 [+0.033, +0.098] | 25/12 | 0.0001 | 0.0017 | permutación de signos |
| football/louvain | propio | 1 | 300 | 0.933 | 0.930 | +0.003 [-0.033, +0.040] | 16/15 | 1.0000 | 1.0000 | McNemar exacta |
| celegans/louvain | propio | 1 | 300 | 0.713 | 0.690 | +0.023 [-0.047, +0.093] | 61/54 | 0.5760 | 1.0000 | McNemar exacta |
| email/louvain | propio | 1 | 300 | 0.763 | 0.730 | +0.033 [-0.023, +0.090] | 41/31 | 0.2888 | 1.0000 | McNemar exacta |
| polblogs/louvain | propio | 1 | 300 | 0.807 | 0.687 | +0.120 [+0.060, +0.183] | 65/29 | 0.0003 | 0.0029 | McNemar exacta |

## HE without a budget

| block | origin | seeds | n | agent | trivial | diff [95% CI] | agent only/trivial only | p | p Holm | test |
|---|---|---|---|---|---|---|---|---|---|---|
| kar/greedy | propio | 3 | 300 | 0.453 | 0.323 | +0.130 [+0.105, +0.155] | 142/29 | 0.0000 | 0.0001 | permutación de signos |
| words/greedy | propio | 8 | 300 | 0.660 | 0.640 | +0.020 [+0.008, +0.032] | 74/99 | 0.0012 | 0.0094 | permutación de signos |
| words/louvain | propio | 1 | 300 | 0.508 | 0.571 | -0.063 [-0.106, -0.020] | 42/75 | 0.0046 | 0.0321 | permutación de signos |
| vote/greedy | propio | 8 | 300 | 0.386 | 0.331 | +0.056 [+0.033, +0.079] | 109/88 | 0.0000 | 0.0002 | permutación de signos |
| vote/louvain | propio | 8 | 300 | 0.210 | 0.192 | +0.018 [+0.004, +0.032] | 120/82 | 0.0131 | 0.0657 | permutación de signos |
| pow/greedy | propio | 6 | 300 | 0.211 | 0.146 | +0.065 [+0.043, +0.088] | 81/40 | 0.0000 | 0.0001 | permutación de signos |
| fb-75/greedy | transferido | 1 | 100 | 0.412 | 0.409 | +0.004 [-0.004, +0.010] | 21/7 | 0.3705 | 0.8137 | permutación de signos |
| fb-75/louvain | propio | 1 | 100 | 0.412 | 0.454 | -0.042 [-0.115, +0.031] | 18/23 | 0.2712 | 0.8137 | permutación de signos |
| polb/greedy | propio | 3 | 300 | 0.561 | 0.217 | +0.344 [+0.312, +0.375] | 226/18 | 0.0000 | 0.0001 | permutación de signos |
| polb/louvain | propio | 1 | 300 | 0.324 | 0.208 | +0.116 [+0.081, +0.152] | 124/40 | 0.0000 | 0.0001 | permutación de signos |
| football/greedy | propio | 3 | 300 | 0.660 | 0.497 | +0.163 [+0.135, +0.193] | 172/47 | 0.0000 | 0.0001 | permutación de signos |
| football/louvain | propio | 1 | 300 | 0.366 | 0.383 | -0.018 [-0.042, +0.006] | 51/69 | 0.1459 | 0.5837 | permutación de signos |
| celegans/louvain | propio | 1 | 300 | 0.369 | 0.297 | +0.072 [+0.022, +0.122] | 112/68 | 0.0053 | 0.0321 | permutación de signos |
| email/louvain | propio | 1 | 300 | 0.237 | 0.237 | +0.001 [-0.039, +0.040] | 64/68 | 0.9732 | 0.9732 | permutación de signos |
| polblogs/louvain | propio | 1 | 300 | 0.384 | 0.107 | +0.278 [+0.237, +0.317] | 181/50 | 0.0000 | 0.0001 | permutación de signos |

## Trivial vs previous methods (SR)

| block | origin | method | n | trivial | method | diff [95% CI] | trivial only/method only | p | p Holm | test |
|---|---|---|---|---|---|---|---|---|---|---|
| kar/greedy | propio | external-drl-agent | 300 | 0.877 | 0.590 | +0.287 [+0.230, +0.343] | 92/6 | 0.0000 | 0.0000 | McNemar exacta |
| kar/greedy | propio | external-nabla-cmh | 300 | 0.877 | 0.777 | +0.100 [+0.040, +0.160] | 60/30 | 0.0021 | 0.0103 | McNemar exacta |
| kar/greedy | propio | external-nabla-cmh-proj | 300 | 0.877 | 0.777 | +0.100 [+0.040, +0.163] | 60/30 | 0.0021 | 0.0103 | McNemar exacta |
| words/greedy | propio | external-drl-agent | 300 | 0.980 | 0.810 | +0.170 [+0.127, +0.217] | 53/2 | 0.0000 | 0.0000 | McNemar exacta |
| words/greedy | propio | external-nabla-cmh | 300 | 0.980 | 1.000 | -0.020 [-0.037, -0.007] | 0/6 | 0.0312 | 0.0938 | McNemar exacta |
| words/greedy | propio | external-nabla-cmh-proj | 300 | 0.980 | 0.840 | +0.140 [+0.100, +0.180] | 42/0 | 0.0000 | 0.0000 | McNemar exacta |
| vote/greedy | propio | external-drl-agent | 300 | 0.840 | 0.677 | +0.163 [+0.120, +0.210] | 53/4 | 0.0000 | 0.0000 | McNemar exacta |
| vote/greedy | propio | external-nabla-cmh | 300 | 0.840 | 0.817 | +0.023 [-0.010, +0.057] | 16/9 | 0.2295 | 0.4590 | McNemar exacta |
| vote/greedy | propio | external-nabla-cmh-proj | 300 | 0.840 | 0.730 | +0.110 [+0.067, +0.153] | 39/6 | 0.0000 | 0.0000 | McNemar exacta |
| pow/greedy | propio | external-drl-agent | 300 | 0.747 | 0.410 | +0.337 [+0.273, +0.397] | 112/11 | 0.0000 | 0.0000 | McNemar exacta |
| pow/greedy | propio | external-nabla-cmh | 300 | 0.747 | 0.763 | -0.017 [-0.063, +0.030] | 22/27 | 0.5682 | 0.5682 | McNemar exacta |
| pow/greedy | propio | external-nabla-cmh-proj | 300 | 0.747 | 0.563 | +0.183 [+0.123, +0.243] | 74/19 | 0.0000 | 0.0000 | McNemar exacta |

## Edits without a budget (nodes both hide in every seed)

| cell | seeds | n | agent | trivial | cheaper/equal/dearer | p Wilcoxon | p Holm |
|---|---|---|---|---|---|---|---|
| celegans/louvain | 1 | 294 | 3.28 | 3.83 | 104/116/74 | 4.67e-05 | 2.80e-04 |
| email/louvain | 1 | 400 | 11.00 | 11.35 | 153/152/95 | 2.79e-03 | 1.40e-02 |
| football/greedy | 3 | 104 | 3.42 | 4.81 | 59/27/18 | 5.01e-09 | 3.51e-08 |
| football/louvain | 1 | 114 | 6.33 | 6.44 | 21/80/13 | 1.11e-01 | 2.22e-01 |
| polb/greedy | 3 | 105 | 3.21 | 6.90 | 85/14/6 | 1.12e-15 | 1.01e-14 |
| polb/louvain | 1 | 105 | 3.98 | 6.30 | 71/25/9 | 6.50e-11 | 5.20e-10 |
| polblogs/louvain | 1 | 396 | 8.35 | 21.68 | 324/61/11 | 2.81e-53 | 2.81e-52 |
| vote/greedy | 8 | 345 | 2.46 | 3.06 | 116/98/131 | 9.34e-03 | 3.73e-02 |
| vote/louvain | 8 | 341 | 2.86 | 3.16 | 147/56/138 | 1.34e-02 | 4.02e-02 |
| words/louvain | 1 | 111 | 1.26 | 1.35 | 22/76/13 | 2.17e-01 | 2.22e-01 |
