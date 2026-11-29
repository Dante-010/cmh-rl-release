# Operating Without the Detection Algorithm: Differentiable HazardStopNet & True Zero-Detector Mode

`HazardStopNet` is trained ONLY on `fit_nodes` of `vote/greedy` by direct gradient ascent on Expected HE,
and evaluated zero-shot across:
1. Held-out `test_nodes` of `vote/greedy`.
2. **Non-modularity detectors** (`walktrap`, `infomap`, `label_propagation`) and unseen graphs (`polb`, `football`).
3. **TRUE Zero-Detector Mode (`t=0..T`)**: 0 detector calls even at `t=0` (local 2-hop PPR/conductance community proxy + `HazardStopNet`).

## kar/greedy [No per-step detector] (n=17)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.542** | 100.0% | **0.477** | 1.000 | 0.871 | 1.94 |
| HazardStopNet (Struct-only) | **0.320** | 59.1% | **0.306** | 0.588 | 0.967 | 1.10 |
| HazardStopNet (GNN+Struct) | **0.289** | 53.3% | **0.263** | 0.588 | 0.892 | 1.20 |
| Heuristic: degcap:0.5 | **0.462** | 85.2% | **0.391** | 0.941 | 0.852 | 2.38 |
| Heuristic: Critic V(s) | **0.360** | 66.3% | **0.316** | 0.706 | 0.862 | 1.83 |
| Heuristic: fixed:1 | **0.275** | 50.6% | **0.260** | 0.529 | 0.963 | 1.00 |

## kar/louvain [No per-step detector] (n=17)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.286** | 100.0% | **0.206** | 0.706 | 0.697 | 3.17 |
| HazardStopNet (Struct-only) | **0.103** | 36.0% | **0.081** | 0.235 | 0.875 | 1.00 |
| HazardStopNet (GNN+Struct) | **0.164** | 57.4% | **0.125** | 0.353 | 0.847 | 1.83 |
| Heuristic: degcap:0.5 | **0.184** | 64.4% | **0.149** | 0.412 | 0.833 | 2.43 |
| Heuristic: Critic V(s) | **0.141** | 49.3% | **0.100** | 0.294 | 0.800 | 2.00 |
| Heuristic: fixed:1 | **0.103** | 36.0% | **0.081** | 0.235 | 0.875 | 1.00 |

## kar/walktrap [No per-step detector] (n=17)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.197** | 100.0% | **0.130** | 0.412 | 0.750 | 2.71 |
| HazardStopNet (Struct-only) | **0.088** | 44.7% | **0.066** | 0.176 | 0.833 | 1.00 |
| HazardStopNet (GNN+Struct) | **0.088** | 44.7% | **0.066** | 0.176 | 0.833 | 1.00 |
| Heuristic: degcap:0.5 | **0.123** | 62.2% | **0.060** | 0.294 | 0.600 | 3.40 |
| Heuristic: Critic V(s) | **0.088** | 44.7% | **0.066** | 0.176 | 0.833 | 1.00 |
| Heuristic: fixed:1 | **0.088** | 44.7% | **0.066** | 0.176 | 0.833 | 1.00 |

## kar/infomap [No per-step detector] (n=17)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.324** | 100.0% | **0.253** | 0.706 | 0.748 | 2.92 |
| HazardStopNet (Struct-only) | **0.216** | 66.6% | **0.201** | 0.412 | 0.952 | 1.00 |
| HazardStopNet (GNN+Struct) | **0.216** | 66.6% | **0.201** | 0.412 | 0.952 | 1.00 |
| Heuristic: degcap:0.5 | **0.157** | 48.4% | **0.141** | 0.353 | 0.909 | 1.83 |
| Heuristic: Critic V(s) | **0.216** | 66.6% | **0.201** | 0.412 | 0.952 | 1.00 |
| Heuristic: fixed:1 | **0.216** | 66.6% | **0.201** | 0.412 | 0.952 | 1.00 |

## kar/label_propagation [No per-step detector] (n=17)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.270** | 100.0% | **0.157** | 0.471 | 0.532 | 3.25 |
| HazardStopNet (Struct-only) | **0.127** | 47.2% | **0.094** | 0.176 | 0.750 | 1.00 |
| HazardStopNet (GNN+Struct) | **0.127** | 47.2% | **0.094** | 0.176 | 0.750 | 1.00 |
| Heuristic: degcap:0.5 | **0.098** | 36.3% | **0.049** | 0.176 | 0.444 | 1.67 |
| Heuristic: Critic V(s) | **0.201** | 74.5% | **0.136** | 0.294 | 0.672 | 2.20 |
| Heuristic: fixed:1 | **0.127** | 47.2% | **0.094** | 0.176 | 0.750 | 1.00 |

## kar/greedy [TRUE ZERO-DETECTOR t=0..T] (n=17)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.431** | 100.0% | **0.363** | 0.882 | 0.832 | 2.47 |
| HazardStopNet (Struct-only) | **0.191** | 44.4% | **0.176** | 0.412 | 0.952 | 1.00 |
| HazardStopNet (GNN+Struct) | **0.191** | 44.4% | **0.176** | 0.412 | 0.952 | 1.00 |
| Heuristic: degcap:0.5 | **0.361** | 83.7% | **0.290** | 0.765 | 0.818 | 2.31 |
| Heuristic: Critic V(s) | **0.230** | 53.5% | **0.201** | 0.471 | 0.913 | 1.38 |
| Heuristic: fixed:1 | **0.191** | 44.4% | **0.176** | 0.412 | 0.952 | 1.00 |

