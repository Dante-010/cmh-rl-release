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

## vote/greedy [TRUE ZERO-DETECTOR t=0..T] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.241** | 100.0% | **0.207** | 0.463 | 0.729 | 2.81 |
| HazardStopNet (Struct-only) | **0.131** | 54.1% | **0.105** | 0.310 | 0.664 | 3.73 |
| HazardStopNet (GNN+Struct) | **0.142** | 58.7% | **0.119** | 0.297 | 0.669 | 2.56 |
| Heuristic: degcap:0.5 | **0.108** | 44.8% | **0.087** | 0.287 | 0.647 | 4.33 |
| Heuristic: Critic V(s) | **0.092** | 38.2% | **0.069** | 0.377 | 0.654 | 7.30 |
| Heuristic: fixed:1 | **0.128** | 53.0% | **0.106** | 0.257 | 0.631 | 1.00 |

## vote/walktrap [No per-step detector] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.369** | 100.0% | **0.358** | 0.853 | 0.946 | 2.96 |
| HazardStopNet (Struct-only) | **0.232** | 62.9% | **0.225** | 0.627 | 0.946 | 2.73 |
| HazardStopNet (GNN+Struct) | **0.229** | 62.1% | **0.225** | 0.557 | 0.952 | 1.61 |
| Heuristic: degcap:0.5 | **0.241** | 65.2% | **0.231** | 0.633 | 0.937 | 2.99 |
| Heuristic: Critic V(s) | **0.163** | 44.1% | **0.158** | 0.770 | 0.945 | 5.25 |
| Heuristic: fixed:1 | **0.165** | 44.8% | **0.161** | 0.420 | 0.938 | 1.00 |

## vote/walktrap [TRUE ZERO-DETECTOR t=0..T] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.207** | 100.0% | **0.176** | 0.490 | 0.720 | 4.17 |
| HazardStopNet (Struct-only) | **0.109** | 52.4% | **0.090** | 0.283 | 0.665 | 2.40 |
| HazardStopNet (GNN+Struct) | **0.118** | 56.8% | **0.101** | 0.273 | 0.670 | 1.79 |
| Heuristic: degcap:0.5 | **0.120** | 58.1% | **0.096** | 0.313 | 0.647 | 2.52 |
| Heuristic: Critic V(s) | **0.087** | 41.9% | **0.073** | 0.400 | 0.708 | 7.33 |
| Heuristic: fixed:1 | **0.094** | 45.2% | **0.080** | 0.223 | 0.626 | 1.00 |

## vote/infomap [No per-step detector] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.445** | 100.0% | **0.403** | 0.863 | 0.886 | 2.37 |
| HazardStopNet (Struct-only) | **0.284** | 64.0% | **0.235** | 0.690 | 0.841 | 3.27 |
| HazardStopNet (GNN+Struct) | **0.290** | 65.3% | **0.268** | 0.617 | 0.901 | 1.62 |
| Heuristic: degcap:0.5 | **0.288** | 64.9% | **0.238** | 0.710 | 0.829 | 3.38 |
| Heuristic: Critic V(s) | **0.234** | 52.7% | **0.209** | 0.780 | 0.903 | 4.74 |
| Heuristic: fixed:1 | **0.253** | 56.9% | **0.231** | 0.513 | 0.887 | 1.00 |

## vote/infomap [TRUE ZERO-DETECTOR t=0..T] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.346** | 100.0% | **0.298** | 0.660 | 0.776 | 3.16 |
| HazardStopNet (Struct-only) | **0.228** | 65.9% | **0.186** | 0.500 | 0.736 | 3.08 |
| HazardStopNet (GNN+Struct) | **0.225** | 65.2% | **0.192** | 0.453 | 0.739 | 2.18 |
| Heuristic: degcap:0.5 | **0.208** | 60.1% | **0.167** | 0.493 | 0.717 | 3.53 |
| Heuristic: Critic V(s) | **0.155** | 44.8% | **0.123** | 0.603 | 0.733 | 7.10 |
| Heuristic: fixed:1 | **0.202** | 58.3% | **0.172** | 0.380 | 0.721 | 1.00 |

## vote/label_propagation [No per-step detector] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.336** | 100.0% | **0.329** | 0.677 | 0.971 | 2.90 |
| HazardStopNet (Struct-only) | **0.174** | 51.8% | **0.166** | 0.440 | 0.958 | 2.48 |
| HazardStopNet (GNN+Struct) | **0.194** | 57.7% | **0.190** | 0.420 | 0.970 | 1.52 |
| Heuristic: degcap:0.5 | **0.178** | 52.9% | **0.170** | 0.450 | 0.960 | 2.96 |
| Heuristic: Critic V(s) | **0.130** | 38.7% | **0.125** | 0.500 | 0.951 | 4.75 |
| Heuristic: fixed:1 | **0.187** | 55.5% | **0.183** | 0.380 | 0.974 | 1.00 |

## vote/label_propagation [TRUE ZERO-DETECTOR t=0..T] (n=300)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.273** | 100.0% | **0.241** | 0.540 | 0.763 | 2.69 |
| HazardStopNet (Struct-only) | **0.126** | 46.1% | **0.105** | 0.330 | 0.695 | 2.59 |
| HazardStopNet (GNN+Struct) | **0.140** | 51.3% | **0.122** | 0.333 | 0.705 | 2.20 |
| Heuristic: degcap:0.5 | **0.122** | 44.8% | **0.103** | 0.333 | 0.697 | 2.76 |
| Heuristic: Critic V(s) | **0.083** | 30.6% | **0.068** | 0.367 | 0.693 | 5.84 |
| Heuristic: fixed:1 | **0.155** | 56.7% | **0.140** | 0.310 | 0.717 | 1.00 |

## polb/greedy [No per-step detector] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.584** | 100.0% | **0.523** | 0.971 | 0.859 | 3.01 |
| HazardStopNet (Struct-only) | **0.352** | 60.2% | **0.312** | 0.657 | 0.893 | 4.30 |
| HazardStopNet (GNN+Struct) | **0.050** | 8.6% | **0.044** | 0.067 | 0.857 | 1.00 |
| Heuristic: degcap:0.5 | **0.412** | 70.4% | **0.362** | 0.762 | 0.880 | 4.19 |
| Heuristic: Critic V(s) | **0.306** | 52.3% | **0.279** | 0.724 | 0.817 | 6.21 |
| Heuristic: fixed:1 | **0.050** | 8.6% | **0.044** | 0.067 | 0.857 | 1.00 |

## polb/greedy [TRUE ZERO-DETECTOR t=0..T] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.557** | 100.0% | **0.520** | 0.924 | 0.911 | 3.02 |
| HazardStopNet (Struct-only) | **0.317** | 57.0% | **0.279** | 0.610 | 0.878 | 4.11 |
| HazardStopNet (GNN+Struct) | **0.059** | 10.7% | **0.055** | 0.076 | 0.927 | 1.00 |
| Heuristic: degcap:0.5 | **0.380** | 68.3% | **0.344** | 0.705 | 0.900 | 4.07 |
| Heuristic: Critic V(s) | **0.171** | 30.7% | **0.134** | 0.771 | 0.712 | 6.69 |
| Heuristic: fixed:1 | **0.059** | 10.7% | **0.055** | 0.076 | 0.927 | 1.00 |

## polb/walktrap [No per-step detector] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.409** | 100.0% | **0.334** | 0.962 | 0.801 | 5.08 |
| HazardStopNet (Struct-only) | **0.193** | 47.3% | **0.153** | 0.371 | 0.812 | 3.05 |
| HazardStopNet (GNN+Struct) | **0.042** | 10.3% | **0.030** | 0.057 | 0.722 | 1.00 |
| Heuristic: degcap:0.5 | **0.189** | 46.3% | **0.145** | 0.352 | 0.768 | 3.27 |
| Heuristic: Critic V(s) | **0.185** | 45.2% | **0.138** | 0.600 | 0.681 | 7.84 |
| Heuristic: fixed:1 | **0.042** | 10.3% | **0.030** | 0.057 | 0.722 | 1.00 |

## polb/infomap [No per-step detector] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.414** | 100.0% | **0.332** | 0.943 | 0.791 | 4.94 |
| HazardStopNet (Struct-only) | **0.196** | 47.4% | **0.149** | 0.362 | 0.788 | 3.11 |
| HazardStopNet (GNN+Struct) | **0.055** | 13.4% | **0.043** | 0.076 | 0.771 | 1.00 |
| Heuristic: degcap:0.5 | **0.197** | 47.7% | **0.151** | 0.362 | 0.770 | 3.58 |
| Heuristic: Critic V(s) | **0.198** | 47.9% | **0.144** | 0.667 | 0.675 | 7.80 |
| Heuristic: fixed:1 | **0.055** | 13.4% | **0.043** | 0.076 | 0.771 | 1.00 |

## football/greedy [No per-step detector] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.693** | 100.0% | **0.601** | 0.971 | 0.793 | 3.04 |
| HazardStopNet (Struct-only) | **0.397** | 57.4% | **0.351** | 0.667 | 0.894 | 4.37 |
| HazardStopNet (GNN+Struct) | **0.079** | 11.5% | **0.045** | 0.838 | 0.585 | 9.65 |
| Heuristic: degcap:0.5 | **0.387** | 55.9% | **0.320** | 0.733 | 0.828 | 5.05 |
| Heuristic: Critic V(s) | **0.325** | 47.0% | **0.271** | 0.724 | 0.776 | 5.92 |
| Heuristic: fixed:1 | **0.302** | 43.5% | **0.283** | 0.333 | 0.938 | 1.00 |

## football/greedy [TRUE ZERO-DETECTOR t=0..T] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.565** | 100.0% | **0.483** | 0.914 | 0.774 | 4.06 |
| HazardStopNet (Struct-only) | **0.331** | 58.6% | **0.290** | 0.552 | 0.892 | 4.33 |
| HazardStopNet (GNN+Struct) | **0.073** | 12.9% | **0.038** | 0.771 | 0.536 | 9.69 |
| Heuristic: degcap:0.5 | **0.307** | 54.3% | **0.263** | 0.581 | 0.858 | 5.05 |
| Heuristic: Critic V(s) | **0.132** | 23.4% | **0.086** | 0.733 | 0.573 | 8.81 |
| Heuristic: fixed:1 | **0.164** | 29.0% | **0.154** | 0.181 | 0.938 | 1.00 |

## football/walktrap [No per-step detector] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.242** | 100.0% | **0.156** | 0.771 | 0.691 | 7.36 |
| HazardStopNet (Struct-only) | **0.061** | 25.2% | **0.036** | 0.095 | 0.625 | 3.60 |
| HazardStopNet (GNN+Struct) | **0.070** | 28.9% | **0.038** | 0.733 | 0.572 | 9.60 |
| Heuristic: degcap:0.5 | **0.075** | 31.0% | **0.028** | 0.143 | 0.370 | 4.60 |
| Heuristic: Critic V(s) | **0.077** | 31.7% | **0.034** | 0.448 | 0.600 | 8.94 |
| Heuristic: fixed:1 | **0.008** | 3.4% | **0.004** | 0.010 | 0.500 | 1.00 |

## football/infomap [No per-step detector] (n=105)

| Stopping Rule | HE ↑ | Retain % ↑ | HE_k ↑ | Coverage ↑ | k(hid) ↑ | Mean Cost |
|---|---:|---:|---:|---:|---:|---:|
| Oracle (detector every step) | **0.147** | 100.0% | **0.075** | 0.410 | 0.467 | 6.67 |
| HazardStopNet (Struct-only) | **0.052** | 35.4% | **0.023** | 0.076 | 0.456 | 2.88 |
| HazardStopNet (GNN+Struct) | **0.039** | 26.5% | **0.010** | 0.390 | 0.253 | 9.15 |
| Heuristic: degcap:0.5 | **0.050** | 34.1% | **0.012** | 0.095 | 0.245 | 4.30 |
| Heuristic: Critic V(s) | **0.076** | 51.8% | **0.038** | 0.248 | 0.386 | 7.35 |
| Heuristic: fixed:1 | **0.042** | 28.6% | **0.034** | 0.048 | 0.800 | 1.00 |

