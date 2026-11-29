# fb-75 / Louvain contra lo publicado, con las dos reglas de parada

SR por episodio publicado, emparejado por nodo objetivo. «nuestra regla»: para en la primera detección que declara oculto; «su regla»: gasta todo el presupuesto y verifica una vez al final. Aleatoria y trivial: las nuestras, mismos nodos y misma corrida que el agente.

## original, nuestra regla, agente fb-75-louvain-seed_0 (presupuesto 34)

| comparación | n | nuestro | publicado | Δ | IC 95 % |
|---|---|---|---|---|---|
| SR agente (sobre sus episodios) | 300 | 0.330 | | | |
| SR random (sobre sus episodios) | 300 | 0.287 | | | |
| SR trivial (sobre sus episodios) | 300 | 0.360 | | | |
| agente − DRL original | 300 | 0.330 | 0.560 | -0.230 | [-0.310; -0.153] |
| agente − Aleatoria (suya) | 300 | 0.330 | 0.487 | -0.157 | [-0.230; -0.080] |

## original, nuestra regla, agente vote-greedy-seed_0 (presupuesto 34)

| comparación | n | nuestro | publicado | Δ | IC 95 % |
|---|---|---|---|---|---|
| SR agente (sobre sus episodios) | 300 | 0.430 | | | |
| agente − DRL original | 300 | 0.430 | 0.560 | -0.130 | [-0.207; -0.050] |
| agente − Aleatoria (suya) | 300 | 0.430 | 0.487 | -0.057 | [-0.133; +0.023] |

## original, su regla, agente fb-75-louvain-seed_0 (presupuesto 34)

| comparación | n | nuestro | publicado | Δ | IC 95 % |
|---|---|---|---|---|---|
| SR agente (sobre sus episodios) | 300 | 0.617 | | | |
| SR random (sobre sus episodios) | 300 | 0.360 | | | |
| SR trivial (sobre sus episodios) | 300 | 0.667 | | | |
| agente − DRL original | 300 | 0.617 | 0.560 | +0.057 | [-0.020; +0.133] |
| agente − Aleatoria (suya) | 300 | 0.617 | 0.487 | +0.130 | [+0.050; +0.213] |

## original, su regla, agente vote-greedy-seed_0 (presupuesto 34)

| comparación | n | nuestro | publicado | Δ | IC 95 % |
|---|---|---|---|---|---|
| SR agente (sobre sus episodios) | 300 | 0.633 | | | |
| agente − DRL original | 300 | 0.633 | 0.560 | +0.073 | [-0.007; +0.150] |
| agente − Aleatoria (suya) | 300 | 0.633 | 0.487 | +0.147 | [+0.067; +0.230] |

## nabla, nuestra regla, agente fb-75-louvain-seed_0 (presupuesto 34)

| comparación | n | nuestro | publicado | Δ | IC 95 % |
|---|---|---|---|---|---|
| SR agente (sobre sus episodios) | 900 | 0.462 | | | |
| SR random (sobre sus episodios) | 900 | 0.309 | | | |
| SR trivial (sobre sus episodios) | 900 | 0.518 | | | |
| agente − DRL original | 900 | 0.462 | 0.291 | +0.171 | [+0.133; +0.208] |
| agente − nabla-CMH | 900 | 0.462 | 0.237 | +0.226 | [+0.188; +0.263] |
| agente − nabla-proj | 900 | 0.462 | 0.306 | +0.157 | [+0.118; +0.197] |
| agente − Aleatoria (suya) | 900 | 0.462 | 0.273 | +0.189 | [+0.151; +0.227] |

## nabla, nuestra regla, agente vote-greedy-seed_0 (presupuesto 34)

| comparación | n | nuestro | publicado | Δ | IC 95 % |
|---|---|---|---|---|---|
| SR agente (sobre sus episodios) | 900 | 0.569 | | | |
| agente − DRL original | 900 | 0.569 | 0.291 | +0.278 | [+0.242; +0.312] |
| agente − nabla-CMH | 900 | 0.569 | 0.237 | +0.332 | [+0.299; +0.367] |
| agente − nabla-proj | 900 | 0.569 | 0.306 | +0.263 | [+0.229; +0.298] |
| agente − Aleatoria (suya) | 900 | 0.569 | 0.273 | +0.296 | [+0.261; +0.330] |

## nabla, su regla, agente fb-75-louvain-seed_0 (presupuesto 34)

| comparación | n | nuestro | publicado | Δ | IC 95 % |
|---|---|---|---|---|---|
| SR agente (sobre sus episodios) | 900 | 0.738 | | | |
| SR random (sobre sus episodios) | 900 | 0.507 | | | |
| SR trivial (sobre sus episodios) | 900 | 0.788 | | | |
| agente − DRL original | 900 | 0.738 | 0.291 | +0.447 | [+0.412; +0.479] |
| agente − nabla-CMH | 900 | 0.738 | 0.237 | +0.501 | [+0.467; +0.534] |
| agente − nabla-proj | 900 | 0.738 | 0.306 | +0.432 | [+0.399; +0.467] |
| agente − Aleatoria (suya) | 900 | 0.738 | 0.273 | +0.464 | [+0.430; +0.499] |

## nabla, su regla, agente vote-greedy-seed_0 (presupuesto 34)

| comparación | n | nuestro | publicado | Δ | IC 95 % |
|---|---|---|---|---|---|
| SR agente (sobre sus episodios) | 900 | 0.746 | | | |
| agente − DRL original | 900 | 0.746 | 0.291 | +0.454 | [+0.420; +0.489] |
| agente − nabla-CMH | 900 | 0.746 | 0.237 | +0.509 | [+0.476; +0.543] |
| agente − nabla-proj | 900 | 0.746 | 0.306 | +0.440 | [+0.406; +0.476] |
| agente − Aleatoria (suya) | 900 | 0.746 | 0.273 | +0.472 | [+0.437; +0.506] |
