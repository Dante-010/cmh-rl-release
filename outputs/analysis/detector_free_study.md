# Operating Without the Detection Algorithm: Differentiable HazardStopNet & True Zero-Detector Mode

`HazardStopNet` is trained ONLY on `fit_nodes` of `vote/greedy` by direct gradient ascent on Expected HE,
and evaluated zero-shot across:
1. Held-out `test_nodes` of `vote/greedy`.
2. **Non-modularity detectors** (`walktrap`, `infomap`, `label_propagation`) and unseen graphs (`polb`, `football`).
3. **TRUE Zero-Detector Mode (`t=0..T`)**: 0 detector calls even at `t=0` (local 2-hop PPR/conductance community proxy + `HazardStopNet`).

## vote/greedy [No per-step detector] (n=80)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.411** | 100.0% | **0.373** | 0.787 | 0.885 | 1.92 |
| HazardStopNet (Struct-only) | **0.270** | 65.8% | **0.237** | 0.650 | 0.877 | 2.81 |
| HazardStopNet (GNN+Struct) | **0.273** | 66.4% | **0.239** | 0.625 | 0.871 | 2.50 |
| Heuristic: degcap:0.5 | **0.245** | 59.6% | **0.217** | 0.600 | 0.871 | 2.88 |
| Heuristic: Critic V(s) | **0.212** | 51.7% | **0.178** | 0.650 | 0.870 | 4.17 |
| Heuristic: fixed:1 | **0.226** | 54.9% | **0.191** | 0.487 | 0.835 | 1.00 |

## vote/greedy [TRUE ZERO-DETECTOR t=0..T] (n=80)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.283** | 100.0% | **0.228** | 0.525 | 0.659 | 2.86 |
| HazardStopNet (Struct-only) | **0.183** | 64.5% | **0.139** | 0.400 | 0.660 | 4.75 |
| HazardStopNet (GNN+Struct) | **0.197** | 69.6% | **0.158** | 0.375 | 0.641 | 3.20 |
| Heuristic: degcap:0.5 | **0.169** | 59.7% | **0.124** | 0.388 | 0.622 | 4.68 |
| Heuristic: Critic V(s) | **0.106** | 37.5% | **0.068** | 0.375 | 0.566 | 7.57 |
| Heuristic: fixed:1 | **0.147** | 52.0% | **0.114** | 0.275 | 0.571 | 1.00 |

## vote/walktrap [No per-step detector] (n=80)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.366** | 100.0% | **0.350** | 0.812 | 0.932 | 3.95 |
| HazardStopNet (Struct-only) | **0.255** | 69.6% | **0.241** | 0.613 | 0.921 | 2.41 |
| HazardStopNet (GNN+Struct) | **0.241** | 65.9% | **0.229** | 0.512 | 0.913 | 1.34 |
| Heuristic: degcap:0.5 | **0.237** | 64.7% | **0.222** | 0.575 | 0.909 | 2.72 |
| Heuristic: Critic V(s) | **0.183** | 50.0% | **0.169** | 0.725 | 0.923 | 5.81 |
| Heuristic: fixed:1 | **0.218** | 59.7% | **0.206** | 0.463 | 0.903 | 1.00 |

## vote/walktrap [TRUE ZERO-DETECTOR t=0..T] (n=80)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.191** | 100.0% | **0.151** | 0.450 | 0.672 | 4.28 |
| HazardStopNet (Struct-only) | **0.113** | 59.1% | **0.086** | 0.263 | 0.584 | 1.81 |
| HazardStopNet (GNN+Struct) | **0.102** | 53.5% | **0.084** | 0.237 | 0.575 | 2.47 |
| Heuristic: degcap:0.5 | **0.118** | 62.0% | **0.084** | 0.275 | 0.546 | 1.82 |
| Heuristic: Critic V(s) | **0.110** | 57.6% | **0.087** | 0.362 | 0.668 | 6.93 |
| Heuristic: fixed:1 | **0.115** | 60.4% | **0.089** | 0.237 | 0.557 | 1.00 |

## vote/infomap [No per-step detector] (n=80)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.474** | 100.0% | **0.424** | 0.900 | 0.870 | 2.83 |
| HazardStopNet (Struct-only) | **0.333** | 70.3% | **0.278** | 0.762 | 0.842 | 3.20 |
| HazardStopNet (GNN+Struct) | **0.326** | 68.8% | **0.286** | 0.650 | 0.859 | 1.62 |
| Heuristic: degcap:0.5 | **0.334** | 70.5% | **0.277** | 0.750 | 0.825 | 3.18 |
| Heuristic: Critic V(s) | **0.261** | 55.1% | **0.222** | 0.825 | 0.875 | 5.89 |
| Heuristic: fixed:1 | **0.294** | 62.2% | **0.256** | 0.562 | 0.840 | 1.00 |

## vote/infomap [TRUE ZERO-DETECTOR t=0..T] (n=80)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.350** | 100.0% | **0.287** | 0.675 | 0.735 | 3.78 |
| HazardStopNet (Struct-only) | **0.189** | 53.9% | **0.143** | 0.450 | 0.682 | 3.42 |
| HazardStopNet (GNN+Struct) | **0.211** | 60.3% | **0.170** | 0.450 | 0.677 | 2.47 |
| Heuristic: degcap:0.5 | **0.197** | 56.5% | **0.154** | 0.475 | 0.691 | 3.76 |
| Heuristic: Critic V(s) | **0.156** | 44.7% | **0.114** | 0.600 | 0.696 | 8.67 |
| Heuristic: fixed:1 | **0.193** | 55.1% | **0.152** | 0.375 | 0.660 | 1.00 |

## vote/label_propagation [No per-step detector] (n=80)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.325** | 100.0% | **0.316** | 0.613 | 0.965 | 4.00 |
| HazardStopNet (Struct-only) | **0.141** | 43.4% | **0.138** | 0.338 | 0.981 | 2.93 |
| HazardStopNet (GNN+Struct) | **0.108** | 33.3% | **0.105** | 0.250 | 0.975 | 1.60 |
| Heuristic: degcap:0.5 | **0.138** | 42.3% | **0.133** | 0.325 | 0.973 | 3.69 |
| Heuristic: Critic V(s) | **0.093** | 28.7% | **0.090** | 0.412 | 0.973 | 8.42 |
| Heuristic: fixed:1 | **0.159** | 48.9% | **0.156** | 0.287 | 0.978 | 1.00 |

## vote/label_propagation [TRUE ZERO-DETECTOR t=0..T] (n=80)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.234** | 100.0% | **0.200** | 0.463 | 0.720 | 3.32 |
| HazardStopNet (Struct-only) | **0.077** | 32.7% | **0.066** | 0.225 | 0.639 | 2.67 |
| HazardStopNet (GNN+Struct) | **0.082** | 34.9% | **0.070** | 0.237 | 0.605 | 2.47 |
| Heuristic: degcap:0.5 | **0.080** | 33.9% | **0.065** | 0.237 | 0.616 | 2.89 |
| Heuristic: Critic V(s) | **0.057** | 24.2% | **0.051** | 0.263 | 0.648 | 6.57 |
| Heuristic: fixed:1 | **0.130** | 55.4% | **0.122** | 0.250 | 0.711 | 1.00 |

## polb/greedy [No per-step detector] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.584** | 100.0% | **0.523** | 0.971 | 0.859 | 3.01 |
| HazardStopNet (Struct-only) | **0.349** | 59.6% | **0.309** | 0.657 | 0.892 | 4.17 |
| HazardStopNet (GNN+Struct) | **0.058** | 10.0% | **0.052** | 0.076 | 0.875 | 1.12 |
| Heuristic: degcap:0.5 | **0.412** | 70.4% | **0.362** | 0.762 | 0.880 | 4.19 |
| Heuristic: Critic V(s) | **0.306** | 52.3% | **0.279** | 0.724 | 0.817 | 6.21 |
| Heuristic: fixed:1 | **0.050** | 8.6% | **0.044** | 0.067 | 0.857 | 1.00 |

## polb/greedy [TRUE ZERO-DETECTOR t=0..T] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.557** | 100.0% | **0.520** | 0.924 | 0.911 | 3.02 |
| HazardStopNet (Struct-only) | **0.346** | 62.2% | **0.303** | 0.667 | 0.870 | 3.97 |
| HazardStopNet (GNN+Struct) | **0.059** | 10.7% | **0.055** | 0.076 | 0.927 | 1.00 |
| Heuristic: degcap:0.5 | **0.380** | 68.3% | **0.344** | 0.705 | 0.900 | 4.07 |
| Heuristic: Critic V(s) | **0.171** | 30.7% | **0.134** | 0.771 | 0.712 | 6.69 |
| Heuristic: fixed:1 | **0.059** | 10.7% | **0.055** | 0.076 | 0.927 | 1.00 |

## polb/walktrap [No per-step detector] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.409** | 100.0% | **0.334** | 0.962 | 0.801 | 5.08 |
| HazardStopNet (Struct-only) | **0.207** | 50.6% | **0.166** | 0.410 | 0.823 | 2.93 |
| HazardStopNet (GNN+Struct) | **0.049** | 12.0% | **0.036** | 0.067 | 0.741 | 1.29 |
| Heuristic: degcap:0.5 | **0.189** | 46.3% | **0.145** | 0.352 | 0.768 | 3.27 |
| Heuristic: Critic V(s) | **0.185** | 45.2% | **0.138** | 0.600 | 0.681 | 7.84 |
| Heuristic: fixed:1 | **0.042** | 10.3% | **0.030** | 0.057 | 0.722 | 1.00 |

## polb/infomap [No per-step detector] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.404** | 100.0% | **0.318** | 0.952 | 0.776 | 5.02 |
| HazardStopNet (Struct-only) | **0.186** | 46.1% | **0.143** | 0.352 | 0.799 | 2.95 |
| HazardStopNet (GNN+Struct) | **0.042** | 10.5% | **0.030** | 0.057 | 0.694 | 1.00 |
| Heuristic: degcap:0.5 | **0.206** | 51.0% | **0.160** | 0.381 | 0.779 | 3.62 |
| Heuristic: Critic V(s) | **0.207** | 51.1% | **0.149** | 0.695 | 0.668 | 7.63 |
| Heuristic: fixed:1 | **0.042** | 10.5% | **0.030** | 0.057 | 0.694 | 1.00 |

## football/greedy [No per-step detector] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.687** | 100.0% | **0.591** | 0.981 | 0.781 | 3.17 |
| HazardStopNet (Struct-only) | **0.391** | 56.9% | **0.341** | 0.619 | 0.884 | 3.98 |
| HazardStopNet (GNN+Struct) | **0.084** | 12.2% | **0.043** | 0.857 | 0.551 | 9.62 |
| Heuristic: degcap:0.5 | **0.387** | 56.4% | **0.306** | 0.733 | 0.790 | 5.05 |
| Heuristic: Critic V(s) | **0.320** | 46.7% | **0.257** | 0.743 | 0.736 | 6.10 |
| Heuristic: fixed:1 | **0.284** | 41.4% | **0.265** | 0.314 | 0.933 | 1.00 |

## football/greedy [TRUE ZERO-DETECTOR t=0..T] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.560** | 100.0% | **0.474** | 0.924 | 0.760 | 4.20 |
| HazardStopNet (Struct-only) | **0.327** | 58.5% | **0.285** | 0.533 | 0.882 | 4.18 |
| HazardStopNet (GNN+Struct) | **0.075** | 13.5% | **0.038** | 0.790 | 0.523 | 9.69 |
| Heuristic: degcap:0.5 | **0.312** | 55.8% | **0.263** | 0.590 | 0.841 | 5.05 |
| Heuristic: Critic V(s) | **0.129** | 23.1% | **0.082** | 0.752 | 0.555 | 8.89 |
| Heuristic: fixed:1 | **0.147** | 26.2% | **0.137** | 0.162 | 0.937 | 1.00 |

## football/walktrap [No per-step detector] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.252** | 100.0% | **0.165** | 0.781 | 0.697 | 7.26 |
| HazardStopNet (Struct-only) | **0.057** | 22.5% | **0.028** | 0.086 | 0.500 | 3.22 |
| HazardStopNet (GNN+Struct) | **0.073** | 29.2% | **0.038** | 0.743 | 0.565 | 9.56 |
| Heuristic: degcap:0.5 | **0.080** | 31.7% | **0.033** | 0.152 | 0.417 | 4.75 |
| Heuristic: Critic V(s) | **0.080** | 31.6% | **0.035** | 0.467 | 0.597 | 8.94 |
| Heuristic: fixed:1 | **0.008** | 3.3% | **0.004** | 0.010 | 0.500 | 1.00 |

## football/infomap [No per-step detector] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.154** | 100.0% | **0.070** | 0.400 | 0.435 | 6.38 |
| HazardStopNet (Struct-only) | **0.046** | 30.0% | **0.017** | 0.067 | 0.367 | 2.86 |
| HazardStopNet (GNN+Struct) | **0.040** | 25.8% | **0.007** | 0.400 | 0.195 | 9.17 |
| Heuristic: degcap:0.5 | **0.055** | 35.9% | **0.010** | 0.105 | 0.177 | 4.36 |
| Heuristic: Critic V(s) | **0.072** | 46.9% | **0.030** | 0.257 | 0.362 | 7.56 |
| Heuristic: fixed:1 | **0.034** | 21.9% | **0.025** | 0.038 | 0.733 | 1.00 |

