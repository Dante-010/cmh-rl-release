# Reward and horizon sensitivity

Screening commands:

```bash
python experiments/reward_sensitivity.py
python experiments/horizon_cap_sensitivity.py
python analysis/reward_horizon_sensitivity.py
```

These are paired diagnostics, not replacements for the thesis grid. 
The labels below use pragmatic escalation thresholds stated in this 
script; they are not significance tests.

## Reward sensitivity

Screening verdict: **VERY RELEVANT screening effect**.

| dataset/alg | seed | reward | cap | episodes | best HE | coverage | mean cost | best ep |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| polblogs/greedy | 70 | fixed | 800 | 1200 | 0.354 | 0.700 | 14.86 | 512 |
| polblogs/greedy | 70 | normalized | 800 | 1200 | 0.564 | 1.000 | 17.16 | 1200 |
| polblogs/greedy | 71 | fixed | 800 | 1200 | 0.382 | 0.863 | 11.42 | 1024 |
| polblogs/greedy | 71 | normalized | 800 | 1200 | 0.541 | 1.000 | 10.56 | 1200 |

Paired change (`normalized − fixed`):

| dataset/alg | seed | ΔHE | Δcoverage | Δmean cost |
|---|---:|---:|---:|---:|
| polblogs/greedy | 70 | +0.211 | +0.300 | +2.31 |
| polblogs/greedy | 71 | +0.159 | +0.137 | -0.86 |
| **mean** | 2 pairs | **+0.185** | **+0.219** | **+0.72** |

## Horizon-cap sensitivity

Screening verdict: **relevant on hubs; check population weighting and key claims**.

| model → cell | policy | caps | tail n/eligible | coverage low→high | tail HE low→high | new successes | projected population ΔHE |
|---|---|---:|---:|---:|---:|---:|---:|
| vote-greedy-seed_0 → polblogs/greedy | Agent | 200→800 | 9/1222 | 0.778→1.000 | 0.283→0.351 | 2 | +0.0005 |
| vote-greedy-seed_0 → polblogs/greedy | Trivial | 200→800 | 9/1222 | 0.556→1.000 | 0.161→0.251 | 4 | +0.0007 |

`projected population ΔHE` is reported only when the complete tail was 
enumerated. It weights the observed tail change by the tail's true 
eligible-node fraction; a top-hub subsample is deliberately not 
extrapolated.

## Thesis-section options (drafts only; not inserted)

### Unbounded cap: short paragraph

El horizonte no acotado conserva una cota operativa para limitar el costo de las llamadas repetidas al detector. La cota histórica de 200 era un resguardo computacional, no una cantidad derivada de la definición del problema ni el resultado de un barrido de hiperparámetros. Una auditoría posterior de los 44 grafos mostró que podía truncar algunos hubs: en los nueve nodos de `polblogs` con grado mayor que 200, elevarla a 800 recuperó dos éxitos del agente (cobertura 0.778→1.000). Sin embargo, al ponderar esos nodos por su frecuencia en esa celda, el cambio proyectado en HE fue sólo +0.0005; además, todos los éxitos recuperados ocurrieron antes del paso 221 (283 para el piso trivial). Por eso la grilla nueva usa 400 como compromiso conservador entre cobertura del extremo y cómputo. Sigue siendo una cota de seguridad: las afirmaciones específicas sobre nodos de grado mayor que 400 requieren una auditoría propia.

### Reward: three sizes

**A — One paragraph (too weak for the observed screen).** State only that `−0.05` was a pragmatic heuristic favouring short solutions and that a normalized alternative was screened. This would hide the size of the measured effect, so it is not recommended.

**B — Compact sensitivity subsection (recommended pending confirmation).** Suggested text:

El costo fijo de `−0.05` por paso fue una heurística pragmática para favorecer soluciones cortas; no fue seleccionado mediante un barrido y no impone una preferencia lexicográfica por el éxito. Como control, ensayamos un costo `−1/H(u)` por paso no terminal, que mantiene positivo todo retorno exitoso y normaliza la penalización por el horizonte del nodo. En dos semillas de una prueba deliberadamente exigente (`polblogs`/FastGreedy, 1.200 episodios), la alternativa aumentó HE en promedio +0.185 y la cobertura +0.219. El efecto es grande, pero preliminar: la celda fue elegida por contener trayectorias largas y el entrenamiento fue más corto que el protocolo principal. Por ello lo tratamos como análisis de sensibilidad y no como reemplazo retroactivo del modelo; antes de modificar toda la grilla corresponde confirmarlo a 8.000 episodios, con una semilla adicional y una celda de trayectorias cortas.

Add the four-row paired table above if space permits. This is roughly half a page with the table, or two paragraphs without it.

**C — Full subsection and complete rerun.** Use only if the confirmation gate preserves the effect. Then motivate the success-first reward formally, report the confirmation, rerun the full experimental grid, and replace rather than mix headline results.

The fixed reward is not curriculum learning because neither the reward nor task distribution changes during training. A future fixed-to-normalized fine-tuning schedule could be described as curriculum-like, but it has not been tested.

## Escalation rule

- A consistent paired reward change of at least 0.05 HE, or 0.10 coverage, is a rerun-level signal.
- A population-weighted cap change of at least 0.03 HE, or 0.05 coverage, is a rerun-level signal.
- Smaller consistent effects justify a short thesis sensitivity paragraph, not replacement of the full grid.
- Mixed signs across two seeds are inconclusive; add seeds before changing the model.
