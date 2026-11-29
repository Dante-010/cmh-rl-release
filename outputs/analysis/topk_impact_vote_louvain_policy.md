# Top-K impact

`logs/gated_ppo/vote/louvain/seed_0/best.pth` on vote/louvain, τ=0.5, β=1.0, anchors=policy

Zero-edit success (detector alone): 0.185 over 178 nodes


| top_k | sr_global | sr_local | agreement | trivially_hidden | he | mean_sim | n | s_per_node |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.478 | 0.983 | 0.483 | 0.635 | 0.193 | 0.492 | 178 | 0.027 |
| 5 | 0.551 | 0.983 | 0.567 | 0.478 | 0.230 | 0.400 | 178 | 0.033 |
| 10 | 0.517 | 0.955 | 0.562 | 0.298 | 0.161 | 0.426 | 178 | 0.027 |
| 20 | 0.607 | 0.927 | 0.646 | 0.354 | 0.222 | 0.366 | 178 | 0.028 |
| 40 | 0.562 | 0.916 | 0.635 | 0.185 | 0.169 | 0.382 | 178 | 0.052 |