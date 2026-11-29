# Operating Without the Detection Algorithm: Differentiable HazardStopNet & True Zero-Detector Mode

`HazardStopNet` is trained ONLY on `fit_nodes` of `vote/greedy` by direct gradient ascent on Expected HE,
and evaluated zero-shot across:
1. Held-out `test_nodes` of `vote/greedy`.
2. **Non-modularity detectors** (`walktrap`, `infomap`, `label_propagation`) and unseen graphs (`polb`, `football`).
3. **TRUE Zero-Detector Mode (`t=0..T`)**: 0 detector calls even at `t=0` (local 2-hop PPR/conductance community proxy + `HazardStopNet`).

## vote/greedy [No per-step detector] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.381** | 100.0% | **0.363** | 0.767 | 0.947 | 2.13 |
| HazardStopNet (Struct-only) | **0.243** | 63.8% | **0.224** | 0.637 | 0.930 | 3.06 |
| HazardStopNet (GNN+Struct) | **0.301** | 78.9% | **0.284** | 0.633 | 0.943 | 1.88 |
| Heuristic: degcap:0.5 | **0.227** | 59.6% | **0.210** | 0.583 | 0.928 | 3.59 |
| Heuristic: Critic V(s) | **0.168** | 44.0% | **0.152** | 0.597 | 0.938 | 4.50 |
| Heuristic: fixed:1 | **0.162** | 42.6% | **0.147** | 0.397 | 0.914 | 1.00 |

## vote/greedy [TRUE ZERO-DETECTOR t=0..T] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.247** | 100.0% | **0.208** | 0.450 | 0.752 | 2.50 |
| HazardStopNet (Struct-only) | **0.113** | 45.6% | **0.086** | 0.290 | 0.694 | 5.09 |
| HazardStopNet (GNN+Struct) | **0.158** | 63.8% | **0.128** | 0.307 | 0.707 | 3.27 |
| Heuristic: degcap:0.5 | **0.128** | 52.0% | **0.099** | 0.310 | 0.693 | 4.65 |
| Heuristic: Critic V(s) | **0.095** | 38.5% | **0.066** | 0.347 | 0.666 | 7.87 |
| Heuristic: fixed:1 | **0.125** | 50.7% | **0.099** | 0.247 | 0.662 | 1.00 |

## vote/walktrap [No per-step detector] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.361** | 100.0% | **0.348** | 0.803 | 0.949 | 3.29 |
| HazardStopNet (Struct-only) | **0.221** | 61.2% | **0.204** | 0.623 | 0.925 | 3.43 |
| HazardStopNet (GNN+Struct) | **0.232** | 64.1% | **0.219** | 0.547 | 0.929 | 1.71 |
| Heuristic: degcap:0.5 | **0.219** | 60.5% | **0.204** | 0.573 | 0.923 | 3.31 |
| Heuristic: Critic V(s) | **0.170** | 47.0% | **0.156** | 0.737 | 0.929 | 5.81 |
| Heuristic: fixed:1 | **0.179** | 49.6% | **0.168** | 0.417 | 0.914 | 1.00 |

## vote/walktrap [TRUE ZERO-DETECTOR t=0..T] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.224** | 100.0% | **0.189** | 0.483 | 0.755 | 4.70 |
| HazardStopNet (Struct-only) | **0.120** | 53.7% | **0.097** | 0.293 | 0.719 | 3.15 |
| HazardStopNet (GNN+Struct) | **0.123** | 54.9% | **0.102** | 0.253 | 0.700 | 2.04 |
| Heuristic: degcap:0.5 | **0.121** | 53.8% | **0.096** | 0.283 | 0.697 | 2.78 |
| Heuristic: Critic V(s) | **0.098** | 43.8% | **0.075** | 0.400 | 0.727 | 8.91 |
| Heuristic: fixed:1 | **0.112** | 50.0% | **0.093** | 0.220 | 0.678 | 1.00 |

## vote/infomap [No per-step detector] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.437** | 100.0% | **0.399** | 0.833 | 0.900 | 2.51 |
| HazardStopNet (Struct-only) | **0.272** | 62.3% | **0.229** | 0.703 | 0.859 | 3.89 |
| HazardStopNet (GNN+Struct) | **0.283** | 64.7% | **0.256** | 0.600 | 0.894 | 1.98 |
| Heuristic: degcap:0.5 | **0.292** | 66.8% | **0.248** | 0.707 | 0.854 | 3.82 |
| Heuristic: Critic V(s) | **0.197** | 45.0% | **0.171** | 0.743 | 0.905 | 6.24 |
| Heuristic: fixed:1 | **0.245** | 55.9% | **0.219** | 0.493 | 0.879 | 1.00 |

## vote/infomap [TRUE ZERO-DETECTOR t=0..T] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.348** | 100.0% | **0.300** | 0.663 | 0.798 | 3.39 |
| HazardStopNet (Struct-only) | **0.217** | 62.2% | **0.172** | 0.500 | 0.763 | 4.25 |
| HazardStopNet (GNN+Struct) | **0.205** | 59.0% | **0.171** | 0.403 | 0.764 | 2.57 |
| Heuristic: degcap:0.5 | **0.209** | 60.1% | **0.169** | 0.480 | 0.757 | 4.15 |
| Heuristic: Critic V(s) | **0.140** | 40.1% | **0.107** | 0.560 | 0.757 | 8.60 |
| Heuristic: fixed:1 | **0.188** | 53.9% | **0.158** | 0.350 | 0.749 | 1.00 |

## vote/label_propagation [No per-step detector] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.292** | 100.0% | **0.286** | 0.587 | 0.982 | 3.73 |
| HazardStopNet (Struct-only) | **0.147** | 50.4% | **0.141** | 0.387 | 0.971 | 2.72 |
| HazardStopNet (GNN+Struct) | **0.152** | 52.0% | **0.147** | 0.350 | 0.976 | 1.88 |
| Heuristic: degcap:0.5 | **0.158** | 53.9% | **0.152** | 0.377 | 0.970 | 2.75 |
| Heuristic: Critic V(s) | **0.113** | 38.7% | **0.108** | 0.440 | 0.961 | 6.03 |
| Heuristic: fixed:1 | **0.153** | 52.2% | **0.148** | 0.297 | 0.973 | 1.00 |

## vote/label_propagation [TRUE ZERO-DETECTOR t=0..T] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.255** | 100.0% | **0.224** | 0.503 | 0.799 | 3.58 |
| HazardStopNet (Struct-only) | **0.102** | 40.1% | **0.082** | 0.297 | 0.728 | 2.87 |
| HazardStopNet (GNN+Struct) | **0.137** | 53.5% | **0.115** | 0.303 | 0.742 | 2.36 |
| Heuristic: degcap:0.5 | **0.112** | 44.0% | **0.090** | 0.300 | 0.725 | 2.84 |
| Heuristic: Critic V(s) | **0.080** | 31.3% | **0.062** | 0.347 | 0.738 | 7.90 |
| Heuristic: fixed:1 | **0.142** | 55.5% | **0.123** | 0.277 | 0.749 | 1.00 |

## polb/greedy [No per-step detector] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.584** | 100.0% | **0.523** | 0.971 | 0.859 | 3.01 |
| HazardStopNet (Struct-only) | **0.360** | 61.7% | **0.320** | 0.714 | 0.889 | 4.05 |
| HazardStopNet (GNN+Struct) | **0.199** | 34.0% | **0.158** | 0.733 | 0.786 | 6.79 |
| Heuristic: degcap:0.5 | **0.412** | 70.4% | **0.362** | 0.762 | 0.880 | 4.19 |
| Heuristic: Critic V(s) | **0.306** | 52.3% | **0.279** | 0.724 | 0.817 | 6.21 |
| Heuristic: fixed:1 | **0.050** | 8.6% | **0.044** | 0.067 | 0.857 | 1.00 |

## polb/greedy [TRUE ZERO-DETECTOR t=0..T] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.557** | 100.0% | **0.520** | 0.924 | 0.911 | 3.02 |
| HazardStopNet (Struct-only) | **0.337** | 60.5% | **0.290** | 0.686 | 0.862 | 3.92 |
| HazardStopNet (GNN+Struct) | **0.198** | 35.6% | **0.172** | 0.514 | 0.838 | 6.57 |
| Heuristic: degcap:0.5 | **0.380** | 68.3% | **0.344** | 0.705 | 0.900 | 4.07 |
| Heuristic: Critic V(s) | **0.171** | 30.7% | **0.134** | 0.771 | 0.712 | 6.69 |
| Heuristic: fixed:1 | **0.059** | 10.7% | **0.055** | 0.076 | 0.927 | 1.00 |

## polb/walktrap [No per-step detector] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.409** | 100.0% | **0.334** | 0.962 | 0.801 | 5.08 |
| HazardStopNet (Struct-only) | **0.206** | 50.5% | **0.163** | 0.438 | 0.809 | 2.80 |
| HazardStopNet (GNN+Struct) | **0.208** | 50.8% | **0.159** | 0.743 | 0.775 | 6.72 |
| Heuristic: degcap:0.5 | **0.189** | 46.3% | **0.145** | 0.352 | 0.768 | 3.27 |
| Heuristic: Critic V(s) | **0.185** | 45.2% | **0.138** | 0.600 | 0.681 | 7.84 |
| Heuristic: fixed:1 | **0.042** | 10.3% | **0.030** | 0.057 | 0.722 | 1.00 |

## polb/infomap [No per-step detector] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.404** | 100.0% | **0.318** | 0.952 | 0.776 | 5.02 |
| HazardStopNet (Struct-only) | **0.192** | 47.6% | **0.152** | 0.400 | 0.798 | 2.90 |
| HazardStopNet (GNN+Struct) | **0.198** | 49.1% | **0.152** | 0.705 | 0.782 | 6.61 |
| Heuristic: degcap:0.5 | **0.206** | 51.0% | **0.160** | 0.381 | 0.779 | 3.62 |
| Heuristic: Critic V(s) | **0.207** | 51.1% | **0.149** | 0.695 | 0.668 | 7.63 |
| Heuristic: fixed:1 | **0.042** | 10.5% | **0.030** | 0.057 | 0.694 | 1.00 |

## football/greedy [No per-step detector] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.687** | 100.0% | **0.591** | 0.981 | 0.781 | 3.17 |
| HazardStopNet (Struct-only) | **0.387** | 56.3% | **0.322** | 0.657 | 0.839 | 4.43 |
| HazardStopNet (GNN+Struct) | **0.080** | 11.7% | **0.043** | 0.848 | 0.557 | 9.66 |
| Heuristic: degcap:0.5 | **0.387** | 56.4% | **0.306** | 0.733 | 0.790 | 5.05 |
| Heuristic: Critic V(s) | **0.320** | 46.7% | **0.257** | 0.743 | 0.736 | 6.10 |
| Heuristic: fixed:1 | **0.284** | 41.4% | **0.265** | 0.314 | 0.933 | 1.00 |

## football/greedy [TRUE ZERO-DETECTOR t=0..T] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.560** | 100.0% | **0.474** | 0.924 | 0.760 | 4.20 |
| HazardStopNet (Struct-only) | **0.303** | 54.1% | **0.261** | 0.514 | 0.871 | 4.43 |
| HazardStopNet (GNN+Struct) | **0.074** | 13.3% | **0.038** | 0.781 | 0.529 | 9.68 |
| Heuristic: degcap:0.5 | **0.312** | 55.8% | **0.263** | 0.590 | 0.841 | 5.05 |
| Heuristic: Critic V(s) | **0.129** | 23.1% | **0.082** | 0.752 | 0.555 | 8.89 |
| Heuristic: fixed:1 | **0.147** | 26.2% | **0.137** | 0.162 | 0.937 | 1.00 |

## football/walktrap [No per-step detector] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.252** | 100.0% | **0.165** | 0.781 | 0.697 | 7.26 |
| HazardStopNet (Struct-only) | **0.046** | 18.2% | **0.020** | 0.076 | 0.450 | 3.75 |
| HazardStopNet (GNN+Struct) | **0.071** | 28.1% | **0.038** | 0.743 | 0.565 | 9.60 |
| Heuristic: degcap:0.5 | **0.080** | 31.7% | **0.033** | 0.152 | 0.417 | 4.75 |
| Heuristic: Critic V(s) | **0.080** | 31.6% | **0.035** | 0.467 | 0.597 | 8.94 |
| Heuristic: fixed:1 | **0.008** | 3.3% | **0.004** | 0.010 | 0.500 | 1.00 |

## football/infomap [No per-step detector] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.154** | 100.0% | **0.070** | 0.400 | 0.435 | 6.38 |
| HazardStopNet (Struct-only) | **0.056** | 36.6% | **0.017** | 0.086 | 0.293 | 3.22 |
| HazardStopNet (GNN+Struct) | **0.040** | 25.8% | **0.007** | 0.400 | 0.195 | 9.17 |
| Heuristic: degcap:0.5 | **0.055** | 35.9% | **0.010** | 0.105 | 0.177 | 4.36 |
| Heuristic: Critic V(s) | **0.072** | 46.9% | **0.030** | 0.257 | 0.362 | 7.56 |
| Heuristic: fixed:1 | **0.034** | 21.9% | **0.025** | 0.038 | 0.733 | 1.00 |

