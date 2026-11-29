# Subgraph & Quotient-Graph Alternatives (`subgraph_n200_m2`, K=10)

Comparing Full-Graph Agent (`full`), V3 Subgraph (`ours_v3`), Volume-Preserving Coarsened Subgraph (`alt_a`),
Quotient-Graph Community Selector (`alt_b1`, 0 full-graph GNN passes), Combined `alt_ab`,
and Quotient Supernode Hub-Attachment (`alt_b2`), with clean online and blind wall-clock timings.

## `amz` (334,864 nodes, 925,873 edges) / `louvain` (200 targets, K=10)

| Variant | |V_sub| | Global SR ↑ | Agree ↑ | Triv.Hid ↓ | HE ↑ | k(u) ↑ | HE_k ↑ | Blind HE_k ↑ | Anchor ms ↓ | Online ms/ep ↓ | Blind ms/ep ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `ours_v3` | 40519 | 0.410 | 0.420 | 0.745 | 0.303 | 1.000 | **0.303** | **0.232** | 3345.0 | **4071.1** | 4323.4 |
| `alt_a` | 40519 | 0.605 | 0.615 | 0.290 | 0.283 | 1.000 | **0.283** | **0.215** | 3345.0 | **5180.4** | 4286.4 |
| `alt_b1` | 61129 | 0.410 | 0.415 | 0.700 | 0.290 | 1.000 | **0.290** | **0.221** | 3.3 | **1338.8** | 1570.6 |
| `alt_ab` | 61129 | 0.630 | 0.650 | 0.290 | 0.312 | 1.000 | **0.312** | **0.210** | 3.3 | **3454.7** | 1578.0 |
| `alt_b2` | 61129 | 0.490 | 0.635 | 0.290 | 0.256 | 1.000 | **0.256** | **0.143** | 3.3 | **10093.9** | 6753.6 |

## `astr` (17,903 nodes, 196,972 edges) / `louvain` (200 targets, K=10)

| Variant | |V_sub| | Global SR ↑ | Agree ↑ | Triv.Hid ↓ | HE ↑ | k(u) ↑ | HE_k ↑ | Blind HE_k ↑ | Anchor ms ↓ | Online ms/ep ↓ | Blind ms/ep ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `ours_v3` | 3116 | 0.475 | 0.460 | 0.815 | 0.389 | 1.000 | **0.389** | **0.236** | 479.4 | **644.7** | 925.5 |
| `alt_a` | 3116 | 0.455 | 0.495 | 0.580 | 0.364 | 1.000 | **0.364** | **0.246** | 479.4 | **787.9** | 927.2 |
| `alt_b1` | 10937 | 0.495 | 0.540 | 0.475 | 0.413 | 1.000 | **0.413** | **0.264** | 1.7 | **2738.5** | 3644.1 |
| `alt_ab` | 10937 | 0.475 | 0.515 | 0.510 | 0.384 | 1.000 | **0.384** | **0.256** | 1.7 | **2437.9** | 3634.9 |
| `alt_b2` | 10937 | 0.490 | 0.510 | 0.510 | 0.382 | 1.000 | **0.382** | **0.264** | 1.7 | **2519.7** | 3790.4 |

