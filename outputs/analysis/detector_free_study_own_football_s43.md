# Operating Without the Detection Algorithm: Differentiable HazardStopNet & True Zero-Detector Mode

`HazardStopNet` is trained ONLY on `fit_nodes` of `vote/greedy` by direct gradient ascent on Expected HE,
and evaluated zero-shot across:
1. Held-out `test_nodes` of `vote/greedy`.
2. **Non-modularity detectors** (`walktrap`, `infomap`, `label_propagation`) and unseen graphs (`polb`, `football`).
3. **TRUE Zero-Detector Mode (`t=0..T`)**: 0 detector calls even at `t=0` (local 2-hop PPR/conductance community proxy + `HazardStopNet`).

## football/greedy [No per-step detector] (n=57)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.693** | 100.0% | **0.623** | 0.982 | 0.808 | 3.11 |
| HazardStopNet (Struct-only) | **0.370** | 53.4% | **0.344** | 0.596 | 0.902 | 4.09 |
| HazardStopNet (GNN+Struct) | **0.402** | 58.0% | **0.368** | 0.684 | 0.852 | 4.38 |
| Heuristic: degcap:0.5 | **0.360** | 51.9% | **0.332** | 0.684 | 0.921 | 5.13 |
| Heuristic: Critic V(s) | **0.319** | 46.0% | **0.272** | 0.772 | 0.757 | 6.34 |
| Heuristic: fixed:1 | **0.350** | 50.5% | **0.344** | 0.386 | 0.983 | 1.00 |

## football/louvain [No per-step detector] (n=57)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.128** | 100.0% | **0.060** | 0.333 | 0.431 | 6.47 |
| HazardStopNet (Struct-only) | **0.041** | 31.7% | **0.004** | 0.088 | 0.083 | 5.00 |
| HazardStopNet (GNN+Struct) | **0.056** | 43.4% | **0.021** | 0.105 | 0.325 | 4.67 |
| Heuristic: degcap:0.5 | **0.046** | 35.6% | **0.008** | 0.088 | 0.180 | 4.40 |
| Heuristic: Critic V(s) | **0.022** | 17.1% | **0.005** | 0.105 | 0.322 | 8.33 |
| Heuristic: fixed:1 | **0.016** | 12.4% | **0.016** | 0.018 | 1.000 | 1.00 |

## football/walktrap [No per-step detector] (n=57)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.207** | 100.0% | **0.132** | 0.737 | 0.687 | 7.71 |
| HazardStopNet (Struct-only) | **0.057** | 27.5% | **0.020** | 0.105 | 0.311 | 4.33 |
| HazardStopNet (GNN+Struct) | **0.038** | 18.2% | **0.012** | 0.088 | 0.230 | 5.40 |
| Heuristic: degcap:0.5 | **0.063** | 30.5% | **0.026** | 0.123 | 0.414 | 4.86 |
| Heuristic: Critic V(s) | **0.063** | 30.3% | **0.029** | 0.439 | 0.654 | 9.24 |
| Heuristic: fixed:1 | **0.000** | 0.0% | **0.000** | 0.000 | nan | nan |

## football/infomap [No per-step detector] (n=57)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.136** | 100.0% | **0.077** | 0.368 | 0.527 | 6.71 |
| HazardStopNet (Struct-only) | **0.058** | 42.4% | **0.020** | 0.105 | 0.319 | 4.33 |
| HazardStopNet (GNN+Struct) | **0.099** | 72.8% | **0.051** | 0.175 | 0.392 | 4.40 |
| Heuristic: degcap:0.5 | **0.046** | 33.6% | **0.009** | 0.088 | 0.200 | 4.40 |
| Heuristic: Critic V(s) | **0.081** | 60.0% | **0.043** | 0.228 | 0.410 | 6.77 |
| Heuristic: fixed:1 | **0.062** | 45.8% | **0.049** | 0.070 | 0.792 | 1.00 |

## football/label_propagation [No per-step detector] (n=57)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.275** | 100.0% | **0.207** | 0.632 | 0.724 | 6.14 |
| HazardStopNet (Struct-only) | **0.085** | 30.8% | **0.040** | 0.158 | 0.402 | 4.67 |
| HazardStopNet (GNN+Struct) | **0.085** | 31.0% | **0.042** | 0.158 | 0.389 | 4.56 |
| Heuristic: degcap:0.5 | **0.055** | 20.1% | **0.016** | 0.105 | 0.289 | 4.50 |
| Heuristic: Critic V(s) | **0.096** | 34.9% | **0.050** | 0.298 | 0.567 | 7.53 |
| Heuristic: fixed:1 | **0.046** | 16.9% | **0.036** | 0.053 | 0.767 | 1.00 |

## football/greedy [TRUE ZERO-DETECTOR t=0..T] (n=57)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.597** | 100.0% | **0.520** | 0.947 | 0.798 | 3.94 |
| HazardStopNet (Struct-only) | **0.318** | 53.3% | **0.280** | 0.561 | 0.820 | 4.59 |
| HazardStopNet (GNN+Struct) | **0.309** | 51.8% | **0.277** | 0.737 | 0.682 | 6.17 |
| Heuristic: degcap:0.5 | **0.333** | 55.7% | **0.300** | 0.632 | 0.903 | 5.08 |
| Heuristic: Critic V(s) | **0.122** | 20.5% | **0.087** | 0.772 | 0.652 | 9.02 |
| Heuristic: fixed:1 | **0.175** | 29.3% | **0.169** | 0.193 | 0.966 | 1.00 |

