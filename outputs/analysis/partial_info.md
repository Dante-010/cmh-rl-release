# Información parcial — ¿se puede atacar sin el algoritmo de detección?

Cada fila es una política YA ENTRENADA evaluada sin acceso al algoritmo de detección para decidir cuándo parar; el grafo completo se mantiene visible en todas las filas. La fila `algoritmo de detección (oráculo)` es el supuesto que usa el resto de la tesis y sirve de referencia.

## `vote` / greedy — política entrenada en el mismo grafo

200 nodos, τ = 0.5, presupuesto no acotado, 1 semilla(s). Referencia `algoritmo de detección`: HE = 0.306.

| regla de parada | HE | cobertura | costo medio | retención |
| regla de parada | HE | cobertura | n | modif. | modif. del oráculo en esos n | retención |
|---|---|---|---|---|---|---|
| algoritmo de detección (oráculo) | 0.306 | 1.000 | 200 | 3.13 | 3.13 | 1.00 |
| crítico | 0.175 | 0.630 | 126 | 4.67 | 2.87 | 0.57 |
| hasta $\deg(u)/2$ | 0.185 | 0.590 | 118 | 2.81 | 1.56 | 0.61 |
| 1 arista fija | 0.176 | 0.490 | 98 | 1.00 | 1.00 | 0.57 |

## `vote` / greedy — política entrenada en `polb` (transferida)

200 nodos, τ = 0.5, presupuesto no acotado, 1 semilla(s). Referencia `algoritmo de detección`: HE = 0.294.

| regla de parada | HE | cobertura | costo medio | retención |
| regla de parada | HE | cobertura | n | modif. | modif. del oráculo en esos n | retención |
|---|---|---|---|---|---|---|
| algoritmo de detección (oráculo) | 0.294 | 0.980 | 196 | 3.67 | 3.67 | 1.00 |
| crítico | 0.163 | 0.475 | 95 | 1.53 | 1.47 | 0.55 |
| hasta $\deg(u)/2$ | 0.202 | 0.585 | 117 | 2.57 | 1.65 | 0.69 |
| 1 arista fija | 0.137 | 0.430 | 86 | 1.00 | 1.00 | 0.47 |

## `polb` / greedy — política entrenada en el mismo grafo

105 nodos, τ = 0.5, presupuesto no acotado, 1 semilla(s). Referencia `algoritmo de detección`: HE = 0.584.

| regla de parada | HE | cobertura | costo medio | retención |
| regla de parada | HE | cobertura | n | modif. | modif. del oráculo en esos n | retención |
|---|---|---|---|---|---|---|
| algoritmo de detección (oráculo) | 0.584 | 1.000 | 105 | 3.01 | 3.01 | 1.00 |
| crítico | 0.293 | 0.743 | 78 | 9.10 | 2.90 | 0.50 |
| hasta $\deg(u)/2$ | 0.412 | 0.762 | 80 | 4.19 | 2.76 | 0.70 |
| 1 arista fija | 0.050 | 0.067 | 7 | 1.00 | 1.00 | 0.09 |


## Parar con r corridas de acuerdo (detector:r)

Las modificaciones se promedian sobre los nodos que esa fila y la fila `r = 1` ocultan ambas (`n`), para que las dos columnas de costo hablen de los mismos nodos.

| celda | r | HE | cobertura | n | modif. | modif. con r=1 |
|---|---|---|---|---|---|---|
| fb-75/louvain | 1 | 0.432 | 0.610 | 61 | 11.05 | 11.05 |
| fb-75/louvain | 3 | 0.428 | 0.690 | 46 | 16.57 | 12.30 |
| polblogs/louvain | 1 | 0.388 | 0.750 | 75 | 6.79 | 6.79 |
| polblogs/louvain | 2 | 0.384 | 0.750 | 61 | 5.51 | 5.54 |
| polblogs/louvain | 3 | 0.427 | 0.880 | 70 | 7.24 | 6.70 |
| vote/greedy | 1 | 0.306 | 1.000 | 200 | 3.13 | 3.13 |
| vote/greedy | 2 | 0.306 | 1.000 | 200 | 3.13 | 3.13 |
| vote/louvain | 1 | 0.226 | 0.690 | 138 | 2.33 | 2.33 |
| vote/louvain | 2 | 0.213 | 0.765 | 116 | 2.59 | 2.17 |
| vote/louvain | 3 | 0.211 | 0.845 | 121 | 3.04 | 2.28 |