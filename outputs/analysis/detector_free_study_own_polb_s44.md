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
| Oracle (detector every step) | **0.426** | 100.0% | **0.341** | 0.865 | 0.771 | 4.56 |
| HazardStopNet (Struct-only) | **0.236** | 55.4% | **0.192** | 0.500 | 0.691 | 3.35 |
| HazardStopNet (GNN+Struct) | **0.243** | 57.2% | **0.190** | 0.423 | 0.757 | 3.27 |
| Heuristic: degcap:0.5 | **0.233** | 54.8% | **0.186** | 0.423 | 0.801 | 3.68 |
| Heuristic: Critic V(s) | **0.224** | 52.6% | **0.170** | 0.654 | 0.694 | 7.35 |
| Heuristic: fixed:1 | **0.071** | 16.6% | **0.050** | 0.096 | 0.700 | 1.00 |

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
| Oracle (detector every step) | **0.417** | 100.0% | **0.333** | 0.962 | 0.794 | 4.94 |
| HazardStopNet (Struct-only) | **0.178** | 42.7% | **0.137** | 0.404 | 0.662 | 3.19 |
| HazardStopNet (GNN+Struct) | **0.163** | 39.1% | **0.114** | 0.327 | 0.630 | 3.00 |
| Heuristic: degcap:0.5 | **0.191** | 45.7% | **0.150** | 0.346 | 0.783 | 3.17 |
| Heuristic: Critic V(s) | **0.204** | 48.9% | **0.144** | 0.692 | 0.628 | 7.61 |
| Heuristic: fixed:1 | **0.040** | 9.6% | **0.029** | 0.058 | 0.722 | 1.00 |

## polb/label_propagation [No per-step detector] (n=52)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.127** | 100.0% | **0.104** | 0.250 | 0.746 | 5.38 |
| HazardStopNet (Struct-only) | **0.044** | 34.4% | **0.035** | 0.115 | 0.500 | 3.83 |
| HazardStopNet (GNN+Struct) | **0.067** | 52.8% | **0.047** | 0.115 | 0.565 | 2.67 |
| Heuristic: degcap:0.5 | **0.067** | 53.0% | **0.042** | 0.115 | 0.601 | 2.33 |
| Heuristic: Critic V(s) | **0.069** | 54.7% | **0.047** | 0.135 | 0.578 | 4.29 |
| Heuristic: fixed:1 | **0.105** | 82.5% | **0.091** | 0.135 | 0.869 | 1.00 |

## polb/greedy [TRUE ZERO-DETECTOR t=0..T] (n=52)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.569** | 100.0% | **0.528** | 0.942 | 0.900 | 2.88 |
| HazardStopNet (Struct-only) | **0.408** | 71.7% | **0.381** | 0.712 | 0.911 | 3.46 |
| HazardStopNet (GNN+Struct) | **0.392** | 68.9% | **0.370** | 0.712 | 0.906 | 3.68 |
| Heuristic: degcap:0.5 | **0.396** | 69.6% | **0.362** | 0.731 | 0.909 | 3.92 |
| Heuristic: Critic V(s) | **0.182** | 31.9% | **0.144** | 0.808 | 0.724 | 6.55 |
| Heuristic: fixed:1 | **0.060** | 10.6% | **0.057** | 0.077 | 0.938 | 1.00 |

