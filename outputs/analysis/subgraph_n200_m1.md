# Subgraph & Quotient-Graph Alternatives (`subgraph_n200_m1`, K=10)

Comparing Full-Graph Agent (`full`), V3 Subgraph (`ours_v3`), Volume-Preserving Coarsened Subgraph (`alt_a`),
Quotient-Graph Community Selector (`alt_b1`, 0 full-graph GNN passes), Combined `alt_ab`,
and Quotient Supernode Hub-Attachment (`alt_b2`), with clean online and blind wall-clock timings.

## `amz` (334,864 nodes, 925,873 edges) / `louvain` (200 targets, K=10)

| Variant | |V_sub| | Global SR ↑ | Agree ↑ | Triv.Hid ↓ | HE ↑ | k(u) ↑ | HE_k ↑ | Blind HE_k ↑ | Anchor ms ↓ | Online ms/ep ↓ | Blind ms/ep ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `ours_v3` | 39033 | 0.370 | 0.370 | 0.775 | 0.253 | 0.865 | **0.249** | **0.145** | 4102.2 | **4852.4** | 5156.1 |
| `alt_a` | 39033 | 0.635 | 0.635 | 0.340 | 0.243 | 0.579 | **0.216** | **0.139** | 4102.2 | **6052.6** | 5103.2 |
| `alt_b1` | 61129 | 0.440 | 0.440 | 0.700 | 0.282 | 0.826 | **0.274** | **0.123** | 4.0 | **1579.7** | 1716.2 |
| `alt_ab` | 61129 | 0.725 | 0.725 | 0.290 | 0.267 | 0.502 | **0.238** | **0.121** | 4.0 | **3952.8** | 1723.2 |
| `alt_b2` | 61129 | 0.635 | 0.700 | 0.290 | 0.283 | 0.683 | **0.254** | **0.117** | 4.0 | **9817.8** | 7321.9 |

## `astr` (17,903 nodes, 196,972 edges) / `louvain` (200 targets, K=10)

| Variant | |V_sub| | Global SR ↑ | Agree ↑ | Triv.Hid ↓ | HE ↑ | k(u) ↑ | HE_k ↑ | Blind HE_k ↑ | Anchor ms ↓ | Online ms/ep ↓ | Blind ms/ep ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `ours_v3` | 7204 | 0.600 | 0.600 | 0.595 | 0.407 | 0.736 | **0.364** | **0.091** | 535.4 | **1567.6** | 2072.9 |
| `alt_a` | 7204 | 0.580 | 0.585 | 0.560 | 0.455 | 0.802 | **0.423** | **0.106** | 535.4 | **1610.0** | 2073.5 |
| `alt_b1` | 10937 | 0.665 | 0.665 | 0.475 | 0.475 | 0.722 | **0.428** | **0.100** | 1.8 | **1952.0** | 4201.6 |
| `alt_ab` | 10937 | 0.600 | 0.600 | 0.510 | 0.424 | 0.747 | **0.385** | **0.094** | 1.8 | **2095.9** | 4197.0 |
| `alt_b2` | 10937 | 0.580 | 0.580 | 0.510 | 0.415 | 0.777 | **0.376** | **0.110** | 1.8 | **2242.5** | 4344.9 |

