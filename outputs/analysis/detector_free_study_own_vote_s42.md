# Operating Without the Detection Algorithm: Differentiable HazardStopNet & True Zero-Detector Mode

`HazardStopNet` is trained ONLY on `fit_nodes` of `vote/greedy` by direct gradient ascent on Expected HE,
and evaluated zero-shot across:
1. Held-out `test_nodes` of `vote/greedy`.
2. **Non-modularity detectors** (`walktrap`, `infomap`, `label_propagation`) and unseen graphs (`polb`, `football`).
3. **TRUE Zero-Detector Mode (`t=0..T`)**: 0 detector calls even at `t=0` (local 2-hop PPR/conductance community proxy + `HazardStopNet`).

## vote/greedy [No per-step detector] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.381** | 100.0% | **0.363** | 0.767 | 0.947 | 2.13 |
| HazardStopNet (Struct-only) | **0.243** | 63.8% | **0.224** | 0.637 | 0.930 | 3.06 |
| HazardStopNet (GNN+Struct) | **0.311** | 81.6% | **0.294** | 0.643 | 0.944 | 1.86 |
| Heuristic: degcap:0.5 | **0.227** | 59.6% | **0.210** | 0.583 | 0.928 | 3.59 |
| Heuristic: Critic V(s) | **0.168** | 44.0% | **0.152** | 0.597 | 0.938 | 4.50 |
| Heuristic: fixed:1 | **0.162** | 42.6% | **0.147** | 0.397 | 0.914 | 1.00 |

## vote/louvain [No per-step detector] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.416** | 100.0% | **0.401** | 0.837 | 0.962 | 2.55 |
| HazardStopNet (Struct-only) | **0.229** | 55.1% | **0.208** | 0.633 | 0.929 | 3.49 |
| HazardStopNet (GNN+Struct) | **0.242** | 58.1% | **0.229** | 0.557 | 0.952 | 1.68 |
| Heuristic: degcap:0.5 | **0.249** | 59.9% | **0.229** | 0.627 | 0.928 | 3.19 |
| Heuristic: Critic V(s) | **0.203** | 48.8% | **0.191** | 0.743 | 0.953 | 5.56 |
| Heuristic: fixed:1 | **0.228** | 54.8% | **0.216** | 0.483 | 0.950 | 1.00 |

## vote/walktrap [No per-step detector] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.361** | 100.0% | **0.348** | 0.803 | 0.949 | 3.29 |
| HazardStopNet (Struct-only) | **0.221** | 61.2% | **0.204** | 0.623 | 0.925 | 3.43 |
| HazardStopNet (GNN+Struct) | **0.229** | 63.4% | **0.216** | 0.540 | 0.928 | 1.55 |
| Heuristic: degcap:0.5 | **0.219** | 60.5% | **0.204** | 0.573 | 0.923 | 3.31 |
| Heuristic: Critic V(s) | **0.170** | 47.0% | **0.156** | 0.737 | 0.929 | 5.81 |
| Heuristic: fixed:1 | **0.179** | 49.6% | **0.168** | 0.417 | 0.914 | 1.00 |

## vote/infomap [No per-step detector] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.437** | 100.0% | **0.399** | 0.833 | 0.900 | 2.51 |
| HazardStopNet (Struct-only) | **0.272** | 62.3% | **0.229** | 0.703 | 0.859 | 3.89 |
| HazardStopNet (GNN+Struct) | **0.273** | 62.4% | **0.247** | 0.583 | 0.894 | 1.88 |
| Heuristic: degcap:0.5 | **0.292** | 66.8% | **0.248** | 0.707 | 0.854 | 3.82 |
| Heuristic: Critic V(s) | **0.197** | 45.0% | **0.171** | 0.743 | 0.905 | 6.24 |
| Heuristic: fixed:1 | **0.245** | 55.9% | **0.219** | 0.493 | 0.879 | 1.00 |

## vote/label_propagation [No per-step detector] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.292** | 100.0% | **0.286** | 0.587 | 0.982 | 3.73 |
| HazardStopNet (Struct-only) | **0.147** | 50.4% | **0.141** | 0.387 | 0.971 | 2.72 |
| HazardStopNet (GNN+Struct) | **0.157** | 53.7% | **0.152** | 0.353 | 0.976 | 2.12 |
| Heuristic: degcap:0.5 | **0.158** | 53.9% | **0.152** | 0.377 | 0.970 | 2.75 |
| Heuristic: Critic V(s) | **0.113** | 38.7% | **0.108** | 0.440 | 0.961 | 6.03 |
| Heuristic: fixed:1 | **0.153** | 52.2% | **0.148** | 0.297 | 0.973 | 1.00 |

## vote/greedy [TRUE ZERO-DETECTOR t=0..T] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.247** | 100.0% | **0.208** | 0.450 | 0.752 | 2.50 |
| HazardStopNet (Struct-only) | **0.113** | 45.6% | **0.086** | 0.290 | 0.694 | 5.09 |
| HazardStopNet (GNN+Struct) | **0.151** | 61.2% | **0.122** | 0.297 | 0.702 | 3.24 |
| Heuristic: degcap:0.5 | **0.128** | 52.0% | **0.099** | 0.310 | 0.693 | 4.65 |
| Heuristic: Critic V(s) | **0.095** | 38.5% | **0.066** | 0.347 | 0.666 | 7.87 |
| Heuristic: fixed:1 | **0.125** | 50.7% | **0.099** | 0.247 | 0.662 | 1.00 |

