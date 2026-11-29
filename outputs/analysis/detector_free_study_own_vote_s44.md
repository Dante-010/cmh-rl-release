# Operating Without the Detection Algorithm: Differentiable HazardStopNet & True Zero-Detector Mode

`HazardStopNet` is trained ONLY on `fit_nodes` of `vote/greedy` by direct gradient ascent on Expected HE,
and evaluated zero-shot across:
1. Held-out `test_nodes` of `vote/greedy`.
2. **Non-modularity detectors** (`walktrap`, `infomap`, `label_propagation`) and unseen graphs (`polb`, `football`).
3. **TRUE Zero-Detector Mode (`t=0..T`)**: 0 detector calls even at `t=0` (local 2-hop PPR/conductance community proxy + `HazardStopNet`).

## vote/greedy [No per-step detector] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.373** | 100.0% | **0.344** | 0.763 | 0.947 | 2.00 |
| HazardStopNet (Struct-only) | **0.242** | 64.9% | **0.215** | 0.630 | 0.937 | 2.77 |
| HazardStopNet (GNN+Struct) | **0.283** | 76.0% | **0.259** | 0.643 | 0.947 | 1.68 |
| Heuristic: degcap:0.5 | **0.234** | 62.9% | **0.212** | 0.613 | 0.934 | 2.74 |
| Heuristic: Critic V(s) | **0.176** | 47.1% | **0.152** | 0.617 | 0.941 | 4.47 |
| Heuristic: fixed:1 | **0.163** | 43.8% | **0.139** | 0.423 | 0.921 | 1.00 |

## vote/louvain [No per-step detector] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.374** | 100.0% | **0.356** | 0.817 | 0.956 | 2.50 |
| HazardStopNet (Struct-only) | **0.202** | 53.9% | **0.187** | 0.583 | 0.950 | 2.64 |
| HazardStopNet (GNN+Struct) | **0.227** | 60.8% | **0.213** | 0.570 | 0.952 | 1.63 |
| Heuristic: degcap:0.5 | **0.225** | 60.0% | **0.209** | 0.610 | 0.947 | 2.85 |
| Heuristic: Critic V(s) | **0.159** | 42.6% | **0.147** | 0.697 | 0.957 | 4.96 |
| Heuristic: fixed:1 | **0.198** | 53.0% | **0.187** | 0.470 | 0.952 | 1.00 |

## vote/walktrap [No per-step detector] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.353** | 100.0% | **0.337** | 0.827 | 0.920 | 2.80 |
| HazardStopNet (Struct-only) | **0.198** | 56.1% | **0.182** | 0.593 | 0.896 | 2.94 |
| HazardStopNet (GNN+Struct) | **0.211** | 59.7% | **0.199** | 0.533 | 0.904 | 1.52 |
| Heuristic: degcap:0.5 | **0.210** | 59.4% | **0.195** | 0.587 | 0.895 | 2.96 |
| Heuristic: Critic V(s) | **0.161** | 45.7% | **0.150** | 0.750 | 0.910 | 5.22 |
| Heuristic: fixed:1 | **0.173** | 49.1% | **0.163** | 0.433 | 0.888 | 1.00 |

## vote/infomap [No per-step detector] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.446** | 100.0% | **0.403** | 0.873 | 0.896 | 1.98 |
| HazardStopNet (Struct-only) | **0.275** | 61.7% | **0.223** | 0.727 | 0.847 | 3.00 |
| HazardStopNet (GNN+Struct) | **0.323** | 72.5% | **0.290** | 0.677 | 0.895 | 1.37 |
| Heuristic: degcap:0.5 | **0.299** | 67.0% | **0.246** | 0.753 | 0.843 | 3.23 |
| Heuristic: Critic V(s) | **0.264** | 59.1% | **0.231** | 0.807 | 0.896 | 4.34 |
| Heuristic: fixed:1 | **0.286** | 64.1% | **0.254** | 0.587 | 0.883 | 1.00 |

## vote/label_propagation [No per-step detector] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.281** | 100.0% | **0.274** | 0.587 | 0.977 | 3.11 |
| HazardStopNet (Struct-only) | **0.139** | 49.4% | **0.131** | 0.393 | 0.965 | 2.69 |
| HazardStopNet (GNN+Struct) | **0.130** | 46.3% | **0.124** | 0.343 | 0.970 | 1.72 |
| Heuristic: degcap:0.5 | **0.152** | 54.2% | **0.146** | 0.400 | 0.969 | 2.89 |
| Heuristic: Critic V(s) | **0.104** | 36.9% | **0.099** | 0.423 | 0.972 | 4.89 |
| Heuristic: fixed:1 | **0.141** | 50.4% | **0.138** | 0.310 | 0.978 | 1.00 |

## vote/greedy [TRUE ZERO-DETECTOR t=0..T] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.227** | 100.0% | **0.187** | 0.463 | 0.697 | 2.42 |
| HazardStopNet (Struct-only) | **0.115** | 50.6% | **0.087** | 0.303 | 0.634 | 3.00 |
| HazardStopNet (GNN+Struct) | **0.146** | 64.5% | **0.120** | 0.317 | 0.658 | 2.05 |
| Heuristic: degcap:0.5 | **0.124** | 54.7% | **0.093** | 0.333 | 0.629 | 3.58 |
| Heuristic: Critic V(s) | **0.099** | 43.7% | **0.071** | 0.367 | 0.637 | 5.74 |
| Heuristic: fixed:1 | **0.116** | 51.3% | **0.091** | 0.270 | 0.607 | 1.00 |

