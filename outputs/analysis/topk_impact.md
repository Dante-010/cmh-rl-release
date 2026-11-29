# Top-K impact

`logs/gated_ppo/vote/greedy/seed_0/best.pth` on vote/greedy, τ=0.5, β=1.0, anchors=policy

Zero-edit success (detector alone): 0.000 over 178 nodes


| top_k | sr_global | sr_local | agreement | trivially_hidden | he | mean_sim | n | s_per_node |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.612 | 0.938 | 0.652 | 0.601 | 0.209 | 0.394 | 178 | 0.042 |
| 5 | 0.640 | 0.927 | 0.702 | 0.461 | 0.215 | 0.368 | 178 | 0.032 |
| 10 | 0.708 | 0.916 | 0.781 | 0.393 | 0.235 | 0.315 | 178 | 0.047 |
| 20 | 0.753 | 0.910 | 0.831 | 0.292 | 0.242 | 0.269 | 178 | 0.056 |
| 40 | 0.753 | 0.904 | 0.837 | 0.236 | 0.239 | 0.272 | 178 | 0.055 |