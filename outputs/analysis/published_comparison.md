# Our agent vs the PUBLISHED external numbers

τ = 0.5. Our agent replayed on the authors' own target nodes, under EXACTLY the budget (in edits) their result files record for that cell — their β is in their halved |E|/|V| convention, so their β=2 ≈ our β=1 — scored with our `eval_goal`. Every row is restricted to the episodes both sides ran; `n` is that intersection. `Δ` is the paired mean difference with a 2000-resample bootstrap 95 % CI.

## `kar` / greedy / β = 1.0 — nabla repository

Budget 3 edits, read from their result file (their β, halved |E|/|V| convention). Our policies: 1 [propio] (kar-greedy-seed_0); 7 replayed this cell in total. 34/34 published targets replayable (0 in a singleton community under our detection run).

| método publicado | n | SR nuestro | SR publicado | Δ | IC 95 % | gana/empata | NMI nuestro | NMI publicado |
|---|---|---|---|---|---|---|---|---|
| Aleatoria (suya) | 102 | 0.941 | 0.422 | **+0.520** | [+0.422, +0.618] | 53/49 | 0.795 | 0.848 |
| DICE | 102 | 0.941 | 0.706 | **+0.235** | [+0.157, +0.324] | 24/78 | 0.795 | 0.851 |
| DRL original | 102 | 0.941 | 0.627 | **+0.314** | [+0.225, +0.402] | 32/70 | 0.795 | 0.787 |
| Grado | 102 | 0.941 | 0.471 | **+0.471** | [+0.373, +0.559] | 48/54 | 0.795 | 0.899 |
| Intermediacion | 102 | 0.941 | 0.471 | **+0.471** | [+0.373, +0.559] | 48/54 | 0.795 | 0.899 |
| Roam | 102 | 0.941 | 0.118 | **+0.824** | [+0.745, +0.892] | 84/18 | 0.795 | 0.978 |
| nabla-CMH | 102 | 0.941 | 0.863 | **+0.078** | [+0.029, +0.127] | 8/94 | 0.795 | 0.794 |
| nabla-proj | 102 | 0.941 | 0.853 | **+0.088** | [+0.039, +0.147] | 9/93 | 0.795 | 0.791 |

## `kar` / greedy / β = 2.0 — nabla repository

Budget 6 edits, read from their result file (their β, halved |E|/|V| convention). Our policies: 1 [propio] (kar-greedy-seed_0); 7 replayed this cell in total. 34/34 published targets replayable (0 in a singleton community under our detection run).

| método publicado | n | SR nuestro | SR publicado | Δ | IC 95 % | gana/empata | NMI nuestro | NMI publicado |
|---|---|---|---|---|---|---|---|---|
| Aleatoria (suya) | 102 | 0.971 | 0.529 | **+0.441** | [+0.343, +0.539] | 45/57 | 0.791 | 0.765 |
| DICE | 102 | 0.971 | 0.765 | **+0.206** | [+0.127, +0.284] | 21/81 | 0.791 | 0.779 |
| DRL original | 102 | 0.971 | 0.765 | **+0.206** | [+0.137, +0.284] | 21/81 | 0.791 | 0.700 |
| Grado | 102 | 0.971 | 0.618 | **+0.353** | [+0.265, +0.451] | 36/66 | 0.791 | 0.816 |
| Intermediacion | 102 | 0.971 | 0.647 | **+0.324** | [+0.235, +0.412] | 33/69 | 0.791 | 0.833 |
| Roam | 102 | 0.971 | 0.147 | **+0.824** | [+0.745, +0.892] | 84/18 | 0.791 | 0.953 |
| nabla-CMH | 102 | 0.971 | 0.971 | **+0.000** | [-0.029, +0.029] | 1/100 | 0.791 | 0.737 |
| nabla-proj | 102 | 0.971 | 0.931 | **+0.039** | [+0.000, +0.088] | 5/96 | 0.791 | 0.692 |

## `words` / greedy / β = 1.0 — nabla repository

Budget 3 edits, read from their result file (their β, halved |E|/|V| convention). Our policies: 1 [propio] (words-greedy-seed_7); 12 replayed this cell in total. 41/41 published targets replayable (0 in a singleton community under our detection run).

| método publicado | n | SR nuestro | SR publicado | Δ | IC 95 % | gana/empata | NMI nuestro | NMI publicado |
|---|---|---|---|---|---|---|---|---|
| Aleatoria (suya) | 123 | 0.902 | 0.488 | **+0.415** | [+0.325, +0.504] | 52/70 | 0.706 | 0.738 |
| DICE | 123 | 0.902 | 0.878 | **+0.024** | [-0.041, +0.081] | 9/108 | 0.706 | 0.747 |
| DRL original | 123 | 0.902 | 0.618 | **+0.285** | [+0.195, +0.366] | 37/84 | 0.706 | 0.751 |
| Grado | 123 | 0.902 | 0.585 | **+0.317** | [+0.220, +0.415] | 45/72 | 0.706 | 0.823 |
| Intermediacion | 123 | 0.902 | 0.585 | **+0.317** | [+0.220, +0.415] | 45/72 | 0.706 | 0.823 |
| Roam | 123 | 0.902 | 0.463 | **+0.439** | [+0.333, +0.545] | 60/57 | 0.706 | 0.785 |
| nabla-CMH | 123 | 0.902 | 0.943 | **-0.041** | [-0.098, +0.016] | 4/110 | 0.706 | 0.770 |
| nabla-proj | 123 | 0.902 | 0.870 | **+0.033** | [-0.041, +0.106] | 13/101 | 0.706 | 0.766 |

## `words` / greedy / β = 2.0 — nabla repository

Budget 6 edits, read from their result file (their β, halved |E|/|V| convention). Our policies: 1 [propio] (words-greedy-seed_7); 12 replayed this cell in total. 41/41 published targets replayable (0 in a singleton community under our detection run).

| método publicado | n | SR nuestro | SR publicado | Δ | IC 95 % | gana/empata | NMI nuestro | NMI publicado |
|---|---|---|---|---|---|---|---|---|
| Aleatoria (suya) | 123 | 1.000 | 0.504 | **+0.496** | [+0.407, +0.585] | 61/62 | 0.693 | 0.743 |
| DICE | 123 | 1.000 | 0.902 | **+0.098** | [+0.049, +0.154] | 12/111 | 0.693 | 0.718 |
| DRL original | 123 | 1.000 | 0.772 | **+0.228** | [+0.154, +0.301] | 28/95 | 0.693 | 0.717 |
| Grado | 123 | 1.000 | 0.659 | **+0.341** | [+0.260, +0.423] | 42/81 | 0.693 | 0.763 |
| Intermediacion | 123 | 1.000 | 0.707 | **+0.293** | [+0.211, +0.374] | 36/87 | 0.693 | 0.797 |
| Roam | 123 | 1.000 | 0.512 | **+0.488** | [+0.398, +0.577] | 60/63 | 0.693 | 0.768 |
| nabla-CMH | 123 | 1.000 | 1.000 | **+0.000** | [+0.000, +0.000] | 0/123 | 0.693 | 0.740 |
| nabla-proj | 123 | 1.000 | 0.878 | **+0.122** | [+0.065, +0.179] | 15/108 | 0.693 | 0.670 |

## `vote` / greedy / β = 1.0 — nabla repository

Budget 3 edits, read from their result file (their β, halved |E|/|V| convention). Our policies: 1 [propio] (vote-greedy-seed_0); 4 replayed this cell in total. 350/350 published targets replayable (0 in a singleton community under our detection run).

| método publicado | n | SR nuestro | SR publicado | Δ | IC 95 % | gana/empata | NMI nuestro | NMI publicado |
|---|---|---|---|---|---|---|---|---|
| Aleatoria (suya) | 669 | 0.806 | 0.581 | **+0.224** | [+0.191, +0.256] | 157/505 | 0.731 | 0.717 |
| DICE | 669 | 0.806 | 0.620 | **+0.185** | [+0.154, +0.215] | 132/529 | 0.731 | 0.756 |
| DRL original | 669 | 0.806 | 0.596 | **+0.209** | [+0.175, +0.245] | 159/491 | 0.731 | 0.715 |
| Grado | 669 | 0.806 | 0.314 | **+0.492** | [+0.453, +0.531] | 333/332 | 0.731 | 0.777 |
| Intermediacion | 669 | 0.806 | 0.314 | **+0.492** | [+0.453, +0.531] | 333/332 | 0.731 | 0.777 |
| Roam | 669 | 0.806 | 0.410 | **+0.396** | [+0.359, +0.433] | 275/384 | 0.731 | 0.784 |
| nabla-CMH | 669 | 0.806 | 0.834 | **-0.028** | [-0.057, +0.000] | 40/570 | 0.731 | 0.750 |
| nabla-proj | 669 | 0.806 | 0.743 | **+0.063** | [+0.033, +0.091] | 74/563 | 0.731 | 0.717 |

## `vote` / greedy / β = 2.0 — nabla repository

Budget 6 edits, read from their result file (their β, halved |E|/|V| convention). Our policies: 1 [propio] (vote-greedy-seed_0); 4 replayed this cell in total. 350/350 published targets replayable (0 in a singleton community under our detection run).

| método publicado | n | SR nuestro | SR publicado | Δ | IC 95 % | gana/empata | NMI nuestro | NMI publicado |
|---|---|---|---|---|---|---|---|---|
| Aleatoria (suya) | 669 | 0.958 | 0.601 | **+0.357** | [+0.321, +0.395] | 239/430 | 0.744 | 0.687 |
| DICE | 669 | 0.958 | 0.789 | **+0.169** | [+0.141, +0.196] | 113/556 | 0.744 | 0.804 |
| DRL original | 669 | 0.958 | 0.743 | **+0.215** | [+0.184, +0.248] | 145/523 | 0.744 | 0.701 |
| Grado | 669 | 0.958 | 0.453 | **+0.505** | [+0.466, +0.544] | 338/331 | 0.744 | 0.751 |
| Intermediacion | 669 | 0.958 | 0.471 | **+0.487** | [+0.448, +0.525] | 326/343 | 0.744 | 0.757 |
| Roam | 669 | 0.958 | 0.393 | **+0.565** | [+0.528, +0.604] | 378/291 | 0.744 | 0.792 |
| nabla-CMH | 669 | 0.958 | 0.898 | **+0.060** | [+0.042, +0.079] | 41/627 | 0.744 | 0.815 |
| nabla-proj | 669 | 0.958 | 0.756 | **+0.202** | [+0.169, +0.233] | 136/532 | 0.744 | 0.713 |

## `pow` / greedy / β = 1.0 — nabla repository

Budget 2 edits, read from their result file (their β, halved |E|/|V| convention). Our policies: 1 [propio] (pow-greedy-seed_2); 10 replayed this cell in total. 384/384 published targets replayable (0 in a singleton community under our detection run).

| método publicado | n | SR nuestro | SR publicado | Δ | IC 95 % | gana/empata | NMI nuestro | NMI publicado |
|---|---|---|---|---|---|---|---|---|
| Aleatoria (suya) | 783 | 0.940 | 0.513 | **+0.427** | [+0.392, +0.458] | 335/447 | 0.915 | 0.914 |
| DICE | 783 | 0.940 | 0.563 | **+0.377** | [+0.341, +0.410] | 295/488 | 0.915 | 0.951 |
| DRL original | 783 | 0.940 | 0.452 | **+0.488** | [+0.451, +0.522] | 383/399 | 0.915 | 0.914 |
| Grado | 783 | 0.940 | 0.147 | **+0.793** | [+0.765, +0.821] | 624/156 | 0.915 | 0.920 |
| Intermediacion | 783 | 0.940 | 0.321 | **+0.619** | [+0.586, +0.654] | 485/298 | 0.915 | 0.920 |
| Roam | 783 | 0.940 | 0.391 | **+0.549** | [+0.515, +0.584] | 430/353 | 0.915 | 0.933 |
| nabla-CMH | 783 | 0.940 | 0.672 | **+0.268** | [+0.236, +0.299] | 210/573 | 0.915 | 0.916 |
| nabla-proj | 783 | 0.940 | 0.603 | **+0.337** | [+0.303, +0.370] | 264/519 | 0.915 | 0.916 |

## `pow` / greedy / β = 2.0 — nabla repository

Budget 4 edits, read from their result file (their β, halved |E|/|V| convention). Our policies: 1 [propio] (pow-greedy-seed_2); 10 replayed this cell in total. 384/384 published targets replayable (0 in a singleton community under our detection run).

| método publicado | n | SR nuestro | SR publicado | Δ | IC 95 % | gana/empata | NMI nuestro | NMI publicado |
|---|---|---|---|---|---|---|---|---|
| Aleatoria (suya) | 783 | 0.981 | 0.453 | **+0.527** | [+0.492, +0.563] | 413/370 | 0.915 | 0.911 |
| DICE | 783 | 0.981 | 0.773 | **+0.208** | [+0.180, +0.238] | 164/618 | 0.915 | 0.917 |
| DRL original | 783 | 0.981 | 0.504 | **+0.476** | [+0.443, +0.512] | 373/410 | 0.915 | 0.912 |
| Grado | 783 | 0.981 | 0.543 | **+0.438** | [+0.404, +0.474] | 343/440 | 0.915 | 0.919 |
| Intermediacion | 783 | 0.981 | 0.668 | **+0.313** | [+0.280, +0.346] | 246/536 | 0.915 | 0.918 |
| Roam | 783 | 0.981 | 0.401 | **+0.580** | [+0.547, +0.616] | 454/329 | 0.915 | 0.922 |
| nabla-CMH | 783 | 0.981 | 0.868 | **+0.112** | [+0.089, +0.137] | 91/689 | 0.915 | 0.920 |
| nabla-proj | 783 | 0.981 | 0.815 | **+0.166** | [+0.140, +0.194] | 131/651 | 0.915 | 0.915 |

## `fb-75` / louvain / β = 1.0 — nabla repository — our rule: whole budget

Budget 34 edits, read from their result file (their β, halved |E|/|V| convention). Our policies: 1 [propio] (fb-75-louvain-seed_0); 2 replayed this cell in total. 723/723 published targets replayable (0 in a singleton community under our detection run).

| método publicado | n | SR nuestro | SR publicado | Δ | IC 95 % | gana/empata | NMI nuestro | NMI publicado |
|---|---|---|---|---|---|---|---|---|
| Aleatoria (suya) | 900 | 0.738 | 0.273 | **+0.464** | [+0.430, +0.499] | 434/450 | 0.629 | 0.978 |
| DICE | 900 | 0.738 | 0.392 | **+0.346** | [+0.313, +0.379] | 328/555 | 0.629 | 0.966 |
| DRL original | 900 | 0.738 | 0.291 | **+0.447** | [+0.412, +0.479] | 415/472 | 0.629 | 0.957 |
| Grado | 900 | 0.738 | 0.356 | **+0.382** | [+0.350, +0.416] | 362/520 | 0.629 | 0.964 |
| Intermediacion | 900 | 0.738 | 0.317 | **+0.421** | [+0.388, +0.454] | 401/477 | 0.629 | 0.963 |
| Roam | 900 | 0.738 | 0.091 | **+0.647** | [+0.616, +0.679] | 591/300 | 0.629 | 0.975 |
| nabla-CMH | 900 | 0.738 | 0.237 | **+0.501** | [+0.467, +0.534] | 466/419 | 0.629 | 0.971 |
| nabla-proj | 900 | 0.738 | 0.306 | **+0.432** | [+0.399, +0.467] | 404/481 | 0.629 | 0.966 |

## `fb-75` / louvain / β = 1.0 — nabla repository — our rule: first success

Budget 34 edits, read from their result file (their β, halved |E|/|V| convention). Our policies: 1 [propio] (fb-75-louvain-seed_0); 2 replayed this cell in total. 723/723 published targets replayable (0 in a singleton community under our detection run).

| método publicado | n | SR nuestro | SR publicado | Δ | IC 95 % | gana/empata | NMI nuestro | NMI publicado |
|---|---|---|---|---|---|---|---|---|
| Aleatoria (suya) | 900 | 0.462 | 0.273 | **+0.189** | [+0.151, +0.227] | 257/556 | 0.674 | 0.978 |
| DICE | 900 | 0.462 | 0.392 | **+0.070** | [+0.030, +0.108] | 194/575 | 0.674 | 0.966 |
| DRL original | 900 | 0.462 | 0.291 | **+0.171** | [+0.133, +0.208] | 238/578 | 0.674 | 0.957 |
| Grado | 900 | 0.462 | 0.356 | **+0.107** | [+0.069, +0.144] | 210/576 | 0.674 | 0.964 |
| Intermediacion | 900 | 0.462 | 0.317 | **+0.146** | [+0.104, +0.187] | 242/547 | 0.674 | 0.963 |
| Roam | 900 | 0.462 | 0.091 | **+0.371** | [+0.339, +0.406] | 359/516 | 0.674 | 0.975 |
| nabla-CMH | 900 | 0.462 | 0.237 | **+0.226** | [+0.188, +0.263] | 267/569 | 0.674 | 0.971 |
| nabla-proj | 900 | 0.462 | 0.306 | **+0.157** | [+0.118, +0.197] | 233/575 | 0.674 | 0.966 |

## `kar` / greedy / β = 1.0 — original repository

Budget 3 edits, read from their result file (their β, halved |E|/|V| convention). Our policies: 1 [propio] (kar-greedy-seed_0); 7 replayed this cell in total. 34/34 published targets replayable (0 in a singleton community under our detection run).

| método publicado | n | SR nuestro | SR publicado | Δ | IC 95 % | gana/empata | NMI nuestro | NMI publicado |
|---|---|---|---|---|---|---|---|---|
| Aleatoria (suya) | 300 | 0.970 | 0.317 | **+0.653** | [+0.597, +0.710] | 198/100 | 0.785 | 0.822 |
| DRL original | 300 | 0.970 | 0.540 | **+0.430** | [+0.370, +0.487] | 133/163 | 0.785 | 0.796 |
| Grado | 300 | 0.970 | 0.423 | **+0.547** | [+0.487, +0.603] | 168/128 | 0.785 | 0.925 |
| Greedy (suyo) | 300 | 0.950 | 0.453 | **+0.497** | [+0.440, +0.553] | 152/145 | 0.773 | 0.925 |
| Intermediacion | 300 | 0.960 | 0.460 | **+0.500** | [+0.437, +0.563] | 157/136 | 0.780 | 0.919 |
| Roam | 300 | 0.970 | 0.127 | **+0.843** | [+0.800, +0.883] | 253/47 | 0.785 | 0.956 |

## `kar` / greedy / β = 2.0 — original repository

Budget 6 edits, read from their result file (their β, halved |E|/|V| convention). Our policies: 1 [propio] (kar-greedy-seed_0); 7 replayed this cell in total. 34/34 published targets replayable (0 in a singleton community under our detection run).

| método publicado | n | SR nuestro | SR publicado | Δ | IC 95 % | gana/empata | NMI nuestro | NMI publicado |
|---|---|---|---|---|---|---|---|---|
| Aleatoria (suya) | 300 | 0.983 | 0.467 | **+0.517** | [+0.457, +0.573] | 155/145 | 0.770 | 0.743 |
| DRL original | 300 | 0.983 | 0.703 | **+0.280** | [+0.230, +0.333] | 84/216 | 0.770 | 0.710 |
| Grado | 300 | 0.983 | 0.437 | **+0.547** | [+0.490, +0.600] | 164/136 | 0.770 | 0.803 |
| Greedy (suyo) | 300 | 0.980 | 0.383 | **+0.597** | [+0.540, +0.650] | 179/121 | 0.780 | 0.807 |
| Intermediacion | 300 | 0.973 | 0.557 | **+0.417** | [+0.360, +0.470] | 125/175 | 0.788 | 0.840 |
| Roam | 300 | 0.983 | 0.137 | **+0.847** | [+0.803, +0.887] | 254/46 | 0.770 | 0.946 |

## `words` / greedy / β = 1.0 — original repository

Budget 3 edits, read from their result file (their β, halved |E|/|V| convention). Our policies: 1 [propio] (words-greedy-seed_7); 12 replayed this cell in total. 41/41 published targets replayable (0 in a singleton community under our detection run).

| método publicado | n | SR nuestro | SR publicado | Δ | IC 95 % | gana/empata | NMI nuestro | NMI publicado |
|---|---|---|---|---|---|---|---|---|
| Aleatoria (suya) | 300 | 0.910 | 0.570 | **+0.340** | [+0.287, +0.397] | 108/186 | 0.732 | 0.764 |
| DRL original | 300 | 0.910 | 0.717 | **+0.193** | [+0.143, +0.250] | 70/218 | 0.732 | 0.770 |
| Grado | 300 | 0.910 | 0.623 | **+0.287** | [+0.233, +0.343] | 94/198 | 0.732 | 0.862 |
| Greedy (suyo) | 300 | 0.923 | 0.640 | **+0.283** | [+0.230, +0.340] | 92/201 | 0.735 | 0.808 |
| Intermediacion | 300 | 0.917 | 0.647 | **+0.270** | [+0.217, +0.323] | 89/203 | 0.738 | 0.854 |
| Roam | 300 | 0.910 | 0.517 | **+0.393** | [+0.333, +0.453] | 125/168 | 0.732 | 0.846 |

## `words` / greedy / β = 2.0 — original repository

Budget 7 edits, read from their result file (their β, halved |E|/|V| convention). Our policies: 1 [propio] (words-greedy-seed_7); 12 replayed this cell in total. 41/41 published targets replayable (0 in a singleton community under our detection run).

| método publicado | n | SR nuestro | SR publicado | Δ | IC 95 % | gana/empata | NMI nuestro | NMI publicado |
|---|---|---|---|---|---|---|---|---|
| Aleatoria (suya) | 300 | 1.000 | 0.710 | **+0.290** | [+0.240, +0.343] | 87/213 | 0.722 | 0.696 |
| DRL original | 300 | 1.000 | 0.883 | **+0.117** | [+0.083, +0.157] | 35/265 | 0.722 | 0.685 |
| Grado | 300 | 1.000 | 0.773 | **+0.227** | [+0.180, +0.273] | 68/232 | 0.722 | 0.789 |
| Greedy (suyo) | 300 | 1.000 | 0.797 | **+0.203** | [+0.157, +0.250] | 61/239 | 0.730 | 0.773 |
| Intermediacion | 300 | 1.000 | 0.797 | **+0.203** | [+0.160, +0.253] | 61/239 | 0.725 | 0.776 |
| Roam | 300 | 1.000 | 0.447 | **+0.553** | [+0.500, +0.613] | 166/134 | 0.722 | 0.749 |

## `vote` / greedy / β = 1.0 — original repository

Budget 3 edits, read from their result file (their β, halved |E|/|V| convention). Our policies: 1 [propio] (vote-greedy-seed_0); 4 replayed this cell in total. 416/416 published targets replayable (0 in a singleton community under our detection run).

| método publicado | n | SR nuestro | SR publicado | Δ | IC 95 % | gana/empata | NMI nuestro | NMI publicado |
|---|---|---|---|---|---|---|---|---|
| Aleatoria (suya) | 300 | 0.757 | 0.353 | **+0.403** | [+0.330, +0.477] | 146/129 | 0.725 | 0.745 |
| DRL original | 300 | 0.757 | 0.497 | **+0.260** | [+0.183, +0.337] | 118/142 | 0.725 | 0.749 |
| Grado | 300 | 0.757 | 0.373 | **+0.383** | [+0.313, +0.457] | 142/131 | 0.725 | 0.737 |
| Greedy (suyo) | 300 | 0.773 | 0.383 | **+0.390** | [+0.310, +0.467] | 149/119 | 0.733 | 0.782 |
| Intermediacion | 300 | 0.797 | 0.387 | **+0.410** | [+0.333, +0.477] | 145/133 | 0.726 | 0.734 |
| Roam | 300 | 0.757 | 0.223 | **+0.533** | [+0.463, +0.603] | 178/104 | 0.725 | 0.938 |

## `vote` / greedy / β = 2.0 — original repository

Budget 6 edits, read from their result file (their β, halved |E|/|V| convention). Our policies: 1 [propio] (vote-greedy-seed_0); 4 replayed this cell in total. 426/426 published targets replayable (0 in a singleton community under our detection run).

| método publicado | n | SR nuestro | SR publicado | Δ | IC 95 % | gana/empata | NMI nuestro | NMI publicado |
|---|---|---|---|---|---|---|---|---|
| Aleatoria (suya) | 300 | 0.903 | 0.470 | **+0.433** | [+0.367, +0.497] | 140/150 | 0.760 | 0.716 |
| DRL original | 300 | 0.903 | 0.653 | **+0.250** | [+0.190, +0.313] | 93/189 | 0.760 | 0.712 |
| Grado | 300 | 0.903 | 0.530 | **+0.373** | [+0.303, +0.440] | 127/158 | 0.760 | 0.768 |
| Greedy (suyo) | 300 | 0.917 | 0.533 | **+0.383** | [+0.320, +0.447] | 130/155 | 0.739 | 0.751 |
| Intermediacion | 300 | 0.873 | 0.550 | **+0.323** | [+0.257, +0.393] | 119/159 | 0.739 | 0.725 |
| Roam | 300 | 0.903 | 0.400 | **+0.503** | [+0.440, +0.563] | 159/133 | 0.760 | 0.833 |

## `pow` / greedy / β = 1.0 — original repository

Budget 2 edits, read from their result file (their β, halved |E|/|V| convention). Our policies: 1 [propio] (pow-greedy-seed_2); 10 replayed this cell in total. 392/392 published targets replayable (0 in a singleton community under our detection run).

| método publicado | n | SR nuestro | SR publicado | Δ | IC 95 % | gana/empata | NMI nuestro | NMI publicado |
|---|---|---|---|---|---|---|---|---|
| Aleatoria (suya) | 300 | 0.957 | 0.380 | **+0.577** | [+0.517, +0.633] | 176/121 | 0.915 | 0.938 |
| DRL original | 300 | 0.957 | 0.713 | **+0.243** | [+0.187, +0.300] | 82/209 | 0.915 | 0.939 |
| Grado | 300 | 0.957 | 0.150 | **+0.807** | [+0.757, +0.850] | 243/56 | 0.915 | 0.942 |
| Greedy (suyo) | 300 | 0.957 | 0.287 | **+0.670** | [+0.610, +0.727] | 205/91 | 0.915 | 0.937 |
| Intermediacion | 300 | 0.953 | 0.640 | **+0.313** | [+0.253, +0.370] | 101/192 | 0.914 | 0.942 |
| Roam | 300 | 0.957 | 0.387 | **+0.570** | [+0.510, +0.630] | 174/123 | 0.915 | 0.939 |

## `pow` / greedy / β = 2.0 — original repository

Budget 4 edits, read from their result file (their β, halved |E|/|V| convention). Our policies: 1 [propio] (pow-greedy-seed_2); 10 replayed this cell in total. 408/408 published targets replayable (0 in a singleton community under our detection run).

| método publicado | n | SR nuestro | SR publicado | Δ | IC 95 % | gana/empata | NMI nuestro | NMI publicado |
|---|---|---|---|---|---|---|---|---|
| Aleatoria (suya) | 300 | 0.993 | 0.473 | **+0.520** | [+0.463, +0.577] | 156/144 | 0.915 | 0.936 |
| DRL original | 300 | 0.993 | 0.917 | **+0.077** | [+0.047, +0.113] | 25/273 | 0.915 | 0.935 |
| Grado | 300 | 0.993 | 0.917 | **+0.077** | [+0.043, +0.110] | 25/273 | 0.915 | 0.939 |
| Greedy (suyo) | 300 | 0.990 | 0.920 | **+0.070** | [+0.037, +0.103] | 24/273 | 0.914 | 0.933 |
| Intermediacion | 300 | 1.000 | 0.930 | **+0.070** | [+0.043, +0.100] | 21/279 | 0.915 | 0.941 |
| Roam | 300 | 0.993 | 0.287 | **+0.707** | [+0.653, +0.760] | 213/86 | 0.915 | 0.937 |

## `fb-75` / louvain / β = 1.0 — original repository — our rule: whole budget

Budget 34 edits, read from their result file (their β, halved |E|/|V| convention). Our policies: 1 [propio] (fb-75-louvain-seed_0); 2 replayed this cell in total. 145/145 published targets replayable (0 in a singleton community under our detection run).

| método publicado | n | SR nuestro | SR publicado | Δ | IC 95 % | gana/empata | NMI nuestro | NMI publicado |
|---|---|---|---|---|---|---|---|---|
| Aleatoria (suya) | 300 | 0.617 | 0.487 | **+0.130** | [+0.050, +0.213] | 100/139 | 0.668 | 0.641 |
| DRL original | 300 | 0.617 | 0.560 | **+0.057** | [-0.020, +0.133] | 78/161 | 0.668 | 0.579 |
| Grado | 300 | 0.617 | 0.417 | **+0.200** | [+0.123, +0.277] | 105/150 | 0.668 | 0.577 |
| Greedy (suyo) | 300 | 0.617 | 0.423 | **+0.193** | [+0.123, +0.263] | 97/164 | 0.668 | 0.575 |
| Intermediacion | 300 | 0.617 | 0.433 | **+0.183** | [+0.103, +0.260] | 104/147 | 0.668 | 0.576 |
| Roam | 300 | 0.617 | 0.343 | **+0.273** | [+0.193, +0.347] | 121/140 | 0.668 | 0.659 |

## `fb-75` / louvain / β = 1.0 — original repository — our rule: first success

Budget 34 edits, read from their result file (their β, halved |E|/|V| convention). Our policies: 1 [propio] (fb-75-louvain-seed_0); 2 replayed this cell in total. 145/145 published targets replayable (0 in a singleton community under our detection run).

| método publicado | n | SR nuestro | SR publicado | Δ | IC 95 % | gana/empata | NMI nuestro | NMI publicado |
|---|---|---|---|---|---|---|---|---|
| Aleatoria (suya) | 300 | 0.330 | 0.487 | **-0.157** | [-0.230, -0.080] | 51/151 | 0.674 | 0.641 |
| DRL original | 300 | 0.330 | 0.560 | **-0.230** | [-0.310, -0.153] | 44/143 | 0.674 | 0.579 |
| Grado | 300 | 0.330 | 0.417 | **-0.087** | [-0.163, -0.010] | 60/154 | 0.674 | 0.577 |
| Greedy (suyo) | 300 | 0.330 | 0.423 | **-0.093** | [-0.163, -0.020] | 52/168 | 0.674 | 0.575 |
| Intermediacion | 300 | 0.330 | 0.433 | **-0.103** | [-0.177, -0.033] | 52/165 | 0.674 | 0.576 |
| Roam | 300 | 0.330 | 0.343 | **-0.013** | [-0.087, +0.063] | 69/158 | 0.674 | 0.659 |


## Nota de lectura

Las columnas externas son los valores que **publicaron sus autores**, leídos de los archivos de resultados que acompañan a cada repositorio; no son reejecuciones locales. Nuestra columna es la misma política evaluada sobre **esos mismos episodios**, con el presupuesto de ellos. Es la comparación que la advertencia de replicación de la Sección `sec:res-agent` no podía hacer.
