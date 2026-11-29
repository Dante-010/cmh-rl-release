# Subgraph & Quotient-Graph Alternatives (`subgraph_astr_full_n200`, K=10)

Comparing Full-Graph Agent (`full`), V3 Subgraph (`ours_v3`), Volume-Preserving Coarsened Subgraph (`alt_a`),
Quotient-Graph Community Selector (`alt_b1`, 0 full-graph GNN passes), Combined `alt_ab`,
and Quotient Supernode Hub-Attachment (`alt_b2`), with clean online and blind wall-clock timings.

## `astr` (17,903 nodes, 196,972 edges) / `louvain` (200 targets, K=10)

| Variant | |V_sub| | Global SR ↑ | Agree ↑ | Triv.Hid ↓ | HE ↑ | k(u) ↑ | HE_k ↑ | Blind HE_k ↑ | Anchor ms ↓ | Online ms/ep ↓ | Blind ms/ep ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `full` | 17903 | 1.000 | 1.000 | 0.000 | 0.628 | 0.547 | **0.465** | **0.094** | 0.0 | **3897.0** | 6184.2 |
| `ours_v3` | 6096 | 0.575 | 0.575 | 0.580 | 0.393 | 0.751 | **0.358** | **0.093** | 516.3 | **1432.9** | 2647.6 |
| `alt_b1` | 10937 | 0.675 | 0.675 | 0.475 | 0.470 | 0.707 | **0.425** | **0.097** | 1.6 | **1921.3** | 3953.1 |

