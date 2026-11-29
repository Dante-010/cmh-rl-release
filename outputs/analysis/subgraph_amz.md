# Subgraph & Quotient-Graph Alternatives (`subgraph_amz`, K=10)

Comparing Full-Graph Agent (`full`), V3 Subgraph (`ours_v3`), Volume-Preserving Coarsened Subgraph (`alt_a`),
Quotient-Graph Community Selector (`alt_b1`, 0 full-graph GNN passes), Combined `alt_ab`,
and Quotient Supernode Hub-Attachment (`alt_b2`), with clean online and blind wall-clock timings.

## `amz` (334,864 nodes, 925,873 edges) / `louvain` (25 targets, K=10)

| Variant | |V_sub| | Global SR ↑ | Agree ↑ | Triv.Hid ↓ | HE ↑ | k(u) ↑ | HE_k ↑ | Blind HE_k ↑ | Anchor ms ↓ | Online ms/ep ↓ | Blind ms/ep ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `ours_v3` | 38811 | 0.480 | 0.480 | 0.840 | 0.320 | 0.840 | **0.320** | **0.110** | 672.7 | **994.2** | 924.8 |
| `alt_a` | 38811 | 0.720 | 0.720 | 0.400 | 0.211 | 0.460 | **0.179** | **0.099** | 672.7 | **1445.2** | 899.2 |
| `alt_b1` | 62394 | 0.640 | 0.640 | 0.720 | 0.460 | 0.784 | **0.450** | **0.065** | 3.4 | **582.6** | 360.4 |
| `alt_ab` | 62394 | 0.720 | 0.720 | 0.440 | 0.460 | 0.612 | **0.423** | **0.128** | 3.4 | **1101.5** | 364.9 |
| `alt_b2` | 62394 | 0.720 | 0.720 | 0.440 | 0.460 | 0.612 | **0.423** | **0.140** | 3.4 | **7468.9** | 6734.6 |

