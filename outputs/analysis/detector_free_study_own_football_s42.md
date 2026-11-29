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
| HazardStopNet (GNN+Struct) | **0.400** | 57.7% | **0.372** | 0.649 | 0.880 | 4.11 |
| Heuristic: degcap:0.5 | **0.360** | 51.9% | **0.332** | 0.684 | 0.921 | 5.13 |
| Heuristic: Critic V(s) | **0.319** | 46.0% | **0.272** | 0.772 | 0.757 | 6.34 |
| Heuristic: fixed:1 | **0.350** | 50.5% | **0.344** | 0.386 | 0.983 | 1.00 |

## football/louvain [No per-step detector] (n=57)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.114** | 100.0% | **0.044** | 0.333 | 0.382 | 6.84 |
| HazardStopNet (Struct-only) | **0.041** | 35.6% | **0.004** | 0.088 | 0.083 | 5.00 |
| HazardStopNet (GNN+Struct) | **0.046** | 40.4% | **0.022** | 0.070 | 0.463 | 3.50 |
| Heuristic: degcap:0.5 | **0.046** | 39.9% | **0.008** | 0.088 | 0.180 | 4.40 |
| Heuristic: Critic V(s) | **0.035** | 30.7% | **0.010** | 0.123 | 0.234 | 7.86 |
| Heuristic: fixed:1 | **0.000** | 0.0% | **0.000** | 0.000 | nan | nan |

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
| Oracle (detector every step) | **0.130** | 100.0% | **0.063** | 0.368 | 0.460 | 6.76 |
| HazardStopNet (Struct-only) | **0.045** | 34.5% | **0.007** | 0.088 | 0.170 | 4.80 |
| HazardStopNet (GNN+Struct) | **0.055** | 42.2% | **0.027** | 0.105 | 0.355 | 4.83 |
| Heuristic: degcap:0.5 | **0.046** | 35.1% | **0.007** | 0.088 | 0.170 | 4.40 |
| Heuristic: Critic V(s) | **0.085** | 65.4% | **0.045** | 0.263 | 0.425 | 7.07 |
| Heuristic: fixed:1 | **0.046** | 35.6% | **0.035** | 0.053 | 0.767 | 1.00 |

## football/label_propagation [No per-step detector] (n=57)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.302** | 100.0% | **0.241** | 0.579 | 0.730 | 5.15 |
| HazardStopNet (Struct-only) | **0.073** | 24.1% | **0.035** | 0.140 | 0.406 | 4.62 |
| HazardStopNet (GNN+Struct) | **0.078** | 25.9% | **0.052** | 0.123 | 0.606 | 3.71 |
| Heuristic: degcap:0.5 | **0.065** | 21.5% | **0.026** | 0.123 | 0.396 | 4.57 |
| Heuristic: Critic V(s) | **0.067** | 22.2% | **0.036** | 0.246 | 0.582 | 7.86 |
| Heuristic: fixed:1 | **0.079** | 26.1% | **0.069** | 0.088 | 0.871 | 1.00 |

## football/greedy [TRUE ZERO-DETECTOR t=0..T] (n=57)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.597** | 100.0% | **0.520** | 0.947 | 0.798 | 3.94 |
| HazardStopNet (Struct-only) | **0.318** | 53.3% | **0.280** | 0.561 | 0.820 | 4.59 |
| HazardStopNet (GNN+Struct) | **0.319** | 53.4% | **0.284** | 0.737 | 0.668 | 6.02 |
| Heuristic: degcap:0.5 | **0.333** | 55.7% | **0.300** | 0.632 | 0.903 | 5.08 |
| Heuristic: Critic V(s) | **0.122** | 20.5% | **0.087** | 0.772 | 0.652 | 9.02 |
| Heuristic: fixed:1 | **0.175** | 29.3% | **0.169** | 0.193 | 0.966 | 1.00 |

