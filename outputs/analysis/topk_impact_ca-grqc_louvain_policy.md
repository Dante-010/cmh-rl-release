# Top-K impact

`logs/gated_ppo/vote/louvain/seed_0/best.pth` on ca-grqc/louvain, τ=0.5, β=1.0, anchors=policy

Zero-edit success (detector alone): 0.367 over 30 nodes


| top_k | sr_global | sr_local | agreement | trivially_hidden | he | mean_sim | n | s_per_node |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.467 | 0.967 | 0.433 | 0.833 | 0.221 | 0.466 | 30 | 0.036 |
| 20 | 0.467 | 0.867 | 0.600 | 0.433 | 0.181 | 0.411 | 30 | 0.049 |