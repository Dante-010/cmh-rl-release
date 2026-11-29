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
| Oracle (detector every step) | **0.676** | 100.0% | **0.604** | 0.982 | 0.829 | 1.25 |
| HazardStopNet (Struct-only) | **0.483** | 71.4% | **0.404** | 0.804 | 0.772 | 2.13 |
| HazardStopNet (GNN+Struct) | **0.541** | 80.0% | **0.479** | 0.821 | 0.801 | 1.52 |
| Heuristic: degcap:0.5 | **0.416** | 61.6% | **0.309** | 0.875 | 0.709 | 3.63 |
| Heuristic: Critic V(s) | **0.563** | 83.2% | **0.496** | 0.821 | 0.807 | 1.07 |
| Heuristic: fixed:1 | **0.549** | 81.2% | **0.485** | 0.786 | 0.803 | 1.00 |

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
| Oracle (detector every step) | **0.036** | 100.0% | **0.019** | 0.161 | 0.222 | 1.56 |
| HazardStopNet (Struct-only) | **0.021** | 58.3% | **0.012** | 0.125 | 0.167 | 1.00 |
| HazardStopNet (GNN+Struct) | **0.009** | 25.0% | **0.004** | 0.107 | 0.083 | 1.00 |
| Heuristic: degcap:0.5 | **0.030** | 83.3% | **0.017** | 0.143 | 0.208 | 1.25 |
| Heuristic: Critic V(s) | **0.009** | 25.0% | **0.004** | 0.107 | 0.083 | 1.00 |
| Heuristic: fixed:1 | **0.021** | 58.3% | **0.012** | 0.125 | 0.167 | 1.00 |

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

