# Cuántos lazos con su comunidad corta cada política

Sobre los nodos que las dos políticas ocultan (`experiments/ties_cut.py`, una corrida nueva sobre la muestra de cada celda). Cortados: aristas de u hacia C_i eliminadas. Conserva: fracción de deg_int(u) que queda. Deja >=1: fracción de nodos con al menos una. ADD: fracción de las modificaciones que son agregados.

| celda | modelo | n | ag cortados | triv cortados | ag conserva | triv conserva | ag deja>=1 | triv deja>=1 | ADD ag | fracasos triv |
|---|---|---|---|---|---|---|---|---|---|---|
| celegans/louvain | celegans-louvain-seed_0 | 290 | 0.01 | 3.97 | 0.999 | 0.479 | 1.000 | 0.797 | 0.998 | 0.024 |
| email/louvain | email-louvain-seed_0 | 392 | 11.06 | 11.67 | 0.340 | 0.327 | 0.763 | 0.727 | 0.002 | 0.020 |
| football/greedy | football-greedy-seed_0 | 104 | 2.42 | 4.81 | 0.691 | 0.401 | 0.923 | 0.760 | 0.376 | 0.096 |
| football/greedy | football-greedy-seed_1 | 104 | 2.17 | 4.81 | 0.722 | 0.401 | 0.952 | 0.760 | 0.477 | 0.096 |
| football/greedy | football-greedy-seed_2 | 104 | 1.91 | 4.81 | 0.754 | 0.401 | 0.962 | 0.760 | 0.544 | 0.096 |
| football/louvain | football-louvain-seed_0 | 115 | 6.29 | 6.40 | 0.185 | 0.166 | 0.791 | 0.783 | 0.019 | 0.000 |
| polb/greedy | polb-greedy-seed_0 | 105 | 1.00 | 6.90 | 0.838 | 0.123 | 0.933 | 0.343 | 0.679 | 0.000 |
| polb/greedy | polb-greedy-seed_1 | 105 | 1.95 | 6.90 | 0.776 | 0.123 | 0.943 | 0.343 | 0.459 | 0.000 |
| polb/greedy | polb-greedy-seed_2 | 105 | 1.13 | 6.90 | 0.800 | 0.123 | 0.895 | 0.343 | 0.619 | 0.000 |
| polb/louvain | polb-louvain-seed_0 | 105 | 1.16 | 6.28 | 0.747 | 0.157 | 0.886 | 0.429 | 0.710 | 0.000 |
| polblogs/louvain | polblogs-louvain-seed_0 | 398 | 0.02 | 21.85 | 0.979 | 0.085 | 0.980 | 0.417 | 0.997 | 0.000 |
| vote/greedy | vote-greedy-seed_0 | 396 | 3.11 | 3.60 | 0.287 | 0.226 | 0.505 | 0.414 | 0.008 | 0.010 |
| vote/greedy | vote-greedy-seed_1 | 396 | 1.47 | 3.60 | 0.444 | 0.226 | 0.616 | 0.414 | 0.468 | 0.010 |
| vote/greedy | vote-greedy-seed_2 | 362 | 0.00 | 3.11 | 1.000 | 0.240 | 1.000 | 0.425 | 1.000 | 0.010 |
| vote/greedy | vote-greedy-seed_3 | 363 | 0.00 | 3.10 | 1.000 | 0.242 | 1.000 | 0.427 | 1.000 | 0.010 |
| vote/greedy | vote-greedy-seed_4 | 396 | 1.38 | 3.60 | 0.521 | 0.226 | 0.684 | 0.414 | 0.535 | 0.010 |
| vote/greedy | vote-greedy-seed_5 | 396 | 1.10 | 3.60 | 0.724 | 0.226 | 0.871 | 0.414 | 0.602 | 0.010 |
| vote/greedy | vote-greedy-seed_6 | 392 | 0.29 | 3.61 | 0.946 | 0.226 | 0.992 | 0.416 | 0.918 | 0.010 |
| vote/greedy | vote-greedy-seed_7 | 386 | 0.10 | 3.44 | 0.964 | 0.230 | 0.990 | 0.417 | 0.969 | 0.010 |
| vote/louvain | vote-louvain-seed_0 | 385 | 0.00 | 3.34 | 1.000 | 0.233 | 1.000 | 0.439 | 1.000 | 0.035 |
| vote/louvain | vote-louvain-seed_1 | 388 | 0.00 | 3.18 | 1.000 | 0.242 | 1.000 | 0.451 | 1.000 | 0.025 |
| vote/louvain | vote-louvain-seed_2 | 385 | 3.02 | 3.18 | 0.253 | 0.232 | 0.468 | 0.431 | 0.040 | 0.037 |
| vote/louvain | vote-louvain-seed_3 | 388 | 0.00 | 3.10 | 1.000 | 0.241 | 1.000 | 0.443 | 1.000 | 0.030 |
| vote/louvain | vote-louvain-seed_4 | 391 | 0.00 | 3.08 | 1.000 | 0.262 | 1.000 | 0.465 | 1.000 | 0.022 |
| vote/louvain | vote-louvain-seed_5 | 379 | 0.00 | 3.14 | 1.000 | 0.233 | 1.000 | 0.427 | 1.000 | 0.040 |
| vote/louvain | vote-louvain-seed_6 | 392 | 3.00 | 3.12 | 0.265 | 0.242 | 0.480 | 0.439 | 0.031 | 0.020 |
| vote/louvain | vote-louvain-seed_7 | 392 | 0.45 | 3.13 | 0.651 | 0.238 | 0.666 | 0.429 | 0.828 | 0.020 |
| words/louvain | words-louvain-seed_0 | 111 | 0.48 | 1.35 | 0.772 | 0.510 | 0.874 | 0.802 | 0.639 | 0.009 |

**28 celdas.** Lazos cortados por ocultamiento: agente 1.56, trivial 4.98; conserva 73.8% contra 25.2%. El agente corta menos en 28 de 28 celdas; razón trivial/agente, mediana 2.8, rango 1.0 a 966.3.

Aparte, fb-75/louvain (fb-75-louvain-seed_0, n=100): cortados agente 11.03, trivial 12.53; conserva 0.722 contra 0.607; ADD agente 0.046.