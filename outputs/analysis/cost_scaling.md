# Cost scaling with internal and external degree (`analysis/cost_scaling.py`)

τ = 0.5; 28 runs over 10 cells; nodes hidden with ≥1 edit, ≥30 per run.

| policy | b_int median | IQR | b_ext median | IQR | b_ext < 0 |
|---|---|---|---|---|---|
| Agent | 0.678 | [0.580, 0.755] | -0.292 | [-0.405, -0.062] | 23/28 |
| Trivial | 0.897 | [0.866, 0.977] | -0.456 | [-0.583, -0.320] | 28/28 |

Agent b_int − trivial b_int: median -0.218, agent lower in 27/28, Wilcoxon p = 3.33e-06

| run | dataset | alg | n agent | b_int ag | b_ext ag | n triv | b_int triv | b_ext triv |
|---|---|---|---|---|---|---|---|---|
| celegans-louvain-seed_0 | celegans | louvain | 297 | 0.812 | -0.494 | 294 | 0.999 | -0.651 |
| email-louvain-seed_0 | email | louvain | 400 | 0.945 | -0.320 | 400 | 0.969 | -0.354 |
| football-greedy-seed_0 | football | greedy | 115 | 0.719 | -0.187 | 104 | 0.903 | -0.332 |
| football-greedy-seed_1 | football | greedy | 115 | 0.574 | -0.326 | 104 | 0.903 | -0.332 |
| football-greedy-seed_2 | football | greedy | 115 | 0.532 | -0.262 | 104 | 0.903 | -0.332 |
| football-louvain-seed_0 | football | louvain | 115 | 1.847 | 0.065 | 114 | 1.521 | -0.130 |
| polb-greedy-seed_0 | polb | greedy | 105 | 0.538 | 0.062 | 105 | 1.015 | -0.282 |
| polb-greedy-seed_1 | polb | greedy | 105 | 0.721 | 0.061 | 105 | 1.015 | -0.282 |
| polb-greedy-seed_2 | polb | greedy | 105 | 0.487 | 0.058 | 105 | 1.015 | -0.282 |
| polb-louvain-seed_0 | polb | louvain | 105 | 0.629 | 0.028 | 105 | 1.002 | -0.142 |
| polblogs-louvain-seed_0 | polblogs | louvain | 397 | 0.754 | -0.052 | 399 | 1.053 | -0.206 |
| vote-greedy-seed_0 | vote | greedy | 400 | 0.758 | -0.525 | 396 | 0.866 | -0.583 |
| vote-greedy-seed_1 | vote | greedy | 400 | 0.734 | -0.399 | 396 | 0.866 | -0.583 |
| vote-greedy-seed_2 | vote | greedy | 351 | 0.421 | -0.023 | 396 | 0.866 | -0.583 |
| vote-greedy-seed_3 | vote | greedy | 362 | 0.446 | -0.081 | 396 | 0.866 | -0.583 |
| vote-greedy-seed_4 | vote | greedy | 400 | 0.678 | -0.370 | 396 | 0.866 | -0.583 |
| vote-greedy-seed_5 | vote | greedy | 399 | 0.630 | -0.298 | 396 | 0.866 | -0.583 |
| vote-greedy-seed_6 | vote | greedy | 395 | 0.592 | -0.222 | 396 | 0.866 | -0.583 |
| vote-greedy-seed_7 | vote | greedy | 385 | 0.582 | -0.229 | 396 | 0.866 | -0.583 |
| vote-louvain-seed_0 | vote | louvain | 400 | 0.630 | -0.285 | 396 | 0.862 | -0.450 |
| vote-louvain-seed_1 | vote | louvain | 400 | 0.675 | -0.446 | 389 | 0.934 | -0.590 |
| vote-louvain-seed_2 | vote | louvain | 399 | 0.860 | -0.423 | 393 | 0.897 | -0.527 |
| vote-louvain-seed_3 | vote | louvain | 400 | 0.748 | -0.474 | 394 | 0.852 | -0.425 |
| vote-louvain-seed_4 | vote | louvain | 398 | 0.754 | -0.448 | 381 | 0.896 | -0.548 |
| vote-louvain-seed_5 | vote | louvain | 395 | 0.678 | -0.321 | 393 | 0.881 | -0.388 |
| vote-louvain-seed_6 | vote | louvain | 400 | 0.817 | -0.448 | 390 | 0.884 | -0.462 |
| vote-louvain-seed_7 | vote | louvain | 400 | 0.788 | -0.374 | 384 | 0.920 | -0.502 |
| words-louvain-seed_0 | words | louvain | 112 | 0.198 | -0.065 | 111 | 0.361 | -0.168 |
