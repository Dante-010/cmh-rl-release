# Top-K impact

`logs/gated_ppo/vote/louvain/seed_0/best.pth` on amz/louvain, τ=0.5, β=1.0, anchors=random



| top_k | sr_global | sr_local | agreement | trivially_hidden | he | mean_sim | n | s_per_node |
|---|---|---|---|---|---|---|---|---|
| 5 | 0.500 | 0.980 | 0.510 | 0.835 | 0.296 | 0.442 | 200 | 1.975 |
| 20 | 0.575 | 0.970 | 0.575 | 0.590 | 0.291 | 0.380 | 200 | 3.241 |
| 80 | 0.665 | 0.965 | 0.690 | 0.260 | 0.331 | 0.305 | 200 | 6.442 |