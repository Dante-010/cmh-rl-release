# Subgraph & Quotient-Graph Alternatives (`subgraph_n200_m0`, K=10)

Comparing Full-Graph Agent (`full`), V3 Subgraph (`ours_v3`), Volume-Preserving Coarsened Subgraph (`alt_a`),
Quotient-Graph Community Selector (`alt_b1`, 0 full-graph GNN passes), Combined `alt_ab`,
and Quotient Supernode Hub-Attachment (`alt_b2`), with clean online and blind wall-clock timings.

## `amz` (334,864 nodes, 925,873 edges) / `louvain` (200 targets, K=10)

| Variant | |V_sub| | Global SR ↑ | Agree ↑ | Triv.Hid ↓ | HE ↑ | k(u) ↑ | HE_k ↑ | Blind HE_k ↑ | Anchor ms ↓ | Online ms/ep ↓ | Blind ms/ep ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `ours_v3` | 35301 | 0.365 | 0.365 | 0.860 | 0.289 | 0.899 | **0.283** | **0.079** | 4371.6 | **4820.8** | 5389.2 |
| `alt_a` | 35301 | 0.730 | 0.730 | 0.290 | 0.249 | 0.436 | **0.206** | **0.087** | 4371.6 | **6108.4** | 5336.7 |
| `alt_b1` | 61129 | 0.465 | 0.465 | 0.700 | 0.285 | 0.784 | **0.274** | **0.083** | 4.0 | **1400.4** | 1788.9 |
| `alt_ab` | 61129 | 0.775 | 0.775 | 0.290 | 0.278 | 0.429 | **0.246** | **0.084** | 4.0 | **3345.7** | 1802.2 |
| `alt_b2` | 61129 | 0.770 | 0.770 | 0.290 | 0.276 | 0.430 | **0.245** | **0.086** | 4.0 | **8954.9** | 7442.3 |

## `astr` (17,903 nodes, 196,972 edges) / `louvain` (200 targets, K=10)

| Variant | |V_sub| | Global SR ↑ | Agree ↑ | Triv.Hid ↓ | HE ↑ | k(u) ↑ | HE_k ↑ | Blind HE_k ↑ | Anchor ms ↓ | Online ms/ep ↓ | Blind ms/ep ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `ours_v3` | 6096 | 0.575 | 0.575 | 0.580 | 0.393 | 0.751 | **0.358** | **0.093** | 507.7 | **1312.2** | 2338.3 |
| `alt_a` | 6096 | 0.560 | 0.560 | 0.570 | 0.409 | 0.768 | **0.372** | **0.097** | 507.7 | **1437.7** | 2338.5 |
| `alt_b1` | 10937 | 0.675 | 0.675 | 0.475 | 0.470 | 0.707 | **0.425** | **0.097** | 1.7 | **1868.1** | 3833.6 |
| `alt_ab` | 10937 | 0.600 | 0.600 | 0.510 | 0.425 | 0.737 | **0.382** | **0.098** | 1.7 | **1820.8** | 3818.5 |
| `alt_b2` | 10937 | 0.595 | 0.595 | 0.510 | 0.424 | 0.738 | **0.382** | **0.111** | 1.7 | **1967.6** | 3983.4 |

