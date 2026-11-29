# Operating Without the Detection Algorithm: Differentiable HazardStopNet & True Zero-Detector Mode

`HazardStopNet` is trained ONLY on `fit_nodes` of `vote/greedy` by direct gradient ascent on Expected HE,
and evaluated zero-shot across:
1. Held-out `test_nodes` of `vote/greedy`.
2. **Non-modularity detectors** (`walktrap`, `infomap`, `label_propagation`) and unseen graphs (`polb`, `football`).
3. **TRUE Zero-Detector Mode (`t=0..T`)**: 0 detector calls even at `t=0` (local 2-hop PPR/conductance community proxy + `HazardStopNet`).

## vote/greedy [No per-step detector] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.384** | 100.0% | **0.368** | 0.767 | 0.959 | 2.07 |
| HazardStopNet (Struct-only) | **0.253** | 65.9% | **0.240** | 0.627 | 0.956 | 2.63 |
| HazardStopNet (GNN+Struct) | **0.289** | 75.1% | **0.278** | 0.627 | 0.962 | 1.78 |
| Heuristic: degcap:0.5 | **0.239** | 62.3% | **0.227** | 0.607 | 0.951 | 2.90 |
| Heuristic: Critic V(s) | **0.151** | 39.3% | **0.142** | 0.587 | 0.957 | 4.58 |
| Heuristic: fixed:1 | **0.149** | 38.8% | **0.140** | 0.387 | 0.946 | 1.00 |

## vote/louvain [No per-step detector] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.384** | 100.0% | **0.368** | 0.837 | 0.962 | 2.64 |
| HazardStopNet (Struct-only) | **0.199** | 51.8% | **0.184** | 0.557 | 0.949 | 2.80 |
| HazardStopNet (GNN+Struct) | **0.221** | 57.5% | **0.213** | 0.527 | 0.969 | 1.35 |
| Heuristic: degcap:0.5 | **0.211** | 54.9% | **0.196** | 0.577 | 0.945 | 3.14 |
| Heuristic: Critic V(s) | **0.170** | 44.4% | **0.160** | 0.713 | 0.949 | 4.72 |
| Heuristic: fixed:1 | **0.201** | 52.5% | **0.194** | 0.463 | 0.969 | 1.00 |

## vote/walktrap [No per-step detector] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.369** | 100.0% | **0.358** | 0.853 | 0.946 | 2.96 |
| HazardStopNet (Struct-only) | **0.232** | 62.9% | **0.225** | 0.627 | 0.946 | 2.73 |
| HazardStopNet (GNN+Struct) | **0.229** | 62.1% | **0.225** | 0.557 | 0.952 | 1.61 |
| Heuristic: degcap:0.5 | **0.241** | 65.2% | **0.231** | 0.633 | 0.937 | 2.99 |
| Heuristic: Critic V(s) | **0.163** | 44.1% | **0.158** | 0.770 | 0.945 | 5.25 |
| Heuristic: fixed:1 | **0.165** | 44.8% | **0.161** | 0.420 | 0.938 | 1.00 |

## vote/infomap [No per-step detector] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.445** | 100.0% | **0.403** | 0.863 | 0.886 | 2.37 |
| HazardStopNet (Struct-only) | **0.284** | 64.0% | **0.235** | 0.690 | 0.841 | 3.27 |
| HazardStopNet (GNN+Struct) | **0.290** | 65.3% | **0.268** | 0.617 | 0.901 | 1.62 |
| Heuristic: degcap:0.5 | **0.288** | 64.9% | **0.238** | 0.710 | 0.829 | 3.38 |
| Heuristic: Critic V(s) | **0.234** | 52.7% | **0.209** | 0.780 | 0.903 | 4.74 |
| Heuristic: fixed:1 | **0.253** | 56.9% | **0.231** | 0.513 | 0.887 | 1.00 |

## vote/label_propagation [No per-step detector] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.336** | 100.0% | **0.329** | 0.677 | 0.971 | 2.90 |
| HazardStopNet (Struct-only) | **0.174** | 51.8% | **0.166** | 0.440 | 0.958 | 2.48 |
| HazardStopNet (GNN+Struct) | **0.194** | 57.7% | **0.190** | 0.420 | 0.970 | 1.52 |
| Heuristic: degcap:0.5 | **0.178** | 52.9% | **0.170** | 0.450 | 0.960 | 2.96 |
| Heuristic: Critic V(s) | **0.130** | 38.7% | **0.125** | 0.500 | 0.951 | 4.75 |
| Heuristic: fixed:1 | **0.187** | 55.5% | **0.183** | 0.380 | 0.974 | 1.00 |

## vote/greedy [TRUE ZERO-DETECTOR t=0..T] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.241** | 100.0% | **0.207** | 0.463 | 0.729 | 2.81 |
| HazardStopNet (Struct-only) | **0.131** | 54.1% | **0.105** | 0.310 | 0.664 | 3.73 |
| HazardStopNet (GNN+Struct) | **0.142** | 58.7% | **0.119** | 0.297 | 0.669 | 2.56 |
| Heuristic: degcap:0.5 | **0.108** | 44.8% | **0.087** | 0.287 | 0.647 | 4.33 |
| Heuristic: Critic V(s) | **0.092** | 38.2% | **0.069** | 0.377 | 0.654 | 7.30 |
| Heuristic: fixed:1 | **0.128** | 53.0% | **0.106** | 0.257 | 0.631 | 1.00 |

