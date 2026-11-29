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
| HazardStopNet (GNN+Struct) | **0.435** | 72.9% | **0.398** | 0.731 | 0.910 | 3.34 |
| Heuristic: degcap:0.5 | **0.438** | 73.4% | **0.391** | 0.808 | 0.894 | 4.05 |
| Heuristic: Critic V(s) | **0.338** | 56.6% | **0.299** | 0.769 | 0.808 | 6.05 |
| Heuristic: fixed:1 | **0.056** | 9.4% | **0.043** | 0.077 | 0.750 | 1.00 |

## polb/louvain [No per-step detector] (n=52)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.427** | 100.0% | **0.354** | 0.846 | 0.790 | 4.45 |
| HazardStopNet (Struct-only) | **0.227** | 53.1% | **0.192** | 0.481 | 0.748 | 3.32 |
| HazardStopNet (GNN+Struct) | **0.229** | 53.7% | **0.188** | 0.423 | 0.771 | 3.50 |
| Heuristic: degcap:0.5 | **0.242** | 56.6% | **0.216** | 0.442 | 0.888 | 3.39 |
| Heuristic: Critic V(s) | **0.218** | 51.0% | **0.176** | 0.635 | 0.716 | 7.36 |
| Heuristic: fixed:1 | **0.103** | 24.0% | **0.096** | 0.135 | 0.929 | 1.00 |

## polb/walktrap [No per-step detector] (n=52)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.414** | 100.0% | **0.339** | 0.942 | 0.817 | 4.88 |
| HazardStopNet (Struct-only) | **0.153** | 36.9% | **0.125** | 0.346 | 0.691 | 2.83 |
| HazardStopNet (GNN+Struct) | **0.175** | 42.3% | **0.137** | 0.327 | 0.745 | 2.76 |
| Heuristic: degcap:0.5 | **0.200** | 48.4% | **0.157** | 0.365 | 0.782 | 3.00 |
| Heuristic: Critic V(s) | **0.213** | 51.5% | **0.156** | 0.635 | 0.665 | 7.52 |
| Heuristic: fixed:1 | **0.057** | 13.7% | **0.039** | 0.077 | 0.708 | 1.00 |

## polb/infomap [No per-step detector] (n=52)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.407** | 100.0% | **0.321** | 0.962 | 0.786 | 4.98 |
| HazardStopNet (Struct-only) | **0.160** | 39.3% | **0.123** | 0.365 | 0.661 | 3.32 |
| HazardStopNet (GNN+Struct) | **0.156** | 38.4% | **0.108** | 0.308 | 0.639 | 3.62 |
| Heuristic: degcap:0.5 | **0.179** | 44.0% | **0.139** | 0.327 | 0.771 | 3.24 |
| Heuristic: Critic V(s) | **0.195** | 47.8% | **0.137** | 0.673 | 0.630 | 7.89 |
| Heuristic: fixed:1 | **0.040** | 9.8% | **0.029** | 0.058 | 0.722 | 1.00 |

## polb/label_propagation [No per-step detector] (n=52)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.138** | 100.0% | **0.099** | 0.346 | 0.619 | 6.61 |
| HazardStopNet (Struct-only) | **0.052** | 38.1% | **0.040** | 0.135 | 0.571 | 3.00 |
| HazardStopNet (GNN+Struct) | **0.061** | 44.2% | **0.042** | 0.115 | 0.583 | 2.33 |
| Heuristic: degcap:0.5 | **0.050** | 36.3% | **0.035** | 0.096 | 0.700 | 2.60 |
| Heuristic: Critic V(s) | **0.061** | 44.1% | **0.046** | 0.115 | 0.689 | 4.33 |
| Heuristic: fixed:1 | **0.047** | 33.9% | **0.047** | 0.058 | 1.000 | 1.00 |

## polb/greedy [TRUE ZERO-DETECTOR t=0..T] (n=52)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.569** | 100.0% | **0.528** | 0.942 | 0.900 | 2.88 |
| HazardStopNet (Struct-only) | **0.408** | 71.7% | **0.381** | 0.712 | 0.911 | 3.46 |
| HazardStopNet (GNN+Struct) | **0.393** | 69.1% | **0.371** | 0.712 | 0.905 | 3.73 |
| Heuristic: degcap:0.5 | **0.396** | 69.6% | **0.362** | 0.731 | 0.909 | 3.92 |
| Heuristic: Critic V(s) | **0.182** | 31.9% | **0.144** | 0.808 | 0.724 | 6.55 |
| Heuristic: fixed:1 | **0.060** | 10.6% | **0.057** | 0.077 | 0.938 | 1.00 |

