# Top-K impact

`logs/gated_ppo/vote/louvain/seed_0/best.pth` on p2p/louvain, τ=0.5, β=1.0, anchors=policy

Zero-edit success (detector alone): 0.867 over 30 nodes


| top_k | sr_global | sr_local | agreement | trivially_hidden | he | mean_sim | n | s_per_node |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.867 | 1.000 | 0.867 | 0.833 | 0.469 | 0.219 | 30 | 0.092 |
| 20 | 0.867 | 0.967 | 0.900 | 0.867 | 0.494 | 0.184 | 30 | 0.155 |