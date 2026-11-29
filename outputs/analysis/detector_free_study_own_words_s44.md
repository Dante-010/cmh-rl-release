# Operating Without the Detection Algorithm: Differentiable HazardStopNet & True Zero-Detector Mode

`HazardStopNet` is trained ONLY on `fit_nodes` of `vote/greedy` by direct gradient ascent on Expected HE,
and evaluated zero-shot across:
1. Held-out `test_nodes` of `vote/greedy`.
2. **Non-modularity detectors** (`walktrap`, `infomap`, `label_propagation`) and unseen graphs (`polb`, `football`).
3. **TRUE Zero-Detector Mode (`t=0..T`)**: 0 detector calls even at `t=0` (local 2-hop PPR/conductance community proxy + `HazardStopNet`).

## words/greedy [No per-step detector] (n=56)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.678** | 100.0% | **0.598** | 1.000 | 0.811 | 1.36 |
| HazardStopNet (Struct-only) | **0.492** | 72.6% | **0.407** | 0.821 | 0.757 | 2.17 |
| HazardStopNet (GNN+Struct) | **0.554** | 81.7% | **0.485** | 0.839 | 0.782 | 1.38 |
| Heuristic: degcap:0.5 | **0.409** | 60.3% | **0.291** | 0.857 | 0.679 | 3.60 |
| Heuristic: Critic V(s) | **0.535** | 78.9% | **0.472** | 0.804 | 0.797 | 1.11 |
| Heuristic: fixed:1 | **0.516** | 76.1% | **0.459** | 0.750 | 0.802 | 1.00 |

## words/louvain [No per-step detector] (n=56)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.675** | 100.0% | **0.594** | 0.964 | 0.805 | 1.20 |
| HazardStopNet (Struct-only) | **0.509** | 75.4% | **0.406** | 0.839 | 0.737 | 2.17 |
| HazardStopNet (GNN+Struct) | **0.573** | 84.8% | **0.494** | 0.875 | 0.775 | 1.51 |
| Heuristic: degcap:0.5 | **0.428** | 63.4% | **0.305** | 0.893 | 0.680 | 3.58 |
| Heuristic: Critic V(s) | **0.618** | 91.5% | **0.537** | 0.893 | 0.790 | 1.20 |
| Heuristic: fixed:1 | **0.615** | 91.1% | **0.543** | 0.857 | 0.803 | 1.00 |

## words/walktrap [No per-step detector] (n=49)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.745** | 100.0% | **0.628** | 0.980 | 0.821 | 1.58 |
| HazardStopNet (Struct-only) | **0.620** | 83.2% | **0.490** | 0.918 | 0.774 | 2.33 |
| HazardStopNet (GNN+Struct) | **0.582** | 78.1% | **0.449** | 0.898 | 0.750 | 2.32 |
| Heuristic: degcap:0.5 | **0.505** | 67.8% | **0.322** | 0.939 | 0.637 | 3.76 |
| Heuristic: Critic V(s) | **0.635** | 85.2% | **0.525** | 0.878 | 0.804 | 1.47 |
| Heuristic: fixed:1 | **0.587** | 78.9% | **0.492** | 0.755 | 0.809 | 1.00 |

## words/infomap [No per-step detector] (n=56)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.040** | 100.0% | **0.020** | 0.179 | 0.226 | 1.70 |
| HazardStopNet (Struct-only) | **0.021** | 51.6% | **0.012** | 0.125 | 0.167 | 1.00 |
| HazardStopNet (GNN+Struct) | **0.015** | 36.8% | **0.006** | 0.125 | 0.119 | 1.14 |
| Heuristic: degcap:0.5 | **0.021** | 51.6% | **0.012** | 0.125 | 0.167 | 1.00 |
| Heuristic: Critic V(s) | **0.015** | 36.8% | **0.006** | 0.125 | 0.119 | 1.14 |
| Heuristic: fixed:1 | **0.021** | 51.6% | **0.012** | 0.125 | 0.167 | 1.00 |

## words/label_propagation [No per-step detector] (n=56)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.000** | 0.0% | **0.000** | 0.089 | 0.000 | 1.00 |
| HazardStopNet (Struct-only) | **0.000** | 0.0% | **0.000** | 0.089 | 0.000 | 1.00 |
| HazardStopNet (GNN+Struct) | **0.000** | 0.0% | **0.000** | 0.089 | 0.000 | 1.00 |
| Heuristic: degcap:0.5 | **0.000** | 0.0% | **0.000** | 0.089 | 0.000 | 1.00 |
| Heuristic: Critic V(s) | **0.000** | 0.0% | **0.000** | 0.089 | 0.000 | 1.00 |
| Heuristic: fixed:1 | **0.000** | 0.0% | **0.000** | 0.089 | 0.000 | 1.00 |

## words/greedy [TRUE ZERO-DETECTOR t=0..T] (n=56)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.580** | 100.0% | **0.460** | 1.000 | 0.742 | 2.41 |
| HazardStopNet (Struct-only) | **0.395** | 68.1% | **0.314** | 0.714 | 0.728 | 2.27 |
| HazardStopNet (GNN+Struct) | **0.348** | 60.0% | **0.276** | 0.821 | 0.685 | 3.87 |
| Heuristic: degcap:0.5 | **0.382** | 65.8% | **0.291** | 0.804 | 0.714 | 3.33 |
| Heuristic: Critic V(s) | **0.353** | 60.9% | **0.287** | 0.875 | 0.700 | 3.96 |
| Heuristic: fixed:1 | **0.298** | 51.3% | **0.223** | 0.500 | 0.667 | 1.00 |

