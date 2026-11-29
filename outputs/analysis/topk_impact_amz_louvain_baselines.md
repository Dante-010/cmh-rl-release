# Baselines on the full graph, amz/louvain, τ=0.5, β=1.0

Same targets as `topk_impact.py --max-nodes 200 --seed 0`; global detection after every edit, fresh global detection judges.

| method | sr_global | hiding_efficiency | coverage | mean_cost | n | s_per_node |
|---|---|---|---|---|---|---|
| Trivial | 0.665 | 0.217 | 0.665 | 2.383 | 200 | 8.575 |
| Random | 0.400 | 0.193 | 0.400 | 1.712 | 200 | 8.624 |
