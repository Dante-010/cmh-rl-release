# Agent WITHOUT the subgraph heuristic, amz/louvain, τ=0.5, β=1.0

`logs/gated_ppo/vote/louvain/seed_0/best.pth`; same targets as `topk_impact.py --max-nodes 200 --seed 0`; global detection after every edit, fresh global detection judges.

| sr_global | hiding_efficiency | coverage | mean_cost | n | s_per_node |
|---|---|---|---|---|---|
| 0.650 | 0.336 | 0.650 | 1.677 | 200 | 6.148 |
