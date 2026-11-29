# Las tres iteraciones del agente

## HE de validación (mejor de cada corrida)

| celda | n | mejor baseline | single-agent | dual-agent | final-agent |
|---|---|---|---|---|---|
| football/greedy | 3 | 0.472 | 0.576 | 0.553 | 0.669 |
| polb/greedy | 3 | 0.187 | 0.425 | 0.488 | 0.573 |
| vote/greedy | 8 | 0.294 | 0.348 | 0.372 | 0.379 |
| vote/louvain | 8 | 0.291 | 0.351 | 0.359 | 0.381 |

| paso | celda | n | Δ HE | p | gana el posterior |
|---|---|---|---|---|---|
| single-agent → dual-agent | Global | 22 | +0.017 | 0.054 | 16/22 |
| single-agent → dual-agent | football/greedy | 3 | -0.023 | 0.582 | 1/3 |
| single-agent → dual-agent | polb/greedy | 3 | +0.063 | 0.185 | 3/3 |
| single-agent → dual-agent | vote/greedy | 8 | +0.024 | 0.045 | 7/8 |
| single-agent → dual-agent | vote/louvain | 8 | +0.008 | 0.214 | 5/8 |
| dual-agent → final | Global | 22 | +0.037 | 0.001 | 18/22 |
| dual-agent → final | football/greedy | 3 | +0.116 | 0.029 | 3/3 |
| dual-agent → final | polb/greedy | 3 | +0.085 | 0.009 | 3/3 |
| dual-agent → final | vote/greedy | 8 | +0.006 | 0.623 | 4/8 |
| dual-agent → final | vote/louvain | 8 | +0.021 | 0.011 | 8/8 |
| single-agent → final | Global | 22 | +0.055 | 0.000 | 20/22 |
| single-agent → final | football/greedy | 3 | +0.093 | 0.086 | 3/3 |
| single-agent → final | polb/greedy | 3 | +0.148 | 0.041 | 3/3 |
| single-agent → final | vote/greedy | 8 | +0.031 | 0.074 | 7/8 |
| single-agent → final | vote/louvain | 8 | +0.029 | 0.005 | 7/8 |

## HE de prueba (secuencia independiente)

| celda | n | mejor baseline | single-agent | dual-agent | final-agent |
|---|---|---|---|---|---|
| football/greedy | 3 | 0.497 | 0.565 | 0.533 | 0.660 |
| polb/greedy | 3 | 0.217 | 0.394 | 0.448 | 0.561 |
| vote/greedy | 8 | 0.331 | 0.348 | 0.378 | 0.386 |
| vote/louvain | 8 | 0.192 | 0.212 | 0.202 | 0.210 |

| paso | celda | n | Δ HE | p | gana el posterior |
|---|---|---|---|---|---|
| single-agent → dual-agent | Global | 22 | +0.010 | 0.339 | 15/22 |
| single-agent → dual-agent | football/greedy | 3 | -0.032 | 0.493 | 1/3 |
| single-agent → dual-agent | polb/greedy | 3 | +0.054 | 0.305 | 3/3 |
| single-agent → dual-agent | vote/greedy | 8 | +0.030 | 0.013 | 7/8 |
| single-agent → dual-agent | vote/louvain | 8 | -0.010 | 0.497 | 4/8 |
| dual-agent → final | Global | 22 | +0.039 | 0.005 | 16/22 |
| dual-agent → final | football/greedy | 3 | +0.127 | 0.021 | 3/3 |
| dual-agent → final | polb/greedy | 3 | +0.113 | 0.005 | 3/3 |
| dual-agent → final | vote/greedy | 8 | +0.008 | 0.589 | 4/8 |
| dual-agent → final | vote/louvain | 8 | +0.008 | 0.278 | 6/8 |
| single-agent → final | Global | 22 | +0.049 | 0.003 | 17/22 |
| single-agent → final | football/greedy | 3 | +0.095 | 0.042 | 3/3 |
| single-agent → final | polb/greedy | 3 | +0.167 | 0.034 | 3/3 |
| single-agent → final | vote/greedy | 8 | +0.038 | 0.017 | 7/8 |
| single-agent → final | vote/louvain | 8 | -0.002 | 0.894 | 4/8 |

| iteración | fracción ADD media |
|---|---|
| single-agent | 0.38 |
| dual-agent | 0.41 |
| final | 0.64 |

## Pasos (SR con beta=1, HE de prueba)

| paso | n | ΔSR | p | ΔHE | p | gana (HE) |
|---|---|---|---|---|---|---|
| single-agent → dual-agent | 22 | +0.014 | 0.255 | +0.010 | 0.339 | 15/22 |
| dual-agent → final | 22 | +0.026 | 0.195 | +0.039 | 0.005 | 16/22 |
| single-agent → final | 22 | +0.040 | 0.050 | +0.049 | 0.003 | 17/22 |
