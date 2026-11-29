# Figuras del capítulo 6

Generado por `analysis/cap6_figures.py`. Cada sección lista los números detrás de una figura, para cotejarlos con su tabla.

## principal_sr_he (τ=0.5, SR con β=1.0, HE sin presupuesto)

| bloque | origen | SR ag | SR triv | sig | HE ag | HE triv | sig |
|---|---|---|---|---|---|---|---|
| kar/greedy | propio | 0.950 | 0.877 | True | 0.453 | 0.323 | True |
| words/greedy | propio | 0.994 | 0.980 | False | 0.660 | 0.640 | True |
| words/louvain | propio | 0.843 | 0.823 | False | 0.508 | 0.571 | True |
| vote/greedy | propio | 0.867 | 0.840 | False | 0.386 | 0.331 | True |
| vote/louvain | propio | 0.681 | 0.694 | False | 0.210 | 0.192 | False |
| pow/greedy | propio | 0.928 | 0.747 | True | 0.211 | 0.146 | True |
| fb-75/greedy | transferido | 0.760 | 0.770 | False | 0.412 | 0.409 | False |
| fb-75/louvain | propio | 0.450 | 0.500 | False | 0.412 | 0.454 | False |
| polb/greedy | propio | 0.951 | 0.760 | True | 0.561 | 0.217 | True |
| polb/louvain | propio | 0.680 | 0.713 | False | 0.324 | 0.208 | True |
| football/greedy | propio | 0.968 | 0.903 | True | 0.660 | 0.497 | True |
| football/louvain | propio | 0.933 | 0.930 | False | 0.366 | 0.383 | False |
| celegans/louvain | propio | 0.713 | 0.690 | False | 0.369 | 0.297 | True |
| email/louvain | propio | 0.763 | 0.730 | False | 0.237 | 0.237 | False |
| polblogs/louvain | propio | 0.807 | 0.687 | True | 0.384 | 0.107 | True |

## curva_ocultamiento (τ=0.5)

| celda | semillas | HE ag | HE triv | H(1) ag | H(1) triv | último b con agente ≥ trivial |
|---|---|---|---|---|---|---|
| vote/greedy | 8 | 0.373 | 0.298 | 0.890 | 0.990 | 0.99 |
|  | cruce (agente < trivial, b > 0,2) desde b = 1.000 | | | | | |
| polblogs/louvain | 1 | 0.556 | 0.142 | 0.975 | 0.998 | 0.99 |
|  | cruce (agente < trivial, b > 0,2) desde b = 1.000 | | | | | |
