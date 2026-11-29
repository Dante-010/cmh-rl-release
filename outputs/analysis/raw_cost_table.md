# Costo en modificaciones, sobre los mismos nodos

Cada fila promedia SOLO los nodos que las tres políticas ocultan (`n`), tomados del *pool* medido en esa celda (`pool`). Las medias condicionadas al éxito de cada política por separado no son comparables entre sí y no se usan acá.

| celda | semillas | pool | n | agente | trivial | aleatoria | razón | agente <= trivial | cob. A/T/R |
|---|---|---|---|---|---|---|---|---|---|
| polblogs/louvain | 1 | 400 | 393 | 8.4 | 21.8 | 17.1 | 2.6x | 98% | 0.993/0.998/0.988 |
| polb/greedy | 3 | 105 | 94 | 3.2 | 7.3 | 8.6 | 2.2x | 95% | 1.000/1.000/0.895 |
| polb/louvain | 1 | 105 | 94 | 3.9 | 6.5 | 7.9 | 1.7x | 93% | 1.000/1.000/0.895 |
| football/greedy | 3 | 115 | 79 | 2.8 | 4.2 | 7.8 | 1.5x | 86% | 1.000/0.904/0.783 |
| vote/greedy | 8 | 400 | 349 | 2.3 | 2.9 | 4.4 | 1.3x | 80% | 0.966/0.990/0.880 |
| celegans/louvain | 1 | 297 | 278 | 3.0 | 3.5 | 6.0 | 1.2x | 76% | 1.000/0.990/0.943 |
| vote/louvain | 8 | 400 | 359 | 2.8 | 3.1 | 4.7 | 1.1x | 79% | 0.998/0.975/0.918 |
| words/louvain | 1 | 112 | 111 | 1.3 | 1.4 | 1.5 | 1.1x | 88% | 1.000/0.991/1.000 |
| email/louvain | 1 | 400 | 304 | 8.8 | 9.2 | 16.8 | 1.0x | 74% | 1.000/1.000/0.760 |
| football/louvain | 1 | 115 | 39 | 4.9 | 4.9 | 10.8 | 1.0x | 85% | 1.000/0.991/0.339 |

**10 celdas.** Sobre los 7397 pares nodo a nodo (nodos que las tres ocultan, sumados sobre celdas y semillas) el agente gasta menos en el 34%, lo mismo en el 47% y más en el 18%.
