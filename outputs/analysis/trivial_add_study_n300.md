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

## `words` / `greedy` ($eta=1$ budget = 7 edits, n = 112)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 1.000 | **0.389** | 1.000 | 0.625 | 0.389 | **0.312** | 1.74 |
| `Trivial-Add-Rand` (Add random) | 0.920 | **0.920** | 1.000 | 0.490 | 1.000 | **0.490** | 3.07 |
| `Trivial-Add-Deg` (Add global hubs) | 0.893 | **0.893** | 0.991 | 0.432 | 1.000 | **0.432** | 3.88 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.973 | **0.973** | 1.000 | 0.573 | 1.000 | **0.573** | 2.26 |
| `Random-Mix` (Valid ADD+REM) | 0.911 | **0.885** | 1.000 | 0.488 | 0.959 | **0.479** | 3.13 |

## `words` / `louvain` ($eta=1$ budget = 7 edits, n = 112)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 1.000 | **0.496** | 1.000 | 0.679 | 0.496 | **0.396** | 1.45 |
| `Trivial-Add-Rand` (Add random) | 1.000 | **1.000** | 1.000 | 0.624 | 1.000 | **0.624** | 1.75 |
| `Trivial-Add-Deg` (Add global hubs) | 1.000 | **1.000** | 1.000 | 0.628 | 1.000 | **0.628** | 1.80 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 1.000 | **1.000** | 1.000 | 0.634 | 1.000 | **0.634** | 1.66 |
| `Random-Mix` (Valid ADD+REM) | 0.991 | **0.968** | 1.000 | 0.626 | 0.975 | **0.616** | 1.77 |

## `words` / `walktrap` ($eta=1$ budget = 7 edits, n = 100)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.960 | **0.391** | 0.990 | 0.700 | 0.400 | **0.310** | 1.98 |
| `Trivial-Add-Rand` (Add random) | 0.870 | **0.870** | 0.990 | 0.516 | 1.000 | **0.516** | 3.52 |
| `Trivial-Add-Deg` (Add global hubs) | 0.870 | **0.870** | 0.980 | 0.522 | 1.000 | **0.522** | 3.57 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.910 | **0.910** | 0.990 | 0.544 | 1.000 | **0.544** | 3.16 |
| `Random-Mix` (Valid ADD+REM) | 0.930 | **0.876** | 1.000 | 0.577 | 0.937 | **0.556** | 2.87 |

## `words` / `infomap` ($eta=1$ budget = 7 edits, n = 112)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.732 | **0.246** | 0.902 | 0.290 | 0.282 | **0.164** | 5.04 |
| `Trivial-Add-Rand` (Add random) | 0.741 | **0.741** | 0.741 | 0.430 | 1.000 | **0.430** | 1.94 |
| `Trivial-Add-Deg` (Add global hubs) | 0.741 | **0.741** | 0.741 | 0.423 | 1.000 | **0.423** | 1.96 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.741 | **0.741** | 0.741 | 0.423 | 1.000 | **0.423** | 1.96 |
| `Random-Mix` (Valid ADD+REM) | 0.857 | **0.603** | 1.000 | 0.404 | 0.650 | **0.309** | 4.63 |

## `words` / `label_propagation` ($eta=1$ budget = 7 edits, n = 112)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.652 | **0.022** | 1.000 | 0.026 | 0.026 | **0.007** | 7.40 |
| `Trivial-Add-Rand` (Add random) | 0.000 | **0.000** | 0.000 | 0.000 | 1.000 | **0.000** | 0.00 |
| `Trivial-Add-Deg` (Add global hubs) | 0.000 | **0.000** | 0.000 | 0.000 | 1.000 | **0.000** | 0.00 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.000 | **0.000** | 0.000 | 0.000 | 1.000 | **0.000** | 0.00 |
| `Random-Mix` (Valid ADD+REM) | 0.652 | **0.003** | 1.000 | 0.005 | 0.005 | **0.001** | 7.55 |

## `polb` / `greedy` ($eta=1$ budget = 8 edits, n = 105)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.771 | **0.139** | 1.000 | 0.213 | 0.150 | **0.089** | 6.75 |
| `Trivial-Add-Rand` (Add random) | 0.562 | **0.562** | 0.838 | 0.146 | 1.000 | **0.146** | 9.84 |
| `Trivial-Add-Deg` (Add global hubs) | 0.638 | **0.638** | 0.876 | 0.138 | 1.000 | **0.138** | 9.13 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.638 | **0.638** | 0.952 | 0.216 | 1.000 | **0.216** | 7.44 |
| `Random-Mix` (Valid ADD+REM) | 0.571 | **0.526** | 0.886 | 0.167 | 0.875 | **0.155** | 9.25 |

## `polb` / `louvain` ($eta=1$ budget = 8 edits, n = 105)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.819 | **0.201** | 1.000 | 0.298 | 0.219 | **0.145** | 5.78 |
| `Trivial-Add-Rand` (Add random) | 0.590 | **0.590** | 0.886 | 0.214 | 1.000 | **0.214** | 8.93 |
| `Trivial-Add-Deg` (Add global hubs) | 0.600 | **0.600** | 0.848 | 0.205 | 1.000 | **0.205** | 9.31 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.848 | **0.848** | 0.990 | 0.386 | 1.000 | **0.386** | 5.09 |
| `Random-Mix` (Valid ADD+REM) | 0.629 | **0.588** | 0.886 | 0.229 | 0.894 | **0.217** | 8.18 |

## `polb` / `walktrap` ($eta=1$ budget = 8 edits, n = 105)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.771 | **0.188** | 1.000 | 0.276 | 0.207 | **0.113** | 6.26 |
| `Trivial-Add-Rand` (Add random) | 0.514 | **0.514** | 0.895 | 0.101 | 1.000 | **0.101** | 9.97 |
| `Trivial-Add-Deg` (Add global hubs) | 0.581 | **0.581** | 0.924 | 0.089 | 1.000 | **0.089** | 9.49 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.829 | **0.829** | 1.000 | 0.329 | 1.000 | **0.329** | 5.87 |
| `Random-Mix` (Valid ADD+REM) | 0.543 | **0.491** | 0.962 | 0.112 | 0.861 | **0.104** | 9.90 |

## `polb` / `infomap` ($eta=1$ budget = 8 edits, n = 105)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.790 | **0.174** | 1.000 | 0.265 | 0.194 | **0.117** | 6.23 |
| `Trivial-Add-Rand` (Add random) | 0.600 | **0.600** | 0.895 | 0.170 | 1.000 | **0.170** | 8.71 |
| `Trivial-Add-Deg` (Add global hubs) | 0.600 | **0.600** | 0.905 | 0.174 | 1.000 | **0.174** | 8.59 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.800 | **0.800** | 1.000 | 0.325 | 1.000 | **0.325** | 6.07 |
| `Random-Mix` (Valid ADD+REM) | 0.638 | **0.591** | 0.933 | 0.182 | 0.888 | **0.169** | 8.16 |

## `polb` / `label_propagation` ($eta=1$ budget = 8 edits, n = 105)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.743 | **0.136** | 1.000 | 0.188 | 0.141 | **0.097** | 7.06 |
| `Trivial-Add-Rand` (Add random) | 0.600 | **0.600** | 1.000 | 0.154 | 1.000 | **0.154** | 8.46 |
| `Trivial-Add-Deg` (Add global hubs) | 0.724 | **0.724** | 1.000 | 0.181 | 1.000 | **0.181** | 7.26 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.695 | **0.695** | 0.990 | 0.175 | 1.000 | **0.175** | 8.18 |
| `Random-Mix` (Valid ADD+REM) | 0.629 | **0.581** | 1.000 | 0.152 | 0.885 | **0.144** | 8.50 |

## `football` / `greedy` ($eta=1$ budget = 10 edits, n = 115)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.904 | **0.379** | 0.913 | 0.512 | 0.379 | **0.291** | 4.90 |
| `Trivial-Add-Rand` (Add random) | 0.591 | **0.591** | 0.774 | 0.357 | 1.000 | **0.357** | 10.40 |
| `Trivial-Add-Deg` (Add global hubs) | 0.417 | **0.417** | 0.739 | 0.291 | 1.000 | **0.291** | 11.18 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.643 | **0.643** | 0.722 | 0.473 | 1.000 | **0.473** | 8.84 |
| `Random-Mix` (Valid ADD+REM) | 0.548 | **0.528** | 0.800 | 0.363 | 0.897 | **0.352** | 10.07 |

## `football` / `louvain` ($eta=1$ budget = 10 edits, n = 115)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 1.000 | **0.169** | 1.000 | 0.404 | 0.169 | **0.096** | 6.39 |
| `Trivial-Add-Rand` (Add random) | 0.148 | **0.148** | 0.261 | 0.074 | 1.000 | **0.074** | 18.50 |
| `Trivial-Add-Deg` (Add global hubs) | 0.148 | **0.148** | 0.278 | 0.066 | 1.000 | **0.066** | 18.76 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.539 | **0.539** | 0.939 | 0.234 | 1.000 | **0.234** | 10.93 |
| `Random-Mix` (Valid ADD+REM) | 0.148 | **0.137** | 0.313 | 0.070 | 0.792 | **0.068** | 18.60 |

## `football` / `walktrap` ($eta=1$ budget = 10 edits, n = 115)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.974 | **0.138** | 0.974 | 0.382 | 0.138 | **0.069** | 6.54 |
| `Trivial-Add-Rand` (Add random) | 0.130 | **0.130** | 0.600 | 0.035 | 1.000 | **0.035** | 16.69 |
| `Trivial-Add-Deg` (Add global hubs) | 0.026 | **0.026** | 0.426 | 0.007 | 1.000 | **0.007** | 19.42 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.461 | **0.461** | 0.583 | 0.162 | 1.000 | **0.162** | 14.12 |
| `Random-Mix` (Valid ADD+REM) | 0.174 | **0.152** | 0.730 | 0.051 | 0.824 | **0.046** | 15.42 |

## `football` / `infomap` ($eta=1$ budget = 10 edits, n = 115)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 1.000 | **0.160** | 1.000 | 0.405 | 0.160 | **0.084** | 6.37 |
| `Trivial-Add-Rand` (Add random) | 0.043 | **0.043** | 0.096 | 0.034 | 1.000 | **0.034** | 20.42 |
| `Trivial-Add-Deg` (Add global hubs) | 0.061 | **0.061** | 0.096 | 0.042 | 1.000 | **0.042** | 20.23 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.887 | **0.887** | 1.000 | 0.329 | 1.000 | **0.329** | 7.50 |
| `Random-Mix` (Valid ADD+REM) | 0.070 | **0.065** | 0.287 | 0.039 | 0.779 | **0.038** | 19.93 |

## `football` / `label_propagation` ($eta=1$ budget = 10 edits, n = 115)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 1.000 | **0.257** | 1.000 | 0.464 | 0.257 | **0.163** | 5.75 |
| `Trivial-Add-Rand` (Add random) | 0.348 | **0.348** | 0.739 | 0.196 | 1.000 | **0.196** | 13.57 |
| `Trivial-Add-Deg` (Add global hubs) | 0.322 | **0.322** | 0.826 | 0.177 | 1.000 | **0.177** | 13.84 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.991 | **0.991** | 1.000 | 0.455 | 1.000 | **0.455** | 5.90 |
| `Random-Mix` (Valid ADD+REM) | 0.357 | **0.333** | 0.791 | 0.186 | 0.850 | **0.177** | 13.72 |

## `vote` / `greedy` ($eta=1$ budget = 6 edits, n = 300)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.863 | **0.233** | 0.990 | 0.316 | 0.252 | **0.177** | 3.45 |
| `Trivial-Add-Rand` (Add random) | 0.757 | **0.757** | 0.910 | 0.235 | 1.000 | **0.235** | 6.00 |
| `Trivial-Add-Deg` (Add global hubs) | 0.867 | **0.867** | 0.953 | 0.235 | 1.000 | **0.235** | 5.46 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.857 | **0.857** | 0.957 | 0.290 | 1.000 | **0.290** | 4.85 |
| `Random-Mix` (Valid ADD+REM) | 0.737 | **0.737** | 0.903 | 0.225 | 0.991 | **0.225** | 6.20 |

## `vote` / `louvain` ($eta=1$ budget = 6 edits, n = 300)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.827 | **0.221** | 0.947 | 0.316 | 0.245 | **0.173** | 3.23 |
| `Trivial-Add-Rand` (Add random) | 0.750 | **0.750** | 0.963 | 0.272 | 1.000 | **0.272** | 5.16 |
| `Trivial-Add-Deg` (Add global hubs) | 0.793 | **0.793** | 0.980 | 0.272 | 1.000 | **0.272** | 5.17 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.780 | **0.780** | 0.927 | 0.307 | 1.000 | **0.307** | 4.51 |
| `Random-Mix` (Valid ADD+REM) | 0.730 | **0.728** | 0.953 | 0.264 | 0.993 | **0.263** | 5.44 |

## `vote` / `walktrap` ($eta=1$ budget = 6 edits, n = 300)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.827 | **0.175** | 0.983 | 0.326 | 0.196 | **0.135** | 3.81 |
| `Trivial-Add-Rand` (Add random) | 0.727 | **0.727** | 0.940 | 0.220 | 1.000 | **0.220** | 6.24 |
| `Trivial-Add-Deg` (Add global hubs) | 0.760 | **0.760** | 0.957 | 0.196 | 1.000 | **0.196** | 6.45 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.800 | **0.800** | 1.000 | 0.248 | 1.000 | **0.248** | 4.99 |
| `Random-Mix` (Valid ADD+REM) | 0.720 | **0.714** | 0.940 | 0.197 | 0.988 | **0.195** | 6.55 |

## `vote` / `infomap` ($eta=1$ budget = 6 edits, n = 300)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.900 | **0.272** | 1.000 | 0.427 | 0.294 | **0.213** | 2.84 |
| `Trivial-Add-Rand` (Add random) | 0.827 | **0.827** | 0.977 | 0.313 | 1.000 | **0.313** | 5.09 |
| `Trivial-Add-Deg` (Add global hubs) | 0.780 | **0.780** | 0.967 | 0.259 | 1.000 | **0.259** | 6.16 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.907 | **0.907** | 1.000 | 0.386 | 1.000 | **0.386** | 3.15 |
| `Random-Mix` (Valid ADD+REM) | 0.810 | **0.805** | 0.977 | 0.311 | 0.991 | **0.311** | 5.20 |

## `vote` / `label_propagation` ($eta=1$ budget = 6 edits, n = 300)

| Baseline | SR ($eta=1$) ↑ | SR_k ($eta=1$) ↑ | Coverage (Unb.) ↑ | Raw HE ↑ | k(u) ↑ | **HE_k** ↑ | Mean Edits ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Trivial-Remove` (Cut C_i) | 0.850 | **0.221** | 0.987 | 0.305 | 0.240 | **0.167** | 3.56 |
| `Trivial-Add-Rand` (Add random) | 0.790 | **0.790** | 0.943 | 0.265 | 1.000 | **0.265** | 5.04 |
| `Trivial-Add-Deg` (Add global hubs) | 0.857 | **0.857** | 0.990 | 0.295 | 1.000 | **0.295** | 4.74 |
| `Trivial-Add-HubComm` (Add 1 comm C_j) | 0.863 | **0.863** | 1.000 | 0.324 | 1.000 | **0.324** | 3.55 |
| `Random-Mix` (Valid ADD+REM) | 0.783 | **0.778** | 0.950 | 0.265 | 0.988 | **0.265** | 5.45 |

