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
| Oracle (detector every step) | **0.652** | 100.0% | **0.584** | 0.964 | 0.818 | 1.41 |
| HazardStopNet (Struct-only) | **0.530** | 81.2% | **0.448** | 0.857 | 0.782 | 2.17 |
| HazardStopNet (GNN+Struct) | **0.486** | 74.5% | **0.429** | 0.750 | 0.786 | 1.36 |
| Heuristic: degcap:0.5 | **0.413** | 63.3% | **0.296** | 0.857 | 0.688 | 3.60 |
| Heuristic: Critic V(s) | **0.517** | 79.2% | **0.461** | 0.768 | 0.799 | 1.09 |
| Heuristic: fixed:1 | **0.514** | 78.8% | **0.459** | 0.732 | 0.802 | 1.00 |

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
| Oracle (detector every step) | **0.131** | 100.0% | **0.067** | 0.339 | 0.330 | 4.84 |
| HazardStopNet (Struct-only) | **0.084** | 64.4% | **0.037** | 0.232 | 0.246 | 1.54 |
| HazardStopNet (GNN+Struct) | **0.068** | 52.3% | **0.014** | 0.304 | 0.149 | 6.53 |
| Heuristic: degcap:0.5 | **0.085** | 64.7% | **0.031** | 0.250 | 0.242 | 2.07 |
| Heuristic: Critic V(s) | **0.064** | 48.7% | **0.015** | 0.304 | 0.140 | 6.76 |
| Heuristic: fixed:1 | **0.060** | 45.5% | **0.025** | 0.179 | 0.167 | 1.00 |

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

