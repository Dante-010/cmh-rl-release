# Operating Without the Detection Algorithm: Differentiable HazardStopNet & True Zero-Detector Mode

`HazardStopNet` is trained ONLY on `fit_nodes` of `vote/greedy` by direct gradient ascent on Expected HE,
and evaluated zero-shot across:
1. Held-out `test_nodes` of `vote/greedy`.
2. **Non-modularity detectors** (`walktrap`, `infomap`, `label_propagation`) and unseen graphs (`polb`, `football`).
3. **TRUE Zero-Detector Mode (`t=0..T`)**: 0 detector calls even at `t=0` (local 2-hop PPR/conductance community proxy + `HazardStopNet`).

## polb/greedy [No per-step detector] (n=52)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.597** | 100.0% | **0.532** | 0.981 | 0.855 | 2.88 |
| HazardStopNet (Struct-only) | **0.448** | 75.1% | **0.414** | 0.808 | 0.864 | 3.43 |
| HazardStopNet (GNN+Struct) | **0.434** | 72.7% | **0.397** | 0.731 | 0.910 | 3.37 |
| Heuristic: degcap:0.5 | **0.438** | 73.4% | **0.391** | 0.808 | 0.894 | 4.05 |
| Heuristic: Critic V(s) | **0.338** | 56.6% | **0.299** | 0.769 | 0.808 | 6.05 |
| Heuristic: fixed:1 | **0.056** | 9.4% | **0.043** | 0.077 | 0.750 | 1.00 |

## polb/louvain [No per-step detector] (n=52)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.429** | 100.0% | **0.358** | 0.885 | 0.804 | 4.67 |
| HazardStopNet (Struct-only) | **0.220** | 51.2% | **0.183** | 0.481 | 0.724 | 3.36 |
| HazardStopNet (GNN+Struct) | **0.247** | 57.6% | **0.194** | 0.481 | 0.738 | 3.60 |
| Heuristic: degcap:0.5 | **0.264** | 61.6% | **0.224** | 0.481 | 0.840 | 3.44 |
| Heuristic: Critic V(s) | **0.227** | 52.8% | **0.176** | 0.673 | 0.682 | 7.31 |
| Heuristic: fixed:1 | **0.071** | 16.4% | **0.063** | 0.096 | 0.900 | 1.00 |

## polb/walktrap [No per-step detector] (n=52)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.414** | 100.0% | **0.339** | 0.942 | 0.817 | 4.88 |
| HazardStopNet (Struct-only) | **0.153** | 36.9% | **0.125** | 0.346 | 0.691 | 2.83 |
| HazardStopNet (GNN+Struct) | **0.173** | 41.8% | **0.136** | 0.327 | 0.736 | 2.82 |
| Heuristic: degcap:0.5 | **0.200** | 48.4% | **0.157** | 0.365 | 0.782 | 3.00 |
| Heuristic: Critic V(s) | **0.213** | 51.5% | **0.156** | 0.635 | 0.665 | 7.52 |
| Heuristic: fixed:1 | **0.057** | 13.7% | **0.039** | 0.077 | 0.708 | 1.00 |

## polb/infomap [No per-step detector] (n=52)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.404** | 100.0% | **0.319** | 0.962 | 0.788 | 4.98 |
| HazardStopNet (Struct-only) | **0.157** | 38.8% | **0.115** | 0.365 | 0.626 | 3.32 |
| HazardStopNet (GNN+Struct) | **0.151** | 37.4% | **0.099** | 0.308 | 0.588 | 3.69 |
| Heuristic: degcap:0.5 | **0.170** | 42.0% | **0.129** | 0.308 | 0.756 | 3.31 |
| Heuristic: Critic V(s) | **0.191** | 47.4% | **0.129** | 0.673 | 0.611 | 7.89 |
| Heuristic: fixed:1 | **0.040** | 9.9% | **0.029** | 0.058 | 0.722 | 1.00 |

## polb/label_propagation [No per-step detector] (n=52)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.238** | 100.0% | **0.166** | 0.442 | 0.636 | 5.57 |
| HazardStopNet (Struct-only) | **0.063** | 26.6% | **0.032** | 0.173 | 0.333 | 3.67 |
| HazardStopNet (GNN+Struct) | **0.081** | 34.2% | **0.039** | 0.173 | 0.380 | 2.78 |
| Heuristic: degcap:0.5 | **0.087** | 36.7% | **0.050** | 0.154 | 0.552 | 2.12 |
| Heuristic: Critic V(s) | **0.112** | 47.2% | **0.063** | 0.269 | 0.477 | 5.29 |
| Heuristic: fixed:1 | **0.105** | 44.0% | **0.083** | 0.135 | 0.786 | 1.00 |

## polb/greedy [TRUE ZERO-DETECTOR t=0..T] (n=52)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.569** | 100.0% | **0.528** | 0.942 | 0.900 | 2.88 |
| HazardStopNet (Struct-only) | **0.408** | 71.7% | **0.381** | 0.712 | 0.911 | 3.46 |
| HazardStopNet (GNN+Struct) | **0.392** | 68.9% | **0.370** | 0.712 | 0.906 | 3.68 |
| Heuristic: degcap:0.5 | **0.396** | 69.6% | **0.362** | 0.731 | 0.909 | 3.92 |
| Heuristic: Critic V(s) | **0.182** | 31.9% | **0.144** | 0.808 | 0.724 | 6.55 |
| Heuristic: fixed:1 | **0.060** | 10.6% | **0.057** | 0.077 | 0.938 | 1.00 |

