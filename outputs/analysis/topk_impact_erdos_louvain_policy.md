# Top-K impact

`logs/gated_ppo/vote/louvain/seed_0/best.pth` on erdos/louvain, τ=0.5, β=1.0, anchors=policy

Zero-edit success (detector alone): 0.433 over 30 nodes


| top_k | sr_global | sr_local | agreement | trivially_hidden | he | mean_sim | n | s_per_node |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.833 | 1.000 | 0.833 | 0.900 | 0.042 | 0.180 | 30 | 0.033 |
| 20 | 0.833 | 0.967 | 0.867 | 0.667 | 0.025 | 0.188 | 30 | 0.042 |