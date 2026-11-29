# Top-K impact

`logs/gated_ppo/vote/louvain/seed_0/best.pth` on ca-hepth/louvain, τ=0.5, β=1.0, anchors=policy

Zero-edit success (detector alone): 0.500 over 30 nodes


| top_k | sr_global | sr_local | agreement | trivially_hidden | he | mean_sim | n | s_per_node |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.567 | 1.000 | 0.567 | 0.933 | 0.338 | 0.389 | 30 | 0.067 |
| 20 | 0.700 | 0.933 | 0.700 | 0.700 | 0.422 | 0.307 | 30 | 0.101 |