# Operating Without the Detection Algorithm: Differentiable HazardStopNet & True Zero-Detector Mode

`HazardStopNet` is trained ONLY on `fit_nodes` of `vote/greedy` by direct gradient ascent on Expected HE,
and evaluated zero-shot across:
1. Held-out `test_nodes` of `vote/greedy`.
2. **Non-modularity detectors** (`walktrap`, `infomap`, `label_propagation`) and unseen graphs (`polb`, `football`).
3. **TRUE Zero-Detector Mode (`t=0..T`)**: 0 detector calls even at `t=0` (local 2-hop PPR/conductance community proxy + `HazardStopNet`).

## vote/greedy [No per-step detector] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.373** | 100.0% | **0.344** | 0.763 | 0.947 | 2.00 |
| HazardStopNet (Struct-only) | **0.242** | 64.9% | **0.215** | 0.630 | 0.937 | 2.77 |
| HazardStopNet (GNN+Struct) | **0.284** | 76.1% | **0.259** | 0.643 | 0.947 | 1.68 |
| Heuristic: degcap:0.5 | **0.234** | 62.9% | **0.212** | 0.613 | 0.934 | 2.74 |
| Heuristic: Critic V(s) | **0.176** | 47.1% | **0.152** | 0.617 | 0.941 | 4.47 |
| Heuristic: fixed:1 | **0.163** | 43.8% | **0.139** | 0.423 | 0.921 | 1.00 |

## vote/greedy [TRUE ZERO-DETECTOR t=0..T] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.227** | 100.0% | **0.187** | 0.463 | 0.697 | 2.42 |
| HazardStopNet (Struct-only) | **0.115** | 50.6% | **0.087** | 0.303 | 0.634 | 3.00 |
| HazardStopNet (GNN+Struct) | **0.147** | 64.7% | **0.120** | 0.317 | 0.659 | 2.06 |
| Heuristic: degcap:0.5 | **0.124** | 54.7% | **0.093** | 0.333 | 0.629 | 3.58 |
| Heuristic: Critic V(s) | **0.099** | 43.7% | **0.071** | 0.367 | 0.637 | 5.74 |
| Heuristic: fixed:1 | **0.116** | 51.3% | **0.091** | 0.270 | 0.607 | 1.00 |

## vote/walktrap [No per-step detector] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.353** | 100.0% | **0.337** | 0.827 | 0.920 | 2.80 |
| HazardStopNet (Struct-only) | **0.198** | 56.1% | **0.182** | 0.593 | 0.896 | 2.94 |
| HazardStopNet (GNN+Struct) | **0.211** | 59.8% | **0.200** | 0.533 | 0.904 | 1.51 |
| Heuristic: degcap:0.5 | **0.210** | 59.4% | **0.195** | 0.587 | 0.895 | 2.96 |
| Heuristic: Critic V(s) | **0.161** | 45.7% | **0.150** | 0.750 | 0.910 | 5.22 |
| Heuristic: fixed:1 | **0.173** | 49.1% | **0.163** | 0.433 | 0.888 | 1.00 |

## vote/walktrap [TRUE ZERO-DETECTOR t=0..T] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.214** | 100.0% | **0.182** | 0.510 | 0.722 | 3.86 |
| HazardStopNet (Struct-only) | **0.097** | 45.3% | **0.080** | 0.280 | 0.657 | 2.29 |
| HazardStopNet (GNN+Struct) | **0.121** | 56.7% | **0.105** | 0.293 | 0.688 | 2.18 |
| Heuristic: degcap:0.5 | **0.117** | 54.9% | **0.096** | 0.320 | 0.671 | 2.91 |
| Heuristic: Critic V(s) | **0.091** | 42.8% | **0.075** | 0.397 | 0.695 | 6.91 |
| Heuristic: fixed:1 | **0.100** | 46.7% | **0.086** | 0.247 | 0.643 | 1.00 |

## vote/infomap [No per-step detector] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.446** | 100.0% | **0.403** | 0.873 | 0.896 | 1.98 |
| HazardStopNet (Struct-only) | **0.275** | 61.7% | **0.223** | 0.727 | 0.847 | 3.00 |
| HazardStopNet (GNN+Struct) | **0.322** | 72.2% | **0.289** | 0.673 | 0.895 | 1.35 |
| Heuristic: degcap:0.5 | **0.299** | 67.0% | **0.246** | 0.753 | 0.843 | 3.23 |
| Heuristic: Critic V(s) | **0.264** | 59.1% | **0.231** | 0.807 | 0.896 | 4.34 |
| Heuristic: fixed:1 | **0.286** | 64.1% | **0.254** | 0.587 | 0.883 | 1.00 |

## vote/infomap [TRUE ZERO-DETECTOR t=0..T] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.323** | 100.0% | **0.275** | 0.643 | 0.754 | 2.68 |
| HazardStopNet (Struct-only) | **0.183** | 56.6% | **0.147** | 0.443 | 0.717 | 3.06 |
| HazardStopNet (GNN+Struct) | **0.213** | 65.8% | **0.184** | 0.447 | 0.746 | 2.44 |
| Heuristic: degcap:0.5 | **0.193** | 59.8% | **0.154** | 0.490 | 0.716 | 3.63 |
| Heuristic: Critic V(s) | **0.145** | 45.0% | **0.116** | 0.560 | 0.706 | 6.58 |
| Heuristic: fixed:1 | **0.190** | 58.9% | **0.164** | 0.383 | 0.725 | 1.00 |

## vote/label_propagation [No per-step detector] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.281** | 100.0% | **0.274** | 0.587 | 0.977 | 3.11 |
| HazardStopNet (Struct-only) | **0.139** | 49.4% | **0.131** | 0.393 | 0.965 | 2.69 |
| HazardStopNet (GNN+Struct) | **0.133** | 47.2% | **0.126** | 0.347 | 0.970 | 1.73 |
| Heuristic: degcap:0.5 | **0.152** | 54.2% | **0.146** | 0.400 | 0.969 | 2.89 |
| Heuristic: Critic V(s) | **0.104** | 36.9% | **0.099** | 0.423 | 0.972 | 4.89 |
| Heuristic: fixed:1 | **0.141** | 50.4% | **0.138** | 0.310 | 0.978 | 1.00 |

## vote/label_propagation [TRUE ZERO-DETECTOR t=0..T] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.249** | 100.0% | **0.216** | 0.510 | 0.744 | 2.88 |
| HazardStopNet (Struct-only) | **0.109** | 43.7% | **0.090** | 0.290 | 0.663 | 1.77 |
| HazardStopNet (GNN+Struct) | **0.112** | 45.1% | **0.096** | 0.290 | 0.672 | 2.08 |
| Heuristic: degcap:0.5 | **0.099** | 39.9% | **0.079** | 0.300 | 0.646 | 2.64 |
| Heuristic: Critic V(s) | **0.077** | 30.7% | **0.064** | 0.340 | 0.696 | 5.74 |
| Heuristic: fixed:1 | **0.111** | 44.6% | **0.097** | 0.267 | 0.667 | 1.00 |

## polb/greedy [No per-step detector] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.584** | 100.0% | **0.523** | 0.971 | 0.859 | 3.01 |
| HazardStopNet (Struct-only) | **0.314** | 53.7% | **0.271** | 0.676 | 0.872 | 4.42 |
| HazardStopNet (GNN+Struct) | **0.215** | 36.7% | **0.191** | 0.390 | 0.862 | 2.88 |
| Heuristic: degcap:0.5 | **0.412** | 70.4% | **0.362** | 0.762 | 0.880 | 4.19 |
| Heuristic: Critic V(s) | **0.306** | 52.3% | **0.279** | 0.724 | 0.817 | 6.21 |
| Heuristic: fixed:1 | **0.050** | 8.6% | **0.044** | 0.067 | 0.857 | 1.00 |

## polb/greedy [TRUE ZERO-DETECTOR t=0..T] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.557** | 100.0% | **0.520** | 0.924 | 0.911 | 3.02 |
| HazardStopNet (Struct-only) | **0.310** | 55.6% | **0.264** | 0.657 | 0.848 | 4.26 |
| HazardStopNet (GNN+Struct) | **0.210** | 37.7% | **0.202** | 0.314 | 0.955 | 2.33 |
| Heuristic: degcap:0.5 | **0.380** | 68.3% | **0.344** | 0.705 | 0.900 | 4.07 |
| Heuristic: Critic V(s) | **0.171** | 30.7% | **0.134** | 0.771 | 0.712 | 6.69 |
| Heuristic: fixed:1 | **0.059** | 10.7% | **0.055** | 0.076 | 0.927 | 1.00 |

## polb/walktrap [No per-step detector] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.409** | 100.0% | **0.334** | 0.962 | 0.801 | 5.08 |
| HazardStopNet (Struct-only) | **0.192** | 46.9% | **0.153** | 0.410 | 0.813 | 3.00 |
| HazardStopNet (GNN+Struct) | **0.122** | 29.8% | **0.097** | 0.267 | 0.781 | 2.79 |
| Heuristic: degcap:0.5 | **0.189** | 46.3% | **0.145** | 0.352 | 0.768 | 3.27 |
| Heuristic: Critic V(s) | **0.185** | 45.2% | **0.138** | 0.600 | 0.681 | 7.84 |
| Heuristic: fixed:1 | **0.042** | 10.3% | **0.030** | 0.057 | 0.722 | 1.00 |

## polb/infomap [No per-step detector] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.412** | 100.0% | **0.331** | 0.952 | 0.790 | 5.00 |
| HazardStopNet (Struct-only) | **0.160** | 38.9% | **0.131** | 0.352 | 0.832 | 3.16 |
| HazardStopNet (GNN+Struct) | **0.114** | 27.8% | **0.092** | 0.248 | 0.811 | 2.58 |
| Heuristic: degcap:0.5 | **0.188** | 45.7% | **0.150** | 0.343 | 0.797 | 3.22 |
| Heuristic: Critic V(s) | **0.211** | 51.2% | **0.155** | 0.695 | 0.673 | 7.56 |
| Heuristic: fixed:1 | **0.049** | 11.8% | **0.036** | 0.067 | 0.738 | 1.00 |

## football/greedy [No per-step detector] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.690** | 100.0% | **0.599** | 0.971 | 0.791 | 3.08 |
| HazardStopNet (Struct-only) | **0.370** | 53.6% | **0.326** | 0.638 | 0.904 | 4.55 |
| HazardStopNet (GNN+Struct) | **0.081** | 11.7% | **0.044** | 0.838 | 0.570 | 9.65 |
| Heuristic: degcap:0.5 | **0.383** | 55.5% | **0.307** | 0.724 | 0.801 | 5.07 |
| Heuristic: Critic V(s) | **0.338** | 49.0% | **0.281** | 0.733 | 0.768 | 5.81 |
| Heuristic: fixed:1 | **0.302** | 43.7% | **0.282** | 0.333 | 0.934 | 1.00 |

## football/greedy [TRUE ZERO-DETECTOR t=0..T] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.554** | 100.0% | **0.472** | 0.905 | 0.766 | 4.14 |
| HazardStopNet (Struct-only) | **0.278** | 50.2% | **0.253** | 0.476 | 0.926 | 4.48 |
| HazardStopNet (GNN+Struct) | **0.078** | 14.1% | **0.040** | 0.724 | 0.573 | 9.55 |
| Heuristic: degcap:0.5 | **0.302** | 54.5% | **0.256** | 0.571 | 0.845 | 5.07 |
| Heuristic: Critic V(s) | **0.135** | 24.4% | **0.091** | 0.724 | 0.581 | 8.76 |
| Heuristic: fixed:1 | **0.164** | 29.6% | **0.154** | 0.181 | 0.938 | 1.00 |

## football/walktrap [No per-step detector] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.254** | 100.0% | **0.167** | 0.800 | 0.701 | 7.33 |
| HazardStopNet (Struct-only) | **0.039** | 15.2% | **0.025** | 0.067 | 0.705 | 4.29 |
| HazardStopNet (GNN+Struct) | **0.074** | 29.1% | **0.040** | 0.762 | 0.579 | 9.61 |
| Heuristic: degcap:0.5 | **0.075** | 29.7% | **0.027** | 0.143 | 0.365 | 4.67 |
| Heuristic: Critic V(s) | **0.081** | 32.0% | **0.036** | 0.486 | 0.599 | 8.98 |
| Heuristic: fixed:1 | **0.008** | 3.3% | **0.004** | 0.010 | 0.500 | 1.00 |

## football/infomap [No per-step detector] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.143** | 100.0% | **0.060** | 0.390 | 0.397 | 6.63 |
| HazardStopNet (Struct-only) | **0.055** | 38.7% | **0.026** | 0.076 | 0.471 | 2.50 |
| HazardStopNet (GNN+Struct) | **0.040** | 27.7% | **0.007** | 0.390 | 0.187 | 9.20 |
| Heuristic: degcap:0.5 | **0.056** | 39.2% | **0.008** | 0.105 | 0.136 | 4.36 |
| Heuristic: Critic V(s) | **0.079** | 55.0% | **0.037** | 0.267 | 0.392 | 7.46 |
| Heuristic: fixed:1 | **0.034** | 23.6% | **0.024** | 0.038 | 0.721 | 1.00 |

