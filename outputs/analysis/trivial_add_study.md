# Trivial-Remove vs. Trivial-Add Baselines (`Trivial-Add-Rand`, `Trivial-Add-Deg`, `Trivial-Add-HubComm`)

Testing the Sapienza suggestion: what happens if a non-learning baseline **ONLY ADDS** external edges
(randomly, to global hubs, or concentrated into the single closest external community `C_j`) instead of
cutting internal ties (`Trivial-Remove`)?

## `kar` / `greedy` ($eta=1$ budget = 4 edits, n = 34)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.912 | **0.184** | 1.000 | 0.336 | 0.191 | **0.121** | 2.62 |
| `Trivial-Add-Rand` (Add random) | 0.588 | **0.588** | 0.853 | 0.248 | 1.000 | **0.248** | 4.68 |
| `Trivial-Add-Deg` (Add global hubs) | 0.676 | **0.676** | 0.824 | 0.226 | 1.000 | **0.226** | 4.71 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.647 | **0.647** | 0.824 | 0.268 | 1.000 | **0.268** | 4.32 |
| `Random-Mix` (Valid ADD+REM) | 0.559 | **0.504** | 0.941 | 0.247 | 0.820 | **0.227** | 4.65 |

## `kar` / `louvain` ($eta=1$ budget = 4 edits, n = 34)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.882 | **0.146** | 0.971 | 0.289 | 0.151 | **0.104** | 2.71 |
| `Trivial-Add-Rand` (Add random) | 0.647 | **0.647** | 0.853 | 0.203 | 1.000 | **0.203** | 4.68 |
| `Trivial-Add-Deg` (Add global hubs) | 0.618 | **0.618** | 0.882 | 0.137 | 1.000 | **0.137** | 5.26 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.882 | **0.882** | 0.941 | 0.249 | 1.000 | **0.249** | 3.38 |
| `Random-Mix` (Valid ADD+REM) | 0.676 | **0.585** | 0.941 | 0.236 | 0.857 | **0.204** | 4.09 |

## `kar` / `walktrap` ($eta=1$ budget = 4 edits, n = 34)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.882 | **0.113** | 0.971 | 0.355 | 0.116 | **0.084** | 2.38 |
| `Trivial-Add-Rand` (Add random) | 0.676 | **0.676** | 1.000 | 0.244 | 1.000 | **0.244** | 4.24 |
| `Trivial-Add-Deg` (Add global hubs) | 0.853 | **0.853** | 1.000 | 0.267 | 1.000 | **0.267** | 3.79 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.559 | **0.559** | 0.971 | 0.299 | 1.000 | **0.299** | 4.41 |
| `Random-Mix` (Valid ADD+REM) | 0.765 | **0.725** | 0.941 | 0.253 | 0.877 | **0.244** | 4.09 |

## `kar` / `infomap` ($eta=1$ budget = 4 edits, n = 34)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.824 | **0.125** | 1.000 | 0.244 | 0.141 | **0.098** | 3.06 |
| `Trivial-Add-Rand` (Add random) | 0.706 | **0.706** | 0.941 | 0.196 | 1.000 | **0.196** | 4.56 |
| `Trivial-Add-Deg` (Add global hubs) | 0.706 | **0.706** | 0.971 | 0.226 | 1.000 | **0.226** | 4.38 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.853 | **0.853** | 0.941 | 0.272 | 1.000 | **0.272** | 4.03 |
| `Random-Mix` (Valid ADD+REM) | 0.676 | **0.565** | 1.000 | 0.244 | 0.820 | **0.211** | 4.15 |

## `kar` / `label_propagation` ($eta=1$ budget = 4 edits, n = 34)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.824 | **0.185** | 1.000 | 0.275 | 0.210 | **0.144** | 2.82 |
| `Trivial-Add-Rand` (Add random) | 0.618 | **0.618** | 0.912 | 0.170 | 1.000 | **0.170** | 4.56 |
| `Trivial-Add-Deg` (Add global hubs) | 0.765 | **0.765** | 0.912 | 0.207 | 1.000 | **0.207** | 4.32 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.765 | **0.765** | 0.912 | 0.207 | 1.000 | **0.207** | 4.32 |
| `Random-Mix` (Valid ADD+REM) | 0.765 | **0.649** | 1.000 | 0.214 | 0.791 | **0.171** | 3.97 |

## `words` / `greedy` ($eta=1$ budget = 7 edits, n = 80)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 1.000 | **0.408** | 1.000 | 0.632 | 0.408 | **0.327** | 1.76 |
| `Trivial-Add-Rand` (Add random) | 0.912 | **0.912** | 1.000 | 0.493 | 1.000 | **0.493** | 3.16 |
| `Trivial-Add-Deg` (Add global hubs) | 0.875 | **0.875** | 1.000 | 0.434 | 1.000 | **0.434** | 4.05 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.975 | **0.975** | 1.000 | 0.552 | 1.000 | **0.552** | 2.42 |
| `Random-Mix` (Valid ADD+REM) | 0.900 | **0.871** | 1.000 | 0.478 | 0.960 | **0.467** | 3.25 |

## `words` / `louvain` ($eta=1$ budget = 7 edits, n = 80)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 1.000 | **0.488** | 1.000 | 0.672 | 0.488 | **0.394** | 1.49 |
| `Trivial-Add-Rand` (Add random) | 1.000 | **1.000** | 1.000 | 0.623 | 1.000 | **0.623** | 1.79 |
| `Trivial-Add-Deg` (Add global hubs) | 1.000 | **1.000** | 1.000 | 0.614 | 1.000 | **0.614** | 1.88 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 1.000 | **1.000** | 1.000 | 0.614 | 1.000 | **0.614** | 1.76 |
| `Random-Mix` (Valid ADD+REM) | 1.000 | **0.978** | 1.000 | 0.624 | 0.978 | **0.615** | 1.80 |

## `words` / `walktrap` ($eta=1$ budget = 7 edits, n = 80)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.950 | **0.387** | 0.988 | 0.698 | 0.398 | **0.314** | 1.96 |
| `Trivial-Add-Rand` (Add random) | 0.850 | **0.850** | 0.988 | 0.495 | 1.000 | **0.495** | 3.76 |
| `Trivial-Add-Deg` (Add global hubs) | 0.863 | **0.863** | 0.988 | 0.509 | 1.000 | **0.509** | 3.70 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.912 | **0.912** | 0.988 | 0.533 | 1.000 | **0.533** | 3.23 |
| `Random-Mix` (Valid ADD+REM) | 0.912 | **0.866** | 1.000 | 0.565 | 0.942 | **0.548** | 3.00 |

## `words` / `infomap` ($eta=1$ budget = 7 edits, n = 80)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.738 | **0.229** | 0.925 | 0.285 | 0.274 | **0.157** | 5.40 |
| `Trivial-Add-Rand` (Add random) | 0.700 | **0.700** | 0.700 | 0.395 | 1.000 | **0.395** | 1.95 |
| `Trivial-Add-Deg` (Add global hubs) | 0.713 | **0.713** | 0.713 | 0.398 | 1.000 | **0.398** | 1.96 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.713 | **0.713** | 0.713 | 0.398 | 1.000 | **0.398** | 1.96 |
| `Random-Mix` (Valid ADD+REM) | 0.825 | **0.585** | 1.000 | 0.397 | 0.645 | **0.300** | 5.03 |

## `words` / `label_propagation` ($eta=1$ budget = 7 edits, n = 80)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.625 | **0.019** | 1.000 | 0.024 | 0.024 | **0.006** | 7.92 |
| `Trivial-Add-Rand` (Add random) | 0.000 | **0.000** | 0.000 | 0.000 | 1.000 | **0.000** | 0.00 |
| `Trivial-Add-Deg` (Add global hubs) | 0.000 | **0.000** | 0.000 | 0.000 | 1.000 | **0.000** | 0.00 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.000 | **0.000** | 0.000 | 0.000 | 1.000 | **0.000** | 0.00 |
| `Random-Mix` (Valid ADD+REM) | 0.625 | **0.004** | 1.000 | 0.005 | 0.005 | **0.001** | 8.09 |

## `polb` / `greedy` ($eta=1$ budget = 8 edits, n = 80)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.812 | **0.126** | 1.000 | 0.199 | 0.132 | **0.079** | 6.41 |
| `Trivial-Add-Rand` (Add random) | 0.588 | **0.588** | 0.850 | 0.130 | 1.000 | **0.130** | 9.09 |
| `Trivial-Add-Deg` (Add global hubs) | 0.662 | **0.662** | 0.887 | 0.124 | 1.000 | **0.124** | 8.72 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.650 | **0.650** | 0.950 | 0.201 | 1.000 | **0.201** | 7.19 |
| `Random-Mix` (Valid ADD+REM) | 0.625 | **0.574** | 0.900 | 0.171 | 0.883 | **0.159** | 8.22 |

## `polb` / `louvain` ($eta=1$ budget = 8 edits, n = 80)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.850 | **0.203** | 1.000 | 0.305 | 0.220 | **0.145** | 5.33 |
| `Trivial-Add-Rand` (Add random) | 0.625 | **0.625** | 0.900 | 0.217 | 1.000 | **0.217** | 8.29 |
| `Trivial-Add-Deg` (Add global hubs) | 0.637 | **0.637** | 0.850 | 0.196 | 1.000 | **0.196** | 8.74 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.875 | **0.875** | 1.000 | 0.378 | 1.000 | **0.378** | 4.90 |
| `Random-Mix` (Valid ADD+REM) | 0.662 | **0.613** | 0.900 | 0.228 | 0.889 | **0.215** | 7.72 |

## `polb` / `walktrap` ($eta=1$ budget = 8 edits, n = 80)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.800 | **0.195** | 1.000 | 0.278 | 0.207 | **0.118** | 5.81 |
| `Trivial-Add-Rand` (Add random) | 0.588 | **0.588** | 0.912 | 0.104 | 1.000 | **0.104** | 9.60 |
| `Trivial-Add-Deg` (Add global hubs) | 0.637 | **0.637** | 0.938 | 0.097 | 1.000 | **0.097** | 8.90 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.838 | **0.838** | 1.000 | 0.320 | 1.000 | **0.320** | 5.71 |
| `Random-Mix` (Valid ADD+REM) | 0.588 | **0.530** | 0.975 | 0.124 | 0.865 | **0.116** | 9.15 |

## `polb` / `infomap` ($eta=1$ budget = 8 edits, n = 80)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.812 | **0.169** | 1.000 | 0.259 | 0.186 | **0.116** | 5.89 |
| `Trivial-Add-Rand` (Add random) | 0.650 | **0.650** | 0.912 | 0.165 | 1.000 | **0.165** | 8.35 |
| `Trivial-Add-Deg` (Add global hubs) | 0.625 | **0.625** | 0.912 | 0.174 | 1.000 | **0.174** | 8.20 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.812 | **0.812** | 1.000 | 0.315 | 1.000 | **0.315** | 5.99 |
| `Random-Mix` (Valid ADD+REM) | 0.650 | **0.599** | 0.938 | 0.180 | 0.882 | **0.166** | 7.81 |

## `polb` / `label_propagation` ($eta=1$ budget = 8 edits, n = 80)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.787 | **0.128** | 1.000 | 0.170 | 0.128 | **0.091** | 6.69 |
| `Trivial-Add-Rand` (Add random) | 0.637 | **0.637** | 1.000 | 0.155 | 1.000 | **0.155** | 8.00 |
| `Trivial-Add-Deg` (Add global hubs) | 0.787 | **0.787** | 1.000 | 0.175 | 1.000 | **0.175** | 6.83 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.713 | **0.713** | 0.988 | 0.175 | 1.000 | **0.175** | 7.67 |
| `Random-Mix` (Valid ADD+REM) | 0.662 | **0.616** | 1.000 | 0.164 | 0.894 | **0.156** | 7.94 |

## `football` / `greedy` ($eta=1$ budget = 10 edits, n = 80)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.963 | **0.381** | 0.963 | 0.534 | 0.381 | **0.291** | 4.83 |
| `Trivial-Add-Rand` (Add random) | 0.525 | **0.525** | 0.738 | 0.326 | 1.000 | **0.326** | 11.35 |
| `Trivial-Add-Deg` (Add global hubs) | 0.400 | **0.400** | 0.713 | 0.275 | 1.000 | **0.275** | 11.62 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.613 | **0.613** | 0.688 | 0.453 | 1.000 | **0.453** | 9.32 |
| `Random-Mix` (Valid ADD+REM) | 0.512 | **0.490** | 0.775 | 0.330 | 0.894 | **0.317** | 10.81 |

## `football` / `louvain` ($eta=1$ budget = 10 edits, n = 80)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 1.000 | **0.177** | 1.000 | 0.407 | 0.177 | **0.097** | 6.34 |
| `Trivial-Add-Rand` (Add random) | 0.163 | **0.163** | 0.263 | 0.081 | 1.000 | **0.081** | 18.44 |
| `Trivial-Add-Deg` (Add global hubs) | 0.150 | **0.150** | 0.275 | 0.066 | 1.000 | **0.066** | 18.66 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.613 | **0.613** | 0.938 | 0.264 | 1.000 | **0.264** | 10.16 |
| `Random-Mix` (Valid ADD+REM) | 0.150 | **0.139** | 0.312 | 0.068 | 0.792 | **0.067** | 18.49 |

## `football` / `walktrap` ($eta=1$ budget = 10 edits, n = 80)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.975 | **0.131** | 0.975 | 0.373 | 0.131 | **0.066** | 6.61 |
| `Trivial-Add-Rand` (Add random) | 0.138 | **0.138** | 0.575 | 0.033 | 1.000 | **0.033** | 16.89 |
| `Trivial-Add-Deg` (Add global hubs) | 0.025 | **0.025** | 0.438 | 0.006 | 1.000 | **0.006** | 19.41 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.487 | **0.487** | 0.575 | 0.182 | 1.000 | **0.182** | 13.76 |
| `Random-Mix` (Valid ADD+REM) | 0.175 | **0.153** | 0.688 | 0.054 | 0.820 | **0.049** | 15.51 |

## `football` / `infomap` ($eta=1$ budget = 10 edits, n = 80)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 1.000 | **0.157** | 1.000 | 0.402 | 0.157 | **0.081** | 6.39 |
| `Trivial-Add-Rand` (Add random) | 0.037 | **0.037** | 0.100 | 0.029 | 1.000 | **0.029** | 20.45 |
| `Trivial-Add-Deg` (Add global hubs) | 0.062 | **0.062** | 0.100 | 0.040 | 1.000 | **0.040** | 20.18 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.900 | **0.900** | 1.000 | 0.330 | 1.000 | **0.330** | 7.38 |
| `Random-Mix` (Valid ADD+REM) | 0.062 | **0.056** | 0.287 | 0.032 | 0.779 | **0.032** | 20.01 |

## `football` / `label_propagation` ($eta=1$ budget = 10 edits, n = 80)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 1.000 | **0.266** | 1.000 | 0.467 | 0.266 | **0.173** | 5.69 |
| `Trivial-Add-Rand` (Add random) | 0.338 | **0.338** | 0.675 | 0.202 | 1.000 | **0.202** | 13.81 |
| `Trivial-Add-Deg` (Add global hubs) | 0.325 | **0.325** | 0.825 | 0.180 | 1.000 | **0.180** | 13.66 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.988 | **0.988** | 1.000 | 0.455 | 1.000 | **0.455** | 5.90 |
| `Random-Mix` (Valid ADD+REM) | 0.325 | **0.298** | 0.787 | 0.171 | 0.846 | **0.162** | 14.11 |

## `vote` / `greedy` ($eta=1$ budget = 6 edits, n = 80)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.838 | **0.205** | 0.988 | 0.295 | 0.235 | **0.159** | 3.73 |
| `Trivial-Add-Rand` (Add random) | 0.713 | **0.713** | 0.887 | 0.215 | 1.000 | **0.215** | 7.09 |
| `Trivial-Add-Deg` (Add global hubs) | 0.875 | **0.875** | 0.925 | 0.208 | 1.000 | **0.208** | 6.39 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.875 | **0.875** | 0.950 | 0.280 | 1.000 | **0.280** | 5.35 |
| `Random-Mix` (Valid ADD+REM) | 0.738 | **0.738** | 0.875 | 0.213 | 0.997 | **0.213** | 6.78 |

## `vote` / `louvain` ($eta=1$ budget = 6 edits, n = 80)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.863 | **0.220** | 0.925 | 0.293 | 0.236 | **0.169** | 2.92 |
| `Trivial-Add-Rand` (Add random) | 0.775 | **0.775** | 0.950 | 0.247 | 1.000 | **0.247** | 5.59 |
| `Trivial-Add-Deg` (Add global hubs) | 0.825 | **0.825** | 0.975 | 0.230 | 1.000 | **0.230** | 5.86 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.775 | **0.775** | 0.912 | 0.278 | 1.000 | **0.278** | 4.29 |
| `Random-Mix` (Valid ADD+REM) | 0.725 | **0.725** | 0.963 | 0.234 | 0.996 | **0.234** | 5.88 |

## `vote` / `walktrap` ($eta=1$ budget = 6 edits, n = 80)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.838 | **0.155** | 0.963 | 0.300 | 0.172 | **0.122** | 3.94 |
| `Trivial-Add-Rand` (Add random) | 0.762 | **0.762** | 0.938 | 0.209 | 1.000 | **0.209** | 6.28 |
| `Trivial-Add-Deg` (Add global hubs) | 0.750 | **0.750** | 0.988 | 0.178 | 1.000 | **0.178** | 6.29 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.812 | **0.812** | 1.000 | 0.253 | 1.000 | **0.253** | 4.74 |
| `Random-Mix` (Valid ADD+REM) | 0.725 | **0.719** | 0.925 | 0.158 | 0.990 | **0.152** | 6.91 |

## `vote` / `infomap` ($eta=1$ budget = 6 edits, n = 80)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.900 | **0.256** | 1.000 | 0.423 | 0.285 | **0.202** | 2.70 |
| `Trivial-Add-Rand` (Add random) | 0.863 | **0.863** | 0.975 | 0.298 | 1.000 | **0.298** | 4.54 |
| `Trivial-Add-Deg` (Add global hubs) | 0.825 | **0.825** | 0.963 | 0.256 | 1.000 | **0.256** | 5.92 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.900 | **0.900** | 1.000 | 0.345 | 1.000 | **0.345** | 3.25 |
| `Random-Mix` (Valid ADD+REM) | 0.838 | **0.836** | 0.963 | 0.305 | 0.993 | **0.303** | 4.74 |

## `vote` / `label_propagation` ($eta=1$ budget = 6 edits, n = 80)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.863 | **0.225** | 0.975 | 0.313 | 0.245 | **0.174** | 3.31 |
| `Trivial-Add-Rand` (Add random) | 0.850 | **0.850** | 0.925 | 0.271 | 1.000 | **0.271** | 4.69 |
| `Trivial-Add-Deg` (Add global hubs) | 0.887 | **0.887** | 0.988 | 0.313 | 1.000 | **0.313** | 4.39 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.875 | **0.875** | 1.000 | 0.338 | 1.000 | **0.338** | 3.05 |
| `Random-Mix` (Valid ADD+REM) | 0.850 | **0.850** | 0.963 | 0.280 | 0.992 | **0.280** | 5.33 |

