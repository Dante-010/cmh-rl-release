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
| HazardStopNet (GNN+Struct) | **0.398** | 57.4% | **0.369** | 0.632 | 0.873 | 3.94 |
| Heuristic: degcap:0.5 | **0.360** | 51.9% | **0.332** | 0.684 | 0.921 | 5.13 |
| Heuristic: Critic V(s) | **0.319** | 46.0% | **0.272** | 0.772 | 0.757 | 6.34 |
| Heuristic: fixed:1 | **0.350** | 50.5% | **0.344** | 0.386 | 0.983 | 1.00 |

## football/louvain [No per-step detector] (n=57)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.120** | 100.0% | **0.052** | 0.333 | 0.431 | 6.68 |
| HazardStopNet (Struct-only) | **0.051** | 42.5% | **0.010** | 0.105 | 0.181 | 4.83 |
| HazardStopNet (GNN+Struct) | **0.034** | 28.0% | **0.009** | 0.070 | 0.265 | 5.00 |
| Heuristic: degcap:0.5 | **0.046** | 37.9% | **0.009** | 0.088 | 0.207 | 4.40 |
| Heuristic: Critic V(s) | **0.042** | 35.1% | **0.020** | 0.158 | 0.454 | 7.78 |
| Heuristic: fixed:1 | **0.016** | 12.9% | **0.012** | 0.018 | 0.800 | 1.00 |

## football/walktrap [No per-step detector] (n=57)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.207** | 100.0% | **0.132** | 0.737 | 0.687 | 7.71 |
| HazardStopNet (Struct-only) | **0.057** | 27.5% | **0.020** | 0.105 | 0.311 | 4.33 |
| HazardStopNet (GNN+Struct) | **0.042** | 20.2% | **0.016** | 0.088 | 0.299 | 5.00 |
| Heuristic: degcap:0.5 | **0.063** | 30.5% | **0.026** | 0.123 | 0.414 | 4.86 |
| Heuristic: Critic V(s) | **0.063** | 30.3% | **0.029** | 0.439 | 0.654 | 9.24 |
| Heuristic: fixed:1 | **0.000** | 0.0% | **0.000** | 0.000 | nan | nan |

## football/infomap [No per-step detector] (n=57)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.122** | 100.0% | **0.057** | 0.316 | 0.425 | 6.50 |
| HazardStopNet (Struct-only) | **0.049** | 40.4% | **0.004** | 0.105 | 0.075 | 5.00 |
| HazardStopNet (GNN+Struct) | **0.058** | 47.1% | **0.023** | 0.123 | 0.289 | 5.29 |
| Heuristic: degcap:0.5 | **0.046** | 37.3% | **0.005** | 0.088 | 0.120 | 4.40 |
| Heuristic: Critic V(s) | **0.067** | 54.9% | **0.030** | 0.211 | 0.394 | 7.33 |
| Heuristic: fixed:1 | **0.031** | 25.1% | **0.023** | 0.035 | 0.733 | 1.00 |

## football/label_propagation [No per-step detector] (n=57)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.276** | 100.0% | **0.206** | 0.561 | 0.746 | 5.47 |
| HazardStopNet (Struct-only) | **0.077** | 28.0% | **0.015** | 0.158 | 0.170 | 4.89 |
| HazardStopNet (GNN+Struct) | **0.074** | 26.9% | **0.043** | 0.105 | 0.581 | 2.83 |
| Heuristic: degcap:0.5 | **0.083** | 30.1% | **0.026** | 0.158 | 0.310 | 4.67 |
| Heuristic: Critic V(s) | **0.081** | 29.3% | **0.051** | 0.228 | 0.628 | 6.92 |
| Heuristic: fixed:1 | **0.047** | 17.1% | **0.039** | 0.053 | 0.822 | 1.00 |

## football/greedy [TRUE ZERO-DETECTOR t=0..T] (n=57)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.597** | 100.0% | **0.520** | 0.947 | 0.798 | 3.94 |
| HazardStopNet (Struct-only) | **0.318** | 53.3% | **0.280** | 0.561 | 0.820 | 4.59 |
| HazardStopNet (GNN+Struct) | **0.304** | 50.9% | **0.269** | 0.702 | 0.647 | 6.03 |
| Heuristic: degcap:0.5 | **0.333** | 55.7% | **0.300** | 0.632 | 0.903 | 5.08 |
| Heuristic: Critic V(s) | **0.122** | 20.5% | **0.087** | 0.772 | 0.652 | 9.02 |
| Heuristic: fixed:1 | **0.175** | 29.3% | **0.169** | 0.193 | 0.966 | 1.00 |

