# Subgraph & Quotient-Graph Alternatives (`subgraph_amz_astr_n200`, K=10)

Comparing Full-Graph Agent (`full`), V3 Subgraph (`ours_v3`), Volume-Preserving Coarsened Subgraph (`alt_a`),
Quotient-Graph Community Selector (`alt_b1`, 0 full-graph GNN passes), Combined `alt_ab`,
and Quotient Supernode Hub-Attachment (`alt_b2`), with clean online and blind wall-clock timings.

## `amz` (334,864 nodes, 925,873 edges) / `louvain` (200 targets, K=10)

| Variant | |V_sub| | Global SR ↑ | Agree ↑ | Triv.Hid ↓ | HE ↑ | k(u) ↑ | HE_k ↑ | Blind HE_k ↑ | Anchor ms ↓ | Online ms/ep ↓ | Blind ms/ep ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `ours_v3` | 35069 | 0.390 | 0.390 | 0.855 | 0.306 | 0.894 | **0.298** | **0.088** | 650.9 | **929.5** | 916.8 |
| `alt_b1` | 61129 | 0.465 | 0.465 | 0.700 | 0.285 | 0.784 | **0.274** | **0.085** | 3.3 | **680.7** | 417.2 |
| `alt_ab` | 61129 | 0.775 | 0.775 | 0.290 | 0.277 | 0.428 | **0.245** | **0.085** | 3.3 | **1642.6** | 422.6 |

## `astr` (17,903 nodes, 196,972 edges) / `louvain` (200 targets, K=10)

| Variant | |V_sub| | Global SR ↑ | Agree ↑ | Triv.Hid ↓ | HE ↑ | k(u) ↑ | HE_k ↑ | Blind HE_k ↑ | Anchor ms ↓ | Online ms/ep ↓ | Blind ms/ep ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `ours_v3` | 6080 | 0.570 | 0.570 | 0.565 | 0.386 | 0.750 | **0.353** | **0.094** | 110.0 | **496.4** | 595.6 |
| `alt_b1` | 10937 | 0.680 | 0.680 | 0.475 | 0.473 | 0.706 | **0.427** | **0.097** | 1.5 | **851.6** | 859.1 |
| `alt_ab` | 10937 | 0.605 | 0.605 | 0.510 | 0.425 | 0.735 | **0.382** | **0.099** | 1.5 | **1018.0** | 864.0 |

