# Is `deg_int(u) > beta` actually impossible?

`SR | infeasible` = fraction of the nodes without the degenerate
strategy's budget guarantee (`deg_int(u) > beta`) that were nonetheless
hidden with `c(u) <= beta` edits.
**Any value above zero refutes the impossibility claim.**

## beta_mul = 0.5

| celda | política | beta | n infeas. | SR \| infeasible | SR \| feasible | brecha |
|---|---|--:|--:|--:|--:|--:|
| celegans/louvain | Agent | 7 | 137 | **0.818** | 1.000 | +0.182 |
| celegans/louvain | Random | 7 | 137 | **0.504** | 0.850 | +0.346 |
| celegans/louvain | Trivial | 7 | 137 | **0.613** | 0.981 | +0.368 |
| email/louvain | Agent | 16 | 201 | **0.468** | 0.995 | +0.527 |
| email/louvain | Random | 16 | 201 | **0.383** | 0.719 | +0.336 |
| email/louvain | Trivial | 16 | 201 | **0.453** | 1.000 | +0.547 |
| football/greedy | Agent | 5 | 309 | **0.767** | 1.000 | +0.233 |
| football/greedy | Random | 5 | 309 | **0.301** | 0.917 | +0.616 |
| football/greedy | Trivial | 5 | 309 | **0.476** | 0.917 | +0.441 |
| football/louvain | Agent | 5 | 106 | **0.151** | 1.000 | +0.849 |
| football/louvain | Random | 5 | 106 | **0.075** | 0.556 | +0.480 |
| football/louvain | Trivial | 5 | 106 | **0.132** | 1.000 | +0.868 |
| polb/greedy | Agent | 4 | 228 | **0.750** | 1.000 | +0.250 |
| polb/greedy | Random | 4 | 228 | **0.132** | 0.552 | +0.420 |
| polb/greedy | Trivial | 4 | 228 | **0.132** | 1.000 | +0.868 |
| polb/louvain | Agent | 4 | 76 | **0.592** | 0.966 | +0.373 |
| polb/louvain | Random | 4 | 76 | **0.237** | 0.621 | +0.384 |
| polb/louvain | Trivial | 4 | 76 | **0.197** | 1.000 | +0.803 |
| polblogs/louvain | Agent | 13 | 188 | **0.574** | 0.986 | +0.411 |
| polblogs/louvain | Random | 13 | 188 | **0.191** | 0.976 | +0.785 |
| polblogs/louvain | Trivial | 13 | 188 | **0.037** | 1.000 | +0.963 |
| vote/greedy | Agent | 3 | 1344 | **0.567** | 0.948 | +0.381 |
| vote/greedy | Random | 3 | 1344 | **0.345** | 0.806 | +0.461 |
| vote/greedy | Trivial | 3 | 1344 | **0.345** | 1.000 | +0.655 |
| vote/louvain | Agent | 3 | 1366 | **0.447** | 0.953 | +0.506 |
| vote/louvain | Random | 3 | 1366 | **0.304** | 0.803 | +0.499 |
| vote/louvain | Trivial | 3 | 1366 | **0.362** | 0.981 | +0.619 |
| words/louvain | Agent | 3 | 51 | **0.922** | 1.000 | +0.078 |
| words/louvain | Random | 3 | 51 | **0.922** | 0.984 | +0.062 |
| words/louvain | Trivial | 3 | 51 | **0.961** | 0.984 | +0.023 |

## beta_mul = 1.0

| celda | política | beta | n infeas. | SR \| infeasible | SR \| feasible | brecha |
|---|---|--:|--:|--:|--:|--:|
| celegans/louvain | Agent | 14 | 35 | **0.943** | 0.992 | +0.050 |
| celegans/louvain | Random | 14 | 35 | **0.486** | 0.847 | +0.362 |
| celegans/louvain | Trivial | 14 | 35 | **0.714** | 0.989 | +0.274 |
| email/louvain | Agent | 32 | 88 | **0.693** | 1.000 | +0.307 |
| email/louvain | Random | 32 | 88 | **0.500** | 0.679 | +0.179 |
| email/louvain | Trivial | 32 | 88 | **0.716** | 1.000 | +0.284 |
| football/greedy | Agent | 10 | 9 | **1.000** | 0.988 | -0.012 |
| football/greedy | Random | 10 | 9 | **0.333** | 0.545 | +0.211 |
| football/greedy | Trivial | 10 | 9 | **1.000** | 0.902 | -0.098 |
| polb/greedy | Agent | 8 | 90 | **0.900** | 1.000 | +0.100 |
| polb/greedy | Random | 8 | 90 | **0.200** | 0.720 | +0.520 |
| polb/greedy | Trivial | 8 | 90 | **0.133** | 1.000 | +0.867 |
| polb/louvain | Agent | 8 | 30 | **0.800** | 0.973 | +0.173 |
| polb/louvain | Random | 8 | 30 | **0.267** | 0.707 | +0.440 |
| polb/louvain | Trivial | 8 | 30 | **0.300** | 1.000 | +0.700 |
| polblogs/louvain | Agent | 27 | 121 | **0.818** | 0.989 | +0.171 |
| polblogs/louvain | Random | 27 | 121 | **0.298** | 0.982 | +0.685 |
| polblogs/louvain | Trivial | 27 | 121 | **0.083** | 1.000 | +0.917 |
| vote/greedy | Agent | 6 | 816 | **0.669** | 0.939 | +0.270 |
| vote/greedy | Random | 6 | 816 | **0.441** | 0.846 | +0.404 |
| vote/greedy | Trivial | 6 | 816 | **0.422** | 0.990 | +0.568 |
| vote/louvain | Agent | 6 | 793 | **0.564** | 0.986 | +0.422 |
| vote/louvain | Random | 6 | 793 | **0.346** | 0.859 | +0.514 |
| vote/louvain | Trivial | 6 | 793 | **0.421** | 0.979 | +0.558 |
| words/louvain | Agent | 7 | 7 | **1.000** | 1.000 | +0.000 |
| words/louvain | Random | 7 | 7 | **1.000** | 1.000 | +0.000 |
| words/louvain | Trivial | 7 | 7 | **1.000** | 0.990 | -0.010 |

## beta_mul = 2.0

| celda | política | beta | n infeas. | SR \| infeasible | SR \| feasible | brecha |
|---|---|--:|--:|--:|--:|--:|
| celegans/louvain | Agent | 28 | 3 | **1.000** | 1.000 | +0.000 |
| celegans/louvain | Random | 28 | 3 | **1.000** | 0.918 | -0.082 |
| celegans/louvain | Trivial | 28 | 3 | **1.000** | 0.990 | -0.010 |
| email/louvain | Agent | 65 | 15 | **1.000** | 1.000 | +0.000 |
| email/louvain | Random | 65 | 15 | **0.733** | 0.719 | -0.014 |
| email/louvain | Trivial | 65 | 15 | **0.933** | 1.000 | +0.067 |
| polb/greedy | Agent | 16 | 30 | **0.933** | 1.000 | +0.067 |
| polb/greedy | Random | 16 | 30 | **0.300** | 0.832 | +0.532 |
| polb/greedy | Trivial | 16 | 30 | **0.200** | 1.000 | +0.800 |
| polb/louvain | Agent | 16 | 10 | **0.900** | 1.000 | +0.100 |
| polb/louvain | Random | 16 | 10 | **0.300** | 0.863 | +0.563 |
| polb/louvain | Trivial | 16 | 10 | **0.400** | 1.000 | +0.600 |
| polblogs/louvain | Agent | 54 | 55 | **0.964** | 0.991 | +0.028 |
| polblogs/louvain | Random | 54 | 55 | **0.436** | 0.986 | +0.549 |
| polblogs/louvain | Trivial | 54 | 55 | **0.164** | 1.000 | +0.836 |
| vote/greedy | Agent | 13 | 320 | **0.766** | 0.965 | +0.200 |
| vote/greedy | Random | 13 | 320 | **0.450** | 0.881 | +0.431 |
| vote/greedy | Trivial | 13 | 320 | **0.500** | 0.989 | +0.489 |
| vote/louvain | Agent | 13 | 288 | **0.753** | 0.993 | +0.239 |
| vote/louvain | Random | 13 | 288 | **0.413** | 0.884 | +0.471 |
| vote/louvain | Trivial | 13 | 288 | **0.486** | 0.975 | +0.488 |
| words/louvain | Agent | 15 | 2 | **1.000** | 1.000 | +0.000 |
| words/louvain | Random | 15 | 2 | **1.000** | 1.000 | +0.000 |
| words/louvain | Trivial | 15 | 2 | **1.000** | 0.991 | -0.009 |
