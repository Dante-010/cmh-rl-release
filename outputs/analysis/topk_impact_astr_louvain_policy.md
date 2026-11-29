# Top-K impact

`logs/gated_ppo/vote/louvain/seed_0/best.pth` on astr/louvain, τ=0.5, β=1.0, anchors=policy

Zero-edit success (detector alone): 0.500 over 30 nodes


| top_k | sr_global | sr_local | agreement | trivially_hidden | he | mean_sim | n | s_per_node |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.533 | 1.000 | 0.533 | 0.900 | 0.364 | 0.430 | 30 | 0.443 |
| 20 | 0.567 | 0.967 | 0.600 | 0.467 | 0.350 | 0.423 | 30 | 0.981 |