# Network size — vote/greedy

Floors (val): random HE 0.216 · trivial HE 0.282

| variante | eje | semillas | HE val (mejor) | Δ vs def. (misma semilla) | params | s |
|---|---|---|---|---|---|---|
| GATv2, $L=2$, $H=128$ \textit{(por defecto)} |  | 8 | 0.379 ± 0.029 |  | 102786 | 1415 |
| $H=64$ | ancho | 2 | 0.316 ± 0.041 | -0.032 | 26818 | 1372 |
| $H=256$ | ancho | 2 | 0.340 ± 0.025 | -0.008 | 402178 | 1431 |
| $L=1$ | profundidad | 2 | 0.328 ± 0.037 | -0.020 | 69250 | 891 |
| $L=3$ | profundidad | 2 | 0.370 ± 0.033 | +0.022 | 136322 | 1541 |
| GCN | codificador | 2 | 0.349 ± 0.007 | +0.001 | 84610 | 1015 |
| GraphSAGE | codificador | 2 | 0.351 ± 0.039 | +0.003 | 102018 | 986 |
