# Hardness report


## Correlaciones agregadas (409 celdas canónicas, gc=1)

| covariable | media | mediana | rango | signo consistente |
|---|---|---|---|---|
| embeddedness | +0.493 | +0.491 | [-0.07; +0.94] | 404/409 |
| degree | -0.244 | -0.237 | [-0.81; +0.38] | 330/409 |
| intra_degree | -0.108 | -0.136 | [-0.73; +0.79] | 251/409 |
| community_len | -0.069 | -0.064 | [-0.64; +0.53] | 263/409 |

All variants (crisp, gc=1, no pilot): embeddedness mean +0.493, positive in 645/650
Canonical cells cover 3 algorithms ['greedy', 'louvain', 'walktrap'] and 25 datasets

## celegans-louvain-seed_0 | celegans/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.537  HE=0.293  mean rel-cost=0.519 (over successes)
  HE by intra-degree bin: [1-5]: HE=0.36 (n=99)  [5-8]: HE=0.35 (n=73)  [8-12]: HE=0.23 (n=64)  [12-47]: HE=0.20 (n=64)
  HE by degree bin:       [1-8]: HE=0.23 (n=84)  [8-12]: HE=0.32 (n=78)  [12-17]: HE=0.31 (n=67)  [17-134]: HE=0.32 (n=71)
  corr(rel_cost, ·): degree=-0.42  intra_degree=-0.31  community_len=-0.08  embeddedness=+0.67

## celegans-louvain-seed_0 | celegans/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.713  budget=14
  feasible   (intra≤14): SR=0.722  (n=255)
  infeasible (intra>14): SR=0.667  (n=45)
  SR by intra-degree bin: [1-5]: 0.75 (n=83)  [5-8]: 0.74 (n=77)  [8-12]: 0.73 (n=70)  [12-51]: 0.63 (n=70)
  corr(goal, ·): degree=-0.10  intra_degree=-0.09  community_len=+0.12  embeddedness=+0.04

## celegans-louvain-seed_0 | celegans/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.723  HE=0.315  mean rel-cost=0.633 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-5]: HE=0.33 (n=85)  [5-8]: HE=0.33 (n=70)  [8-13]: HE=0.34 (n=78)  [13-51]: HE=0.26 (n=67)
  HE by degree bin:       [1-8]: HE=0.25 (n=84)  [8-12]: HE=0.32 (n=78)  [12-17]: HE=0.24 (n=67)  [17-134]: HE=0.45 (n=71)
  corr(rel_cost, ·): degree=-0.24  intra_degree=-0.14  community_len=-0.22  embeddedness=+0.59

## celegans-louvain-seed_0 | celegans/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.613  HE=0.369  mean rel-cost=0.406 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.36 (n=77)  [4-8]: HE=0.43 (n=90)  [8-11]: HE=0.34 (n=63)  [11-51]: HE=0.32 (n=70)
  HE by degree bin:       [1-8]: HE=0.27 (n=84)  [8-12]: HE=0.43 (n=78)  [12-17]: HE=0.31 (n=67)  [17-134]: HE=0.48 (n=71)
  corr(rel_cost, ·): degree=-0.45  intra_degree=-0.28  community_len=-0.02  embeddedness=+0.70

## celegans-louvain-seed_0 | celegans/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.723  HE=0.541  mean rel-cost=0.262 (over successes)
  HE by intra-degree bin: [1-5]: HE=0.51 (n=102)  [5-7]: HE=0.61 (n=61)  [7-12]: HE=0.50 (n=70)  [12-44]: HE=0.56 (n=67)
  HE by degree bin:       [1-8]: HE=0.42 (n=84)  [8-12]: HE=0.59 (n=78)  [12-17]: HE=0.48 (n=67)  [17-134]: HE=0.69 (n=71)
  corr(rel_cost, ·): degree=-0.40  intra_degree=-0.29  community_len=+0.26  embeddedness=+0.60

## celegans-louvain-seed_0 | celegans/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.970  budget=14
  feasible   (intra≤14): SR=0.974  (n=76)
  infeasible (intra>14): SR=0.958  (n=24)
  SR by intra-degree bin: [1-6]: 1.00 (n=25)  [6-9]: 1.00 (n=32)  [9-14]: 0.89 (n=19)  [14-60]: 0.96 (n=24)
  corr(goal, ·): degree=-0.43  intra_degree=-0.36  community_len=+0.11  embeddedness=+0.08

## email-louvain-seed_0 | email/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.590  HE=0.190  mean rel-cost=0.680 (over successes)
  HE by intra-degree bin: [1-5]: HE=0.22 (n=82)  [5-16]: HE=0.23 (n=68)  [16-27]: HE=0.15 (n=76)  [27-72]: HE=0.17 (n=74)
  HE by degree bin:       [1-7]: HE=0.15 (n=80)  [7-24]: HE=0.27 (n=70)  [24-43]: HE=0.17 (n=79)  [43-175]: HE=0.19 (n=71)
  corr(rel_cost, ·): degree=-0.50  intra_degree=-0.29  community_len=-0.03  embeddedness=+0.88

## email-louvain-seed_0 | email/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.763  budget=32
  feasible   (intra≤32): SR=0.823  (n=248)
  infeasible (intra>32): SR=0.481  (n=52)
  SR by intra-degree bin: [1-5]: 0.89 (n=80)  [5-17]: 0.82 (n=73)  [17-27]: 0.75 (n=72)  [27-68]: 0.59 (n=75)
  corr(goal, ·): degree=-0.28  intra_degree=-0.32  community_len=-0.04  embeddedness=+0.17

## email-louvain-seed_0 | email/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.790  HE=0.252  mean rel-cost=0.765 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-5]: HE=0.23 (n=81)  [5-16]: HE=0.30 (n=69)  [16-27]: HE=0.23 (n=79)  [27-68]: HE=0.26 (n=71)
  HE by degree bin:       [1-7]: HE=0.16 (n=80)  [7-24]: HE=0.30 (n=70)  [24-43]: HE=0.22 (n=79)  [43-175]: HE=0.34 (n=71)
  corr(rel_cost, ·): degree=-0.32  intra_degree=-0.14  community_len=-0.03  embeddedness=+0.65

## email-louvain-seed_0 | email/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.607  HE=0.237  mean rel-cost=0.610 (over successes)
  HE by intra-degree bin: [1-5]: HE=0.23 (n=80)  [5-16]: HE=0.29 (n=71)  [16-27]: HE=0.26 (n=74)  [27-69]: HE=0.17 (n=75)
  HE by degree bin:       [1-7]: HE=0.17 (n=80)  [7-24]: HE=0.33 (n=70)  [24-43]: HE=0.23 (n=79)  [43-175]: HE=0.23 (n=71)
  corr(rel_cost, ·): degree=-0.47  intra_degree=-0.34  community_len=-0.12  embeddedness=+0.80

## email-louvain-seed_0 | email/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.783  HE=0.575  mean rel-cost=0.266 (over successes)
  HE by intra-degree bin: [1-5]: HE=0.39 (n=81)  [5-17]: HE=0.66 (n=74)  [17-30]: HE=0.56 (n=70)  [30-88]: HE=0.71 (n=75)
  HE by degree bin:       [1-7]: HE=0.36 (n=80)  [7-24]: HE=0.62 (n=70)  [24-43]: HE=0.61 (n=79)  [43-175]: HE=0.73 (n=71)
  corr(rel_cost, ·): degree=-0.43  intra_degree=-0.42  community_len=-0.29  embeddedness=+0.50

## email-louvain-seed_0 | email/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.920  budget=32
  feasible   (intra≤32): SR=1.000  (n=82)
  infeasible (intra>32): SR=0.556  (n=18)
  SR by intra-degree bin: [1-6]: 1.00 (n=27)  [6-19]: 1.00 (n=26)  [19-27]: 1.00 (n=22)  [27-68]: 0.68 (n=25)
  corr(goal, ·): degree=-0.40  intra_degree=-0.54  community_len=-0.13  embeddedness=+0.05

## fb-75-louvain-seed_0 | fb-75/louvain τ=0.5 β=1.0 gc=1 [node-hiding]

n=100  SR=0.450  budget=68
  feasible   (intra≤68): SR=0.455  (n=77)
  infeasible (intra>68): SR=0.435  (n=23)
  SR by intra-degree bin: [1-15]: 0.48 (n=25)  [15-30]: 0.43 (n=28)  [30-66]: 0.48 (n=23)  [66-241]: 0.42 (n=24)
  corr(goal, ·): degree=-0.08  intra_degree=-0.15  community_len=-0.20  embeddedness=-0.14

## fb-75-louvain-seed_0 | fb-75/louvain τ=0.5 β=None gc=1 [node-hiding]

n=100  coverage=0.580  HE=0.412  mean rel-cost=0.290 (over successes)
  HE by intra-degree bin: [1-13]: HE=0.45 (n=29)  [13-28]: HE=0.40 (n=21)  [28-59]: HE=0.43 (n=25)  [59-241]: HE=0.37 (n=25)
  HE by degree bin:       [1-20]: HE=0.42 (n=25)  [20-54]: HE=0.24 (n=25)  [54-104]: HE=0.56 (n=25)  [104-421]: HE=0.44 (n=25)
  corr(rel_cost, ·): degree=-0.34  intra_degree=-0.10  community_len=+0.30  embeddedness=+0.71

## football-demon-seed_0 | football/demon τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.943  HE=0.483  mean rel-cost=0.502 (over successes)
  HE by intra-degree bin: [2-6]: HE=0.72 (n=79)  [6-8]: HE=0.41 (n=94)  [8-9]: HE=0.39 (n=82)  [9-11]: HE=0.39 (n=45)
  HE by degree bin:       [7-10]: HE=0.44 (n=95)  [10-11]: HE=0.50 (n=180)  [11-12]: HE=0.53 (n=25)
  corr(rel_cost, ·): degree=-0.20  intra_degree=+0.42  community_len=-0.07  embeddedness=+0.48

## football-demon-seed_0 | football/demon τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=1.000  budget=10
  feasible   (intra≤10): SR=1.000  (n=288)
  infeasible (intra>10): SR=1.000  (n=12)
  SR by intra-degree bin: [2-7]: 1.00 (n=75)  [7-8]: 1.00 (n=88)  [8-9]: 1.00 (n=68)  [9-11]: 1.00 (n=69)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## football-demon-seed_0 | football/demon τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.997  HE=0.428  mean rel-cost=0.576 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [2-5]: HE=0.85 (n=79)  [5-8]: HE=0.31 (n=85)  [8-9]: HE=0.26 (n=77)  [9-11]: HE=0.25 (n=59)
  HE by degree bin:       [7-10]: HE=0.45 (n=95)  [10-11]: HE=0.42 (n=180)  [11-12]: HE=0.42 (n=25)
  corr(rel_cost, ·): degree=+0.20  intra_degree=+0.88  community_len=-0.21  embeddedness=+0.89

## football-demon-seed_0 | football/demon τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.987  HE=0.520  mean rel-cost=0.473 (over successes)
  HE by intra-degree bin: [2-5]: HE=0.83 (n=39)  [5-8]: HE=0.43 (n=41)  [8-9]: HE=0.41 (n=36)  [9-11]: HE=0.38 (n=34)
  HE by degree bin:       [8-10]: HE=0.54 (n=50)  [10-11]: HE=0.52 (n=90)  [11-12]: HE=0.46 (n=10)
  corr(rel_cost, ·): degree=+0.27  intra_degree=+0.91  community_len=+0.01  embeddedness=+0.92

## football-demon-seed_0 | football/demon τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.963  HE=0.531  mean rel-cost=0.449 (over successes)
  HE by intra-degree bin: [2-5]: HE=0.84 (n=79)  [5-8]: HE=0.45 (n=85)  [8-9]: HE=0.41 (n=73)  [9-11]: HE=0.40 (n=63)
  HE by degree bin:       [7-10]: HE=0.58 (n=95)  [10-11]: HE=0.52 (n=180)  [11-12]: HE=0.47 (n=25)
  corr(rel_cost, ·): degree=+0.20  intra_degree=+0.85  community_len=-0.21  embeddedness=+0.87

## football-demon-seed_0 | football/demon τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.970  budget=10
  feasible   (intra≤10): SR=0.968  (n=94)
  infeasible (intra>10): SR=1.000  (n=6)
  SR by intra-degree bin: [2-5]: 0.96 (n=28)  [5-8]: 0.96 (n=27)  [8-9]: 0.95 (n=21)  [9-11]: 1.00 (n=24)
  corr(goal, ·): degree=+0.15  intra_degree=+0.05  community_len=-0.02  embeddedness=+0.03

## football-demon-seed_1 | football/demon τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.993  HE=0.548  mean rel-cost=0.448 (over successes)
  HE by intra-degree bin: [2-5]: HE=0.85 (n=43)  [5-8]: HE=0.45 (n=34)  [8-9]: HE=0.43 (n=39)  [9-11]: HE=0.40 (n=34)
  HE by degree bin:       [8-10]: HE=0.59 (n=50)  [10-11]: HE=0.54 (n=90)  [11-12]: HE=0.46 (n=10)
  corr(rel_cost, ·): degree=+0.25  intra_degree=+0.91  community_len=-0.27  embeddedness=+0.93

## football-demon-seed_2 | football/demon τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.960  HE=0.511  mean rel-cost=0.468 (over successes)
  HE by intra-degree bin: [2-6]: HE=0.74 (n=42)  [6-8]: HE=0.43 (n=41)  [8-9]: HE=0.43 (n=42)  [9-11]: HE=0.40 (n=25)
  HE by degree bin:       [8-10]: HE=0.49 (n=50)  [10-11]: HE=0.52 (n=90)  [11-12]: HE=0.57 (n=10)
  corr(rel_cost, ·): degree=+0.09  intra_degree=+0.88  community_len=-0.28  embeddedness=+0.89

## football-greedy-seed_0 | football/demon τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.833  HE=0.212  mean rel-cost=0.945 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.43 (n=40)  [7-9]: HE=0.14 (n=74)  [9-12]: HE=0.12 (n=36)
  HE by degree bin:       [8-10]: HE=0.30 (n=50)  [10-11]: HE=0.18 (n=90)  [11-12]: HE=0.03 (n=10)
  corr(rel_cost, ·): degree=+0.35  intra_degree=+0.41  community_len=-0.21  embeddedness=+0.35

## football-greedy-seed_0 | football/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.977  HE=0.531  mean rel-cost=0.488 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.65 (n=101)  [7-8]: HE=0.44 (n=77)  [8-9]: HE=0.49 (n=81)  [9-11]: HE=0.51 (n=41)
  HE by degree bin:       [7-10]: HE=0.53 (n=95)  [10-11]: HE=0.50 (n=180)  [11-12]: HE=0.75 (n=25)
  corr(rel_cost, ·): degree=+0.06  intra_degree=+0.20  community_len=-0.32  embeddedness=+0.20

## football-greedy-seed_0 | football/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.980  budget=10
  feasible   (intra≤10): SR=0.979  (n=292)
  infeasible (intra>10): SR=1.000  (n=8)
  SR by intra-degree bin: [2-7]: 0.98 (n=101)  [7-8]: 0.95 (n=77)  [8-9]: 1.00 (n=81)  [9-11]: 1.00 (n=41)
  corr(goal, ·): degree=+0.06  intra_degree=+0.02  community_len=+0.24  embeddedness=-0.00

## football-greedy-seed_0 | football/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=1.000  HE=0.612  mean rel-cost=0.418 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [2-7]: HE=0.73 (n=101)  [7-8]: HE=0.49 (n=77)  [8-9]: HE=0.62 (n=81)  [9-11]: HE=0.54 (n=41)
  HE by degree bin:       [7-10]: HE=0.59 (n=95)  [10-11]: HE=0.60 (n=180)  [11-12]: HE=0.80 (n=25)
  corr(rel_cost, ·): degree=-0.07  intra_degree=+0.26  community_len=-0.02  embeddedness=+0.30

## football-greedy-seed_0 | football/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.667  mean rel-cost=0.333 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.78 (n=101)  [7-8]: HE=0.55 (n=77)  [8-9]: HE=0.68 (n=81)  [9-11]: HE=0.59 (n=41)
  HE by degree bin:       [7-10]: HE=0.63 (n=95)  [10-11]: HE=0.66 (n=180)  [11-12]: HE=0.84 (n=25)
  corr(rel_cost, ·): degree=-0.11  intra_degree=+0.29  community_len=-0.05  embeddedness=+0.34

## football-greedy-seed_0 | football/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.762  mean rel-cost=0.238 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.81 (n=101)  [7-8]: HE=0.74 (n=77)  [8-9]: HE=0.76 (n=81)  [9-11]: HE=0.68 (n=41)
  HE by degree bin:       [7-10]: HE=0.75 (n=95)  [10-11]: HE=0.75 (n=180)  [11-12]: HE=0.89 (n=25)
  corr(rel_cost, ·): degree=-0.07  intra_degree=+0.18  community_len=+0.27  embeddedness=+0.22

## football-greedy-seed_0 | football/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.930  budget=10
  feasible   (intra≤10): SR=0.929  (n=98)
  infeasible (intra>10): SR=1.000  (n=2)
  SR by intra-degree bin: [3-7]: 0.88 (n=33)  [7-8]: 0.92 (n=25)  [8-9]: 0.97 (n=30)  [9-11]: 1.00 (n=12)
  corr(goal, ·): degree=+0.29  intra_degree=+0.07  community_len=+0.33  embeddedness=-0.04

## football-greedy-seed_0 | football/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.647  HE=0.148  mean rel-cost=1.004 (over successes)
  HE by intra-degree bin: [3-7]: HE=0.30 (n=87)  [7-8]: HE=0.07 (n=175)  [8-9]: HE=0.14 (n=38)
  HE by degree bin:       [7-10]: HE=0.21 (n=95)  [10-11]: HE=0.12 (n=180)  [11-12]: HE=0.08 (n=25)
  corr(rel_cost, ·): degree=+0.31  intra_degree=+0.46  community_len=-0.58  embeddedness=+0.37

## football-greedy-seed_0 | football/walktrap τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.990  HE=0.272  mean rel-cost=0.756 (over successes)
  HE by intra-degree bin: [4-7]: HE=0.40 (n=81)  [7-8]: HE=0.23 (n=202)  [8-9]: HE=0.17 (n=17)
  HE by degree bin:       [7-10]: HE=0.28 (n=95)  [10-11]: HE=0.25 (n=180)  [11-12]: HE=0.40 (n=25)
  corr(rel_cost, ·): degree=+0.06  intra_degree=+0.49  community_len=-0.38  embeddedness=+0.53

## football-greedy-seed_0_beta1.0 | football/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.970  budget=10
  feasible   (intra≤10): SR=0.969  (n=292)
  infeasible (intra>10): SR=1.000  (n=8)
  SR by intra-degree bin: [2-7]: 0.99 (n=101)  [7-8]: 0.95 (n=77)  [8-9]: 1.00 (n=81)  [9-11]: 0.90 (n=41)
  corr(goal, ·): degree=+0.02  intra_degree=-0.09  community_len=+0.07  embeddedness=-0.11

## football-greedy-seed_0_gated | football/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.960  HE=0.526  mean rel-cost=0.475 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.65 (n=101)  [7-8]: HE=0.44 (n=77)  [8-9]: HE=0.46 (n=81)  [9-11]: HE=0.51 (n=41)
  HE by degree bin:       [7-10]: HE=0.48 (n=95)  [10-11]: HE=0.52 (n=180)  [11-12]: HE=0.76 (n=25)
  corr(rel_cost, ·): degree=-0.00  intra_degree=+0.26  community_len=-0.12  embeddedness=+0.27

## football-greedy-seed_0_gated | football/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.950  budget=10
  feasible   (intra≤10): SR=0.959  (n=292)
  infeasible (intra>10): SR=0.625  (n=8)
  SR by intra-degree bin: [2-7]: 0.97 (n=101)  [7-8]: 0.92 (n=77)  [8-9]: 1.00 (n=81)  [9-11]: 0.85 (n=41)
  corr(goal, ·): degree=-0.11  intra_degree=-0.12  community_len=+0.19  embeddedness=-0.08

## football-greedy-seed_0_gated | football/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=1.000  HE=0.550  mean rel-cost=0.504 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [2-7]: HE=0.71 (n=101)  [7-8]: HE=0.46 (n=77)  [8-9]: HE=0.52 (n=81)  [9-11]: HE=0.38 (n=41)
  HE by degree bin:       [7-10]: HE=0.50 (n=95)  [10-11]: HE=0.55 (n=180)  [11-12]: HE=0.78 (n=25)
  corr(rel_cost, ·): degree=-0.04  intra_degree=+0.36  community_len=-0.01  embeddedness=+0.40

## football-greedy-seed_0_gated | football/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.631  mean rel-cost=0.378 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.74 (n=101)  [7-8]: HE=0.52 (n=77)  [8-9]: HE=0.63 (n=81)  [9-11]: HE=0.58 (n=41)
  HE by degree bin:       [7-10]: HE=0.59 (n=95)  [10-11]: HE=0.63 (n=180)  [11-12]: HE=0.79 (n=25)
  corr(rel_cost, ·): degree=-0.05  intra_degree=+0.25  community_len=-0.16  embeddedness=+0.28

## football-greedy-seed_0_gated | football/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.727  mean rel-cost=0.273 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.80 (n=101)  [7-8]: HE=0.64 (n=77)  [8-9]: HE=0.75 (n=81)  [9-11]: HE=0.66 (n=41)
  HE by degree bin:       [7-10]: HE=0.66 (n=95)  [10-11]: HE=0.74 (n=180)  [11-12]: HE=0.90 (n=25)
  corr(rel_cost, ·): degree=-0.17  intra_degree=+0.19  community_len=+0.14  embeddedness=+0.26

## football-greedy-seed_0_gated | football/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.840  budget=10
  feasible   (intra≤10): SR=0.837  (n=98)
  infeasible (intra>10): SR=1.000  (n=2)
  SR by intra-degree bin: [3-7]: 0.94 (n=33)  [7-8]: 0.84 (n=25)  [8-9]: 0.73 (n=30)  [9-11]: 0.83 (n=12)
  corr(goal, ·): degree=-0.02  intra_degree=-0.18  community_len=+0.06  embeddedness=-0.20

## football-greedy-seed_0_itdual | football/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.850  budget=10
  feasible   (intra≤10): SR=0.866  (n=292)
  infeasible (intra>10): SR=0.250  (n=8)
  SR by intra-degree bin: [2-7]: 0.95 (n=101)  [7-8]: 0.90 (n=77)  [8-9]: 0.88 (n=81)  [9-11]: 0.46 (n=41)
  corr(goal, ·): degree=+0.02  intra_degree=-0.32  community_len=-0.01  embeddedness=-0.34

## football-greedy-seed_0_itdual | football/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.993  HE=0.512  mean rel-cost=0.524 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.70 (n=101)  [7-8]: HE=0.49 (n=77)  [8-9]: HE=0.40 (n=81)  [9-11]: HE=0.31 (n=41)
  HE by degree bin:       [7-10]: HE=0.49 (n=95)  [10-11]: HE=0.50 (n=180)  [11-12]: HE=0.68 (n=25)
  corr(rel_cost, ·): degree=-0.04  intra_degree=+0.44  community_len=+0.06  embeddedness=+0.47

## football-greedy-seed_0_itsingle | football/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.903  budget=10
  feasible   (intra≤10): SR=0.901  (n=292)
  infeasible (intra>10): SR=1.000  (n=8)
  SR by intra-degree bin: [2-7]: 0.94 (n=101)  [7-8]: 0.90 (n=77)  [8-9]: 0.95 (n=81)  [9-11]: 0.73 (n=41)
  corr(goal, ·): degree=-0.07  intra_degree=-0.15  community_len=-0.05  embeddedness=-0.13

## football-greedy-seed_0_itsingle | football/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.599  mean rel-cost=0.407 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.70 (n=101)  [7-8]: HE=0.50 (n=77)  [8-9]: HE=0.59 (n=81)  [9-11]: HE=0.56 (n=41)
  HE by degree bin:       [7-10]: HE=0.53 (n=95)  [10-11]: HE=0.62 (n=180)  [11-12]: HE=0.70 (n=25)
  corr(rel_cost, ·): degree=-0.08  intra_degree=+0.21  community_len=-0.06  embeddedness=+0.25

## football-greedy-seed_0_remfirst | football/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.406  mean rel-cost=0.599 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.64 (n=101)  [7-8]: HE=0.39 (n=77)  [8-9]: HE=0.25 (n=81)  [9-11]: HE=0.17 (n=41)
  HE by degree bin:       [7-10]: HE=0.40 (n=95)  [10-11]: HE=0.38 (n=180)  [11-12]: HE=0.58 (n=25)
  corr(rel_cost, ·): degree=+0.06  intra_degree=+0.66  community_len=+0.14  embeddedness=+0.66

## football-greedy-seed_0_remfirst | football/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.940  budget=10
  feasible   (intra≤10): SR=0.938  (n=292)
  infeasible (intra>10): SR=1.000  (n=8)
  SR by intra-degree bin: [2-7]: 0.99 (n=101)  [7-8]: 1.00 (n=77)  [8-9]: 0.86 (n=81)  [9-11]: 0.85 (n=41)
  corr(goal, ·): degree=-0.07  intra_degree=-0.19  community_len=-0.03  embeddedness=-0.17

## football-greedy-seed_0_remfirst | football/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=1.000  HE=0.475  mean rel-cost=0.609 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [2-7]: HE=0.71 (n=101)  [7-8]: HE=0.43 (n=77)  [8-9]: HE=0.32 (n=81)  [9-11]: HE=0.30 (n=41)
  HE by degree bin:       [7-10]: HE=0.47 (n=95)  [10-11]: HE=0.45 (n=180)  [11-12]: HE=0.63 (n=25)
  corr(rel_cost, ·): degree=+0.04  intra_degree=+0.48  community_len=+0.13  embeddedness=+0.49

## football-greedy-seed_0_remfirst | football/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.542  mean rel-cost=0.463 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.75 (n=101)  [7-8]: HE=0.50 (n=77)  [8-9]: HE=0.42 (n=81)  [9-11]: HE=0.35 (n=41)
  HE by degree bin:       [7-10]: HE=0.52 (n=95)  [10-11]: HE=0.54 (n=180)  [11-12]: HE=0.68 (n=25)
  corr(rel_cost, ·): degree=+0.00  intra_degree=+0.50  community_len=+0.05  embeddedness=+0.52

## football-greedy-seed_0_remfirst | football/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.729  mean rel-cost=0.271 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.81 (n=101)  [7-8]: HE=0.64 (n=77)  [8-9]: HE=0.75 (n=81)  [9-11]: HE=0.65 (n=41)
  HE by degree bin:       [7-10]: HE=0.67 (n=95)  [10-11]: HE=0.74 (n=180)  [11-12]: HE=0.88 (n=25)
  corr(rel_cost, ·): degree=-0.16  intra_degree=+0.22  community_len=+0.13  embeddedness=+0.29

## football-greedy-seed_0_remfirst | football/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.910  budget=10
  feasible   (intra≤10): SR=0.908  (n=98)
  infeasible (intra>10): SR=1.000  (n=2)
  SR by intra-degree bin: [3-7]: 0.97 (n=33)  [7-8]: 1.00 (n=25)  [8-9]: 0.77 (n=30)  [9-11]: 0.92 (n=12)
  corr(goal, ·): degree=-0.00  intra_degree=-0.18  community_len=-0.07  embeddedness=-0.20

## football-greedy-seed_1 | football/demon τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.507  HE=0.163  mean rel-cost=0.794 (over successes)
  HE by intra-degree bin: [2-5]: HE=0.32 (n=43)  [5-8]: HE=0.13 (n=34)  [8-9]: HE=0.07 (n=39)  [9-11]: HE=0.11 (n=34)
  HE by degree bin:       [8-10]: HE=0.22 (n=50)  [10-11]: HE=0.15 (n=90)  [11-12]: HE=0.00 (n=10)
  corr(rel_cost, ·): degree=+0.31  intra_degree=+0.28  community_len=-0.40  embeddedness=+0.24

## football-greedy-seed_1 | football/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.950  HE=0.515  mean rel-cost=0.483 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.62 (n=101)  [7-8]: HE=0.45 (n=77)  [8-9]: HE=0.48 (n=81)  [9-11]: HE=0.45 (n=41)
  HE by degree bin:       [7-10]: HE=0.42 (n=95)  [10-11]: HE=0.53 (n=180)  [11-12]: HE=0.74 (n=25)
  corr(rel_cost, ·): degree=-0.04  intra_degree=+0.20  community_len=-0.16  embeddedness=+0.22

## football-greedy-seed_1 | football/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.960  budget=10
  feasible   (intra≤10): SR=0.959  (n=292)
  infeasible (intra>10): SR=1.000  (n=8)
  SR by intra-degree bin: [2-7]: 0.97 (n=101)  [7-8]: 0.95 (n=77)  [8-9]: 0.94 (n=81)  [9-11]: 1.00 (n=41)
  corr(goal, ·): degree=+0.02  intra_degree=-0.03  community_len=+0.10  embeddedness=-0.04

## football-greedy-seed_1 | football/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.997  HE=0.574  mean rel-cost=0.462 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [2-7]: HE=0.70 (n=101)  [7-8]: HE=0.46 (n=77)  [8-9]: HE=0.56 (n=81)  [9-11]: HE=0.49 (n=41)
  HE by degree bin:       [7-10]: HE=0.48 (n=95)  [10-11]: HE=0.59 (n=180)  [11-12]: HE=0.80 (n=25)
  corr(rel_cost, ·): degree=-0.13  intra_degree=+0.27  community_len=+0.01  embeddedness=+0.33

## football-greedy-seed_1 | football/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.638  mean rel-cost=0.362 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.77 (n=101)  [7-8]: HE=0.53 (n=77)  [8-9]: HE=0.63 (n=81)  [9-11]: HE=0.54 (n=41)
  HE by degree bin:       [7-10]: HE=0.54 (n=95)  [10-11]: HE=0.66 (n=180)  [11-12]: HE=0.84 (n=25)
  corr(rel_cost, ·): degree=-0.17  intra_degree=+0.31  community_len=+0.03  embeddedness=+0.39

## football-greedy-seed_1 | football/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.731  mean rel-cost=0.269 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.80 (n=101)  [7-8]: HE=0.66 (n=77)  [8-9]: HE=0.74 (n=81)  [9-11]: HE=0.69 (n=41)
  HE by degree bin:       [7-10]: HE=0.70 (n=95)  [10-11]: HE=0.73 (n=180)  [11-12]: HE=0.89 (n=25)
  corr(rel_cost, ·): degree=-0.10  intra_degree=+0.16  community_len=+0.17  embeddedness=+0.21

## football-greedy-seed_1 | football/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.930  budget=10
  feasible   (intra≤10): SR=0.929  (n=98)
  infeasible (intra>10): SR=1.000  (n=2)
  SR by intra-degree bin: [3-7]: 0.94 (n=33)  [7-8]: 0.96 (n=25)  [8-9]: 0.87 (n=30)  [9-11]: 1.00 (n=12)
  corr(goal, ·): degree=+0.03  intra_degree=-0.06  community_len=+0.02  embeddedness=-0.07

## football-greedy-seed_1 | football/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.560  HE=0.134  mean rel-cost=0.970 (over successes)
  HE by intra-degree bin: [3-7]: HE=0.23 (n=87)  [7-8]: HE=0.08 (n=175)  [8-9]: HE=0.17 (n=38)
  HE by degree bin:       [7-10]: HE=0.20 (n=95)  [10-11]: HE=0.10 (n=180)  [11-12]: HE=0.14 (n=25)
  corr(rel_cost, ·): degree=+0.30  intra_degree=+0.42  community_len=-0.63  embeddedness=+0.34

## football-greedy-seed_1 | football/walktrap τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.940  HE=0.275  mean rel-cost=0.747 (over successes)
  HE by intra-degree bin: [4-7]: HE=0.43 (n=81)  [7-8]: HE=0.23 (n=202)  [8-9]: HE=0.12 (n=17)
  HE by degree bin:       [7-10]: HE=0.30 (n=95)  [10-11]: HE=0.25 (n=180)  [11-12]: HE=0.38 (n=25)
  corr(rel_cost, ·): degree=+0.10  intra_degree=+0.43  community_len=-0.47  embeddedness=+0.43

## football-greedy-seed_1_beta1.0 | football/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.930  budget=10
  feasible   (intra≤10): SR=0.928  (n=292)
  infeasible (intra>10): SR=1.000  (n=8)
  SR by intra-degree bin: [2-7]: 1.00 (n=101)  [7-8]: 0.84 (n=77)  [8-9]: 0.93 (n=81)  [9-11]: 0.93 (n=41)
  corr(goal, ·): degree=+0.08  intra_degree=-0.11  community_len=+0.12  embeddedness=-0.15

## football-greedy-seed_1_gated | football/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.557  mean rel-cost=0.450 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.73 (n=101)  [7-8]: HE=0.42 (n=77)  [8-9]: HE=0.50 (n=81)  [9-11]: HE=0.51 (n=41)
  HE by degree bin:       [7-10]: HE=0.54 (n=95)  [10-11]: HE=0.53 (n=180)  [11-12]: HE=0.78 (n=25)
  corr(rel_cost, ·): degree=-0.03  intra_degree=+0.38  community_len=+0.10  embeddedness=+0.41

## football-greedy-seed_1_gated | football/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.980  budget=10
  feasible   (intra≤10): SR=0.990  (n=292)
  infeasible (intra>10): SR=0.625  (n=8)
  SR by intra-degree bin: [2-7]: 0.99 (n=101)  [7-8]: 1.00 (n=77)  [8-9]: 0.99 (n=81)  [9-11]: 0.90 (n=41)
  corr(goal, ·): degree=-0.00  intra_degree=-0.16  community_len=-0.10  embeddedness=-0.16

## football-greedy-seed_1_gated | football/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=1.000  HE=0.565  mean rel-cost=0.488 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [2-7]: HE=0.73 (n=101)  [7-8]: HE=0.42 (n=77)  [8-9]: HE=0.57 (n=81)  [9-11]: HE=0.43 (n=41)
  HE by degree bin:       [7-10]: HE=0.54 (n=95)  [10-11]: HE=0.55 (n=180)  [11-12]: HE=0.80 (n=25)
  corr(rel_cost, ·): degree=-0.00  intra_degree=+0.34  community_len=+0.11  embeddedness=+0.35

## football-greedy-seed_1_gated | football/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.639  mean rel-cost=0.362 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.77 (n=101)  [7-8]: HE=0.52 (n=77)  [8-9]: HE=0.62 (n=81)  [9-11]: HE=0.58 (n=41)
  HE by degree bin:       [7-10]: HE=0.58 (n=95)  [10-11]: HE=0.64 (n=180)  [11-12]: HE=0.82 (n=25)
  corr(rel_cost, ·): degree=-0.09  intra_degree=+0.29  community_len=+0.03  embeddedness=+0.34

## football-greedy-seed_1_gated | football/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.738  mean rel-cost=0.262 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.82 (n=101)  [7-8]: HE=0.67 (n=77)  [8-9]: HE=0.74 (n=81)  [9-11]: HE=0.67 (n=41)
  HE by degree bin:       [7-10]: HE=0.72 (n=95)  [10-11]: HE=0.73 (n=180)  [11-12]: HE=0.89 (n=25)
  corr(rel_cost, ·): degree=-0.06  intra_degree=+0.20  community_len=+0.27  embeddedness=+0.23

## football-greedy-seed_1_gated | football/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.910  budget=10
  feasible   (intra≤10): SR=0.908  (n=98)
  infeasible (intra>10): SR=1.000  (n=2)
  SR by intra-degree bin: [3-7]: 0.88 (n=33)  [7-8]: 0.96 (n=25)  [8-9]: 0.90 (n=30)  [9-11]: 0.92 (n=12)
  corr(goal, ·): degree=+0.04  intra_degree=-0.01  community_len=+0.13  embeddedness=-0.02

## football-greedy-seed_1_itdual | football/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.947  budget=10
  feasible   (intra≤10): SR=0.945  (n=292)
  infeasible (intra>10): SR=1.000  (n=8)
  SR by intra-degree bin: [2-7]: 0.94 (n=101)  [7-8]: 0.95 (n=77)  [8-9]: 1.00 (n=81)  [9-11]: 0.85 (n=41)
  corr(goal, ·): degree=-0.13  intra_degree=-0.07  community_len=+0.23  embeddedness=-0.02

## football-greedy-seed_1_itdual | football/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.502  mean rel-cost=0.498 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.65 (n=101)  [7-8]: HE=0.47 (n=77)  [8-9]: HE=0.44 (n=81)  [9-11]: HE=0.34 (n=41)
  HE by degree bin:       [7-10]: HE=0.50 (n=95)  [10-11]: HE=0.48 (n=180)  [11-12]: HE=0.66 (n=25)
  corr(rel_cost, ·): degree=-0.01  intra_degree=+0.41  community_len=-0.02  embeddedness=+0.44

## football-greedy-seed_1_itsingle | football/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.933  budget=10
  feasible   (intra≤10): SR=0.938  (n=292)
  infeasible (intra>10): SR=0.750  (n=8)
  SR by intra-degree bin: [2-7]: 0.94 (n=101)  [7-8]: 0.88 (n=77)  [8-9]: 1.00 (n=81)  [9-11]: 0.88 (n=41)
  corr(goal, ·): degree=+0.06  intra_degree=-0.06  community_len=+0.29  embeddedness=-0.09

## football-greedy-seed_1_itsingle | football/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.555  mean rel-cost=0.447 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.72 (n=101)  [7-8]: HE=0.49 (n=77)  [8-9]: HE=0.44 (n=81)  [9-11]: HE=0.51 (n=41)
  HE by degree bin:       [7-10]: HE=0.49 (n=95)  [10-11]: HE=0.57 (n=180)  [11-12]: HE=0.67 (n=25)
  corr(rel_cost, ·): degree=-0.07  intra_degree=+0.41  community_len=-0.13  embeddedness=+0.46

## football-greedy-seed_1_remfirst | football/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.415  mean rel-cost=0.590 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.61 (n=101)  [7-8]: HE=0.38 (n=77)  [8-9]: HE=0.29 (n=81)  [9-11]: HE=0.24 (n=41)
  HE by degree bin:       [7-10]: HE=0.39 (n=95)  [10-11]: HE=0.40 (n=180)  [11-12]: HE=0.64 (n=25)
  corr(rel_cost, ·): degree=+0.01  intra_degree=+0.55  community_len=+0.12  embeddedness=+0.57

## football-greedy-seed_1_remfirst | football/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.967  budget=10
  feasible   (intra≤10): SR=0.966  (n=292)
  infeasible (intra>10): SR=1.000  (n=8)
  SR by intra-degree bin: [2-7]: 1.00 (n=101)  [7-8]: 0.95 (n=77)  [8-9]: 1.00 (n=81)  [9-11]: 0.85 (n=41)
  corr(goal, ·): degree=-0.08  intra_degree=-0.14  community_len=+0.08  embeddedness=-0.11

## football-greedy-seed_1_remfirst | football/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=1.000  HE=0.479  mean rel-cost=0.581 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [2-7]: HE=0.69 (n=101)  [7-8]: HE=0.40 (n=77)  [8-9]: HE=0.35 (n=81)  [9-11]: HE=0.36 (n=41)
  HE by degree bin:       [7-10]: HE=0.46 (n=95)  [10-11]: HE=0.46 (n=180)  [11-12]: HE=0.67 (n=25)
  corr(rel_cost, ·): degree=+0.00  intra_degree=+0.44  community_len=+0.05  embeddedness=+0.46

## football-greedy-seed_1_remfirst | football/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.555  mean rel-cost=0.449 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.74 (n=101)  [7-8]: HE=0.46 (n=77)  [8-9]: HE=0.49 (n=81)  [9-11]: HE=0.41 (n=41)
  HE by degree bin:       [7-10]: HE=0.53 (n=95)  [10-11]: HE=0.55 (n=180)  [11-12]: HE=0.73 (n=25)
  corr(rel_cost, ·): degree=-0.03  intra_degree=+0.43  community_len=-0.05  embeddedness=+0.46

## football-greedy-seed_1_remfirst | football/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.754  mean rel-cost=0.246 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.81 (n=101)  [7-8]: HE=0.69 (n=77)  [8-9]: HE=0.78 (n=81)  [9-11]: HE=0.68 (n=41)
  HE by degree bin:       [7-10]: HE=0.73 (n=95)  [10-11]: HE=0.75 (n=180)  [11-12]: HE=0.88 (n=25)
  corr(rel_cost, ·): degree=-0.13  intra_degree=+0.17  community_len=+0.30  embeddedness=+0.23

## football-greedy-seed_1_remfirst | football/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.990  budget=10
  feasible   (intra≤10): SR=0.990  (n=98)
  infeasible (intra>10): SR=1.000  (n=2)
  SR by intra-degree bin: [3-7]: 1.00 (n=33)  [7-8]: 1.00 (n=25)  [8-9]: 1.00 (n=30)  [9-11]: 0.92 (n=12)
  corr(goal, ·): degree=-0.04  intra_degree=-0.13  community_len=-0.05  embeddedness=-0.12

## football-greedy-seed_2 | football/demon τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.840  HE=0.171  mean rel-cost=1.067 (over successes)
  HE by intra-degree bin: [2-5]: HE=0.39 (n=38)  [5-8]: HE=0.16 (n=42)  [8-9]: HE=0.03 (n=35)  [9-11]: HE=0.08 (n=35)
  HE by degree bin:       [8-10]: HE=0.26 (n=50)  [10-11]: HE=0.14 (n=90)  [11-12]: HE=0.07 (n=10)
  corr(rel_cost, ·): degree=+0.34  intra_degree=+0.49  community_len=-0.21  embeddedness=+0.46

## football-greedy-seed_2 | football/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.987  HE=0.532  mean rel-cost=0.480 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.70 (n=101)  [7-8]: HE=0.44 (n=77)  [8-9]: HE=0.42 (n=81)  [9-11]: HE=0.52 (n=41)
  HE by degree bin:       [7-10]: HE=0.48 (n=95)  [10-11]: HE=0.53 (n=180)  [11-12]: HE=0.74 (n=25)
  corr(rel_cost, ·): degree=-0.00  intra_degree=+0.30  community_len=-0.06  embeddedness=+0.32

## football-greedy-seed_2 | football/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.963  budget=10
  feasible   (intra≤10): SR=0.962  (n=292)
  infeasible (intra>10): SR=1.000  (n=8)
  SR by intra-degree bin: [2-7]: 0.98 (n=101)  [7-8]: 0.95 (n=77)  [8-9]: 0.99 (n=81)  [9-11]: 0.90 (n=41)
  corr(goal, ·): degree=-0.04  intra_degree=-0.08  community_len=+0.09  embeddedness=-0.08

## football-greedy-seed_2 | football/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=1.000  HE=0.625  mean rel-cost=0.401 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [2-7]: HE=0.74 (n=101)  [7-8]: HE=0.52 (n=77)  [8-9]: HE=0.58 (n=81)  [9-11]: HE=0.62 (n=41)
  HE by degree bin:       [7-10]: HE=0.56 (n=95)  [10-11]: HE=0.64 (n=180)  [11-12]: HE=0.77 (n=25)
  corr(rel_cost, ·): degree=-0.06  intra_degree=+0.24  community_len=-0.01  embeddedness=+0.28

## football-greedy-seed_2 | football/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.676  mean rel-cost=0.326 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.79 (n=101)  [7-8]: HE=0.57 (n=77)  [8-9]: HE=0.64 (n=81)  [9-11]: HE=0.68 (n=41)
  HE by degree bin:       [7-10]: HE=0.61 (n=95)  [10-11]: HE=0.69 (n=180)  [11-12]: HE=0.84 (n=25)
  corr(rel_cost, ·): degree=-0.14  intra_degree=+0.25  community_len=+0.00  embeddedness=+0.31

## football-greedy-seed_2 | football/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.766  mean rel-cost=0.236 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.80 (n=101)  [7-8]: HE=0.74 (n=77)  [8-9]: HE=0.74 (n=81)  [9-11]: HE=0.76 (n=41)
  HE by degree bin:       [7-10]: HE=0.72 (n=95)  [10-11]: HE=0.77 (n=180)  [11-12]: HE=0.89 (n=25)
  corr(rel_cost, ·): degree=-0.13  intra_degree=+0.13  community_len=+0.23  embeddedness=+0.19

## football-greedy-seed_2 | football/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.900  budget=10
  feasible   (intra≤10): SR=0.898  (n=98)
  infeasible (intra>10): SR=1.000  (n=2)
  SR by intra-degree bin: [3-7]: 0.91 (n=33)  [7-8]: 0.96 (n=25)  [8-9]: 0.97 (n=30)  [9-11]: 0.58 (n=12)
  corr(goal, ·): degree=-0.15  intra_degree=-0.18  community_len=+0.10  embeddedness=-0.13

## football-greedy-seed_2 | football/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.677  HE=0.114  mean rel-cost=1.046 (over successes)
  HE by intra-degree bin: [3-7]: HE=0.25 (n=85)  [7-8]: HE=0.05 (n=179)  [8-10]: HE=0.09 (n=36)
  HE by degree bin:       [7-10]: HE=0.21 (n=95)  [10-11]: HE=0.08 (n=180)  [11-12]: HE=0.01 (n=25)
  corr(rel_cost, ·): degree=+0.38  intra_degree=+0.53  community_len=-0.64  embeddedness=+0.44

## football-greedy-seed_2 | football/walktrap τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.990  HE=0.257  mean rel-cost=0.772 (over successes)
  HE by intra-degree bin: [4-7]: HE=0.39 (n=81)  [7-8]: HE=0.22 (n=202)  [8-9]: HE=0.12 (n=17)
  HE by degree bin:       [7-10]: HE=0.28 (n=95)  [10-11]: HE=0.23 (n=180)  [11-12]: HE=0.33 (n=25)
  corr(rel_cost, ·): degree=+0.14  intra_degree=+0.53  community_len=-0.46  embeddedness=+0.53

## football-greedy-seed_2_beta1.0 | football/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.990  budget=10
  feasible   (intra≤10): SR=0.990  (n=292)
  infeasible (intra>10): SR=1.000  (n=8)
  SR by intra-degree bin: [2-7]: 1.00 (n=101)  [7-8]: 1.00 (n=77)  [8-9]: 1.00 (n=81)  [9-11]: 0.93 (n=41)
  corr(goal, ·): degree=+0.08  intra_degree=-0.12  community_len=-0.12  embeddedness=-0.17

## football-greedy-seed_2_gated | football/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.394  mean rel-cost=0.650 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.59 (n=101)  [7-8]: HE=0.34 (n=77)  [8-9]: HE=0.29 (n=81)  [9-11]: HE=0.22 (n=41)
  HE by degree bin:       [7-10]: HE=0.43 (n=95)  [10-11]: HE=0.35 (n=180)  [11-12]: HE=0.57 (n=25)
  corr(rel_cost, ·): degree=+0.14  intra_degree=+0.53  community_len=+0.02  embeddedness=+0.50

## football-greedy-seed_2_gated | football/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.890  budget=10
  feasible   (intra≤10): SR=0.897  (n=292)
  infeasible (intra>10): SR=0.625  (n=8)
  SR by intra-degree bin: [2-7]: 0.93 (n=101)  [7-8]: 0.91 (n=77)  [8-9]: 0.88 (n=81)  [9-11]: 0.78 (n=41)
  corr(goal, ·): degree=-0.16  intra_degree=-0.17  community_len=+0.12  embeddedness=-0.12

## football-greedy-seed_2_gated | football/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=1.000  HE=0.443  mean rel-cost=0.645 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [2-7]: HE=0.64 (n=101)  [7-8]: HE=0.37 (n=77)  [8-9]: HE=0.35 (n=81)  [9-11]: HE=0.28 (n=41)
  HE by degree bin:       [7-10]: HE=0.46 (n=95)  [10-11]: HE=0.41 (n=180)  [11-12]: HE=0.65 (n=25)
  corr(rel_cost, ·): degree=+0.06  intra_degree=+0.45  community_len=-0.05  embeddedness=+0.45

## football-greedy-seed_2_gated | football/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.524  mean rel-cost=0.507 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.72 (n=101)  [7-8]: HE=0.44 (n=77)  [8-9]: HE=0.45 (n=81)  [9-11]: HE=0.35 (n=41)
  HE by degree bin:       [7-10]: HE=0.51 (n=95)  [10-11]: HE=0.51 (n=180)  [11-12]: HE=0.68 (n=25)
  corr(rel_cost, ·): degree=+0.04  intra_degree=+0.46  community_len=-0.03  embeddedness=+0.46

## football-greedy-seed_2_gated | football/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.720  mean rel-cost=0.285 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.81 (n=101)  [7-8]: HE=0.66 (n=77)  [8-9]: HE=0.72 (n=81)  [9-11]: HE=0.61 (n=41)
  HE by degree bin:       [7-10]: HE=0.70 (n=95)  [10-11]: HE=0.71 (n=180)  [11-12]: HE=0.88 (n=25)
  corr(rel_cost, ·): degree=-0.05  intra_degree=+0.24  community_len=+0.22  embeddedness=+0.27

## football-greedy-seed_2_gated | football/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.850  budget=10
  feasible   (intra≤10): SR=0.847  (n=98)
  infeasible (intra>10): SR=1.000  (n=2)
  SR by intra-degree bin: [3-7]: 0.70 (n=33)  [7-8]: 1.00 (n=25)  [8-9]: 0.87 (n=30)  [9-11]: 0.92 (n=12)
  corr(goal, ·): degree=+0.11  intra_degree=+0.13  community_len=+0.13  embeddedness=+0.10

## football-greedy-seed_2_itdual | football/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.937  budget=10
  feasible   (intra≤10): SR=0.945  (n=292)
  infeasible (intra>10): SR=0.625  (n=8)
  SR by intra-degree bin: [2-7]: 0.99 (n=101)  [7-8]: 0.96 (n=77)  [8-9]: 0.98 (n=81)  [9-11]: 0.68 (n=41)
  corr(goal, ·): degree=-0.06  intra_degree=-0.24  community_len=-0.17  embeddedness=-0.23

## football-greedy-seed_2_itdual | football/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.584  mean rel-cost=0.421 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.74 (n=101)  [7-8]: HE=0.50 (n=77)  [8-9]: HE=0.53 (n=81)  [9-11]: HE=0.45 (n=41)
  HE by degree bin:       [7-10]: HE=0.56 (n=95)  [10-11]: HE=0.58 (n=180)  [11-12]: HE=0.71 (n=25)
  corr(rel_cost, ·): degree=-0.01  intra_degree=+0.41  community_len=+0.03  embeddedness=+0.42

## football-greedy-seed_2_itsingle | football/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.883  budget=10
  feasible   (intra≤10): SR=0.901  (n=292)
  infeasible (intra>10): SR=0.250  (n=8)
  SR by intra-degree bin: [2-7]: 0.98 (n=101)  [7-8]: 0.96 (n=77)  [8-9]: 0.83 (n=81)  [9-11]: 0.61 (n=41)
  corr(goal, ·): degree=-0.16  intra_degree=-0.32  community_len=-0.11  embeddedness=-0.26

## football-greedy-seed_2_itsingle | football/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.990  HE=0.542  mean rel-cost=0.490 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.77 (n=101)  [7-8]: HE=0.49 (n=77)  [8-9]: HE=0.48 (n=81)  [9-11]: HE=0.21 (n=41)
  HE by degree bin:       [7-10]: HE=0.52 (n=95)  [10-11]: HE=0.54 (n=180)  [11-12]: HE=0.58 (n=25)
  corr(rel_cost, ·): degree=+0.09  intra_degree=+0.51  community_len=+0.09  embeddedness=+0.49

## football-greedy-seed_2_remfirst | football/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.438  mean rel-cost=0.562 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.65 (n=101)  [7-8]: HE=0.41 (n=77)  [8-9]: HE=0.30 (n=81)  [9-11]: HE=0.24 (n=41)
  HE by degree bin:       [7-10]: HE=0.46 (n=95)  [10-11]: HE=0.40 (n=180)  [11-12]: HE=0.62 (n=25)
  corr(rel_cost, ·): degree=+0.08  intra_degree=+0.62  community_len=+0.10  embeddedness=+0.62

## football-greedy-seed_2_remfirst | football/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.967  budget=10
  feasible   (intra≤10): SR=0.966  (n=292)
  infeasible (intra>10): SR=1.000  (n=8)
  SR by intra-degree bin: [2-7]: 1.00 (n=101)  [7-8]: 0.95 (n=77)  [8-9]: 1.00 (n=81)  [9-11]: 0.85 (n=41)
  corr(goal, ·): degree=-0.08  intra_degree=-0.14  community_len=+0.08  embeddedness=-0.11

## football-greedy-seed_2_remfirst | football/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=1.000  HE=0.478  mean rel-cost=0.587 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [2-7]: HE=0.69 (n=101)  [7-8]: HE=0.39 (n=77)  [8-9]: HE=0.33 (n=81)  [9-11]: HE=0.40 (n=41)
  HE by degree bin:       [7-10]: HE=0.47 (n=95)  [10-11]: HE=0.45 (n=180)  [11-12]: HE=0.72 (n=25)
  corr(rel_cost, ·): degree=-0.01  intra_degree=+0.43  community_len=+0.05  embeddedness=+0.45

## football-greedy-seed_2_remfirst | football/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.565  mean rel-cost=0.435 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.74 (n=101)  [7-8]: HE=0.49 (n=77)  [8-9]: HE=0.48 (n=81)  [9-11]: HE=0.44 (n=41)
  HE by degree bin:       [7-10]: HE=0.53 (n=95)  [10-11]: HE=0.56 (n=180)  [11-12]: HE=0.76 (n=25)
  corr(rel_cost, ·): degree=-0.06  intra_degree=+0.43  community_len=+0.01  embeddedness=+0.48

## football-greedy-seed_2_remfirst | football/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.745  mean rel-cost=0.255 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.84 (n=101)  [7-8]: HE=0.69 (n=77)  [8-9]: HE=0.72 (n=81)  [9-11]: HE=0.66 (n=41)
  HE by degree bin:       [7-10]: HE=0.75 (n=95)  [10-11]: HE=0.73 (n=180)  [11-12]: HE=0.87 (n=25)
  corr(rel_cost, ·): degree=-0.01  intra_degree=+0.25  community_len=+0.34  embeddedness=+0.26

## football-greedy-seed_2_remfirst | football/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.980  budget=10
  feasible   (intra≤10): SR=0.980  (n=98)
  infeasible (intra>10): SR=1.000  (n=2)
  SR by intra-degree bin: [3-7]: 0.97 (n=33)  [7-8]: 1.00 (n=25)  [8-9]: 1.00 (n=30)  [9-11]: 0.92 (n=12)
  corr(goal, ·): degree=+0.03  intra_degree=-0.05  community_len=+0.08  embeddedness=-0.06

## football-louvain-seed_0 | football/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.957  HE=0.491  mean rel-cost=0.494 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.68 (n=101)  [7-8]: HE=0.46 (n=77)  [8-9]: HE=0.40 (n=81)  [9-11]: HE=0.26 (n=41)
  HE by degree bin:       [7-10]: HE=0.44 (n=95)  [10-11]: HE=0.49 (n=180)  [11-12]: HE=0.71 (n=25)
  corr(rel_cost, ·): degree=-0.03  intra_degree=+0.37  community_len=+0.11  embeddedness=+0.40

## football-louvain-seed_0 | football/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.853  HE=0.326  mean rel-cost=0.624 (over successes)
  HE by intra-degree bin: [3-7]: HE=0.47 (n=85)  [7-8]: HE=0.29 (n=179)  [8-10]: HE=0.18 (n=36)
  HE by degree bin:       [7-10]: HE=0.34 (n=95)  [10-11]: HE=0.31 (n=180)  [11-12]: HE=0.40 (n=25)
  corr(rel_cost, ·): degree=+0.18  intra_degree=+0.73  community_len=-0.13  embeddedness=+0.77

## football-louvain-seed_0 | football/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.933  budget=10
  feasible   (intra≤10): SR=0.949  (n=294)
  infeasible (intra>10): SR=0.167  (n=6)
  SR by intra-degree bin: [3-7]: 0.87 (n=79)  [7-8]: 1.00 (n=161)  [8-11]: 0.83 (n=60)
  corr(goal, ·): degree=+0.10  intra_degree=+0.00  community_len=-0.17  embeddedness=-0.02

## football-louvain-seed_0 | football/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.930  HE=0.257  mean rel-cost=0.776 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [3-7]: HE=0.38 (n=79)  [7-8]: HE=0.26 (n=161)  [8-11]: HE=0.09 (n=60)
  HE by degree bin:       [7-10]: HE=0.27 (n=95)  [10-11]: HE=0.24 (n=180)  [11-12]: HE=0.33 (n=25)
  corr(rel_cost, ·): degree=+0.16  intra_degree=+0.73  community_len=+0.29  embeddedness=+0.74

## football-louvain-seed_0 | football/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.810  HE=0.366  mean rel-cost=0.554 (over successes)
  HE by intra-degree bin: [3-7]: HE=0.61 (n=90)  [7-8]: HE=0.27 (n=169)  [8-11]: HE=0.20 (n=41)
  HE by degree bin:       [7-10]: HE=0.44 (n=95)  [10-11]: HE=0.32 (n=180)  [11-12]: HE=0.39 (n=25)
  corr(rel_cost, ·): degree=+0.21  intra_degree=+0.64  community_len=+0.02  embeddedness=+0.65

## football-louvain-seed_0 | football/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.723  HE=0.415  mean rel-cost=0.427 (over successes)
  HE by intra-degree bin: [3-7]: HE=0.61 (n=85)  [7-8]: HE=0.36 (n=179)  [8-10]: HE=0.23 (n=36)
  HE by degree bin:       [7-10]: HE=0.44 (n=95)  [10-11]: HE=0.39 (n=180)  [11-12]: HE=0.53 (n=25)
  corr(rel_cost, ·): degree=+0.12  intra_degree=+0.40  community_len=-0.13  embeddedness=+0.41

## football-louvain-seed_0 | football/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.960  budget=10
  feasible   (intra≤10): SR=0.960  (n=100)
  infeasible (intra>10): SR=nan  (n=0)
  SR by intra-degree bin: [3-7]: 0.97 (n=30)  [7-8]: 0.95 (n=57)  [8-9]: 1.00 (n=13)
  corr(goal, ·): degree=-0.02  intra_degree=-0.03  community_len=+0.05  embeddedness=-0.02

## football-louvain-seed_0 | football/walktrap τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.380  mean rel-cost=0.627 (over successes)
  HE by intra-degree bin: [4-7]: HE=0.53 (n=81)  [7-8]: HE=0.34 (n=202)  [8-9]: HE=0.20 (n=17)
  HE by degree bin:       [7-10]: HE=0.38 (n=95)  [10-11]: HE=0.37 (n=180)  [11-12]: HE=0.48 (n=25)
  corr(rel_cost, ·): degree=+0.11  intra_degree=+0.64  community_len=-0.23  embeddedness=+0.66

## football-slpa-seed_0 | football/slpa τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.803  HE=0.335  mean rel-cost=0.584 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.60 (n=79)  [7-8]: HE=0.27 (n=132)  [8-9]: HE=0.22 (n=70)  [9-11]: HE=0.13 (n=19)
  HE by degree bin:       [7-10]: HE=0.39 (n=95)  [10-11]: HE=0.30 (n=180)  [11-12]: HE=0.36 (n=25)
  corr(rel_cost, ·): degree=+0.34  intra_degree=+0.84  community_len=-0.17  embeddedness=+0.83

## football-slpa-seed_0 | football/slpa τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.740  budget=10
  feasible   (intra≤10): SR=0.740  (n=300)
  infeasible (intra>10): SR=nan  (n=0)
  SR by intra-degree bin: [2-7]: 0.82 (n=94)  [7-8]: 0.71 (n=156)  [8-10]: 0.68 (n=50)
  corr(goal, ·): degree=-0.10  intra_degree=-0.15  community_len=+0.04  embeddedness=-0.13

## football-slpa-seed_0 | football/slpa τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.790  HE=0.249  mean rel-cost=0.743 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [2-7]: HE=0.35 (n=82)  [7-8]: HE=0.23 (n=166)  [8-11]: HE=0.15 (n=52)
  HE by degree bin:       [7-10]: HE=0.31 (n=95)  [10-11]: HE=0.21 (n=180)  [11-12]: HE=0.27 (n=25)
  corr(rel_cost, ·): degree=+0.13  intra_degree=+0.41  community_len=-0.04  embeddedness=+0.41

## football-slpa-seed_0 | football/slpa τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.617  HE=0.246  mean rel-cost=0.601 (over successes)
  HE by intra-degree bin: [2-8]: HE=0.27 (n=219)  [8-9]: HE=0.21 (n=68)  [9-11]: HE=0.04 (n=13)
  HE by degree bin:       [7-10]: HE=0.29 (n=95)  [10-11]: HE=0.23 (n=180)  [11-12]: HE=0.23 (n=25)
  corr(rel_cost, ·): degree=+0.10  intra_degree=+0.43  community_len=-0.11  embeddedness=+0.46

## football-slpa-seed_0 | football/slpa τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.613  HE=0.489  mean rel-cost=0.203 (over successes)
  HE by intra-degree bin: [2-7]: HE=0.56 (n=76)  [7-8]: HE=0.41 (n=128)  [8-9]: HE=0.50 (n=62)  [9-11]: HE=0.61 (n=34)
  HE by degree bin:       [7-10]: HE=0.46 (n=95)  [10-11]: HE=0.49 (n=180)  [11-12]: HE=0.60 (n=25)
  corr(rel_cost, ·): degree=-0.07  intra_degree=+0.10  community_len=-0.28  embeddedness=+0.14

## football-slpa-seed_0 | football/slpa τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.950  budget=10
  feasible   (intra≤10): SR=0.958  (n=95)
  infeasible (intra>10): SR=0.800  (n=5)
  SR by intra-degree bin: [3-8]: 0.96 (n=55)  [8-9]: 0.93 (n=27)  [9-11]: 0.94 (n=18)
  corr(goal, ·): degree=-0.10  intra_degree=-0.10  community_len=+0.10  embeddedness=-0.08

## generalist-seed_0 | ca-grqc/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.860  HE=0.235  mean rel-cost=0.726 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.15 (n=60)  [2-3]: HE=0.32 (n=24)  [3-6]: HE=0.22 (n=28)  [6-61]: HE=0.33 (n=38)
  HE by degree bin:       [1-2]: HE=0.08 (n=53)  [2-3]: HE=0.33 (n=25)  [3-7]: HE=0.33 (n=34)  [7-62]: HE=0.29 (n=38)
  corr(rel_cost, ·): degree=-0.05  intra_degree=-0.00  community_len=-0.09  embeddedness=+0.43

## generalist-seed_0 | celegans/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.643  HE=0.375  mean rel-cost=0.422 (over successes)
  HE by intra-degree bin: [1-5]: HE=0.39 (n=85)  [5-8]: HE=0.41 (n=74)  [8-12]: HE=0.41 (n=73)  [12-52]: HE=0.29 (n=68)
  HE by degree bin:       [1-8]: HE=0.24 (n=84)  [8-12]: HE=0.41 (n=78)  [12-17]: HE=0.40 (n=67)  [17-134]: HE=0.46 (n=71)
  corr(rel_cost, ·): degree=-0.40  intra_degree=-0.22  community_len=+0.02  embeddedness=+0.74

## generalist-seed_0 | email/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.560  HE=0.202  mean rel-cost=0.641 (over successes)
  HE by intra-degree bin: [1-5]: HE=0.23 (n=38)  [5-17]: HE=0.19 (n=38)  [17-26]: HE=0.26 (n=37)  [26-69]: HE=0.12 (n=37)
  HE by degree bin:       [1-8]: HE=0.17 (n=39)  [8-25]: HE=0.24 (n=36)  [25-43]: HE=0.18 (n=41)  [43-175]: HE=0.22 (n=34)
  corr(rel_cost, ·): degree=-0.54  intra_degree=-0.37  community_len=-0.11  embeddedness=+0.85

## generalist-seed_0 | fb-75/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=15  SR=0.667  budget=68
  feasible   (intra≤68): SR=0.769  (n=13)
  infeasible (intra>68): SR=0.000  (n=2)
  SR by intra-degree bin: [1-8]: 0.75 (n=4)  [8-21]: 0.75 (n=4)  [21-60]: 0.67 (n=3)  [60-105]: 0.50 (n=4)
  corr(goal, ·): degree=-0.26  intra_degree=-0.38  community_len=+0.17  embeddedness=+0.14

## generalist-seed_0 | fb-75/louvain τ=0.5 β=1.0 gc=1 [node-hiding]

n=100  SR=0.580  budget=68
  feasible   (intra≤68): SR=0.679  (n=78)
  infeasible (intra>68): SR=0.227  (n=22)
  SR by intra-degree bin: [1-14]: 0.68 (n=25)  [14-32]: 0.72 (n=25)  [32-63]: 0.68 (n=25)  [63-241]: 0.24 (n=25)
  corr(goal, ·): degree=-0.30  intra_degree=-0.36  community_len=-0.19  embeddedness=-0.07

## generalist-seed_0 | fb-75/louvain τ=0.5 β=None gc=1 [node-hiding]

n=100  coverage=0.510  HE=0.323  mean rel-cost=0.367 (over successes)
  HE by intra-degree bin: [1-14]: HE=0.38 (n=26)  [14-30]: HE=0.33 (n=24)  [30-63]: HE=0.27 (n=25)  [63-241]: HE=0.32 (n=25)
  HE by degree bin:       [1-20]: HE=0.38 (n=25)  [20-54]: HE=0.17 (n=25)  [54-104]: HE=0.35 (n=25)  [104-421]: HE=0.39 (n=25)
  corr(rel_cost, ·): degree=-0.39  intra_degree=-0.19  community_len=+0.15  embeddedness=+0.74

## generalist-seed_0 | football/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.837  HE=0.337  mean rel-cost=0.601 (over successes)
  HE by intra-degree bin: [3-7]: HE=0.45 (n=85)  [7-8]: HE=0.30 (n=179)  [8-10]: HE=0.27 (n=36)
  HE by degree bin:       [7-10]: HE=0.35 (n=95)  [10-11]: HE=0.32 (n=180)  [11-12]: HE=0.42 (n=25)
  corr(rel_cost, ·): degree=+0.19  intra_degree=+0.68  community_len=-0.10  embeddedness=+0.71

## generalist-seed_0 | kar/greedy τ=0.3 β=0.5 gc=log [node-hiding]

n=300  SR=0.507  budget=2
  feasible   (intra≤2): SR=0.932  (n=118)
  infeasible (intra>2): SR=0.231  (n=182)
  SR by intra-degree bin: [1-2]: 0.93 (n=118)  [2-3]: 0.36 (n=88)  [3-4]: 0.00 (n=32)  [4-14]: 0.16 (n=62)
  corr(goal, ·): degree=-0.45  intra_degree=-0.52  community_len=+0.22  embeddedness=-0.23

## generalist-seed_0 | kar/greedy τ=0.3 β=1.0 gc=log [node-hiding]

n=300  SR=0.557  budget=4
  feasible   (intra≤4): SR=0.660  (n=238)
  infeasible (intra>4): SR=0.161  (n=62)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 0.44 (n=88)  [3-4]: 0.00 (n=32)  [4-14]: 0.16 (n=62)
  corr(goal, ·): degree=-0.50  intra_degree=-0.56  community_len=+0.34  embeddedness=-0.19

## generalist-seed_0 | kar/greedy τ=0.3 β=2.0 gc=log [node-hiding]

n=300  SR=0.700  budget=9
  feasible   (intra≤9): SR=0.742  (n=283)
  infeasible (intra>9): SR=0.000  (n=17)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 0.69 (n=88)  [3-4]: 0.25 (n=32)  [4-14]: 0.37 (n=62)
  corr(goal, ·): degree=-0.47  intra_degree=-0.56  community_len=+0.35  embeddedness=-0.26

## generalist-seed_0 | kar/greedy τ=0.5 β=0.5 gc=log [node-hiding]

n=300  SR=0.507  budget=2
  feasible   (intra≤2): SR=0.932  (n=118)
  infeasible (intra>2): SR=0.231  (n=182)
  SR by intra-degree bin: [1-2]: 0.93 (n=118)  [2-3]: 0.36 (n=88)  [3-4]: 0.00 (n=32)  [4-14]: 0.16 (n=62)
  corr(goal, ·): degree=-0.45  intra_degree=-0.52  community_len=+0.22  embeddedness=-0.23

## generalist-seed_0 | kar/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.580  budget=4
  feasible   (intra≤4): SR=0.660  (n=238)
  infeasible (intra>4): SR=0.274  (n=62)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 0.44 (n=88)  [3-4]: 0.00 (n=32)  [4-14]: 0.27 (n=62)
  corr(goal, ·): degree=-0.50  intra_degree=-0.53  community_len=+0.40  embeddedness=-0.15

## generalist-seed_0 | kar/greedy τ=0.5 β=2.0 gc=log [node-hiding]

n=300  SR=0.700  budget=9
  feasible   (intra≤9): SR=0.742  (n=283)
  infeasible (intra>9): SR=0.000  (n=17)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 0.69 (n=88)  [3-4]: 0.25 (n=32)  [4-14]: 0.37 (n=62)
  corr(goal, ·): degree=-0.47  intra_degree=-0.56  community_len=+0.35  embeddedness=-0.26

## generalist-seed_0 | kar/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.830  HE=0.234  mean rel-cost=0.795 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.23 (n=118)  [2-3]: HE=0.26 (n=88)  [3-4]: HE=0.00 (n=32)  [4-14]: HE=0.32 (n=62)
  HE by degree bin:       [1-2]: HE=0.16 (n=101)  [2-3]: HE=0.36 (n=58)  [3-5]: HE=0.19 (n=86)  [5-17]: HE=0.31 (n=55)
  corr(rel_cost, ·): degree=-0.14  intra_degree=-0.01  community_len=-0.43  embeddedness=+0.49

## generalist-seed_0 | kar/greedy τ=0.8 β=0.5 gc=log [node-hiding]

n=300  SR=0.670  budget=2
  feasible   (intra≤2): SR=0.932  (n=118)
  infeasible (intra>2): SR=0.500  (n=182)
  SR by intra-degree bin: [1-2]: 0.93 (n=118)  [2-3]: 0.61 (n=88)  [3-4]: 0.25 (n=32)  [4-14]: 0.47 (n=62)
  corr(goal, ·): degree=-0.38  intra_degree=-0.48  community_len=+0.09  embeddedness=-0.33

## generalist-seed_0 | kar/greedy τ=0.8 β=1.0 gc=log [node-hiding]

n=300  SR=0.947  budget=4
  feasible   (intra≤4): SR=1.000  (n=238)
  infeasible (intra>4): SR=0.742  (n=62)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 1.00 (n=32)  [4-14]: 0.74 (n=62)
  corr(goal, ·): degree=-0.78  intra_degree=-0.56  community_len=+0.01  embeddedness=+0.24

## generalist-seed_0 | kar/greedy τ=0.8 β=2.0 gc=log [node-hiding]

n=300  SR=0.947  budget=9
  feasible   (intra≤9): SR=0.968  (n=283)
  infeasible (intra>9): SR=0.588  (n=17)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 1.00 (n=32)  [4-14]: 0.74 (n=62)
  corr(goal, ·): degree=-0.78  intra_degree=-0.56  community_len=+0.01  embeddedness=+0.24

## generalist-seed_0 | p2p/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.987  HE=0.542  mean rel-cost=0.451 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.34 (n=91)  [2-4]: HE=0.86 (n=23)  [4-13]: HE=0.84 (n=36)
  HE by degree bin:       [1-3]: HE=0.25 (n=76)  [3-11]: HE=0.82 (n=41)  [11-25]: HE=0.87 (n=33)
  corr(rel_cost, ·): degree=-0.76  intra_degree=-0.60  community_len=-0.00  embeddedness=+0.83

## generalist-seed_0 | polb/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.690  HE=0.298  mean rel-cost=0.570 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.41 (n=92)  [4-6]: HE=0.23 (n=77)  [6-9]: HE=0.21 (n=61)  [9-25]: HE=0.31 (n=70)
  HE by degree bin:       [2-5]: HE=0.32 (n=123)  [5-7]: HE=0.22 (n=51)  [7-10]: HE=0.29 (n=52)  [10-25]: HE=0.31 (n=74)
  corr(rel_cost, ·): degree=-0.23  intra_degree=-0.12  community_len=-0.03  embeddedness=+0.43

## generalist-seed_0 | polblogs/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.700  HE=0.289  mean rel-cost=0.616 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.34 (n=43)  [4-13]: HE=0.40 (n=36)  [13-38]: HE=0.28 (n=34)  [38-139]: HE=0.13 (n=37)
  HE by degree bin:       [1-4]: HE=0.29 (n=39)  [4-14]: HE=0.42 (n=44)  [14-40]: HE=0.31 (n=29)  [40-147]: HE=0.13 (n=38)
  corr(rel_cost, ·): degree=-0.04  intra_degree=+0.01  community_len=+0.17  embeddedness=+0.39

## generalist-seed_0 | pow/greedy τ=0.3 β=0.5 gc=log [node-hiding]

n=300  SR=0.470  budget=1
  feasible   (intra≤1): SR=1.000  (n=95)
  infeasible (intra>1): SR=0.224  (n=205)
  SR by intra-degree bin: [1-2]: 0.65 (n=195)  [2-3]: 0.24 (n=51)  [3-11]: 0.06 (n=54)
  corr(goal, ·): degree=-0.53  intra_degree=-0.57  community_len=-0.09  embeddedness=-0.16

## generalist-seed_0 | pow/greedy τ=0.3 β=1.0 gc=log [node-hiding]

n=300  SR=0.767  budget=2
  feasible   (intra≤2): SR=1.000  (n=195)
  infeasible (intra>2): SR=0.333  (n=105)
  SR by intra-degree bin: [1-2]: 1.00 (n=195)  [2-3]: 0.49 (n=51)  [3-11]: 0.19 (n=54)
  corr(goal, ·): degree=-0.67  intra_degree=-0.69  community_len=-0.02  embeddedness=-0.03

## generalist-seed_0 | pow/greedy τ=0.3 β=2.0 gc=log [node-hiding]

n=300  SR=0.977  budget=5
  feasible   (intra≤5): SR=1.000  (n=279)
  infeasible (intra>5): SR=0.667  (n=21)
  SR by intra-degree bin: [1-2]: 1.00 (n=195)  [2-3]: 1.00 (n=51)  [3-11]: 0.87 (n=54)
  corr(goal, ·): degree=-0.48  intra_degree=-0.49  community_len=+0.04  embeddedness=-0.01

## generalist-seed_0 | pow/greedy τ=0.5 β=0.5 gc=log [node-hiding]

n=300  SR=0.510  budget=1
  feasible   (intra≤1): SR=1.000  (n=95)
  infeasible (intra>1): SR=0.283  (n=205)
  SR by intra-degree bin: [1-2]: 0.67 (n=195)  [2-3]: 0.29 (n=51)  [3-11]: 0.13 (n=54)
  corr(goal, ·): degree=-0.48  intra_degree=-0.52  community_len=-0.04  embeddedness=-0.14

## generalist-seed_0 | pow/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.783  budget=2
  feasible   (intra≤2): SR=1.000  (n=195)
  infeasible (intra>2): SR=0.381  (n=105)
  SR by intra-degree bin: [1-2]: 1.00 (n=195)  [2-3]: 0.51 (n=51)  [3-11]: 0.26 (n=54)
  corr(goal, ·): degree=-0.62  intra_degree=-0.64  community_len=-0.01  embeddedness=-0.02

## generalist-seed_0 | pow/greedy τ=0.5 β=2.0 gc=log [node-hiding]

n=300  SR=0.987  budget=5
  feasible   (intra≤5): SR=1.000  (n=279)
  infeasible (intra>5): SR=0.810  (n=21)
  SR by intra-degree bin: [1-2]: 1.00 (n=195)  [2-3]: 1.00 (n=51)  [3-11]: 0.93 (n=54)
  corr(goal, ·): degree=-0.44  intra_degree=-0.44  community_len=+0.05  embeddedness=+0.00

## generalist-seed_0 | pow/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.177  mean rel-cost=0.823 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.11 (n=195)  [2-3]: HE=0.28 (n=51)  [3-11]: HE=0.34 (n=54)
  HE by degree bin:       [1-2]: HE=0.09 (n=189)  [2-3]: HE=0.30 (n=54)  [3-12]: HE=0.35 (n=57)
  corr(rel_cost, ·): degree=-0.47  intra_degree=-0.41  community_len=-0.09  embeddedness=+0.38

## generalist-seed_0 | pow/greedy τ=0.8 β=0.5 gc=log [node-hiding]

n=300  SR=0.583  budget=1
  feasible   (intra≤1): SR=1.000  (n=95)
  infeasible (intra>1): SR=0.390  (n=205)
  SR by intra-degree bin: [1-2]: 0.73 (n=195)  [2-3]: 0.43 (n=51)  [3-11]: 0.20 (n=54)
  corr(goal, ·): degree=-0.47  intra_degree=-0.50  community_len=+0.02  embeddedness=-0.11

## generalist-seed_0 | pow/greedy τ=0.8 β=1.0 gc=log [node-hiding]

n=300  SR=0.820  budget=2
  feasible   (intra≤2): SR=1.000  (n=195)
  infeasible (intra>2): SR=0.486  (n=105)
  SR by intra-degree bin: [1-2]: 1.00 (n=195)  [2-3]: 0.61 (n=51)  [3-11]: 0.37 (n=54)
  corr(goal, ·): degree=-0.60  intra_degree=-0.62  community_len=+0.05  embeddedness=-0.01

## generalist-seed_0 | pow/greedy τ=0.8 β=2.0 gc=log [node-hiding]

n=300  SR=0.990  budget=5
  feasible   (intra≤5): SR=1.000  (n=279)
  infeasible (intra>5): SR=0.857  (n=21)
  SR by intra-degree bin: [1-2]: 1.00 (n=195)  [2-3]: 1.00 (n=51)  [3-11]: 0.94 (n=54)
  corr(goal, ·): degree=-0.32  intra_degree=-0.34  community_len=+0.05  embeddedness=-0.02

## generalist-seed_0 | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.740  HE=0.212  mean rel-cost=0.715 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.19 (n=169)  [3-7]: HE=0.30 (n=65)  [7-43]: HE=0.17 (n=66)
  HE by degree bin:       [1-2]: HE=0.09 (n=109)  [2-4]: HE=0.30 (n=65)  [4-9]: HE=0.34 (n=63)  [9-49]: HE=0.20 (n=63)
  corr(rel_cost, ·): degree=-0.39  intra_degree=-0.28  community_len=+0.11  embeddedness=+0.61

## generalist-seed_0 | words/greedy τ=0.3 β=0.5 gc=log [node-hiding]

n=300  SR=0.900  budget=3
  feasible   (intra≤3): SR=1.000  (n=178)
  infeasible (intra>3): SR=0.754  (n=122)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 0.90 (n=67)  [5-12]: 0.58 (n=55)
  corr(goal, ·): degree=-0.43  intra_degree=-0.53  community_len=-0.11  embeddedness=-0.01

## generalist-seed_0 | words/greedy τ=0.3 β=1.0 gc=log [node-hiding]

n=300  SR=0.973  budget=7
  feasible   (intra≤7): SR=1.000  (n=274)
  infeasible (intra>7): SR=0.692  (n=26)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 0.85 (n=55)
  corr(goal, ·): degree=-0.43  intra_degree=-0.36  community_len=+0.14  embeddedness=+0.08

## generalist-seed_0 | words/greedy τ=0.3 β=2.0 gc=log [node-hiding]

n=300  SR=1.000  budget=15
  feasible   (intra≤15): SR=1.000  (n=300)
  infeasible (intra>15): SR=nan  (n=0)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 1.00 (n=55)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## generalist-seed_0 | words/greedy τ=0.5 β=0.5 gc=log [node-hiding]

n=300  SR=0.943  budget=3
  feasible   (intra≤3): SR=1.000  (n=178)
  infeasible (intra>3): SR=0.861  (n=122)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 0.96 (n=67)  [5-12]: 0.75 (n=55)
  corr(goal, ·): degree=-0.28  intra_degree=-0.36  community_len=-0.03  embeddedness=+0.06

## generalist-seed_0 | words/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.980  budget=7
  feasible   (intra≤7): SR=1.000  (n=274)
  infeasible (intra>7): SR=0.769  (n=26)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 0.89 (n=55)
  corr(goal, ·): degree=-0.17  intra_degree=-0.26  community_len=+0.13  embeddedness=+0.03

## generalist-seed_0 | words/greedy τ=0.5 β=2.0 gc=log [node-hiding]

n=300  SR=1.000  budget=15
  feasible   (intra≤15): SR=1.000  (n=300)
  infeasible (intra>15): SR=nan  (n=0)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 1.00 (n=55)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## generalist-seed_0 | words/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.650  mean rel-cost=0.350 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.48 (n=113)  [2-3]: HE=0.77 (n=65)  [3-5]: HE=0.69 (n=67)  [5-12]: HE=0.81 (n=55)
  HE by degree bin:       [1-3]: HE=0.33 (n=83)  [3-6]: HE=0.72 (n=82)  [6-10]: HE=0.78 (n=68)  [10-49]: HE=0.83 (n=67)
  corr(rel_cost, ·): degree=-0.54  intra_degree=-0.45  community_len=+0.11  embeddedness=+0.77

## generalist-seed_0 | words/greedy τ=0.8 β=0.5 gc=log [node-hiding]

n=300  SR=0.983  budget=3
  feasible   (intra≤3): SR=1.000  (n=178)
  infeasible (intra>3): SR=0.959  (n=122)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 0.91 (n=55)
  corr(goal, ·): degree=-0.08  intra_degree=-0.13  community_len=-0.11  embeddedness=+0.02

## generalist-seed_0 | words/greedy τ=0.8 β=1.0 gc=log [node-hiding]

n=300  SR=1.000  budget=7
  feasible   (intra≤7): SR=1.000  (n=274)
  infeasible (intra>7): SR=1.000  (n=26)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 1.00 (n=55)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## generalist-seed_0 | words/greedy τ=0.8 β=2.0 gc=log [node-hiding]

n=300  SR=1.000  budget=15
  feasible   (intra≤15): SR=1.000  (n=300)
  infeasible (intra>15): SR=nan  (n=0)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 1.00 (n=55)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## generalist-seed_0 | words/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.887  HE=0.598  mean rel-cost=0.326 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.46 (n=114)  [2-3]: HE=0.68 (n=46)  [3-5]: HE=0.69 (n=106)  [5-11]: HE=0.68 (n=34)
  HE by degree bin:       [1-3]: HE=0.32 (n=83)  [3-6]: HE=0.65 (n=82)  [6-10]: HE=0.72 (n=68)  [10-49]: HE=0.76 (n=67)
  corr(rel_cost, ·): degree=-0.57  intra_degree=-0.58  community_len=+0.19  embeddedness=+0.76

## generalist-seed_1 | ca-grqc/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.833  HE=0.189  mean rel-cost=0.773 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.13 (n=61)  [2-3]: HE=0.17 (n=22)  [3-6]: HE=0.23 (n=35)  [6-61]: HE=0.27 (n=32)
  HE by degree bin:       [1-2]: HE=0.07 (n=53)  [2-3]: HE=0.19 (n=25)  [3-7]: HE=0.29 (n=34)  [7-62]: HE=0.28 (n=38)
  corr(rel_cost, ·): degree=-0.06  intra_degree=-0.01  community_len=+0.09  embeddedness=+0.47

## generalist-seed_1 | celegans/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.570  HE=0.345  mean rel-cost=0.416 (over successes)
  HE by intra-degree bin: [1-5]: HE=0.39 (n=86)  [5-8]: HE=0.36 (n=71)  [8-13]: HE=0.29 (n=79)  [13-63]: HE=0.34 (n=64)
  HE by degree bin:       [1-8]: HE=0.26 (n=84)  [8-12]: HE=0.38 (n=78)  [12-17]: HE=0.25 (n=67)  [17-134]: HE=0.50 (n=71)
  corr(rel_cost, ·): degree=-0.44  intra_degree=-0.27  community_len=+0.16  embeddedness=+0.71

## generalist-seed_1 | email/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.560  HE=0.203  mean rel-cost=0.646 (over successes)
  HE by intra-degree bin: [1-7]: HE=0.23 (n=47)  [7-18]: HE=0.21 (n=28)  [18-27]: HE=0.21 (n=40)  [27-75]: HE=0.15 (n=35)
  HE by degree bin:       [1-8]: HE=0.18 (n=39)  [8-25]: HE=0.23 (n=36)  [25-43]: HE=0.24 (n=41)  [43-175]: HE=0.15 (n=34)
  corr(rel_cost, ·): degree=-0.51  intra_degree=-0.40  community_len=-0.24  embeddedness=+0.76

## generalist-seed_1 | fb-ego/louvain τ=0.5 β=None gc=1 [node-hiding]

n=60  coverage=0.850  HE=0.070  mean rel-cost=0.920 (over successes)
  HE by intra-degree bin: [2-13]: HE=0.08 (n=16)  [13-26]: HE=0.08 (n=14)  [26-68]: HE=0.06 (n=15)  [68-206]: HE=0.06 (n=15)
  HE by degree bin:       [2-14]: HE=0.03 (n=16)  [14-28]: HE=0.09 (n=14)  [28-71]: HE=0.08 (n=16)  [71-222]: HE=0.08 (n=14)
  corr(rel_cost, ·): degree=-0.02  intra_degree=+0.06  community_len=+0.21  embeddedness=+0.90

## generalist-seed_1 | football/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.873  HE=0.354  mean rel-cost=0.595 (over successes)
  HE by intra-degree bin: [3-7]: HE=0.49 (n=87)  [7-8]: HE=0.31 (n=175)  [8-9]: HE=0.25 (n=38)
  HE by degree bin:       [7-10]: HE=0.35 (n=95)  [10-11]: HE=0.34 (n=180)  [11-12]: HE=0.47 (n=25)
  corr(rel_cost, ·): degree=+0.11  intra_degree=+0.64  community_len=-0.12  embeddedness=+0.69

## generalist-seed_1 | p2p/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.993  HE=0.550  mean rel-cost=0.447 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.33 (n=88)  [2-4]: HE=0.85 (n=28)  [4-12]: HE=0.87 (n=34)
  HE by degree bin:       [1-3]: HE=0.25 (n=76)  [3-11]: HE=0.82 (n=41)  [11-25]: HE=0.91 (n=33)
  corr(rel_cost, ·): degree=-0.77  intra_degree=-0.62  community_len=-0.05  embeddedness=+0.84

## generalist-seed_1 | polb/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.747  HE=0.386  mean rel-cost=0.485 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.49 (n=103)  [4-6]: HE=0.37 (n=74)  [6-9]: HE=0.32 (n=54)  [9-23]: HE=0.30 (n=69)
  HE by degree bin:       [2-5]: HE=0.44 (n=123)  [5-7]: HE=0.36 (n=51)  [7-10]: HE=0.36 (n=52)  [10-25]: HE=0.34 (n=74)
  corr(rel_cost, ·): degree=-0.03  intra_degree=+0.06  community_len=-0.03  embeddedness=+0.36

## generalist-seed_1 | polblogs/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.660  HE=0.300  mean rel-cost=0.545 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.36 (n=43)  [4-13]: HE=0.52 (n=36)  [13-38]: HE=0.24 (n=34)  [38-139]: HE=0.07 (n=37)
  HE by degree bin:       [1-4]: HE=0.31 (n=39)  [4-14]: HE=0.52 (n=44)  [14-40]: HE=0.26 (n=29)  [40-147]: HE=0.07 (n=38)
  corr(rel_cost, ·): degree=+0.05  intra_degree=+0.10  community_len=+0.10  embeddedness=+0.46

## generalist-seed_1 | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.720  HE=0.226  mean rel-cost=0.691 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.23 (n=169)  [3-7]: HE=0.26 (n=66)  [7-42]: HE=0.16 (n=65)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.35 (n=65)  [4-9]: HE=0.33 (n=63)  [9-49]: HE=0.20 (n=63)
  corr(rel_cost, ·): degree=-0.39  intra_degree=-0.29  community_len=+0.04  embeddedness=+0.60

## generalist-seed_1 | words/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.817  HE=0.551  mean rel-cost=0.325 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.46 (n=117)  [2-3]: HE=0.71 (n=48)  [3-5]: HE=0.62 (n=93)  [5-14]: HE=0.46 (n=42)
  HE by degree bin:       [1-3]: HE=0.32 (n=83)  [3-6]: HE=0.63 (n=82)  [6-10]: HE=0.68 (n=68)  [10-49]: HE=0.62 (n=67)
  corr(rel_cost, ·): degree=-0.58  intra_degree=-0.57  community_len=-0.08  embeddedness=+0.70

## kar-greedy-seed_0 | kar/greedy τ=0.3 β=0.5 gc=log [node-hiding]

n=300  SR=0.707  budget=2
  feasible   (intra≤2): SR=1.000  (n=118)
  infeasible (intra>2): SR=0.516  (n=182)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 0.60 (n=88)  [3-4]: 0.25 (n=32)  [4-14]: 0.53 (n=62)
  corr(goal, ·): degree=-0.25  intra_degree=-0.50  community_len=+0.12  embeddedness=-0.45

## kar-greedy-seed_0 | kar/greedy τ=0.3 β=1.0 gc=log [node-hiding]

n=300  SR=0.920  budget=4
  feasible   (intra≤4): SR=1.000  (n=238)
  infeasible (intra>4): SR=0.613  (n=62)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 1.00 (n=32)  [4-14]: 0.61 (n=62)
  corr(goal, ·): degree=-0.56  intra_degree=-0.77  community_len=-0.34  embeddedness=-0.15

## kar-greedy-seed_0 | kar/greedy τ=0.3 β=2.0 gc=log [node-hiding]

n=300  SR=1.000  budget=9
  feasible   (intra≤9): SR=1.000  (n=283)
  infeasible (intra>9): SR=1.000  (n=17)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 1.00 (n=32)  [4-14]: 1.00 (n=62)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## kar-greedy-seed_0 | kar/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.437  mean rel-cost=0.563 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.43 (n=118)  [2-3]: HE=0.38 (n=88)  [3-4]: HE=0.31 (n=32)  [4-14]: HE=0.60 (n=62)
  HE by degree bin:       [1-2]: HE=0.39 (n=101)  [2-3]: HE=0.26 (n=58)  [3-5]: HE=0.46 (n=86)  [5-17]: HE=0.67 (n=55)
  corr(rel_cost, ·): degree=-0.39  intra_degree=-0.13  community_len=-0.14  embeddedness=+0.64

## kar-greedy-seed_0 | kar/greedy τ=0.5 β=0.5 gc=log [node-hiding]

n=300  SR=0.773  budget=2
  feasible   (intra≤2): SR=1.000  (n=118)
  infeasible (intra>2): SR=0.626  (n=182)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 0.69 (n=88)  [3-4]: 0.25 (n=32)  [4-14]: 0.73 (n=62)
  corr(goal, ·): degree=-0.24  intra_degree=-0.47  community_len=+0.24  embeddedness=-0.41

## kar-greedy-seed_0 | kar/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.977  budget=4
  feasible   (intra≤4): SR=1.000  (n=238)
  infeasible (intra>4): SR=0.887  (n=62)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 1.00 (n=32)  [4-14]: 0.89 (n=62)
  corr(goal, ·): degree=-0.53  intra_degree=-0.63  community_len=-0.18  embeddedness=-0.02

## kar-greedy-seed_0 | kar/greedy τ=0.5 β=2.0 gc=log [node-hiding]

n=300  SR=1.000  budget=9
  feasible   (intra≤9): SR=1.000  (n=283)
  infeasible (intra>9): SR=1.000  (n=17)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 1.00 (n=32)  [4-14]: 1.00 (n=62)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## kar-greedy-seed_0 | kar/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.492  mean rel-cost=0.508 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.43 (n=118)  [2-3]: HE=0.46 (n=88)  [3-4]: HE=0.31 (n=32)  [4-14]: HE=0.75 (n=62)
  HE by degree bin:       [1-2]: HE=0.39 (n=101)  [2-3]: HE=0.36 (n=58)  [3-5]: HE=0.55 (n=86)  [5-17]: HE=0.74 (n=55)
  corr(rel_cost, ·): degree=-0.45  intra_degree=-0.26  community_len=-0.37  embeddedness=+0.52

## kar-greedy-seed_0 | kar/greedy τ=0.8 β=0.5 gc=log [node-hiding]

n=300  SR=0.943  budget=2
  feasible   (intra≤2): SR=1.000  (n=118)
  infeasible (intra>2): SR=0.907  (n=182)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 1.00 (n=32)  [4-14]: 0.73 (n=62)
  corr(goal, ·): degree=-0.65  intra_degree=-0.84  community_len=-0.28  embeddedness=-0.09

## kar-greedy-seed_0 | kar/greedy τ=0.8 β=1.0 gc=log [node-hiding]

n=300  SR=1.000  budget=4
  feasible   (intra≤4): SR=1.000  (n=238)
  infeasible (intra>4): SR=1.000  (n=62)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 1.00 (n=32)  [4-14]: 1.00 (n=62)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## kar-greedy-seed_0 | kar/greedy τ=0.8 β=2.0 gc=log [node-hiding]

n=300  SR=1.000  budget=9
  feasible   (intra≤9): SR=1.000  (n=283)
  infeasible (intra>9): SR=1.000  (n=17)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 1.00 (n=32)  [4-14]: 1.00 (n=62)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## kar-greedy-seed_0 | kar/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.554  mean rel-cost=0.446 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.43 (n=118)  [2-3]: HE=0.57 (n=88)  [3-4]: HE=0.56 (n=32)  [4-14]: HE=0.77 (n=62)
  HE by degree bin:       [1-2]: HE=0.39 (n=101)  [2-3]: HE=0.51 (n=58)  [3-5]: HE=0.64 (n=86)  [5-17]: HE=0.77 (n=55)
  corr(rel_cost, ·): degree=-0.57  intra_degree=-0.43  community_len=-0.30  embeddedness=+0.40

## kar-greedy-seed_1 | kar/greedy τ=0.3 β=0.5 gc=log [node-hiding]

n=300  SR=0.517  budget=2
  feasible   (intra≤2): SR=0.932  (n=118)
  infeasible (intra>2): SR=0.247  (n=182)
  SR by intra-degree bin: [1-2]: 0.93 (n=118)  [2-3]: 0.28 (n=88)  [3-4]: 0.00 (n=32)  [4-14]: 0.32 (n=62)
  corr(goal, ·): degree=-0.18  intra_degree=-0.45  community_len=+0.04  embeddedness=-0.49

## kar-greedy-seed_1 | kar/greedy τ=0.3 β=1.0 gc=log [node-hiding]

n=300  SR=0.920  budget=4
  feasible   (intra≤4): SR=1.000  (n=238)
  infeasible (intra>4): SR=0.613  (n=62)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 1.00 (n=32)  [4-14]: 0.61 (n=62)
  corr(goal, ·): degree=-0.56  intra_degree=-0.77  community_len=-0.34  embeddedness=-0.15

## kar-greedy-seed_1 | kar/greedy τ=0.3 β=2.0 gc=log [node-hiding]

n=300  SR=1.000  budget=9
  feasible   (intra≤9): SR=1.000  (n=283)
  infeasible (intra>9): SR=1.000  (n=17)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 1.00 (n=32)  [4-14]: 1.00 (n=62)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## kar-greedy-seed_1 | kar/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.349  mean rel-cost=0.669 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.43 (n=118)  [2-3]: HE=0.24 (n=88)  [3-4]: HE=0.06 (n=32)  [4-14]: HE=0.51 (n=62)
  HE by degree bin:       [1-2]: HE=0.39 (n=101)  [2-3]: HE=0.20 (n=58)  [3-5]: HE=0.27 (n=86)  [5-17]: HE=0.57 (n=55)
  corr(rel_cost, ·): degree=-0.38  intra_degree=-0.09  community_len=-0.04  embeddedness=+0.70

## kar-greedy-seed_1 | kar/greedy τ=0.5 β=0.5 gc=log [node-hiding]

n=300  SR=0.603  budget=2
  feasible   (intra≤2): SR=0.932  (n=118)
  infeasible (intra>2): SR=0.390  (n=182)
  SR by intra-degree bin: [1-2]: 0.93 (n=118)  [2-3]: 0.44 (n=88)  [3-4]: 0.00 (n=32)  [4-14]: 0.52 (n=62)
  corr(goal, ·): degree=-0.21  intra_degree=-0.42  community_len=+0.25  embeddedness=-0.37

## kar-greedy-seed_1 | kar/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.977  budget=4
  feasible   (intra≤4): SR=1.000  (n=238)
  infeasible (intra>4): SR=0.887  (n=62)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 1.00 (n=32)  [4-14]: 0.89 (n=62)
  corr(goal, ·): degree=-0.53  intra_degree=-0.63  community_len=-0.18  embeddedness=-0.02

## kar-greedy-seed_1 | kar/greedy τ=0.5 β=2.0 gc=log [node-hiding]

n=300  SR=1.000  budget=9
  feasible   (intra≤9): SR=1.000  (n=283)
  infeasible (intra>9): SR=1.000  (n=17)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 1.00 (n=32)  [4-14]: 1.00 (n=62)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## kar-greedy-seed_1 | kar/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.429  mean rel-cost=0.585 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.43 (n=118)  [2-3]: HE=0.36 (n=88)  [3-4]: HE=0.06 (n=32)  [4-14]: HE=0.71 (n=62)
  HE by degree bin:       [1-2]: HE=0.39 (n=101)  [2-3]: HE=0.36 (n=58)  [3-5]: HE=0.35 (n=86)  [5-17]: HE=0.70 (n=55)
  corr(rel_cost, ·): degree=-0.42  intra_degree=-0.23  community_len=-0.31  embeddedness=+0.51

## kar-greedy-seed_1 | kar/greedy τ=0.8 β=0.5 gc=log [node-hiding]

n=300  SR=0.897  budget=2
  feasible   (intra≤2): SR=1.000  (n=118)
  infeasible (intra>2): SR=0.830  (n=182)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 0.75 (n=32)  [4-14]: 0.63 (n=62)
  corr(goal, ·): degree=-0.27  intra_degree=-0.43  community_len=-0.12  embeddedness=-0.16

## kar-greedy-seed_1 | kar/greedy τ=0.8 β=1.0 gc=log [node-hiding]

n=300  SR=1.000  budget=4
  feasible   (intra≤4): SR=1.000  (n=238)
  infeasible (intra>4): SR=1.000  (n=62)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 1.00 (n=32)  [4-14]: 1.00 (n=62)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## kar-greedy-seed_1 | kar/greedy τ=0.8 β=2.0 gc=log [node-hiding]

n=300  SR=1.000  budget=9
  feasible   (intra≤9): SR=1.000  (n=283)
  infeasible (intra>9): SR=1.000  (n=17)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 1.00 (n=32)  [4-14]: 1.00 (n=62)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## kar-greedy-seed_1 | kar/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.523  mean rel-cost=0.477 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.43 (n=118)  [2-3]: HE=0.52 (n=88)  [3-4]: HE=0.44 (n=32)  [4-14]: HE=0.75 (n=62)
  HE by degree bin:       [1-2]: HE=0.39 (n=101)  [2-3]: HE=0.51 (n=58)  [3-5]: HE=0.55 (n=86)  [5-17]: HE=0.75 (n=55)
  corr(rel_cost, ·): degree=-0.61  intra_degree=-0.46  community_len=-0.19  embeddedness=+0.43

## kar-greedy-seed_2 | kar/greedy τ=0.3 β=0.5 gc=log [node-hiding]

n=300  SR=0.630  budget=2
  feasible   (intra≤2): SR=1.000  (n=118)
  infeasible (intra>2): SR=0.390  (n=182)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 0.43 (n=88)  [3-4]: 0.00 (n=32)  [4-14]: 0.53 (n=62)
  corr(goal, ·): degree=-0.21  intra_degree=-0.46  community_len=+0.04  embeddedness=-0.50

## kar-greedy-seed_2 | kar/greedy τ=0.3 β=1.0 gc=log [node-hiding]

n=300  SR=0.823  budget=4
  feasible   (intra≤4): SR=0.899  (n=238)
  infeasible (intra>4): SR=0.532  (n=62)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 0.25 (n=32)  [4-14]: 0.53 (n=62)
  corr(goal, ·): degree=-0.43  intra_degree=-0.64  community_len=-0.01  embeddedness=-0.27

## kar-greedy-seed_2 | kar/greedy τ=0.3 β=2.0 gc=log [node-hiding]

n=300  SR=0.907  budget=9
  feasible   (intra≤9): SR=0.922  (n=283)
  infeasible (intra>9): SR=0.647  (n=17)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 0.31 (n=32)  [4-14]: 0.90 (n=62)
  corr(goal, ·): degree=-0.20  intra_degree=-0.34  community_len=+0.16  embeddedness=-0.23

## kar-greedy-seed_2 | kar/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.368  mean rel-cost=0.732 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.41 (n=118)  [2-3]: HE=0.27 (n=88)  [3-4]: HE=0.06 (n=32)  [4-14]: HE=0.58 (n=62)
  HE by degree bin:       [1-2]: HE=0.39 (n=101)  [2-3]: HE=0.17 (n=58)  [3-5]: HE=0.30 (n=86)  [5-17]: HE=0.66 (n=55)
  corr(rel_cost, ·): degree=-0.23  intra_degree=-0.00  community_len=-0.22  embeddedness=+0.55

## kar-greedy-seed_2 | kar/greedy τ=0.5 β=0.5 gc=log [node-hiding]

n=300  SR=0.700  budget=2
  feasible   (intra≤2): SR=1.000  (n=118)
  infeasible (intra>2): SR=0.505  (n=182)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 0.59 (n=88)  [3-4]: 0.00 (n=32)  [4-14]: 0.65 (n=62)
  corr(goal, ·): degree=-0.25  intra_degree=-0.47  community_len=+0.22  embeddedness=-0.39

## kar-greedy-seed_2 | kar/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.897  budget=4
  feasible   (intra≤4): SR=0.899  (n=238)
  infeasible (intra>4): SR=0.887  (n=62)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 0.25 (n=32)  [4-14]: 0.89 (n=62)
  corr(goal, ·): degree=-0.23  intra_degree=-0.38  community_len=+0.17  embeddedness=-0.24

## kar-greedy-seed_2 | kar/greedy τ=0.5 β=2.0 gc=log [node-hiding]

n=300  SR=0.920  budget=9
  feasible   (intra≤9): SR=0.933  (n=283)
  infeasible (intra>9): SR=0.706  (n=17)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 0.41 (n=32)  [4-14]: 0.92 (n=62)
  corr(goal, ·): degree=-0.18  intra_degree=-0.31  community_len=+0.16  embeddedness=-0.21

## kar-greedy-seed_2 | kar/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.437  mean rel-cost=0.663 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.43 (n=118)  [2-3]: HE=0.39 (n=88)  [3-4]: HE=0.06 (n=32)  [4-14]: HE=0.71 (n=62)
  HE by degree bin:       [1-2]: HE=0.39 (n=101)  [2-3]: HE=0.36 (n=58)  [3-5]: HE=0.38 (n=86)  [5-17]: HE=0.70 (n=55)
  corr(rel_cost, ·): degree=-0.24  intra_degree=-0.05  community_len=-0.36  embeddedness=+0.46

## kar-greedy-seed_2 | kar/greedy τ=0.8 β=0.5 gc=log [node-hiding]

n=300  SR=0.870  budget=2
  feasible   (intra≤2): SR=1.000  (n=118)
  infeasible (intra>2): SR=0.786  (n=182)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 0.25 (n=32)  [4-14]: 0.76 (n=62)
  corr(goal, ·): degree=-0.24  intra_degree=-0.40  community_len=+0.15  embeddedness=-0.23

## kar-greedy-seed_2 | kar/greedy τ=0.8 β=1.0 gc=log [node-hiding]

n=300  SR=0.920  budget=4
  feasible   (intra≤4): SR=0.899  (n=238)
  infeasible (intra>4): SR=1.000  (n=62)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 0.25 (n=32)  [4-14]: 1.00 (n=62)
  corr(goal, ·): degree=+0.04  intra_degree=-0.07  community_len=+0.29  embeddedness=-0.26

## kar-greedy-seed_2 | kar/greedy τ=0.8 β=2.0 gc=log [node-hiding]

n=300  SR=1.000  budget=9
  feasible   (intra≤9): SR=1.000  (n=283)
  infeasible (intra>9): SR=1.000  (n=17)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 1.00 (n=32)  [4-14]: 1.00 (n=62)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## kar-greedy-seed_2 | kar/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.499  mean rel-cost=0.561 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.43 (n=118)  [2-3]: HE=0.52 (n=88)  [3-4]: HE=0.19 (n=32)  [4-14]: HE=0.77 (n=62)
  HE by degree bin:       [1-2]: HE=0.39 (n=101)  [2-3]: HE=0.51 (n=58)  [3-5]: HE=0.46 (n=86)  [5-17]: HE=0.76 (n=55)
  corr(rel_cost, ·): degree=-0.35  intra_degree=-0.20  community_len=-0.36  embeddedness=+0.41

## polb-demon-seed_0 | polb/demon τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.980  HE=0.503  mean rel-cost=0.487 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.59 (n=89)  [4-6]: HE=0.50 (n=86)  [6-10]: HE=0.42 (n=53)  [10-25]: HE=0.47 (n=72)
  HE by degree bin:       [3-5]: HE=0.53 (n=117)  [5-7]: HE=0.47 (n=50)  [7-10]: HE=0.50 (n=58)  [10-25]: HE=0.48 (n=75)
  corr(rel_cost, ·): degree=+0.13  intra_degree=+0.27  community_len=-0.07  embeddedness=+0.66

## polb-demon-seed_0 | polb/demon τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.880  budget=8
  feasible   (intra≤8): SR=0.980  (n=205)
  infeasible (intra>8): SR=0.663  (n=95)
  SR by intra-degree bin: [2-4]: 0.98 (n=89)  [4-6]: 1.00 (n=86)  [6-10]: 0.96 (n=53)  [10-25]: 0.56 (n=72)
  corr(goal, ·): degree=-0.73  intra_degree=-0.72  community_len=-0.05  embeddedness=-0.06

## polb-demon-seed_0 | polb/demon τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.980  HE=0.413  mean rel-cost=0.580 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [2-4]: HE=0.57 (n=89)  [4-6]: HE=0.39 (n=81)  [6-10]: HE=0.29 (n=57)  [10-25]: HE=0.34 (n=73)
  HE by degree bin:       [3-5]: HE=0.47 (n=117)  [5-7]: HE=0.42 (n=50)  [7-10]: HE=0.37 (n=58)  [10-25]: HE=0.35 (n=75)
  corr(rel_cost, ·): degree=+0.23  intra_degree=+0.32  community_len=-0.05  embeddedness=+0.53

## polb-demon-seed_0 | polb/demon τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.983  HE=0.504  mean rel-cost=0.487 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.59 (n=89)  [4-6]: HE=0.50 (n=86)  [6-10]: HE=0.40 (n=53)  [10-25]: HE=0.48 (n=72)
  HE by degree bin:       [3-5]: HE=0.54 (n=117)  [5-7]: HE=0.47 (n=50)  [7-10]: HE=0.49 (n=58)  [10-25]: HE=0.49 (n=75)
  corr(rel_cost, ·): degree=+0.13  intra_degree=+0.26  community_len=-0.07  embeddedness=+0.65

## polb-demon-seed_0 | polb/demon τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.980  HE=0.504  mean rel-cost=0.486 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.58 (n=89)  [4-6]: HE=0.50 (n=86)  [6-10]: HE=0.41 (n=53)  [10-25]: HE=0.48 (n=72)
  HE by degree bin:       [3-5]: HE=0.53 (n=117)  [5-7]: HE=0.50 (n=50)  [7-10]: HE=0.49 (n=58)  [10-25]: HE=0.49 (n=75)
  corr(rel_cost, ·): degree=+0.14  intra_degree=+0.28  community_len=-0.05  embeddedness=+0.68

## polb-demon-seed_0 | polb/demon τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.910  budget=8
  feasible   (intra≤8): SR=1.000  (n=66)
  infeasible (intra>8): SR=0.735  (n=34)
  SR by intra-degree bin: [2-4]: 1.00 (n=28)  [4-6]: 1.00 (n=28)  [6-10]: 1.00 (n=20)  [10-25]: 0.62 (n=24)
  corr(goal, ·): degree=-0.77  intra_degree=-0.75  community_len=+0.03  embeddedness=-0.06

## polb-greedy-seed_0 | polb/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.558  mean rel-cost=0.451 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.49 (n=89)  [4-6]: HE=0.50 (n=78)  [6-9]: HE=0.58 (n=62)  [9-25]: HE=0.68 (n=71)
  HE by degree bin:       [2-5]: HE=0.48 (n=123)  [5-7]: HE=0.43 (n=51)  [7-10]: HE=0.70 (n=52)  [10-25]: HE=0.68 (n=74)
  corr(rel_cost, ·): degree=-0.36  intra_degree=-0.30  community_len=-0.26  embeddedness=+0.22

## polb-greedy-seed_0 | polb/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.977  budget=8
  feasible   (intra≤8): SR=0.981  (n=212)
  infeasible (intra>8): SR=0.966  (n=88)
  SR by intra-degree bin: [1-4]: 1.00 (n=89)  [4-6]: 0.95 (n=78)  [6-9]: 1.00 (n=62)  [9-25]: 0.96 (n=71)
  corr(goal, ·): degree=-0.06  intra_degree=-0.07  community_len=-0.01  embeddedness=-0.02

## polb-greedy-seed_0 | polb/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=1.000  HE=0.505  mean rel-cost=0.521 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-4]: HE=0.46 (n=89)  [4-6]: HE=0.45 (n=78)  [6-9]: HE=0.55 (n=62)  [9-25]: HE=0.59 (n=71)
  HE by degree bin:       [2-5]: HE=0.44 (n=123)  [5-7]: HE=0.37 (n=51)  [7-10]: HE=0.67 (n=52)  [10-25]: HE=0.58 (n=74)
  corr(rel_cost, ·): degree=-0.27  intra_degree=-0.22  community_len=-0.24  embeddedness=+0.22

## polb-greedy-seed_0 | polb/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.575  mean rel-cost=0.425 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.49 (n=89)  [4-6]: HE=0.52 (n=78)  [6-9]: HE=0.61 (n=62)  [9-25]: HE=0.70 (n=71)
  HE by degree bin:       [2-5]: HE=0.49 (n=123)  [5-7]: HE=0.48 (n=51)  [7-10]: HE=0.70 (n=52)  [10-25]: HE=0.70 (n=74)
  corr(rel_cost, ·): degree=-0.48  intra_degree=-0.40  community_len=-0.24  embeddedness=+0.25

## polb-greedy-seed_0 | polb/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.597  mean rel-cost=0.403 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.50 (n=89)  [4-6]: HE=0.55 (n=78)  [6-9]: HE=0.61 (n=62)  [9-25]: HE=0.75 (n=71)
  HE by degree bin:       [2-5]: HE=0.50 (n=123)  [5-7]: HE=0.52 (n=51)  [7-10]: HE=0.70 (n=52)  [10-25]: HE=0.75 (n=74)
  corr(rel_cost, ·): degree=-0.57  intra_degree=-0.49  community_len=-0.28  embeddedness=+0.24

## polb-greedy-seed_0 | polb/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.890  budget=8
  feasible   (intra≤8): SR=0.903  (n=72)
  infeasible (intra>8): SR=0.857  (n=28)
  SR by intra-degree bin: [2-4]: 1.00 (n=26)  [4-6]: 0.83 (n=29)  [6-9]: 0.83 (n=23)  [9-25]: 0.91 (n=22)
  corr(goal, ·): degree=+0.03  intra_degree=+0.00  community_len=-0.13  embeddedness=-0.13

## polb-greedy-seed_0 | polb/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.637  HE=0.272  mean rel-cost=0.575 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.40 (n=92)  [4-6]: HE=0.24 (n=78)  [6-9]: HE=0.20 (n=60)  [9-25]: HE=0.20 (n=70)
  HE by degree bin:       [2-5]: HE=0.32 (n=123)  [5-7]: HE=0.24 (n=51)  [7-10]: HE=0.28 (n=52)  [10-25]: HE=0.21 (n=74)
  corr(rel_cost, ·): degree=-0.08  intra_degree=+0.01  community_len=-0.03  embeddedness=+0.41

## polb-greedy-seed_0 | polb/walktrap τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.990  HE=0.406  mean rel-cost=0.590 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.50 (n=94)  [4-6]: HE=0.37 (n=75)  [6-10]: HE=0.37 (n=64)  [10-25]: HE=0.35 (n=67)
  HE by degree bin:       [2-5]: HE=0.41 (n=123)  [5-7]: HE=0.42 (n=51)  [7-10]: HE=0.42 (n=52)  [10-25]: HE=0.37 (n=74)
  corr(rel_cost, ·): degree=+0.12  intra_degree=+0.24  community_len=+0.10  embeddedness=+0.56

## polb-greedy-seed_0_beta1.0 | polb/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.920  budget=8
  feasible   (intra≤8): SR=0.981  (n=212)
  infeasible (intra>8): SR=0.773  (n=88)
  SR by intra-degree bin: [1-4]: 1.00 (n=89)  [4-6]: 0.95 (n=78)  [6-9]: 0.95 (n=62)  [9-25]: 0.76 (n=71)
  corr(goal, ·): degree=-0.33  intra_degree=-0.33  community_len=-0.02  embeddedness=-0.06

## polb-greedy-seed_0_gated | polb/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.537  mean rel-cost=0.473 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.49 (n=89)  [4-6]: HE=0.49 (n=78)  [6-9]: HE=0.57 (n=62)  [9-25]: HE=0.61 (n=71)
  HE by degree bin:       [2-5]: HE=0.47 (n=123)  [5-7]: HE=0.42 (n=51)  [7-10]: HE=0.70 (n=52)  [10-25]: HE=0.61 (n=74)
  corr(rel_cost, ·): degree=-0.24  intra_degree=-0.17  community_len=-0.20  embeddedness=+0.25

## polb-greedy-seed_0_gated | polb/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.937  budget=8
  feasible   (intra≤8): SR=0.981  (n=212)
  infeasible (intra>8): SR=0.830  (n=88)
  SR by intra-degree bin: [1-4]: 1.00 (n=89)  [4-6]: 0.95 (n=78)  [6-9]: 1.00 (n=62)  [9-25]: 0.79 (n=71)
  corr(goal, ·): degree=-0.22  intra_degree=-0.25  community_len=-0.05  embeddedness=-0.11

## polb-greedy-seed_0_gated | polb/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.997  HE=0.483  mean rel-cost=0.560 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-4]: HE=0.46 (n=89)  [4-6]: HE=0.44 (n=78)  [6-9]: HE=0.51 (n=62)  [9-25]: HE=0.54 (n=71)
  HE by degree bin:       [2-5]: HE=0.44 (n=123)  [5-7]: HE=0.32 (n=51)  [7-10]: HE=0.67 (n=52)  [10-25]: HE=0.53 (n=74)
  corr(rel_cost, ·): degree=-0.21  intra_degree=-0.15  community_len=-0.19  embeddedness=+0.25

## polb-greedy-seed_0_gated | polb/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.997  HE=0.563  mean rel-cost=0.435 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.49 (n=89)  [4-6]: HE=0.52 (n=78)  [6-9]: HE=0.62 (n=62)  [9-25]: HE=0.66 (n=71)
  HE by degree bin:       [2-5]: HE=0.48 (n=123)  [5-7]: HE=0.46 (n=51)  [7-10]: HE=0.72 (n=52)  [10-25]: HE=0.65 (n=74)
  corr(rel_cost, ·): degree=-0.41  intra_degree=-0.33  community_len=-0.16  embeddedness=+0.28

## polb-greedy-seed_0_gated | polb/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.596  mean rel-cost=0.404 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.51 (n=89)  [4-6]: HE=0.55 (n=78)  [6-9]: HE=0.62 (n=62)  [9-25]: HE=0.74 (n=71)
  HE by degree bin:       [2-5]: HE=0.50 (n=123)  [5-7]: HE=0.50 (n=51)  [7-10]: HE=0.72 (n=52)  [10-25]: HE=0.73 (n=74)
  corr(rel_cost, ·): degree=-0.54  intra_degree=-0.45  community_len=-0.22  embeddedness=+0.27

## polb-greedy-seed_0_gated | polb/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.950  budget=8
  feasible   (intra≤8): SR=0.986  (n=72)
  infeasible (intra>8): SR=0.857  (n=28)
  SR by intra-degree bin: [2-4]: 1.00 (n=26)  [4-6]: 0.97 (n=29)  [6-9]: 1.00 (n=23)  [9-25]: 0.82 (n=22)
  corr(goal, ·): degree=-0.25  intra_degree=-0.26  community_len=-0.12  embeddedness=-0.08

## polb-greedy-seed_0_itdual | polb/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.710  budget=8
  feasible   (intra≤8): SR=0.802  (n=212)
  infeasible (intra>8): SR=0.489  (n=88)
  SR by intra-degree bin: [1-4]: 0.96 (n=89)  [4-6]: 0.77 (n=78)  [6-9]: 0.55 (n=62)  [9-25]: 0.48 (n=71)
  corr(goal, ·): degree=-0.30  intra_degree=-0.30  community_len=+0.10  embeddedness=-0.18

## polb-greedy-seed_0_itdual | polb/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.967  HE=0.451  mean rel-cost=0.616 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.46 (n=89)  [4-6]: HE=0.40 (n=78)  [6-9]: HE=0.38 (n=62)  [9-25]: HE=0.56 (n=71)
  HE by degree bin:       [2-5]: HE=0.44 (n=123)  [5-7]: HE=0.27 (n=51)  [7-10]: HE=0.56 (n=52)  [10-25]: HE=0.52 (n=74)
  corr(rel_cost, ·): degree=-0.23  intra_degree=-0.19  community_len=-0.28  embeddedness=+0.14

## polb-greedy-seed_0_itsingle | polb/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.767  budget=8
  feasible   (intra≤8): SR=0.825  (n=212)
  infeasible (intra>8): SR=0.625  (n=88)
  SR by intra-degree bin: [1-4]: 0.92 (n=89)  [4-6]: 0.77 (n=78)  [6-9]: 0.73 (n=62)  [9-25]: 0.61 (n=71)
  corr(goal, ·): degree=-0.21  intra_degree=-0.20  community_len=+0.15  embeddedness=-0.07

## polb-greedy-seed_0_itsingle | polb/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.967  HE=0.450  mean rel-cost=0.658 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.42 (n=89)  [4-6]: HE=0.37 (n=78)  [6-9]: HE=0.45 (n=62)  [9-25]: HE=0.58 (n=71)
  HE by degree bin:       [2-5]: HE=0.41 (n=123)  [5-7]: HE=0.24 (n=51)  [7-10]: HE=0.55 (n=52)  [10-25]: HE=0.59 (n=74)
  corr(rel_cost, ·): degree=-0.32  intra_degree=-0.27  community_len=-0.38  embeddedness=+0.16

## polb-greedy-seed_0_remfirst | polb/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.250  mean rel-cost=0.750 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.37 (n=89)  [4-6]: HE=0.13 (n=78)  [6-9]: HE=0.23 (n=62)  [9-25]: HE=0.24 (n=71)
  HE by degree bin:       [2-5]: HE=0.22 (n=123)  [5-7]: HE=0.22 (n=51)  [7-10]: HE=0.35 (n=52)  [10-25]: HE=0.25 (n=74)
  corr(rel_cost, ·): degree=+0.03  intra_degree=+0.20  community_len=+0.23  embeddedness=+0.73

## polb-greedy-seed_0_remfirst | polb/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.763  budget=8
  feasible   (intra≤8): SR=1.000  (n=212)
  infeasible (intra>8): SR=0.193  (n=88)
  SR by intra-degree bin: [1-4]: 1.00 (n=89)  [4-6]: 1.00 (n=78)  [6-9]: 0.84 (n=62)  [9-25]: 0.14 (n=71)
  corr(goal, ·): degree=-0.80  intra_degree=-0.82  community_len=-0.22  embeddedness=-0.22

## polb-greedy-seed_0_remfirst | polb/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.987  HE=0.186  mean rel-cost=1.011 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-4]: HE=0.32 (n=89)  [4-6]: HE=0.11 (n=78)  [6-9]: HE=0.18 (n=62)  [9-25]: HE=0.10 (n=71)
  HE by degree bin:       [2-5]: HE=0.18 (n=123)  [5-7]: HE=0.18 (n=51)  [7-10]: HE=0.29 (n=52)  [10-25]: HE=0.12 (n=74)
  corr(rel_cost, ·): degree=+0.09  intra_degree=+0.22  community_len=+0.30  embeddedness=+0.62

## polb-greedy-seed_0_remfirst | polb/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.987  HE=0.267  mean rel-cost=0.730 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.37 (n=89)  [4-6]: HE=0.15 (n=78)  [6-9]: HE=0.28 (n=62)  [9-25]: HE=0.26 (n=71)
  HE by degree bin:       [2-5]: HE=0.23 (n=123)  [5-7]: HE=0.26 (n=51)  [7-10]: HE=0.38 (n=52)  [10-25]: HE=0.26 (n=74)
  corr(rel_cost, ·): degree=-0.03  intra_degree=+0.13  community_len=+0.31  embeddedness=+0.70

## polb-greedy-seed_0_remfirst | polb/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.285  mean rel-cost=0.715 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.37 (n=89)  [4-6]: HE=0.16 (n=78)  [6-9]: HE=0.28 (n=62)  [9-25]: HE=0.32 (n=71)
  HE by degree bin:       [2-5]: HE=0.23 (n=123)  [5-7]: HE=0.26 (n=51)  [7-10]: HE=0.38 (n=52)  [10-25]: HE=0.33 (n=74)
  corr(rel_cost, ·): degree=-0.14  intra_degree=+0.00  community_len=+0.28  embeddedness=+0.66

## polb-greedy-seed_0_remfirst | polb/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.770  budget=8
  feasible   (intra≤8): SR=1.000  (n=72)
  infeasible (intra>8): SR=0.179  (n=28)
  SR by intra-degree bin: [2-4]: 1.00 (n=26)  [4-6]: 1.00 (n=29)  [6-9]: 0.83 (n=23)  [9-25]: 0.14 (n=22)
  corr(goal, ·): degree=-0.79  intra_degree=-0.81  community_len=-0.27  embeddedness=-0.21

## polb-greedy-seed_1 | polb/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.518  mean rel-cost=0.482 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.44 (n=89)  [4-6]: HE=0.51 (n=78)  [6-9]: HE=0.58 (n=62)  [9-25]: HE=0.57 (n=71)
  HE by degree bin:       [2-5]: HE=0.44 (n=123)  [5-7]: HE=0.44 (n=51)  [7-10]: HE=0.71 (n=52)  [10-25]: HE=0.57 (n=74)
  corr(rel_cost, ·): degree=-0.13  intra_degree=-0.04  community_len=-0.20  embeddedness=+0.31

## polb-greedy-seed_1 | polb/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.897  budget=8
  feasible   (intra≤8): SR=0.981  (n=212)
  infeasible (intra>8): SR=0.693  (n=88)
  SR by intra-degree bin: [1-4]: 1.00 (n=89)  [4-6]: 0.95 (n=78)  [6-9]: 1.00 (n=62)  [9-25]: 0.62 (n=71)
  corr(goal, ·): degree=-0.60  intra_degree=-0.63  community_len=-0.09  embeddedness=-0.15

## polb-greedy-seed_1 | polb/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.993  HE=0.454  mean rel-cost=0.589 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-4]: HE=0.40 (n=89)  [4-6]: HE=0.45 (n=78)  [6-9]: HE=0.55 (n=62)  [9-25]: HE=0.44 (n=71)
  HE by degree bin:       [2-5]: HE=0.40 (n=123)  [5-7]: HE=0.37 (n=51)  [7-10]: HE=0.68 (n=52)  [10-25]: HE=0.44 (n=74)
  corr(rel_cost, ·): degree=-0.00  intra_degree=+0.07  community_len=-0.15  embeddedness=+0.26

## polb-greedy-seed_1 | polb/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.993  HE=0.539  mean rel-cost=0.458 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.44 (n=89)  [4-6]: HE=0.52 (n=78)  [6-9]: HE=0.63 (n=62)  [9-25]: HE=0.60 (n=71)
  HE by degree bin:       [2-5]: HE=0.45 (n=123)  [5-7]: HE=0.48 (n=51)  [7-10]: HE=0.73 (n=52)  [10-25]: HE=0.60 (n=74)
  corr(rel_cost, ·): degree=-0.24  intra_degree=-0.16  community_len=-0.12  embeddedness=+0.30

## polb-greedy-seed_1 | polb/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.549  mean rel-cost=0.451 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.44 (n=89)  [4-6]: HE=0.52 (n=78)  [6-9]: HE=0.63 (n=62)  [9-25]: HE=0.64 (n=71)
  HE by degree bin:       [2-5]: HE=0.45 (n=123)  [5-7]: HE=0.48 (n=51)  [7-10]: HE=0.73 (n=52)  [10-25]: HE=0.64 (n=74)
  corr(rel_cost, ·): degree=-0.30  intra_degree=-0.22  community_len=-0.13  embeddedness=+0.28

## polb-greedy-seed_1 | polb/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.930  budget=8
  feasible   (intra≤8): SR=0.986  (n=72)
  infeasible (intra>8): SR=0.786  (n=28)
  SR by intra-degree bin: [2-4]: 1.00 (n=26)  [4-6]: 0.97 (n=29)  [6-9]: 1.00 (n=23)  [9-25]: 0.73 (n=22)
  corr(goal, ·): degree=-0.52  intra_degree=-0.54  community_len=-0.13  embeddedness=-0.11

## polb-greedy-seed_1 | polb/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.643  HE=0.244  mean rel-cost=0.621 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.34 (n=92)  [4-6]: HE=0.26 (n=78)  [6-9]: HE=0.22 (n=60)  [9-25]: HE=0.12 (n=70)
  HE by degree bin:       [2-5]: HE=0.31 (n=123)  [5-7]: HE=0.17 (n=51)  [7-10]: HE=0.32 (n=52)  [10-25]: HE=0.13 (n=74)
  corr(rel_cost, ·): degree=+0.03  intra_degree=+0.12  community_len=-0.07  embeddedness=+0.40

## polb-greedy-seed_1 | polb/walktrap τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.990  HE=0.349  mean rel-cost=0.647 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.48 (n=94)  [4-6]: HE=0.36 (n=75)  [6-10]: HE=0.28 (n=64)  [10-25]: HE=0.22 (n=67)
  HE by degree bin:       [2-5]: HE=0.41 (n=123)  [5-7]: HE=0.35 (n=51)  [7-10]: HE=0.36 (n=52)  [10-25]: HE=0.24 (n=74)
  corr(rel_cost, ·): degree=+0.31  intra_degree=+0.42  community_len=+0.12  embeddedness=+0.61

## polb-greedy-seed_1_beta1.0 | polb/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.973  budget=8
  feasible   (intra≤8): SR=0.981  (n=212)
  infeasible (intra>8): SR=0.955  (n=88)
  SR by intra-degree bin: [1-4]: 1.00 (n=89)  [4-6]: 0.95 (n=78)  [6-9]: 1.00 (n=62)  [9-25]: 0.94 (n=71)
  corr(goal, ·): degree=-0.08  intra_degree=-0.09  community_len=-0.01  embeddedness=-0.03

## polb-greedy-seed_1_gated | polb/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.528  mean rel-cost=0.474 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.49 (n=89)  [4-6]: HE=0.51 (n=78)  [6-9]: HE=0.58 (n=62)  [9-25]: HE=0.54 (n=71)
  HE by degree bin:       [2-5]: HE=0.48 (n=123)  [5-7]: HE=0.44 (n=51)  [7-10]: HE=0.70 (n=52)  [10-25]: HE=0.54 (n=74)
  corr(rel_cost, ·): degree=-0.11  intra_degree=-0.04  community_len=-0.24  embeddedness=+0.32

## polb-greedy-seed_1_gated | polb/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.877  budget=8
  feasible   (intra≤8): SR=1.000  (n=212)
  infeasible (intra>8): SR=0.580  (n=88)
  SR by intra-degree bin: [1-4]: 1.00 (n=89)  [4-6]: 1.00 (n=78)  [6-9]: 1.00 (n=62)  [9-25]: 0.48 (n=71)
  corr(goal, ·): degree=-0.76  intra_degree=-0.76  community_len=-0.13  embeddedness=-0.13

## polb-greedy-seed_1_gated | polb/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.993  HE=0.443  mean rel-cost=0.572 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-4]: HE=0.42 (n=89)  [4-6]: HE=0.45 (n=78)  [6-9]: HE=0.53 (n=62)  [9-25]: HE=0.39 (n=71)
  HE by degree bin:       [2-5]: HE=0.42 (n=123)  [5-7]: HE=0.34 (n=51)  [7-10]: HE=0.67 (n=52)  [10-25]: HE=0.39 (n=74)
  corr(rel_cost, ·): degree=+0.05  intra_degree=+0.10  community_len=-0.14  embeddedness=+0.30

## polb-greedy-seed_1_gated | polb/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.993  HE=0.541  mean rel-cost=0.458 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.49 (n=89)  [4-6]: HE=0.51 (n=78)  [6-9]: HE=0.63 (n=62)  [9-25]: HE=0.56 (n=71)
  HE by degree bin:       [2-5]: HE=0.48 (n=123)  [5-7]: HE=0.47 (n=51)  [7-10]: HE=0.72 (n=52)  [10-25]: HE=0.56 (n=74)
  corr(rel_cost, ·): degree=-0.19  intra_degree=-0.13  community_len=-0.18  embeddedness=+0.31

## polb-greedy-seed_1_gated | polb/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.549  mean rel-cost=0.453 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.49 (n=89)  [4-6]: HE=0.51 (n=78)  [6-9]: HE=0.63 (n=62)  [9-25]: HE=0.59 (n=71)
  HE by degree bin:       [2-5]: HE=0.48 (n=123)  [5-7]: HE=0.47 (n=51)  [7-10]: HE=0.72 (n=52)  [10-25]: HE=0.59 (n=74)
  corr(rel_cost, ·): degree=-0.25  intra_degree=-0.19  community_len=-0.19  embeddedness=+0.29

## polb-greedy-seed_1_gated | polb/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.860  budget=8
  feasible   (intra≤8): SR=0.958  (n=72)
  infeasible (intra>8): SR=0.607  (n=28)
  SR by intra-degree bin: [2-4]: 0.88 (n=26)  [4-6]: 1.00 (n=29)  [6-9]: 1.00 (n=23)  [9-25]: 0.50 (n=22)
  corr(goal, ·): degree=-0.58  intra_degree=-0.58  community_len=-0.15  embeddedness=-0.02

## polb-greedy-seed_1_itdual | polb/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.697  budget=8
  feasible   (intra≤8): SR=0.755  (n=212)
  infeasible (intra>8): SR=0.557  (n=88)
  SR by intra-degree bin: [1-4]: 0.92 (n=89)  [4-6]: 0.65 (n=78)  [6-9]: 0.63 (n=62)  [9-25]: 0.52 (n=71)
  corr(goal, ·): degree=-0.20  intra_degree=-0.19  community_len=+0.19  embeddedness=-0.09

## polb-greedy-seed_1_itdual | polb/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.947  HE=0.441  mean rel-cost=0.642 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.39 (n=89)  [4-6]: HE=0.39 (n=78)  [6-9]: HE=0.43 (n=62)  [9-25]: HE=0.57 (n=71)
  HE by degree bin:       [2-5]: HE=0.39 (n=123)  [5-7]: HE=0.24 (n=51)  [7-10]: HE=0.55 (n=52)  [10-25]: HE=0.58 (n=74)
  corr(rel_cost, ·): degree=-0.33  intra_degree=-0.29  community_len=-0.43  embeddedness=+0.12

## polb-greedy-seed_1_itsingle | polb/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.750  budget=8
  feasible   (intra≤8): SR=0.962  (n=212)
  infeasible (intra>8): SR=0.239  (n=88)
  SR by intra-degree bin: [1-4]: 1.00 (n=89)  [4-6]: 1.00 (n=78)  [6-9]: 0.82 (n=62)  [9-25]: 0.10 (n=71)
  corr(goal, ·): degree=-0.80  intra_degree=-0.81  community_len=-0.05  embeddedness=-0.17

## polb-greedy-seed_1_itsingle | polb/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.987  HE=0.309  mean rel-cost=0.721 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.41 (n=89)  [4-6]: HE=0.26 (n=78)  [6-9]: HE=0.30 (n=62)  [9-25]: HE=0.23 (n=71)
  HE by degree bin:       [2-5]: HE=0.31 (n=123)  [5-7]: HE=0.27 (n=51)  [7-10]: HE=0.46 (n=52)  [10-25]: HE=0.22 (n=74)
  corr(rel_cost, ·): degree=+0.02  intra_degree=+0.13  community_len=-0.11  embeddedness=+0.52

## polb-greedy-seed_1_remfirst | polb/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.243  mean rel-cost=0.757 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.37 (n=89)  [4-6]: HE=0.13 (n=78)  [6-9]: HE=0.23 (n=62)  [9-25]: HE=0.21 (n=71)
  HE by degree bin:       [2-5]: HE=0.22 (n=123)  [5-7]: HE=0.22 (n=51)  [7-10]: HE=0.36 (n=52)  [10-25]: HE=0.21 (n=74)
  corr(rel_cost, ·): degree=+0.08  intra_degree=+0.24  community_len=+0.23  embeddedness=+0.74

## polb-greedy-seed_1_remfirst | polb/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.763  budget=8
  feasible   (intra≤8): SR=1.000  (n=212)
  infeasible (intra>8): SR=0.193  (n=88)
  SR by intra-degree bin: [1-4]: 1.00 (n=89)  [4-6]: 1.00 (n=78)  [6-9]: 0.84 (n=62)  [9-25]: 0.14 (n=71)
  corr(goal, ·): degree=-0.80  intra_degree=-0.82  community_len=-0.22  embeddedness=-0.22

## polb-greedy-seed_1_remfirst | polb/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.987  HE=0.187  mean rel-cost=1.003 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-4]: HE=0.32 (n=89)  [4-6]: HE=0.11 (n=78)  [6-9]: HE=0.18 (n=62)  [9-25]: HE=0.10 (n=71)
  HE by degree bin:       [2-5]: HE=0.18 (n=123)  [5-7]: HE=0.18 (n=51)  [7-10]: HE=0.30 (n=52)  [10-25]: HE=0.12 (n=74)
  corr(rel_cost, ·): degree=+0.11  intra_degree=+0.24  community_len=+0.29  embeddedness=+0.64

## polb-greedy-seed_1_remfirst | polb/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.987  HE=0.262  mean rel-cost=0.735 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.37 (n=89)  [4-6]: HE=0.15 (n=78)  [6-9]: HE=0.28 (n=62)  [9-25]: HE=0.23 (n=71)
  HE by degree bin:       [2-5]: HE=0.23 (n=123)  [5-7]: HE=0.26 (n=51)  [7-10]: HE=0.38 (n=52)  [10-25]: HE=0.24 (n=74)
  corr(rel_cost, ·): degree=-0.00  intra_degree=+0.15  community_len=+0.31  embeddedness=+0.70

## polb-greedy-seed_1_remfirst | polb/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.280  mean rel-cost=0.720 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.37 (n=89)  [4-6]: HE=0.16 (n=78)  [6-9]: HE=0.28 (n=62)  [9-25]: HE=0.30 (n=71)
  HE by degree bin:       [2-5]: HE=0.23 (n=123)  [5-7]: HE=0.26 (n=51)  [7-10]: HE=0.38 (n=52)  [10-25]: HE=0.30 (n=74)
  corr(rel_cost, ·): degree=-0.11  intra_degree=+0.04  community_len=+0.27  embeddedness=+0.66

## polb-greedy-seed_1_remfirst | polb/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.750  budget=8
  feasible   (intra≤8): SR=0.986  (n=72)
  infeasible (intra>8): SR=0.143  (n=28)
  SR by intra-degree bin: [2-4]: 1.00 (n=26)  [4-6]: 0.97 (n=29)  [6-9]: 0.78 (n=23)  [9-25]: 0.14 (n=22)
  corr(goal, ·): degree=-0.76  intra_degree=-0.78  community_len=-0.28  embeddedness=-0.21

## polb-greedy-seed_2 | polb/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.557  mean rel-cost=0.443 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.46 (n=89)  [4-6]: HE=0.51 (n=78)  [6-9]: HE=0.59 (n=62)  [9-25]: HE=0.70 (n=71)
  HE by degree bin:       [2-5]: HE=0.46 (n=123)  [5-7]: HE=0.45 (n=51)  [7-10]: HE=0.69 (n=52)  [10-25]: HE=0.70 (n=74)
  corr(rel_cost, ·): degree=-0.43  intra_degree=-0.36  community_len=-0.27  embeddedness=+0.23

## polb-greedy-seed_2 | polb/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.980  budget=8
  feasible   (intra≤8): SR=0.981  (n=212)
  infeasible (intra>8): SR=0.977  (n=88)
  SR by intra-degree bin: [1-4]: 1.00 (n=89)  [4-6]: 0.95 (n=78)  [6-9]: 1.00 (n=62)  [9-25]: 0.97 (n=71)
  corr(goal, ·): degree=-0.08  intra_degree=-0.08  community_len=-0.01  embeddedness=-0.01

## polb-greedy-seed_2 | polb/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.997  HE=0.504  mean rel-cost=0.518 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-4]: HE=0.41 (n=89)  [4-6]: HE=0.45 (n=78)  [6-9]: HE=0.55 (n=62)  [9-25]: HE=0.64 (n=71)
  HE by degree bin:       [2-5]: HE=0.42 (n=123)  [5-7]: HE=0.37 (n=51)  [7-10]: HE=0.66 (n=52)  [10-25]: HE=0.63 (n=74)
  corr(rel_cost, ·): degree=-0.33  intra_degree=-0.27  community_len=-0.23  embeddedness=+0.18

## polb-greedy-seed_2 | polb/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.570  mean rel-cost=0.430 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.46 (n=89)  [4-6]: HE=0.53 (n=78)  [6-9]: HE=0.60 (n=62)  [9-25]: HE=0.73 (n=71)
  HE by degree bin:       [2-5]: HE=0.47 (n=123)  [5-7]: HE=0.47 (n=51)  [7-10]: HE=0.69 (n=52)  [10-25]: HE=0.73 (n=74)
  corr(rel_cost, ·): degree=-0.52  intra_degree=-0.45  community_len=-0.23  embeddedness=+0.20

## polb-greedy-seed_2 | polb/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.579  mean rel-cost=0.421 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.46 (n=89)  [4-6]: HE=0.53 (n=78)  [6-9]: HE=0.60 (n=62)  [9-25]: HE=0.77 (n=71)
  HE by degree bin:       [2-5]: HE=0.47 (n=123)  [5-7]: HE=0.47 (n=51)  [7-10]: HE=0.69 (n=52)  [10-25]: HE=0.76 (n=74)
  corr(rel_cost, ·): degree=-0.58  intra_degree=-0.51  community_len=-0.23  embeddedness=+0.19

## polb-greedy-seed_2 | polb/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.960  budget=8
  feasible   (intra≤8): SR=0.944  (n=72)
  infeasible (intra>8): SR=1.000  (n=28)
  SR by intra-degree bin: [2-4]: 0.88 (n=26)  [4-6]: 0.97 (n=29)  [6-9]: 1.00 (n=23)  [9-25]: 1.00 (n=22)
  corr(goal, ·): degree=+0.16  intra_degree=+0.16  community_len=-0.01  embeddedness=+0.19

## polb-greedy-seed_2 | polb/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.697  HE=0.249  mean rel-cost=0.642 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.35 (n=92)  [4-6]: HE=0.22 (n=78)  [6-9]: HE=0.20 (n=60)  [9-25]: HE=0.19 (n=70)
  HE by degree bin:       [2-5]: HE=0.29 (n=123)  [5-7]: HE=0.18 (n=51)  [7-10]: HE=0.32 (n=52)  [10-25]: HE=0.18 (n=74)
  corr(rel_cost, ·): degree=+0.05  intra_degree=+0.17  community_len=+0.07  embeddedness=+0.50

## polb-greedy-seed_2 | polb/walktrap τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.993  HE=0.341  mean rel-cost=0.657 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.42 (n=94)  [4-6]: HE=0.35 (n=75)  [6-10]: HE=0.29 (n=64)  [10-25]: HE=0.26 (n=67)
  HE by degree bin:       [2-5]: HE=0.39 (n=123)  [5-7]: HE=0.29 (n=51)  [7-10]: HE=0.37 (n=52)  [10-25]: HE=0.28 (n=74)
  corr(rel_cost, ·): degree=+0.19  intra_degree=+0.29  community_len=-0.01  embeddedness=+0.54

## polb-greedy-seed_2_beta1.0 | polb/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.897  budget=8
  feasible   (intra≤8): SR=0.991  (n=212)
  infeasible (intra>8): SR=0.670  (n=88)
  SR by intra-degree bin: [1-4]: 1.00 (n=89)  [4-6]: 0.97 (n=78)  [6-9]: 1.00 (n=62)  [9-25]: 0.59 (n=71)
  corr(goal, ·): degree=-0.73  intra_degree=-0.74  community_len=-0.14  embeddedness=-0.14

## polb-greedy-seed_2_gated | polb/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.550  mean rel-cost=0.452 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.50 (n=89)  [4-6]: HE=0.51 (n=78)  [6-9]: HE=0.57 (n=62)  [9-25]: HE=0.65 (n=71)
  HE by degree bin:       [2-5]: HE=0.48 (n=123)  [5-7]: HE=0.43 (n=51)  [7-10]: HE=0.70 (n=52)  [10-25]: HE=0.64 (n=74)
  corr(rel_cost, ·): degree=-0.30  intra_degree=-0.23  community_len=-0.27  embeddedness=+0.29

## polb-greedy-seed_2_gated | polb/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.973  budget=8
  feasible   (intra≤8): SR=0.981  (n=212)
  infeasible (intra>8): SR=0.955  (n=88)
  SR by intra-degree bin: [1-4]: 1.00 (n=89)  [4-6]: 0.95 (n=78)  [6-9]: 1.00 (n=62)  [9-25]: 0.94 (n=71)
  corr(goal, ·): degree=-0.07  intra_degree=-0.08  community_len=-0.06  embeddedness=-0.03

## polb-greedy-seed_2_gated | polb/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.993  HE=0.505  mean rel-cost=0.528 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-4]: HE=0.47 (n=89)  [4-6]: HE=0.46 (n=78)  [6-9]: HE=0.49 (n=62)  [9-25]: HE=0.62 (n=71)
  HE by degree bin:       [2-5]: HE=0.46 (n=123)  [5-7]: HE=0.29 (n=51)  [7-10]: HE=0.67 (n=52)  [10-25]: HE=0.61 (n=74)
  corr(rel_cost, ·): degree=-0.25  intra_degree=-0.19  community_len=-0.16  embeddedness=+0.22

## polb-greedy-seed_2_gated | polb/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.997  HE=0.565  mean rel-cost=0.433 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.50 (n=89)  [4-6]: HE=0.53 (n=78)  [6-9]: HE=0.57 (n=62)  [9-25]: HE=0.68 (n=71)
  HE by degree bin:       [2-5]: HE=0.50 (n=123)  [5-7]: HE=0.43 (n=51)  [7-10]: HE=0.70 (n=52)  [10-25]: HE=0.67 (n=74)
  corr(rel_cost, ·): degree=-0.40  intra_degree=-0.33  community_len=-0.25  embeddedness=+0.27

## polb-greedy-seed_2_gated | polb/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.598  mean rel-cost=0.402 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.52 (n=89)  [4-6]: HE=0.53 (n=78)  [6-9]: HE=0.60 (n=62)  [9-25]: HE=0.76 (n=71)
  HE by degree bin:       [2-5]: HE=0.51 (n=123)  [5-7]: HE=0.47 (n=51)  [7-10]: HE=0.70 (n=52)  [10-25]: HE=0.75 (n=74)
  corr(rel_cost, ·): degree=-0.53  intra_degree=-0.46  community_len=-0.25  embeddedness=+0.22

## polb-greedy-seed_2_gated | polb/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.940  budget=8
  feasible   (intra≤8): SR=0.944  (n=72)
  infeasible (intra>8): SR=0.929  (n=28)
  SR by intra-degree bin: [2-4]: 0.88 (n=26)  [4-6]: 0.97 (n=29)  [6-9]: 1.00 (n=23)  [9-25]: 0.91 (n=22)
  corr(goal, ·): degree=+0.03  intra_degree=+0.03  community_len=-0.06  embeddedness=+0.11

## polb-greedy-seed_2_itdual | polb/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.847  budget=8
  feasible   (intra≤8): SR=0.887  (n=212)
  infeasible (intra>8): SR=0.750  (n=88)
  SR by intra-degree bin: [1-4]: 1.00 (n=89)  [4-6]: 0.78 (n=78)  [6-9]: 0.89 (n=62)  [9-25]: 0.69 (n=71)
  corr(goal, ·): degree=-0.21  intra_degree=-0.21  community_len=+0.01  embeddedness=-0.13

## polb-greedy-seed_2_itdual | polb/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.993  HE=0.452  mean rel-cost=0.648 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.43 (n=89)  [4-6]: HE=0.39 (n=78)  [6-9]: HE=0.42 (n=62)  [9-25]: HE=0.57 (n=71)
  HE by degree bin:       [2-5]: HE=0.42 (n=123)  [5-7]: HE=0.26 (n=51)  [7-10]: HE=0.58 (n=52)  [10-25]: HE=0.55 (n=74)
  corr(rel_cost, ·): degree=-0.32  intra_degree=-0.26  community_len=-0.33  embeddedness=+0.21

## polb-greedy-seed_2_itsingle | polb/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.697  budget=8
  feasible   (intra≤8): SR=0.769  (n=212)
  infeasible (intra>8): SR=0.523  (n=88)
  SR by intra-degree bin: [1-4]: 0.96 (n=89)  [4-6]: 0.68 (n=78)  [6-9]: 0.55 (n=62)  [9-25]: 0.52 (n=71)
  corr(goal, ·): degree=-0.22  intra_degree=-0.22  community_len=+0.14  embeddedness=-0.17

## polb-greedy-seed_2_itsingle | polb/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.917  HE=0.423  mean rel-cost=0.630 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.41 (n=89)  [4-6]: HE=0.39 (n=78)  [6-9]: HE=0.38 (n=62)  [9-25]: HE=0.51 (n=71)
  HE by degree bin:       [2-5]: HE=0.41 (n=123)  [5-7]: HE=0.26 (n=51)  [7-10]: HE=0.56 (n=52)  [10-25]: HE=0.46 (n=74)
  corr(rel_cost, ·): degree=-0.23  intra_degree=-0.21  community_len=-0.41  embeddedness=+0.11

## polb-greedy-seed_2_remfirst | polb/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.246  mean rel-cost=0.754 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.37 (n=89)  [4-6]: HE=0.12 (n=78)  [6-9]: HE=0.23 (n=62)  [9-25]: HE=0.23 (n=71)
  HE by degree bin:       [2-5]: HE=0.22 (n=123)  [5-7]: HE=0.20 (n=51)  [7-10]: HE=0.37 (n=52)  [10-25]: HE=0.24 (n=74)
  corr(rel_cost, ·): degree=+0.04  intra_degree=+0.21  community_len=+0.22  embeddedness=+0.74

## polb-greedy-seed_2_remfirst | polb/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.763  budget=8
  feasible   (intra≤8): SR=1.000  (n=212)
  infeasible (intra>8): SR=0.193  (n=88)
  SR by intra-degree bin: [1-4]: 1.00 (n=89)  [4-6]: 1.00 (n=78)  [6-9]: 0.84 (n=62)  [9-25]: 0.14 (n=71)
  corr(goal, ·): degree=-0.80  intra_degree=-0.82  community_len=-0.22  embeddedness=-0.22

## polb-greedy-seed_2_remfirst | polb/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.987  HE=0.180  mean rel-cost=1.015 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-4]: HE=0.32 (n=89)  [4-6]: HE=0.10 (n=78)  [6-9]: HE=0.16 (n=62)  [9-25]: HE=0.10 (n=71)
  HE by degree bin:       [2-5]: HE=0.18 (n=123)  [5-7]: HE=0.12 (n=51)  [7-10]: HE=0.31 (n=52)  [10-25]: HE=0.12 (n=74)
  corr(rel_cost, ·): degree=+0.07  intra_degree=+0.21  community_len=+0.27  embeddedness=+0.64

## polb-greedy-seed_2_remfirst | polb/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.987  HE=0.262  mean rel-cost=0.735 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.37 (n=89)  [4-6]: HE=0.14 (n=78)  [6-9]: HE=0.28 (n=62)  [9-25]: HE=0.24 (n=71)
  HE by degree bin:       [2-5]: HE=0.23 (n=123)  [5-7]: HE=0.24 (n=51)  [7-10]: HE=0.39 (n=52)  [10-25]: HE=0.25 (n=74)
  corr(rel_cost, ·): degree=-0.01  intra_degree=+0.15  community_len=+0.31  embeddedness=+0.71

## polb-greedy-seed_2_remfirst | polb/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.280  mean rel-cost=0.720 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.37 (n=89)  [4-6]: HE=0.15 (n=78)  [6-9]: HE=0.28 (n=62)  [9-25]: HE=0.31 (n=71)
  HE by degree bin:       [2-5]: HE=0.23 (n=123)  [5-7]: HE=0.24 (n=51)  [7-10]: HE=0.39 (n=52)  [10-25]: HE=0.31 (n=74)
  corr(rel_cost, ·): degree=-0.11  intra_degree=+0.04  community_len=+0.27  embeddedness=+0.67

## polb-greedy-seed_2_remfirst | polb/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.760  budget=8
  feasible   (intra≤8): SR=1.000  (n=72)
  infeasible (intra>8): SR=0.143  (n=28)
  SR by intra-degree bin: [2-4]: 1.00 (n=26)  [4-6]: 1.00 (n=29)  [6-9]: 0.78 (n=23)  [9-25]: 0.14 (n=22)
  corr(goal, ·): degree=-0.78  intra_degree=-0.80  community_len=-0.28  embeddedness=-0.22

## polb-louvain-seed_0 | polb/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.990  HE=0.370  mean rel-cost=0.659 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.45 (n=89)  [4-6]: HE=0.41 (n=78)  [6-9]: HE=0.29 (n=62)  [9-25]: HE=0.30 (n=71)
  HE by degree bin:       [2-5]: HE=0.44 (n=123)  [5-7]: HE=0.28 (n=51)  [7-10]: HE=0.37 (n=52)  [10-25]: HE=0.31 (n=74)
  corr(rel_cost, ·): degree=+0.03  intra_degree=+0.11  community_len=+0.12  embeddedness=+0.40

## polb-louvain-seed_0 | polb/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.627  HE=0.229  mean rel-cost=0.668 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.33 (n=103)  [4-6]: HE=0.26 (n=74)  [6-9]: HE=0.13 (n=54)  [9-23]: HE=0.13 (n=69)
  HE by degree bin:       [2-5]: HE=0.28 (n=123)  [5-7]: HE=0.24 (n=51)  [7-10]: HE=0.19 (n=52)  [10-25]: HE=0.16 (n=74)
  corr(rel_cost, ·): degree=-0.06  intra_degree=+0.02  community_len=-0.13  embeddedness=+0.31

## polb-louvain-seed_0 | polb/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.680  budget=8
  feasible   (intra≤8): SR=0.795  (n=219)
  infeasible (intra>8): SR=0.370  (n=81)
  SR by intra-degree bin: [2-4]: 0.91 (n=101)  [4-6]: 0.76 (n=78)  [6-9]: 0.54 (n=57)  [9-23]: 0.34 (n=64)
  corr(goal, ·): degree=-0.42  intra_degree=-0.49  community_len=-0.23  embeddedness=-0.17

## polb-louvain-seed_0 | polb/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.787  HE=0.302  mean rel-cost=0.659 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [2-4]: HE=0.41 (n=92)  [4-6]: HE=0.28 (n=78)  [6-9]: HE=0.18 (n=60)  [9-25]: HE=0.29 (n=70)
  HE by degree bin:       [2-5]: HE=0.36 (n=123)  [5-7]: HE=0.20 (n=51)  [7-10]: HE=0.31 (n=52)  [10-25]: HE=0.28 (n=74)
  corr(rel_cost, ·): degree=+0.08  intra_degree=+0.17  community_len=-0.11  embeddedness=+0.39

## polb-louvain-seed_0 | polb/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.700  HE=0.324  mean rel-cost=0.543 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.42 (n=92)  [4-6]: HE=0.33 (n=78)  [6-9]: HE=0.26 (n=60)  [9-25]: HE=0.24 (n=70)
  HE by degree bin:       [2-5]: HE=0.37 (n=123)  [5-7]: HE=0.33 (n=51)  [7-10]: HE=0.32 (n=52)  [10-25]: HE=0.25 (n=74)
  corr(rel_cost, ·): degree=-0.23  intra_degree=-0.12  community_len=-0.09  embeddedness=+0.40

## polb-louvain-seed_0 | polb/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.670  HE=0.375  mean rel-cost=0.449 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.42 (n=103)  [4-6]: HE=0.36 (n=74)  [6-9]: HE=0.28 (n=54)  [9-23]: HE=0.40 (n=69)
  HE by degree bin:       [2-5]: HE=0.36 (n=123)  [5-7]: HE=0.35 (n=51)  [7-10]: HE=0.40 (n=52)  [10-25]: HE=0.40 (n=74)
  corr(rel_cost, ·): degree=-0.34  intra_degree=-0.24  community_len=-0.02  embeddedness=+0.35

## polb-louvain-seed_0 | polb/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.900  budget=8
  feasible   (intra≤8): SR=0.986  (n=72)
  infeasible (intra>8): SR=0.679  (n=28)
  SR by intra-degree bin: [1-4]: 1.00 (n=27)  [4-6]: 1.00 (n=30)  [6-9]: 0.90 (n=21)  [9-25]: 0.64 (n=22)
  corr(goal, ·): degree=-0.57  intra_degree=-0.59  community_len=-0.12  embeddedness=-0.15

## polb-louvain-seed_0 | polb/walktrap τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.993  HE=0.446  mean rel-cost=0.557 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.51 (n=94)  [4-6]: HE=0.43 (n=75)  [6-10]: HE=0.45 (n=64)  [10-25]: HE=0.37 (n=67)
  HE by degree bin:       [2-5]: HE=0.44 (n=123)  [5-7]: HE=0.39 (n=51)  [7-10]: HE=0.57 (n=52)  [10-25]: HE=0.40 (n=74)
  corr(rel_cost, ·): degree=+0.10  intra_degree=+0.19  community_len=-0.13  embeddedness=+0.43

## polb-slpa-seed_0 | polb/slpa τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.803  HE=0.149  mean rel-cost=0.835 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.28 (n=94)  [4-6]: HE=0.14 (n=83)  [6-10]: HE=0.07 (n=59)  [10-25]: HE=0.04 (n=64)
  HE by degree bin:       [2-5]: HE=0.18 (n=123)  [5-7]: HE=0.13 (n=51)  [7-10]: HE=0.20 (n=52)  [10-25]: HE=0.08 (n=74)
  corr(rel_cost, ·): degree=+0.05  intra_degree=+0.16  community_len=+0.23  embeddedness=+0.56

## polb-slpa-seed_0 | polb/slpa τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.627  budget=8
  feasible   (intra≤8): SR=0.889  (n=207)
  infeasible (intra>8): SR=0.043  (n=93)
  SR by intra-degree bin: [1-4]: 0.84 (n=88)  [4-6]: 0.90 (n=89)  [6-10]: 0.59 (n=56)  [10-25]: 0.01 (n=67)
  corr(goal, ·): degree=-0.69  intra_degree=-0.67  community_len=+0.02  embeddedness=-0.05

## polb-slpa-seed_0 | polb/slpa τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.880  HE=0.119  mean rel-cost=1.129 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [2-4]: HE=0.25 (n=87)  [4-6]: HE=0.13 (n=86)  [6-10]: HE=0.03 (n=55)  [10-25]: HE=0.02 (n=72)
  HE by degree bin:       [2-5]: HE=0.13 (n=123)  [5-7]: HE=0.12 (n=51)  [7-10]: HE=0.20 (n=52)  [10-25]: HE=0.04 (n=74)
  corr(rel_cost, ·): degree=+0.22  intra_degree=+0.31  community_len=+0.17  embeddedness=+0.64

## polb-slpa-seed_0 | polb/slpa τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.810  HE=0.142  mean rel-cost=0.829 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.26 (n=80)  [4-6]: HE=0.09 (n=85)  [6-10]: HE=0.15 (n=68)  [10-25]: HE=0.06 (n=67)
  HE by degree bin:       [2-5]: HE=0.13 (n=123)  [5-7]: HE=0.11 (n=51)  [7-10]: HE=0.26 (n=52)  [10-25]: HE=0.10 (n=74)
  corr(rel_cost, ·): degree=-0.03  intra_degree=+0.06  community_len=+0.11  embeddedness=+0.60

## polb-slpa-seed_0 | polb/slpa τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.710  HE=0.147  mean rel-cost=0.793 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.24 (n=76)  [4-6]: HE=0.15 (n=86)  [6-10]: HE=0.14 (n=70)  [10-25]: HE=0.05 (n=68)
  HE by degree bin:       [2-5]: HE=0.15 (n=123)  [5-7]: HE=0.18 (n=51)  [7-10]: HE=0.20 (n=52)  [10-25]: HE=0.08 (n=74)
  corr(rel_cost, ·): degree=-0.14  intra_degree=-0.08  community_len=-0.10  embeddedness=+0.37

## polb-slpa-seed_0 | polb/slpa τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.660  budget=8
  feasible   (intra≤8): SR=0.914  (n=70)
  infeasible (intra>8): SR=0.067  (n=30)
  SR by intra-degree bin: [2-5]: 0.93 (n=45)  [5-6]: 0.82 (n=11)  [6-9]: 0.70 (n=20)  [9-25]: 0.04 (n=24)
  corr(goal, ·): degree=-0.71  intra_degree=-0.70  community_len=-0.18  embeddedness=-0.05

## polblogs-louvain-seed_0 | polblogs/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.740  HE=0.395  mean rel-cost=0.551 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.24 (n=76)  [3-12]: HE=0.46 (n=77)  [12-35]: HE=0.50 (n=74)  [35-139]: HE=0.38 (n=73)
  HE by degree bin:       [1-4]: HE=0.25 (n=86)  [4-13]: HE=0.50 (n=67)  [13-36]: HE=0.49 (n=72)  [36-147]: HE=0.38 (n=75)
  corr(rel_cost, ·): degree=-0.20  intra_degree=-0.19  community_len=-0.58  embeddedness=-0.07

## polblogs-louvain-seed_0 | polblogs/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.807  budget=27
  feasible   (intra≤27): SR=0.860  (n=214)
  infeasible (intra>27): SR=0.674  (n=86)
  SR by intra-degree bin: [1-3]: 0.91 (n=77)  [3-12]: 0.85 (n=75)  [12-35]: 0.81 (n=75)  [35-139]: 0.64 (n=73)
  corr(goal, ·): degree=-0.39  intra_degree=-0.38  community_len=-0.06  embeddedness=+0.09

## polblogs-louvain-seed_0 | polblogs/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.860  HE=0.377  mean rel-cost=0.640 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-3]: HE=0.21 (n=77)  [3-12]: HE=0.46 (n=75)  [12-35]: HE=0.46 (n=75)  [35-139]: HE=0.38 (n=73)
  HE by degree bin:       [1-4]: HE=0.25 (n=86)  [4-13]: HE=0.44 (n=67)  [13-36]: HE=0.46 (n=72)  [36-147]: HE=0.39 (n=75)
  corr(rel_cost, ·): degree=-0.12  intra_degree=-0.11  community_len=-0.51  embeddedness=-0.03

## polblogs-louvain-seed_0 | polblogs/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.740  HE=0.384  mean rel-cost=0.539 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.21 (n=77)  [3-12]: HE=0.49 (n=76)  [12-35]: HE=0.49 (n=74)  [35-139]: HE=0.35 (n=73)
  HE by degree bin:       [1-4]: HE=0.24 (n=86)  [4-13]: HE=0.48 (n=67)  [13-36]: HE=0.50 (n=72)  [36-147]: HE=0.35 (n=75)
  corr(rel_cost, ·): degree=-0.22  intra_degree=-0.21  community_len=-0.53  embeddedness=-0.06

## polblogs-louvain-seed_0 | polblogs/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.730  HE=0.382  mean rel-cost=0.541 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.22 (n=77)  [3-12]: HE=0.46 (n=75)  [12-35]: HE=0.48 (n=75)  [35-139]: HE=0.36 (n=73)
  HE by degree bin:       [1-4]: HE=0.24 (n=86)  [4-13]: HE=0.48 (n=67)  [13-36]: HE=0.49 (n=72)  [36-147]: HE=0.35 (n=75)
  corr(rel_cost, ·): degree=-0.21  intra_degree=-0.20  community_len=-0.44  embeddedness=-0.00

## polblogs-louvain-seed_0 | polblogs/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.890  budget=27
  feasible   (intra≤27): SR=0.943  (n=70)
  infeasible (intra>27): SR=0.767  (n=30)
  SR by intra-degree bin: [1-3]: 0.85 (n=26)  [3-10]: 1.00 (n=24)  [10-38]: 1.00 (n=26)  [38-139]: 0.71 (n=24)
  corr(goal, ·): degree=-0.48  intra_degree=-0.48  community_len=+0.49  embeddedness=+0.29

## polblogs-louvain-seed_0_beta1.0 | polblogs/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.717  HE=0.384  mean rel-cost=0.477 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.25 (n=77)  [3-12]: HE=0.47 (n=75)  [12-35]: HE=0.45 (n=75)  [35-139]: HE=0.36 (n=73)
  HE by degree bin:       [1-4]: HE=0.27 (n=86)  [4-13]: HE=0.47 (n=67)  [13-36]: HE=0.46 (n=72)  [36-147]: HE=0.37 (n=75)
  corr(rel_cost, ·): degree=-0.34  intra_degree=-0.32  community_len=-0.31  embeddedness=+0.26

## polblogs-louvain-seed_0_beta1.0 | polblogs/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.793  budget=27
  feasible   (intra≤27): SR=0.850  (n=214)
  infeasible (intra>27): SR=0.651  (n=86)
  SR by intra-degree bin: [1-3]: 0.91 (n=77)  [3-12]: 0.80 (n=75)  [12-35]: 0.87 (n=75)  [35-139]: 0.59 (n=73)
  corr(goal, ·): degree=-0.40  intra_degree=-0.40  community_len=-0.11  embeddedness=+0.02

## polblogs-louvain-seed_0_beta1.0 | polblogs/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.863  HE=0.399  mean rel-cost=0.555 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-4]: HE=0.23 (n=75)  [4-12]: HE=0.44 (n=77)  [12-35]: HE=0.46 (n=74)  [35-139]: HE=0.47 (n=74)
  HE by degree bin:       [1-4]: HE=0.26 (n=86)  [4-13]: HE=0.42 (n=67)  [13-36]: HE=0.47 (n=72)  [36-147]: HE=0.47 (n=75)
  corr(rel_cost, ·): degree=-0.15  intra_degree=-0.12  community_len=-0.37  embeddedness=+0.34

## polblogs-louvain-seed_0_beta1.0 | polblogs/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.750  HE=0.401  mean rel-cost=0.495 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.25 (n=77)  [3-12]: HE=0.52 (n=76)  [12-35]: HE=0.49 (n=74)  [35-139]: HE=0.34 (n=73)
  HE by degree bin:       [1-4]: HE=0.26 (n=86)  [4-13]: HE=0.54 (n=67)  [13-36]: HE=0.49 (n=72)  [36-147]: HE=0.35 (n=75)
  corr(rel_cost, ·): degree=-0.33  intra_degree=-0.31  community_len=-0.35  embeddedness=+0.29

## polblogs-louvain-seed_0_beta1.0 | polblogs/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.747  HE=0.398  mean rel-cost=0.476 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.25 (n=77)  [3-12]: HE=0.53 (n=75)  [12-35]: HE=0.46 (n=75)  [35-139]: HE=0.35 (n=73)
  HE by degree bin:       [1-4]: HE=0.26 (n=86)  [4-13]: HE=0.56 (n=67)  [13-36]: HE=0.48 (n=72)  [36-147]: HE=0.34 (n=75)
  corr(rel_cost, ·): degree=-0.36  intra_degree=-0.33  community_len=-0.26  embeddedness=+0.34

## polblogs-louvain-seed_0_beta1.0 | polblogs/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.920  budget=27
  feasible   (intra≤27): SR=1.000  (n=70)
  infeasible (intra>27): SR=0.733  (n=30)
  SR by intra-degree bin: [1-4]: 1.00 (n=25)  [4-10]: 1.00 (n=26)  [10-38]: 1.00 (n=25)  [38-139]: 0.67 (n=24)
  corr(goal, ·): degree=-0.72  intra_degree=-0.73  community_len=+0.01  embeddedness=-0.10

## pow-greedy-seed_0 | pow/greedy τ=0.3 β=0.5 gc=log [node-hiding]

n=300  SR=0.130  budget=1
  feasible   (intra≤1): SR=0.179  (n=95)
  infeasible (intra>1): SR=0.107  (n=205)
  SR by intra-degree bin: [1-2]: 0.15 (n=195)  [2-3]: 0.16 (n=51)  [3-11]: 0.04 (n=54)
  corr(goal, ·): degree=-0.06  intra_degree=-0.14  community_len=+0.12  embeddedness=-0.44

## pow-greedy-seed_0 | pow/greedy τ=0.3 β=1.0 gc=log [node-hiding]

n=300  SR=0.950  budget=2
  feasible   (intra≤2): SR=0.974  (n=195)
  infeasible (intra>2): SR=0.905  (n=105)
  SR by intra-degree bin: [1-2]: 0.97 (n=195)  [2-3]: 0.98 (n=51)  [3-11]: 0.83 (n=54)
  corr(goal, ·): degree=-0.19  intra_degree=-0.21  community_len=+0.21  embeddedness=-0.05

## pow-greedy-seed_0 | pow/greedy τ=0.3 β=2.0 gc=log [node-hiding]

n=300  SR=0.953  budget=5
  feasible   (intra≤5): SR=0.964  (n=279)
  infeasible (intra>5): SR=0.810  (n=21)
  SR by intra-degree bin: [1-2]: 0.97 (n=195)  [2-3]: 0.98 (n=51)  [3-11]: 0.85 (n=54)
  corr(goal, ·): degree=-0.18  intra_degree=-0.20  community_len=+0.22  embeddedness=-0.05

## pow-greedy-seed_0 | pow/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.960  HE=0.189  mean rel-cost=1.112 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.05 (n=195)  [2-3]: HE=0.39 (n=51)  [3-11]: HE=0.52 (n=54)
  HE by degree bin:       [1-2]: HE=0.03 (n=189)  [2-3]: HE=0.38 (n=54)  [3-12]: HE=0.54 (n=57)
  corr(rel_cost, ·): degree=-0.39  intra_degree=-0.37  community_len=-0.20  embeddedness=+0.15

## pow-greedy-seed_0 | pow/greedy τ=0.5 β=0.5 gc=log [node-hiding]

n=300  SR=0.143  budget=1
  feasible   (intra≤1): SR=0.189  (n=95)
  infeasible (intra>1): SR=0.122  (n=205)
  SR by intra-degree bin: [1-2]: 0.16 (n=195)  [2-3]: 0.18 (n=51)  [3-11]: 0.04 (n=54)
  corr(goal, ·): degree=-0.07  intra_degree=-0.14  community_len=+0.10  embeddedness=-0.41

## pow-greedy-seed_0 | pow/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.957  budget=2
  feasible   (intra≤2): SR=0.979  (n=195)
  infeasible (intra>2): SR=0.914  (n=105)
  SR by intra-degree bin: [1-2]: 0.98 (n=195)  [2-3]: 0.98 (n=51)  [3-11]: 0.85 (n=54)
  corr(goal, ·): degree=-0.21  intra_degree=-0.23  community_len=+0.17  embeddedness=-0.05

## pow-greedy-seed_0 | pow/greedy τ=0.5 β=2.0 gc=log [node-hiding]

n=300  SR=0.963  budget=5
  feasible   (intra≤5): SR=0.975  (n=279)
  infeasible (intra>5): SR=0.810  (n=21)
  SR by intra-degree bin: [1-2]: 0.98 (n=195)  [2-3]: 0.98 (n=51)  [3-11]: 0.87 (n=54)
  corr(goal, ·): degree=-0.22  intra_degree=-0.23  community_len=+0.15  embeddedness=-0.04

## pow-greedy-seed_0 | pow/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.967  HE=0.196  mean rel-cost=1.080 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.05 (n=195)  [2-3]: HE=0.39 (n=51)  [3-11]: HE=0.53 (n=54)
  HE by degree bin:       [1-2]: HE=0.03 (n=189)  [2-3]: HE=0.39 (n=54)  [3-12]: HE=0.55 (n=57)
  corr(rel_cost, ·): degree=-0.43  intra_degree=-0.41  community_len=-0.15  embeddedness=+0.17

## pow-greedy-seed_0 | pow/greedy τ=0.8 β=0.5 gc=log [node-hiding]

n=300  SR=0.210  budget=1
  feasible   (intra≤1): SR=0.253  (n=95)
  infeasible (intra>1): SR=0.190  (n=205)
  SR by intra-degree bin: [1-2]: 0.23 (n=195)  [2-3]: 0.24 (n=51)  [3-11]: 0.13 (n=54)
  corr(goal, ·): degree=-0.06  intra_degree=-0.12  community_len=+0.11  embeddedness=-0.32

## pow-greedy-seed_0 | pow/greedy τ=0.8 β=1.0 gc=log [node-hiding]

n=300  SR=0.963  budget=2
  feasible   (intra≤2): SR=0.985  (n=195)
  infeasible (intra>2): SR=0.924  (n=105)
  SR by intra-degree bin: [1-2]: 0.98 (n=195)  [2-3]: 0.98 (n=51)  [3-11]: 0.87 (n=54)
  corr(goal, ·): degree=-0.22  intra_degree=-0.23  community_len=+0.13  embeddedness=-0.04

## pow-greedy-seed_0 | pow/greedy τ=0.8 β=2.0 gc=log [node-hiding]

n=300  SR=0.973  budget=5
  feasible   (intra≤5): SR=0.986  (n=279)
  infeasible (intra>5): SR=0.810  (n=21)
  SR by intra-degree bin: [1-2]: 0.99 (n=195)  [2-3]: 0.98 (n=51)  [3-11]: 0.89 (n=54)
  corr(goal, ·): degree=-0.26  intra_degree=-0.28  community_len=+0.14  embeddedness=-0.04

## pow-greedy-seed_0 | pow/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.215  mean rel-cost=1.066 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.07 (n=195)  [2-3]: HE=0.41 (n=51)  [3-11]: HE=0.57 (n=54)
  HE by degree bin:       [1-2]: HE=0.05 (n=189)  [2-3]: HE=0.41 (n=54)  [3-12]: HE=0.58 (n=57)
  corr(rel_cost, ·): degree=-0.57  intra_degree=-0.55  community_len=-0.15  embeddedness=+0.20

## pow-greedy-seed_1 | pow/greedy τ=0.3 β=0.5 gc=log [node-hiding]

n=300  SR=0.427  budget=1
  feasible   (intra≤1): SR=0.968  (n=95)
  infeasible (intra>1): SR=0.176  (n=205)
  SR by intra-degree bin: [1-2]: 0.62 (n=195)  [2-3]: 0.12 (n=51)  [3-11]: 0.04 (n=54)
  corr(goal, ·): degree=-0.54  intra_degree=-0.58  community_len=-0.07  embeddedness=-0.13

## pow-greedy-seed_1 | pow/greedy τ=0.3 β=1.0 gc=log [node-hiding]

n=300  SR=0.950  budget=2
  feasible   (intra≤2): SR=0.974  (n=195)
  infeasible (intra>2): SR=0.905  (n=105)
  SR by intra-degree bin: [1-2]: 0.97 (n=195)  [2-3]: 0.98 (n=51)  [3-11]: 0.83 (n=54)
  corr(goal, ·): degree=-0.21  intra_degree=-0.23  community_len=+0.22  embeddedness=-0.05

## pow-greedy-seed_1 | pow/greedy τ=0.3 β=2.0 gc=log [node-hiding]

n=300  SR=0.980  budget=5
  feasible   (intra≤5): SR=0.986  (n=279)
  infeasible (intra>5): SR=0.905  (n=21)
  SR by intra-degree bin: [1-2]: 0.99 (n=195)  [2-3]: 1.00 (n=51)  [3-11]: 0.93 (n=54)
  corr(goal, ·): degree=-0.18  intra_degree=-0.19  community_len=+0.12  embeddedness=-0.03

## pow-greedy-seed_1 | pow/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.987  HE=0.216  mean rel-cost=0.835 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.09 (n=195)  [2-3]: HE=0.38 (n=51)  [3-11]: HE=0.53 (n=54)
  HE by degree bin:       [1-2]: HE=0.07 (n=189)  [2-3]: HE=0.39 (n=54)  [3-12]: HE=0.54 (n=57)
  corr(rel_cost, ·): degree=-0.34  intra_degree=-0.31  community_len=-0.15  embeddedness=+0.18

## pow-greedy-seed_1 | pow/greedy τ=0.5 β=0.5 gc=log [node-hiding]

n=300  SR=0.453  budget=1
  feasible   (intra≤1): SR=0.979  (n=95)
  infeasible (intra>1): SR=0.210  (n=205)
  SR by intra-degree bin: [1-2]: 0.65 (n=195)  [2-3]: 0.14 (n=51)  [3-11]: 0.04 (n=54)
  corr(goal, ·): degree=-0.56  intra_degree=-0.59  community_len=-0.02  embeddedness=-0.11

## pow-greedy-seed_1 | pow/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.957  budget=2
  feasible   (intra≤2): SR=0.979  (n=195)
  infeasible (intra>2): SR=0.914  (n=105)
  SR by intra-degree bin: [1-2]: 0.98 (n=195)  [2-3]: 0.98 (n=51)  [3-11]: 0.85 (n=54)
  corr(goal, ·): degree=-0.23  intra_degree=-0.25  community_len=+0.18  embeddedness=-0.05

## pow-greedy-seed_1 | pow/greedy τ=0.5 β=2.0 gc=log [node-hiding]

n=300  SR=0.983  budget=5
  feasible   (intra≤5): SR=0.989  (n=279)
  infeasible (intra>5): SR=0.905  (n=21)
  SR by intra-degree bin: [1-2]: 0.99 (n=195)  [2-3]: 1.00 (n=51)  [3-11]: 0.94 (n=54)
  corr(goal, ·): degree=-0.17  intra_degree=-0.18  community_len=+0.09  embeddedness=-0.03

## pow-greedy-seed_1 | pow/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.990  HE=0.229  mean rel-cost=0.813 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.10 (n=195)  [2-3]: HE=0.39 (n=51)  [3-11]: HE=0.54 (n=54)
  HE by degree bin:       [1-2]: HE=0.08 (n=189)  [2-3]: HE=0.40 (n=54)  [3-12]: HE=0.55 (n=57)
  corr(rel_cost, ·): degree=-0.35  intra_degree=-0.32  community_len=-0.14  embeddedness=+0.18

## pow-greedy-seed_1 | pow/greedy τ=0.8 β=0.5 gc=log [node-hiding]

n=300  SR=0.507  budget=1
  feasible   (intra≤1): SR=0.979  (n=95)
  infeasible (intra>1): SR=0.288  (n=205)
  SR by intra-degree bin: [1-2]: 0.69 (n=195)  [2-3]: 0.20 (n=51)  [3-11]: 0.13 (n=54)
  corr(goal, ·): degree=-0.52  intra_degree=-0.55  community_len=+0.00  embeddedness=-0.09

## pow-greedy-seed_1 | pow/greedy τ=0.8 β=1.0 gc=log [node-hiding]

n=300  SR=0.963  budget=2
  feasible   (intra≤2): SR=0.985  (n=195)
  infeasible (intra>2): SR=0.924  (n=105)
  SR by intra-degree bin: [1-2]: 0.98 (n=195)  [2-3]: 0.98 (n=51)  [3-11]: 0.87 (n=54)
  corr(goal, ·): degree=-0.24  intra_degree=-0.26  community_len=+0.14  embeddedness=-0.04

## pow-greedy-seed_1 | pow/greedy τ=0.8 β=2.0 gc=log [node-hiding]

n=300  SR=0.987  budget=5
  feasible   (intra≤5): SR=0.993  (n=279)
  infeasible (intra>5): SR=0.905  (n=21)
  SR by intra-degree bin: [1-2]: 0.99 (n=195)  [2-3]: 1.00 (n=51)  [3-11]: 0.96 (n=54)
  corr(goal, ·): degree=-0.15  intra_degree=-0.16  community_len=+0.06  embeddedness=-0.03

## pow-greedy-seed_1 | pow/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.251  mean rel-cost=0.781 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.12 (n=195)  [2-3]: HE=0.41 (n=51)  [3-11]: HE=0.57 (n=54)
  HE by degree bin:       [1-2]: HE=0.11 (n=189)  [2-3]: HE=0.41 (n=54)  [3-12]: HE=0.58 (n=57)
  corr(rel_cost, ·): degree=-0.46  intra_degree=-0.43  community_len=-0.12  embeddedness=+0.20

## pow-greedy-seed_2 | pow/greedy τ=0.3 β=0.5 gc=log [node-hiding]

n=300  SR=0.457  budget=1
  feasible   (intra≤1): SR=1.000  (n=95)
  infeasible (intra>1): SR=0.205  (n=205)
  SR by intra-degree bin: [1-2]: 0.65 (n=195)  [2-3]: 0.18 (n=51)  [3-11]: 0.04 (n=54)
  corr(goal, ·): degree=-0.56  intra_degree=-0.59  community_len=-0.12  embeddedness=-0.11

## pow-greedy-seed_2 | pow/greedy τ=0.3 β=1.0 gc=log [node-hiding]

n=300  SR=0.943  budget=2
  feasible   (intra≤2): SR=1.000  (n=195)
  infeasible (intra>2): SR=0.838  (n=105)
  SR by intra-degree bin: [1-2]: 1.00 (n=195)  [2-3]: 0.86 (n=51)  [3-11]: 0.81 (n=54)
  corr(goal, ·): degree=-0.29  intra_degree=-0.31  community_len=+0.15  embeddedness=-0.05

## pow-greedy-seed_2 | pow/greedy τ=0.3 β=2.0 gc=log [node-hiding]

n=300  SR=0.987  budget=5
  feasible   (intra≤5): SR=0.993  (n=279)
  infeasible (intra>5): SR=0.905  (n=21)
  SR by intra-degree bin: [1-2]: 1.00 (n=195)  [2-3]: 1.00 (n=51)  [3-11]: 0.93 (n=54)
  corr(goal, ·): degree=-0.25  intra_degree=-0.27  community_len=+0.14  embeddedness=-0.03

## pow-greedy-seed_2 | pow/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.993  HE=0.217  mean rel-cost=0.781 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.09 (n=195)  [2-3]: HE=0.36 (n=51)  [3-11]: HE=0.53 (n=54)
  HE by degree bin:       [1-2]: HE=0.08 (n=189)  [2-3]: HE=0.37 (n=54)  [3-12]: HE=0.54 (n=57)
  corr(rel_cost, ·): degree=-0.60  intra_degree=-0.56  community_len=-0.12  embeddedness=+0.31

## pow-greedy-seed_2 | pow/greedy τ=0.5 β=0.5 gc=log [node-hiding]

n=300  SR=0.483  budget=1
  feasible   (intra≤1): SR=1.000  (n=95)
  infeasible (intra>1): SR=0.244  (n=205)
  SR by intra-degree bin: [1-2]: 0.68 (n=195)  [2-3]: 0.22 (n=51)  [3-11]: 0.04 (n=54)
  corr(goal, ·): degree=-0.57  intra_degree=-0.59  community_len=-0.05  embeddedness=-0.10

## pow-greedy-seed_2 | pow/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.950  budget=2
  feasible   (intra≤2): SR=1.000  (n=195)
  infeasible (intra>2): SR=0.857  (n=105)
  SR by intra-degree bin: [1-2]: 1.00 (n=195)  [2-3]: 0.88 (n=51)  [3-11]: 0.83 (n=54)
  corr(goal, ·): degree=-0.29  intra_degree=-0.31  community_len=+0.14  embeddedness=-0.05

## pow-greedy-seed_2 | pow/greedy τ=0.5 β=2.0 gc=log [node-hiding]

n=300  SR=0.990  budget=5
  feasible   (intra≤5): SR=0.996  (n=279)
  infeasible (intra>5): SR=0.905  (n=21)
  SR by intra-degree bin: [1-2]: 1.00 (n=195)  [2-3]: 1.00 (n=51)  [3-11]: 0.94 (n=54)
  corr(goal, ·): degree=-0.26  intra_degree=-0.27  community_len=+0.11  embeddedness=-0.02

## pow-greedy-seed_2 | pow/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.997  HE=0.232  mean rel-cost=0.767 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.11 (n=195)  [2-3]: HE=0.38 (n=51)  [3-11]: HE=0.54 (n=54)
  HE by degree bin:       [1-2]: HE=0.09 (n=189)  [2-3]: HE=0.39 (n=54)  [3-12]: HE=0.55 (n=57)
  corr(rel_cost, ·): degree=-0.64  intra_degree=-0.60  community_len=-0.14  embeddedness=+0.31

## pow-greedy-seed_2 | pow/greedy τ=0.8 β=0.5 gc=log [node-hiding]

n=300  SR=0.543  budget=1
  feasible   (intra≤1): SR=1.000  (n=95)
  infeasible (intra>1): SR=0.332  (n=205)
  SR by intra-degree bin: [1-2]: 0.72 (n=195)  [2-3]: 0.29 (n=51)  [3-11]: 0.13 (n=54)
  corr(goal, ·): degree=-0.54  intra_degree=-0.56  community_len=-0.01  embeddedness=-0.07

## pow-greedy-seed_2 | pow/greedy τ=0.8 β=1.0 gc=log [node-hiding]

n=300  SR=0.960  budget=2
  feasible   (intra≤2): SR=1.000  (n=195)
  infeasible (intra>2): SR=0.886  (n=105)
  SR by intra-degree bin: [1-2]: 1.00 (n=195)  [2-3]: 0.90 (n=51)  [3-11]: 0.87 (n=54)
  corr(goal, ·): degree=-0.27  intra_degree=-0.29  community_len=+0.10  embeddedness=-0.05

## pow-greedy-seed_2 | pow/greedy τ=0.8 β=2.0 gc=log [node-hiding]

n=300  SR=0.993  budget=5
  feasible   (intra≤5): SR=1.000  (n=279)
  infeasible (intra>5): SR=0.905  (n=21)
  SR by intra-degree bin: [1-2]: 1.00 (n=195)  [2-3]: 1.00 (n=51)  [3-11]: 0.96 (n=54)
  corr(goal, ·): degree=-0.26  intra_degree=-0.27  community_len=+0.07  embeddedness=-0.02

## pow-greedy-seed_2 | pow/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.259  mean rel-cost=0.741 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.13 (n=195)  [2-3]: HE=0.41 (n=51)  [3-11]: HE=0.57 (n=54)
  HE by degree bin:       [1-2]: HE=0.12 (n=189)  [2-3]: HE=0.42 (n=54)  [3-12]: HE=0.58 (n=57)
  corr(rel_cost, ·): degree=-0.67  intra_degree=-0.64  community_len=-0.14  embeddedness=+0.29

## vote-greedy-seed_0 | ca-grqc/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.820  HE=0.179  mean rel-cost=0.782 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.15 (n=62)  [2-3]: HE=0.13 (n=22)  [3-6]: HE=0.23 (n=28)  [6-61]: HE=0.22 (n=38)
  HE by degree bin:       [1-2]: HE=0.07 (n=53)  [2-3]: HE=0.21 (n=25)  [3-7]: HE=0.31 (n=34)  [7-62]: HE=0.20 (n=38)
  corr(rel_cost, ·): degree=-0.07  intra_degree=-0.02  community_len=-0.04  embeddedness=+0.52

## vote-greedy-seed_0 | celegans/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.617  HE=0.321  mean rel-cost=0.483 (over successes)
  HE by intra-degree bin: [1-5]: HE=0.40 (n=92)  [5-8]: HE=0.35 (n=83)  [8-12]: HE=0.25 (n=54)  [12-45]: HE=0.24 (n=71)
  HE by degree bin:       [1-8]: HE=0.32 (n=84)  [8-12]: HE=0.31 (n=78)  [12-17]: HE=0.27 (n=67)  [17-134]: HE=0.38 (n=71)
  corr(rel_cost, ·): degree=-0.39  intra_degree=-0.15  community_len=+0.15  embeddedness=+0.76

## vote-greedy-seed_0 | email/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.560  HE=0.221  mean rel-cost=0.605 (over successes)
  HE by intra-degree bin: [1-5]: HE=0.21 (n=38)  [5-18]: HE=0.25 (n=37)  [18-25]: HE=0.31 (n=38)  [25-58]: HE=0.12 (n=37)
  HE by degree bin:       [1-8]: HE=0.13 (n=39)  [8-25]: HE=0.32 (n=36)  [25-43]: HE=0.25 (n=41)  [43-175]: HE=0.19 (n=34)
  corr(rel_cost, ·): degree=-0.50  intra_degree=-0.32  community_len=-0.32  embeddedness=+0.80

## vote-greedy-seed_0 | fb-75/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=100  SR=0.760  budget=68
  feasible   (intra≤68): SR=0.985  (n=65)
  infeasible (intra>68): SR=0.343  (n=35)
  SR by intra-degree bin: [1-15]: 1.00 (n=26)  [15-40]: 0.96 (n=24)  [40-87]: 0.84 (n=25)  [87-271]: 0.24 (n=25)
  corr(goal, ·): degree=-0.64  intra_degree=-0.75  community_len=-0.12  embeddedness=-0.31

## vote-greedy-seed_0 | fb-75/greedy τ=0.5 β=None gc=1 [node-hiding]

n=100  coverage=1.000  HE=0.412  mean rel-cost=0.588 (over successes)
  HE by intra-degree bin: [1-15]: HE=0.41 (n=26)  [15-40]: HE=0.41 (n=24)  [40-87]: HE=0.43 (n=25)  [87-271]: HE=0.39 (n=25)
  HE by degree bin:       [1-20]: HE=0.38 (n=25)  [20-54]: HE=0.39 (n=25)  [54-104]: HE=0.45 (n=25)  [104-421]: HE=0.44 (n=25)
  corr(rel_cost, ·): degree=-0.17  intra_degree=+0.02  community_len=-0.29  embeddedness=+0.92

## vote-greedy-seed_0 | fb-75/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=15  SR=0.667  budget=68
  feasible   (intra≤68): SR=0.692  (n=13)
  infeasible (intra>68): SR=0.500  (n=2)
  SR by intra-degree bin: [1-8]: 1.00 (n=4)  [8-19]: 0.75 (n=4)  [19-60]: 0.00 (n=3)  [60-102]: 0.75 (n=4)
  corr(goal, ·): degree=-0.05  intra_degree=-0.27  community_len=+0.27  embeddedness=-0.07

## vote-greedy-seed_0 | fb-75/louvain τ=0.5 β=1.0 gc=1 [node-hiding]

n=100  SR=0.520  budget=68
  feasible   (intra≤68): SR=0.595  (n=79)
  infeasible (intra>68): SR=0.238  (n=21)
  SR by intra-degree bin: [1-14]: 0.76 (n=25)  [14-30]: 0.48 (n=27)  [30-64]: 0.62 (n=24)  [64-242]: 0.21 (n=24)
  corr(goal, ·): degree=-0.19  intra_degree=-0.26  community_len=-0.05  embeddedness=+0.11

## vote-greedy-seed_0 | fb-75/louvain τ=0.5 β=None gc=1 [node-hiding]

n=100  coverage=0.510  HE=0.350  mean rel-cost=0.314 (over successes)
  HE by intra-degree bin: [1-12]: HE=0.29 (n=26)  [12-30]: HE=0.31 (n=24)  [30-71]: HE=0.41 (n=25)  [71-242]: HE=0.40 (n=25)
  HE by degree bin:       [1-20]: HE=0.28 (n=25)  [20-54]: HE=0.25 (n=25)  [54-104]: HE=0.44 (n=25)  [104-421]: HE=0.44 (n=25)
  corr(rel_cost, ·): degree=-0.36  intra_degree=-0.18  community_len=+0.19  embeddedness=+0.67

## vote-greedy-seed_0 | football/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.767  HE=0.292  mean rel-cost=0.632 (over successes)
  HE by intra-degree bin: [3-7]: HE=0.40 (n=87)  [7-8]: HE=0.26 (n=175)  [8-9]: HE=0.18 (n=38)
  HE by degree bin:       [7-10]: HE=0.30 (n=95)  [10-11]: HE=0.28 (n=180)  [11-12]: HE=0.31 (n=25)
  corr(rel_cost, ·): degree=+0.31  intra_degree=+0.63  community_len=-0.03  embeddedness=+0.58

## vote-greedy-seed_0 | kar/greedy τ=0.3 β=0.5 gc=log [node-hiding]

n=300  SR=0.520  budget=2
  feasible   (intra≤2): SR=1.000  (n=118)
  infeasible (intra>2): SR=0.209  (n=182)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 0.20 (n=88)  [3-4]: 0.00 (n=32)  [4-14]: 0.32 (n=62)
  corr(goal, ·): degree=-0.22  intra_degree=-0.47  community_len=+0.05  embeddedness=-0.43

## vote-greedy-seed_0 | kar/greedy τ=0.3 β=1.0 gc=log [node-hiding]

n=300  SR=0.920  budget=4
  feasible   (intra≤4): SR=1.000  (n=238)
  infeasible (intra>4): SR=0.613  (n=62)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 1.00 (n=32)  [4-14]: 0.61 (n=62)
  corr(goal, ·): degree=-0.56  intra_degree=-0.77  community_len=-0.34  embeddedness=-0.15

## vote-greedy-seed_0 | kar/greedy τ=0.3 β=2.0 gc=log [node-hiding]

n=300  SR=0.950  budget=9
  feasible   (intra≤9): SR=1.000  (n=283)
  infeasible (intra>9): SR=0.118  (n=17)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 1.00 (n=32)  [4-14]: 0.76 (n=62)
  corr(goal, ·): degree=-0.62  intra_degree=-0.80  community_len=-0.27  embeddedness=-0.08

## vote-greedy-seed_0 | kar/greedy τ=0.5 β=0.5 gc=log [node-hiding]

n=300  SR=0.660  budget=2
  feasible   (intra≤2): SR=1.000  (n=118)
  infeasible (intra>2): SR=0.440  (n=182)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 0.55 (n=88)  [3-4]: 0.00 (n=32)  [4-14]: 0.52 (n=62)
  corr(goal, ·): degree=-0.26  intra_degree=-0.47  community_len=+0.28  embeddedness=-0.34

## vote-greedy-seed_0 | kar/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.943  budget=4
  feasible   (intra≤4): SR=1.000  (n=238)
  infeasible (intra>4): SR=0.726  (n=62)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 1.00 (n=32)  [4-14]: 0.73 (n=62)
  corr(goal, ·): degree=-0.65  intra_degree=-0.84  community_len=-0.28  embeddedness=-0.09

## vote-greedy-seed_0 | kar/greedy τ=0.5 β=2.0 gc=log [node-hiding]

n=300  SR=0.950  budget=9
  feasible   (intra≤9): SR=1.000  (n=283)
  infeasible (intra>9): SR=0.118  (n=17)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 1.00 (n=32)  [4-14]: 0.76 (n=62)
  corr(goal, ·): degree=-0.62  intra_degree=-0.80  community_len=-0.27  embeddedness=-0.08

## vote-greedy-seed_0 | kar/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.360  mean rel-cost=0.640 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.27 (n=118)  [2-3]: HE=0.39 (n=88)  [3-4]: HE=0.19 (n=32)  [4-14]: HE=0.59 (n=62)
  HE by degree bin:       [1-2]: HE=0.20 (n=101)  [2-3]: HE=0.36 (n=58)  [3-5]: HE=0.41 (n=86)  [5-17]: HE=0.59 (n=55)
  corr(rel_cost, ·): degree=-0.38  intra_degree=-0.11  community_len=+0.07  embeddedness=+0.70

## vote-greedy-seed_0 | kar/greedy τ=0.8 β=0.5 gc=log [node-hiding]

n=300  SR=0.897  budget=2
  feasible   (intra≤2): SR=1.000  (n=118)
  infeasible (intra>2): SR=0.830  (n=182)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 0.75 (n=32)  [4-14]: 0.63 (n=62)
  corr(goal, ·): degree=-0.27  intra_degree=-0.43  community_len=-0.12  embeddedness=-0.16

## vote-greedy-seed_0 | kar/greedy τ=0.8 β=1.0 gc=log [node-hiding]

n=300  SR=1.000  budget=4
  feasible   (intra≤4): SR=1.000  (n=238)
  infeasible (intra>4): SR=1.000  (n=62)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 1.00 (n=32)  [4-14]: 1.00 (n=62)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## vote-greedy-seed_0 | kar/greedy τ=0.8 β=2.0 gc=log [node-hiding]

n=300  SR=1.000  budget=9
  feasible   (intra≤9): SR=1.000  (n=283)
  infeasible (intra>9): SR=1.000  (n=17)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 1.00 (n=32)  [4-14]: 1.00 (n=62)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## vote-greedy-seed_0 | lfr-mu0.1/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.211  mean rel-cost=0.789 (over successes)
  HE by intra-degree bin: [2-5]: HE=0.29 (n=41)  [5-7]: HE=0.19 (n=46)  [7-10]: HE=0.17 (n=34)  [10-45]: HE=0.18 (n=29)
  HE by degree bin:       [3-7]: HE=0.21 (n=60)  [7-8]: HE=0.21 (n=20)  [8-12]: HE=0.23 (n=32)  [12-51]: HE=0.20 (n=38)
  corr(rel_cost, ·): degree=-0.01  intra_degree=+0.16  community_len=+0.09  embeddedness=+0.88

## vote-greedy-seed_0 | lfr-mu0.2/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.544  mean rel-cost=0.456 (over successes)
  HE by intra-degree bin: [2-5]: HE=0.66 (n=56)  [5-6]: HE=0.47 (n=30)  [6-8]: HE=0.43 (n=34)  [8-35]: HE=0.54 (n=30)
  HE by degree bin:       [4-7]: HE=0.56 (n=56)  [7-8]: HE=0.51 (n=21)  [8-11]: HE=0.51 (n=44)  [11-50]: HE=0.59 (n=29)
  corr(rel_cost, ·): degree=-0.06  intra_degree=+0.11  community_len=-0.24  embeddedness=+0.47

## vote-greedy-seed_0 | lfr-mu0.3/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.647  mean rel-cost=0.353 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.73 (n=46)  [4-6]: HE=0.62 (n=44)  [6-8]: HE=0.54 (n=32)  [8-38]: HE=0.68 (n=28)
  HE by degree bin:       [3-7]: HE=0.64 (n=49)  [7-9]: HE=0.60 (n=41)  [9-11]: HE=0.69 (n=27)  [11-52]: HE=0.68 (n=33)
  corr(rel_cost, ·): degree=-0.12  intra_degree=+0.06  community_len=+0.22  embeddedness=+0.52

## vote-greedy-seed_0 | lfr-mu0.4/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.821  mean rel-cost=0.179 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.83 (n=50)  [3-5]: HE=0.80 (n=42)  [5-6]: HE=0.83 (n=25)  [6-25]: HE=0.83 (n=33)
  HE by degree bin:       [4-7]: HE=0.77 (n=43)  [7-9]: HE=0.82 (n=40)  [9-12]: HE=0.83 (n=37)  [12-52]: HE=0.88 (n=30)
  corr(rel_cost, ·): degree=-0.21  intra_degree=+0.01  community_len=+0.12  embeddedness=+0.45

## vote-greedy-seed_0 | lfr-mu0.5/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.839  mean rel-cost=0.161 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.82 (n=50)  [3-4]: HE=0.87 (n=32)  [4-6]: HE=0.82 (n=40)  [6-17]: HE=0.87 (n=28)
  HE by degree bin:       [4-7]: HE=0.78 (n=48)  [7-9]: HE=0.85 (n=46)  [9-11]: HE=0.85 (n=21)  [11-51]: HE=0.90 (n=35)
  corr(rel_cost, ·): degree=-0.38  intra_degree=-0.14  community_len=+0.15  embeddedness=+0.44

## vote-greedy-seed_0 | lfr-mu0.6/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.854  mean rel-cost=0.146 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.83 (n=63)  [3-4]: HE=0.89 (n=36)  [4-5]: HE=0.80 (n=18)  [5-26]: HE=0.90 (n=33)
  HE by degree bin:       [4-7]: HE=0.80 (n=56)  [7-8]: HE=0.83 (n=21)  [8-11]: HE=0.89 (n=38)  [11-49]: HE=0.92 (n=35)
  corr(rel_cost, ·): degree=-0.47  intra_degree=-0.23  community_len=+0.29  embeddedness=+0.47

## vote-greedy-seed_0 | lfr-mu0.7/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.856  mean rel-cost=0.144 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.84 (n=52)  [3-4]: HE=0.86 (n=27)  [4-5]: HE=0.83 (n=34)  [5-19]: HE=0.90 (n=37)
  HE by degree bin:       [4-7]: HE=0.80 (n=52)  [7-8]: HE=0.86 (n=27)  [8-11]: HE=0.88 (n=40)  [11-51]: HE=0.91 (n=31)
  corr(rel_cost, ·): degree=-0.46  intra_degree=-0.28  community_len=-0.00  embeddedness=+0.31

## vote-greedy-seed_0 | lfr-n100/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.592  mean rel-cost=0.408 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.68 (n=53)  [4-5]: HE=0.61 (n=34)  [5-6]: HE=0.62 (n=27)  [6-24]: HE=0.43 (n=36)
  HE by degree bin:       [4-6]: HE=0.63 (n=44)  [6-8]: HE=0.55 (n=38)  [8-10]: HE=0.61 (n=39)  [10-33]: HE=0.57 (n=29)
  corr(rel_cost, ·): degree=+0.07  intra_degree=+0.38  community_len=+0.20  embeddedness=+0.60

## vote-greedy-seed_0 | lfr-n1000/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.785  mean rel-cost=0.215 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.76 (n=61)  [4-5]: HE=0.79 (n=21)  [5-7]: HE=0.75 (n=37)  [7-25]: HE=0.87 (n=31)
  HE by degree bin:       [4-6]: HE=0.70 (n=39)  [6-8]: HE=0.75 (n=37)  [8-11]: HE=0.82 (n=41)  [11-31]: HE=0.88 (n=33)
  corr(rel_cost, ·): degree=-0.34  intra_degree=-0.20  community_len=+0.33  embeddedness=+0.32

## vote-greedy-seed_0 | lfr-n2000/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.798  mean rel-cost=0.202 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.79 (n=55)  [4-5]: HE=0.73 (n=21)  [5-8]: HE=0.78 (n=43)  [8-38]: HE=0.88 (n=31)
  HE by degree bin:       [4-7]: HE=0.73 (n=56)  [7-9]: HE=0.76 (n=25)  [9-14]: HE=0.86 (n=38)  [14-48]: HE=0.87 (n=31)
  corr(rel_cost, ·): degree=-0.34  intra_degree=-0.20  community_len=+0.05  embeddedness=+0.29

## vote-greedy-seed_0 | lfr-n250/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.560  mean rel-cost=0.440 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.73 (n=45)  [3-5]: HE=0.50 (n=54)  [5-6]: HE=0.58 (n=16)  [6-30]: HE=0.42 (n=35)
  HE by degree bin:       [4-6]: HE=0.56 (n=47)  [6-8]: HE=0.56 (n=39)  [8-10]: HE=0.58 (n=32)  [10-47]: HE=0.55 (n=32)
  corr(rel_cost, ·): degree=-0.00  intra_degree=+0.26  community_len=+0.16  embeddedness=+0.64

## vote-greedy-seed_0 | lfr-n500/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.647  mean rel-cost=0.353 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.73 (n=46)  [4-6]: HE=0.62 (n=44)  [6-8]: HE=0.54 (n=32)  [8-38]: HE=0.68 (n=28)
  HE by degree bin:       [3-7]: HE=0.64 (n=49)  [7-9]: HE=0.60 (n=41)  [9-11]: HE=0.69 (n=27)  [11-52]: HE=0.68 (n=33)
  corr(rel_cost, ·): degree=-0.12  intra_degree=+0.06  community_len=+0.22  embeddedness=+0.52

## vote-greedy-seed_0 | p2p/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.551  mean rel-cost=0.449 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.34 (n=91)  [2-5]: HE=0.88 (n=31)  [5-14]: HE=0.87 (n=28)
  HE by degree bin:       [1-3]: HE=0.25 (n=76)  [3-11]: HE=0.82 (n=41)  [11-25]: HE=0.91 (n=33)
  corr(rel_cost, ·): degree=-0.76  intra_degree=-0.61  community_len=-0.08  embeddedness=+0.82

## vote-greedy-seed_0 | polb/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.807  HE=0.213  mean rel-cost=0.736 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.30 (n=88)  [4-6]: HE=0.15 (n=81)  [6-10]: HE=0.24 (n=64)  [10-25]: HE=0.16 (n=67)
  HE by degree bin:       [2-5]: HE=0.21 (n=123)  [5-7]: HE=0.21 (n=51)  [7-10]: HE=0.28 (n=52)  [10-25]: HE=0.17 (n=74)
  corr(rel_cost, ·): degree=-0.05  intra_degree=+0.04  community_len=+0.03  embeddedness=+0.45

## vote-greedy-seed_0 | polblogs/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.840  HE=0.100  mean rel-cost=0.881 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.12 (n=42)  [4-13]: HE=0.12 (n=37)  [13-38]: HE=0.08 (n=34)  [38-139]: HE=0.08 (n=37)
  HE by degree bin:       [1-4]: HE=0.09 (n=39)  [4-14]: HE=0.12 (n=44)  [14-40]: HE=0.09 (n=29)  [40-147]: HE=0.10 (n=38)
  corr(rel_cost, ·): degree=-0.01  intra_degree=+0.07  community_len=+0.37  embeddedness=+0.82

## vote-greedy-seed_0 | pow/greedy τ=0.3 β=0.5 gc=log [node-hiding]

n=300  SR=0.470  budget=1
  feasible   (intra≤1): SR=0.989  (n=95)
  infeasible (intra>1): SR=0.229  (n=205)
  SR by intra-degree bin: [1-2]: 0.64 (n=195)  [2-3]: 0.24 (n=51)  [3-11]: 0.07 (n=54)
  corr(goal, ·): degree=-0.53  intra_degree=-0.56  community_len=-0.12  embeddedness=-0.12

## vote-greedy-seed_0 | pow/greedy τ=0.3 β=1.0 gc=log [node-hiding]

n=300  SR=0.757  budget=2
  feasible   (intra≤2): SR=0.995  (n=195)
  infeasible (intra>2): SR=0.314  (n=105)
  SR by intra-degree bin: [1-2]: 0.99 (n=195)  [2-3]: 0.45 (n=51)  [3-11]: 0.19 (n=54)
  corr(goal, ·): degree=-0.66  intra_degree=-0.68  community_len=-0.02  embeddedness=-0.04

## vote-greedy-seed_0 | pow/greedy τ=0.3 β=2.0 gc=log [node-hiding]

n=300  SR=0.973  budget=5
  feasible   (intra≤5): SR=0.993  (n=279)
  infeasible (intra>5): SR=0.714  (n=21)
  SR by intra-degree bin: [1-2]: 1.00 (n=195)  [2-3]: 0.96 (n=51)  [3-11]: 0.89 (n=54)
  corr(goal, ·): degree=-0.36  intra_degree=-0.38  community_len=+0.01  embeddedness=-0.04

## vote-greedy-seed_0 | pow/greedy τ=0.5 β=0.5 gc=log [node-hiding]

n=300  SR=0.513  budget=1
  feasible   (intra≤1): SR=0.989  (n=95)
  infeasible (intra>1): SR=0.293  (n=205)
  SR by intra-degree bin: [1-2]: 0.68 (n=195)  [2-3]: 0.27 (n=51)  [3-11]: 0.15 (n=54)
  corr(goal, ·): degree=-0.49  intra_degree=-0.51  community_len=-0.05  embeddedness=-0.10

## vote-greedy-seed_0 | pow/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.777  budget=2
  feasible   (intra≤2): SR=0.995  (n=195)
  infeasible (intra>2): SR=0.371  (n=105)
  SR by intra-degree bin: [1-2]: 0.99 (n=195)  [2-3]: 0.47 (n=51)  [3-11]: 0.28 (n=54)
  corr(goal, ·): degree=-0.61  intra_degree=-0.63  community_len=-0.03  embeddedness=-0.03

## vote-greedy-seed_0 | pow/greedy τ=0.5 β=2.0 gc=log [node-hiding]

n=300  SR=0.980  budget=5
  feasible   (intra≤5): SR=0.993  (n=279)
  infeasible (intra>5): SR=0.810  (n=21)
  SR by intra-degree bin: [1-2]: 1.00 (n=195)  [2-3]: 0.96 (n=51)  [3-11]: 0.93 (n=54)
  corr(goal, ·): degree=-0.30  intra_degree=-0.32  community_len=+0.02  embeddedness=-0.03

## vote-greedy-seed_0 | pow/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.176  mean rel-cost=0.833 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.11 (n=195)  [2-3]: HE=0.26 (n=51)  [3-11]: HE=0.33 (n=54)
  HE by degree bin:       [1-2]: HE=0.09 (n=189)  [2-3]: HE=0.29 (n=54)  [3-12]: HE=0.34 (n=57)
  corr(rel_cost, ·): degree=-0.43  intra_degree=-0.37  community_len=-0.06  embeddedness=+0.34

## vote-greedy-seed_0 | pow/greedy τ=0.8 β=0.5 gc=log [node-hiding]

n=300  SR=0.577  budget=1
  feasible   (intra≤1): SR=0.989  (n=95)
  infeasible (intra>1): SR=0.385  (n=205)
  SR by intra-degree bin: [1-2]: 0.72 (n=195)  [2-3]: 0.37 (n=51)  [3-11]: 0.24 (n=54)
  corr(goal, ·): degree=-0.45  intra_degree=-0.48  community_len=+0.03  embeddedness=-0.11

## vote-greedy-seed_0 | pow/greedy τ=0.8 β=1.0 gc=log [node-hiding]

n=300  SR=0.810  budget=2
  feasible   (intra≤2): SR=0.995  (n=195)
  infeasible (intra>2): SR=0.467  (n=105)
  SR by intra-degree bin: [1-2]: 0.99 (n=195)  [2-3]: 0.53 (n=51)  [3-11]: 0.41 (n=54)
  corr(goal, ·): degree=-0.55  intra_degree=-0.57  community_len=+0.06  embeddedness=-0.01

## vote-greedy-seed_0 | pow/greedy τ=0.8 β=2.0 gc=log [node-hiding]

n=300  SR=0.987  budget=5
  feasible   (intra≤5): SR=0.996  (n=279)
  infeasible (intra>5): SR=0.857  (n=21)
  SR by intra-degree bin: [1-2]: 1.00 (n=195)  [2-3]: 0.98 (n=51)  [3-11]: 0.94 (n=54)
  corr(goal, ·): degree=-0.27  intra_degree=-0.28  community_len=+0.04  embeddedness=-0.03

## vote-greedy-seed_0 | vote/greedy τ=0.3 β=0.5 gc=log [node-hiding]

n=300  SR=0.720  budget=3
  feasible   (intra≤3): SR=1.000  (n=170)
  infeasible (intra>3): SR=0.354  (n=130)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.54 (n=63)  [7-36]: 0.18 (n=67)
  corr(goal, ·): degree=-0.57  intra_degree=-0.65  community_len=-0.20  embeddedness=-0.11

## vote-greedy-seed_0 | vote/greedy τ=0.3 β=1.0 gc=log [node-hiding]

n=300  SR=0.807  budget=6
  feasible   (intra≤6): SR=0.977  (n=222)
  infeasible (intra>6): SR=0.321  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.84 (n=63)  [7-36]: 0.28 (n=67)
  corr(goal, ·): degree=-0.60  intra_degree=-0.67  community_len=-0.15  embeddedness=-0.09

## vote-greedy-seed_0 | vote/greedy τ=0.3 β=2.0 gc=log [node-hiding]

n=300  SR=0.940  budget=13
  feasible   (intra≤13): SR=0.985  (n=266)
  infeasible (intra>13): SR=0.588  (n=34)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.97 (n=63)  [7-36]: 0.76 (n=67)
  corr(goal, ·): degree=-0.41  intra_degree=-0.50  community_len=-0.11  embeddedness=-0.08

## vote-greedy-seed_0 | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.997  HE=0.315  mean rel-cost=0.687 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.20 (n=136)  [2-3]: HE=0.37 (n=34)  [3-7]: HE=0.42 (n=63)  [7-36]: HE=0.42 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.43 (n=65)  [4-9]: HE=0.41 (n=63)  [9-49]: HE=0.47 (n=63)
  corr(rel_cost, ·): degree=-0.36  intra_degree=-0.25  community_len=+0.09  embeddedness=+0.58

## vote-greedy-seed_0 | vote/greedy τ=0.5 β=0.5 gc=log [node-hiding]

n=300  SR=0.757  budget=3
  feasible   (intra≤3): SR=1.000  (n=170)
  infeasible (intra>3): SR=0.438  (n=130)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.63 (n=63)  [7-36]: 0.25 (n=67)
  corr(goal, ·): degree=-0.49  intra_degree=-0.61  community_len=-0.25  embeddedness=-0.20

## vote-greedy-seed_0 | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.850  budget=6
  feasible   (intra≤6): SR=0.986  (n=222)
  infeasible (intra>6): SR=0.462  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.89 (n=63)  [7-36]: 0.43 (n=67)
  corr(goal, ·): degree=-0.47  intra_degree=-0.59  community_len=-0.15  embeddedness=-0.17

## vote-greedy-seed_0 | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.767  budget=6
  feasible   (intra≤6): SR=0.887  (n=222)
  infeasible (intra>6): SR=0.423  (n=78)
  SR by intra-degree bin: [1-2]: 0.85 (n=136)  [2-3]: 0.94 (n=34)  [3-7]: 0.89 (n=63)  [7-36]: 0.39 (n=67)
  corr(goal, ·): degree=-0.36  intra_degree=-0.44  community_len=+0.07  embeddedness=-0.05

## vote-greedy-seed_0 | vote/greedy τ=0.5 β=2.0 gc=log [node-hiding]

n=300  SR=0.950  budget=13
  feasible   (intra≤13): SR=0.996  (n=266)
  infeasible (intra>13): SR=0.588  (n=34)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 1.00 (n=63)  [7-36]: 0.78 (n=67)
  corr(goal, ·): degree=-0.43  intra_degree=-0.54  community_len=-0.10  embeddedness=-0.12

## vote-greedy-seed_0 | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=1.000  HE=0.312  mean rel-cost=0.744 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.39 (n=34)  [3-7]: HE=0.44 (n=63)  [7-36]: HE=0.36 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.41 (n=65)  [4-9]: HE=0.45 (n=63)  [9-49]: HE=0.42 (n=63)
  corr(rel_cost, ·): degree=-0.20  intra_degree=-0.06  community_len=+0.16  embeddedness=+0.62

## vote-greedy-seed_0 | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.345  mean rel-cost=0.656 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.39 (n=34)  [3-7]: HE=0.49 (n=63)  [7-36]: HE=0.46 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.43 (n=65)  [4-9]: HE=0.49 (n=63)  [9-49]: HE=0.52 (n=63)
  corr(rel_cost, ·): degree=-0.41  intra_degree=-0.28  community_len=+0.11  embeddedness=+0.66

## vote-greedy-seed_0 | vote/greedy τ=0.8 β=0.5 gc=log [node-hiding]

n=300  SR=0.863  budget=3
  feasible   (intra≤3): SR=1.000  (n=170)
  infeasible (intra>3): SR=0.685  (n=130)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.84 (n=63)  [7-36]: 0.54 (n=67)
  corr(goal, ·): degree=-0.42  intra_degree=-0.50  community_len=-0.06  embeddedness=-0.10

## vote-greedy-seed_0 | vote/greedy τ=0.8 β=1.0 gc=log [node-hiding]

n=300  SR=0.920  budget=6
  feasible   (intra≤6): SR=0.991  (n=222)
  infeasible (intra>6): SR=0.718  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.94 (n=63)  [7-36]: 0.70 (n=67)
  corr(goal, ·): degree=-0.38  intra_degree=-0.46  community_len=-0.00  embeddedness=-0.09

## vote-greedy-seed_0 | vote/greedy τ=0.8 β=2.0 gc=log [node-hiding]

n=300  SR=0.973  budget=13
  feasible   (intra≤13): SR=1.000  (n=266)
  infeasible (intra>13): SR=0.765  (n=34)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 1.00 (n=63)  [7-36]: 0.88 (n=67)
  corr(goal, ·): degree=-0.35  intra_degree=-0.43  community_len=-0.02  embeddedness=-0.08

## vote-greedy-seed_0 | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.443  mean rel-cost=0.559 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.23 (n=136)  [2-3]: HE=0.49 (n=34)  [3-7]: HE=0.64 (n=63)  [7-36]: HE=0.67 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.52 (n=65)  [4-9]: HE=0.69 (n=63)  [9-49]: HE=0.67 (n=63)
  corr(rel_cost, ·): degree=-0.48  intra_degree=-0.41  community_len=-0.08  embeddedness=+0.50

## vote-greedy-seed_0 | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.750  budget=6
  feasible   (intra≤6): SR=0.883  (n=77)
  infeasible (intra>6): SR=0.304  (n=23)
  SR by intra-degree bin: [1-2]: 0.92 (n=50)  [2-6]: 0.81 (n=27)  [6-36]: 0.30 (n=23)
  corr(goal, ·): degree=-0.49  intra_degree=-0.53  community_len=+0.04  embeddedness=+0.04

## vote-greedy-seed_0 | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.737  HE=0.202  mean rel-cost=0.735 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.20 (n=170)  [3-6]: HE=0.30 (n=55)  [6-43]: HE=0.14 (n=75)
  HE by degree bin:       [1-2]: HE=0.09 (n=109)  [2-4]: HE=0.29 (n=65)  [4-9]: HE=0.35 (n=63)  [9-49]: HE=0.16 (n=63)
  corr(rel_cost, ·): degree=-0.35  intra_degree=-0.24  community_len=+0.01  embeddedness=+0.55

## vote-greedy-seed_0 | vote/walktrap τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.349  mean rel-cost=0.661 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.25 (n=175)  [3-6]: HE=0.60 (n=52)  [6-44]: HE=0.41 (n=73)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.44 (n=65)  [4-9]: HE=0.54 (n=63)  [9-49]: HE=0.48 (n=63)
  corr(rel_cost, ·): degree=-0.27  intra_degree=-0.11  community_len=+0.04  embeddedness=+0.67

## vote-greedy-seed_0 | words/greedy τ=0.3 β=0.5 gc=log [node-hiding]

n=300  SR=0.910  budget=3
  feasible   (intra≤3): SR=1.000  (n=178)
  infeasible (intra>3): SR=0.779  (n=122)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 0.96 (n=67)  [5-12]: 0.56 (n=55)
  corr(goal, ·): degree=-0.40  intra_degree=-0.54  community_len=-0.11  embeddedness=+0.05

## vote-greedy-seed_0 | words/greedy τ=0.3 β=1.0 gc=log [node-hiding]

n=300  SR=0.983  budget=7
  feasible   (intra≤7): SR=1.000  (n=274)
  infeasible (intra>7): SR=0.808  (n=26)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 0.91 (n=55)
  corr(goal, ·): degree=-0.33  intra_degree=-0.36  community_len=-0.11  embeddedness=+0.06

## vote-greedy-seed_0 | words/greedy τ=0.3 β=2.0 gc=log [node-hiding]

n=300  SR=1.000  budget=15
  feasible   (intra≤15): SR=1.000  (n=300)
  infeasible (intra>15): SR=nan  (n=0)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 1.00 (n=55)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## vote-greedy-seed_0 | words/greedy τ=0.5 β=0.5 gc=log [node-hiding]

n=300  SR=0.943  budget=3
  feasible   (intra≤3): SR=1.000  (n=178)
  infeasible (intra>3): SR=0.861  (n=122)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 0.96 (n=67)  [5-12]: 0.75 (n=55)
  corr(goal, ·): degree=-0.27  intra_degree=-0.36  community_len=-0.06  embeddedness=+0.04

## vote-greedy-seed_0 | words/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.993  budget=7
  feasible   (intra≤7): SR=1.000  (n=274)
  infeasible (intra>7): SR=0.923  (n=26)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 0.96 (n=55)
  corr(goal, ·): degree=-0.34  intra_degree=-0.29  community_len=-0.07  embeddedness=+0.07

## vote-greedy-seed_0 | words/greedy τ=0.5 β=2.0 gc=log [node-hiding]

n=300  SR=1.000  budget=15
  feasible   (intra≤15): SR=1.000  (n=300)
  infeasible (intra>15): SR=nan  (n=0)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 1.00 (n=55)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## vote-greedy-seed_0 | words/greedy τ=0.8 β=0.5 gc=log [node-hiding]

n=300  SR=0.973  budget=3
  feasible   (intra≤3): SR=1.000  (n=178)
  infeasible (intra>3): SR=0.934  (n=122)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 0.85 (n=55)
  corr(goal, ·): degree=-0.24  intra_degree=-0.28  community_len=-0.14  embeddedness=+0.04

## vote-greedy-seed_0 | words/greedy τ=0.8 β=1.0 gc=log [node-hiding]

n=300  SR=1.000  budget=7
  feasible   (intra≤7): SR=1.000  (n=274)
  infeasible (intra>7): SR=1.000  (n=26)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 1.00 (n=55)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## vote-greedy-seed_0 | words/greedy τ=0.8 β=2.0 gc=log [node-hiding]

n=300  SR=1.000  budget=15
  feasible   (intra≤15): SR=1.000  (n=300)
  infeasible (intra>15): SR=nan  (n=0)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 1.00 (n=55)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## vote-greedy-seed_0 | words/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.827  HE=0.548  mean rel-cost=0.337 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.47 (n=124)  [2-3]: HE=0.60 (n=42)  [3-5]: HE=0.64 (n=75)  [5-17]: HE=0.55 (n=59)
  HE by degree bin:       [1-3]: HE=0.28 (n=83)  [3-6]: HE=0.71 (n=82)  [6-10]: HE=0.64 (n=68)  [10-49]: HE=0.59 (n=67)
  corr(rel_cost, ·): degree=-0.58  intra_degree=-0.58  community_len=+0.08  embeddedness=+0.73

## vote-greedy-seed_0_L1 | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.993  HE=0.317  mean rel-cost=0.687 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.38 (n=34)  [3-7]: HE=0.41 (n=63)  [7-36]: HE=0.41 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.44 (n=65)  [4-9]: HE=0.41 (n=63)  [9-49]: HE=0.46 (n=63)
  corr(rel_cost, ·): degree=-0.33  intra_degree=-0.24  community_len=+0.08  embeddedness=+0.54

## vote-greedy-seed_0_L1 | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.847  budget=6
  feasible   (intra≤6): SR=0.986  (n=222)
  infeasible (intra>6): SR=0.449  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.89 (n=63)  [7-36]: 0.42 (n=67)
  corr(goal, ·): degree=-0.48  intra_degree=-0.60  community_len=-0.16  embeddedness=-0.17

## vote-greedy-seed_0_L1 | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=1.000  HE=0.317  mean rel-cost=0.741 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.41 (n=34)  [3-7]: HE=0.44 (n=63)  [7-36]: HE=0.35 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.43 (n=65)  [4-9]: HE=0.47 (n=63)  [9-49]: HE=0.40 (n=63)
  corr(rel_cost, ·): degree=-0.20  intra_degree=-0.06  community_len=+0.14  embeddedness=+0.61

## vote-greedy-seed_0_L1 | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.353  mean rel-cost=0.650 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.41 (n=34)  [3-7]: HE=0.49 (n=63)  [7-36]: HE=0.47 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.46 (n=65)  [4-9]: HE=0.49 (n=63)  [9-49]: HE=0.53 (n=63)
  corr(rel_cost, ·): degree=-0.41  intra_degree=-0.29  community_len=+0.10  embeddedness=+0.65

## vote-greedy-seed_0_L1 | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.445  mean rel-cost=0.558 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.24 (n=136)  [2-3]: HE=0.51 (n=34)  [3-7]: HE=0.63 (n=63)  [7-36]: HE=0.66 (n=67)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.53 (n=65)  [4-9]: HE=0.67 (n=63)  [9-49]: HE=0.67 (n=63)
  corr(rel_cost, ·): degree=-0.47  intra_degree=-0.41  community_len=-0.07  embeddedness=+0.50

## vote-greedy-seed_0_L1 | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.670  budget=6
  feasible   (intra≤6): SR=0.779  (n=77)
  infeasible (intra>6): SR=0.304  (n=23)
  SR by intra-degree bin: [1-2]: 0.80 (n=50)  [2-6]: 0.74 (n=27)  [6-36]: 0.30 (n=23)
  corr(goal, ·): degree=-0.41  intra_degree=-0.46  community_len=+0.02  embeddedness=-0.08

## vote-greedy-seed_0_L3 | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.368  mean rel-cost=0.650 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.24 (n=136)  [2-3]: HE=0.39 (n=34)  [3-7]: HE=0.45 (n=63)  [7-36]: HE=0.54 (n=67)
  HE by degree bin:       [1-2]: HE=0.14 (n=109)  [2-4]: HE=0.47 (n=65)  [4-9]: HE=0.47 (n=63)  [9-49]: HE=0.56 (n=63)
  corr(rel_cost, ·): degree=-0.41  intra_degree=-0.33  community_len=-0.11  embeddedness=+0.49

## vote-greedy-seed_0_L3 | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.890  budget=6
  feasible   (intra≤6): SR=1.000  (n=222)
  infeasible (intra>6): SR=0.577  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.97 (n=63)  [7-36]: 0.54 (n=67)
  corr(goal, ·): degree=-0.50  intra_degree=-0.60  community_len=-0.09  embeddedness=-0.13

## vote-greedy-seed_0_L3 | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.997  HE=0.357  mean rel-cost=0.690 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.25 (n=136)  [2-3]: HE=0.41 (n=34)  [3-7]: HE=0.42 (n=63)  [7-36]: HE=0.49 (n=67)
  HE by degree bin:       [1-2]: HE=0.15 (n=109)  [2-4]: HE=0.45 (n=65)  [4-9]: HE=0.45 (n=63)  [9-49]: HE=0.52 (n=63)
  corr(rel_cost, ·): degree=-0.25  intra_degree=-0.16  community_len=-0.03  embeddedness=+0.51

## vote-greedy-seed_0_L3 | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.401  mean rel-cost=0.616 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.25 (n=136)  [2-3]: HE=0.43 (n=34)  [3-7]: HE=0.52 (n=63)  [7-36]: HE=0.58 (n=67)
  HE by degree bin:       [1-2]: HE=0.15 (n=109)  [2-4]: HE=0.48 (n=65)  [4-9]: HE=0.54 (n=63)  [9-49]: HE=0.61 (n=63)
  corr(rel_cost, ·): degree=-0.42  intra_degree=-0.34  community_len=-0.08  embeddedness=+0.54

## vote-greedy-seed_0_L3 | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.436  mean rel-cost=0.581 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.27 (n=136)  [2-3]: HE=0.45 (n=34)  [3-7]: HE=0.52 (n=63)  [7-36]: HE=0.69 (n=67)
  HE by degree bin:       [1-2]: HE=0.16 (n=109)  [2-4]: HE=0.50 (n=65)  [4-9]: HE=0.56 (n=63)  [9-49]: HE=0.72 (n=63)
  corr(rel_cost, ·): degree=-0.48  intra_degree=-0.41  community_len=-0.08  embeddedness=+0.50

## vote-greedy-seed_0_L3 | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.850  budget=6
  feasible   (intra≤6): SR=1.000  (n=77)
  infeasible (intra>6): SR=0.348  (n=23)
  SR by intra-degree bin: [1-2]: 1.00 (n=50)  [2-6]: 1.00 (n=27)  [6-36]: 0.35 (n=23)
  corr(goal, ·): degree=-0.69  intra_degree=-0.76  community_len=-0.19  embeddedness=-0.06

## vote-greedy-seed_0_beta1.0 | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.963  HE=0.339  mean rel-cost=0.677 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.23 (n=136)  [2-3]: HE=0.36 (n=34)  [3-7]: HE=0.38 (n=63)  [7-36]: HE=0.50 (n=67)
  HE by degree bin:       [1-2]: HE=0.15 (n=109)  [2-4]: HE=0.41 (n=65)  [4-9]: HE=0.45 (n=63)  [9-49]: HE=0.49 (n=63)
  corr(rel_cost, ·): degree=-0.21  intra_degree=-0.21  community_len=-0.15  embeddedness=+0.21

## vote-greedy-seed_0_beta1.0 | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.903  budget=6
  feasible   (intra≤6): SR=0.973  (n=222)
  infeasible (intra>6): SR=0.705  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.87 (n=63)  [7-36]: 0.69 (n=67)
  corr(goal, ·): degree=-0.43  intra_degree=-0.46  community_len=-0.00  embeddedness=+0.00

## vote-greedy-seed_0_beta1.0 | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.997  HE=0.354  mean rel-cost=0.721 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.24 (n=136)  [2-3]: HE=0.37 (n=34)  [3-7]: HE=0.35 (n=63)  [7-36]: HE=0.58 (n=67)
  HE by degree bin:       [1-2]: HE=0.16 (n=109)  [2-4]: HE=0.40 (n=65)  [4-9]: HE=0.42 (n=63)  [9-49]: HE=0.59 (n=63)
  corr(rel_cost, ·): degree=-0.28  intra_degree=-0.21  community_len=-0.08  embeddedness=+0.39

## vote-greedy-seed_0_beta1.0 | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.385  mean rel-cost=0.642 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.24 (n=136)  [2-3]: HE=0.37 (n=34)  [3-7]: HE=0.44 (n=63)  [7-36]: HE=0.63 (n=67)
  HE by degree bin:       [1-2]: HE=0.16 (n=109)  [2-4]: HE=0.42 (n=65)  [4-9]: HE=0.48 (n=63)  [9-49]: HE=0.65 (n=63)
  corr(rel_cost, ·): degree=-0.45  intra_degree=-0.39  community_len=-0.14  embeddedness=+0.43

## vote-greedy-seed_0_beta1.0 | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.409  mean rel-cost=0.616 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.26 (n=136)  [2-3]: HE=0.38 (n=34)  [3-7]: HE=0.44 (n=63)  [7-36]: HE=0.70 (n=67)
  HE by degree bin:       [1-2]: HE=0.16 (n=109)  [2-4]: HE=0.44 (n=65)  [4-9]: HE=0.49 (n=63)  [9-49]: HE=0.72 (n=63)
  corr(rel_cost, ·): degree=-0.50  intra_degree=-0.45  community_len=-0.11  embeddedness=+0.44

## vote-greedy-seed_0_beta1.0 | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.870  budget=6
  feasible   (intra≤6): SR=0.974  (n=77)
  infeasible (intra>6): SR=0.522  (n=23)
  SR by intra-degree bin: [1-2]: 1.00 (n=50)  [2-6]: 0.93 (n=27)  [6-36]: 0.52 (n=23)
  corr(goal, ·): degree=-0.54  intra_degree=-0.56  community_len=-0.02  embeddedness=+0.02

## vote-greedy-seed_0_enc-gcn | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.993  HE=0.328  mean rel-cost=0.673 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.20 (n=136)  [2-3]: HE=0.37 (n=34)  [3-7]: HE=0.44 (n=63)  [7-36]: HE=0.46 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.43 (n=65)  [4-9]: HE=0.44 (n=63)  [9-49]: HE=0.50 (n=63)
  corr(rel_cost, ·): degree=-0.36  intra_degree=-0.27  community_len=+0.06  embeddedness=+0.52

## vote-greedy-seed_0_enc-gcn | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.827  budget=6
  feasible   (intra≤6): SR=0.968  (n=222)
  infeasible (intra>6): SR=0.423  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.84 (n=63)  [7-36]: 0.37 (n=67)
  corr(goal, ·): degree=-0.55  intra_degree=-0.66  community_len=-0.21  embeddedness=-0.20

## vote-greedy-seed_0_enc-gcn | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.997  HE=0.320  mean rel-cost=0.762 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.39 (n=34)  [3-7]: HE=0.45 (n=63)  [7-36]: HE=0.38 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.41 (n=65)  [4-9]: HE=0.48 (n=63)  [9-49]: HE=0.43 (n=63)
  corr(rel_cost, ·): degree=-0.17  intra_degree=-0.06  community_len=+0.13  embeddedness=+0.54

## vote-greedy-seed_0_enc-gcn | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.355  mean rel-cost=0.646 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.39 (n=34)  [3-7]: HE=0.51 (n=63)  [7-36]: HE=0.49 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.43 (n=65)  [4-9]: HE=0.51 (n=63)  [9-49]: HE=0.54 (n=63)
  corr(rel_cost, ·): degree=-0.41  intra_degree=-0.30  community_len=+0.08  embeddedness=+0.64

## vote-greedy-seed_0_enc-gcn | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.416  mean rel-cost=0.586 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.23 (n=136)  [2-3]: HE=0.51 (n=34)  [3-7]: HE=0.62 (n=63)  [7-36]: HE=0.55 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.53 (n=65)  [4-9]: HE=0.63 (n=63)  [9-49]: HE=0.59 (n=63)
  corr(rel_cost, ·): degree=-0.40  intra_degree=-0.30  community_len=-0.03  embeddedness=+0.56

## vote-greedy-seed_0_enc-gcn | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.620  budget=6
  feasible   (intra≤6): SR=0.727  (n=77)
  infeasible (intra>6): SR=0.261  (n=23)
  SR by intra-degree bin: [1-2]: 0.80 (n=50)  [2-6]: 0.59 (n=27)  [6-36]: 0.26 (n=23)
  corr(goal, ·): degree=-0.41  intra_degree=-0.49  community_len=+0.11  embeddedness=-0.18

## vote-greedy-seed_0_enc-sage | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.354  mean rel-cost=0.655 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.39 (n=34)  [3-7]: HE=0.48 (n=63)  [7-36]: HE=0.52 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.45 (n=65)  [4-9]: HE=0.49 (n=63)  [9-49]: HE=0.54 (n=63)
  corr(rel_cost, ·): degree=-0.41  intra_degree=-0.33  community_len=-0.02  embeddedness=+0.51

## vote-greedy-seed_0_enc-sage | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.900  budget=6
  feasible   (intra≤6): SR=0.991  (n=222)
  infeasible (intra>6): SR=0.641  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.94 (n=63)  [7-36]: 0.61 (n=67)
  corr(goal, ·): degree=-0.46  intra_degree=-0.57  community_len=-0.07  embeddedness=-0.15

## vote-greedy-seed_0_enc-sage | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=1.000  HE=0.335  mean rel-cost=0.699 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.39 (n=34)  [3-7]: HE=0.45 (n=63)  [7-36]: HE=0.44 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.43 (n=65)  [4-9]: HE=0.45 (n=63)  [9-49]: HE=0.50 (n=63)
  corr(rel_cost, ·): degree=-0.26  intra_degree=-0.14  community_len=+0.07  embeddedness=+0.58

## vote-greedy-seed_0_enc-sage | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.388  mean rel-cost=0.617 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.40 (n=34)  [3-7]: HE=0.54 (n=63)  [7-36]: HE=0.58 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.46 (n=65)  [4-9]: HE=0.56 (n=63)  [9-49]: HE=0.61 (n=63)
  corr(rel_cost, ·): degree=-0.46  intra_degree=-0.36  community_len=+0.00  embeddedness=+0.59

## vote-greedy-seed_0_enc-sage | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.424  mean rel-cost=0.581 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.23 (n=136)  [2-3]: HE=0.49 (n=34)  [3-7]: HE=0.55 (n=63)  [7-36]: HE=0.67 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.52 (n=65)  [4-9]: HE=0.57 (n=63)  [9-49]: HE=0.71 (n=63)
  corr(rel_cost, ·): degree=-0.52  intra_degree=-0.44  community_len=-0.04  embeddedness=+0.55

## vote-greedy-seed_0_enc-sage | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.850  budget=6
  feasible   (intra≤6): SR=0.974  (n=77)
  infeasible (intra>6): SR=0.435  (n=23)
  SR by intra-degree bin: [1-2]: 0.98 (n=50)  [2-6]: 0.96 (n=27)  [6-36]: 0.43 (n=23)
  corr(goal, ·): degree=-0.53  intra_degree=-0.62  community_len=-0.12  embeddedness=-0.05

## vote-greedy-seed_0_gated | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.997  HE=0.370  mean rel-cost=0.633 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.25 (n=136)  [2-3]: HE=0.47 (n=34)  [3-7]: HE=0.44 (n=63)  [7-36]: HE=0.49 (n=67)
  HE by degree bin:       [1-2]: HE=0.16 (n=109)  [2-4]: HE=0.49 (n=65)  [4-9]: HE=0.47 (n=63)  [9-49]: HE=0.51 (n=63)
  corr(rel_cost, ·): degree=-0.37  intra_degree=-0.29  community_len=-0.02  embeddedness=+0.51

## vote-greedy-seed_0_gated | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.890  budget=6
  feasible   (intra≤6): SR=0.995  (n=222)
  infeasible (intra>6): SR=0.590  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.95 (n=63)  [7-36]: 0.55 (n=67)
  corr(goal, ·): degree=-0.49  intra_degree=-0.61  community_len=-0.09  embeddedness=-0.17

## vote-greedy-seed_0_gated | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=1.000  HE=0.362  mean rel-cost=0.665 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.26 (n=136)  [2-3]: HE=0.48 (n=34)  [3-7]: HE=0.42 (n=63)  [7-36]: HE=0.45 (n=67)
  HE by degree bin:       [1-2]: HE=0.17 (n=109)  [2-4]: HE=0.47 (n=65)  [4-9]: HE=0.44 (n=63)  [9-49]: HE=0.51 (n=63)
  corr(rel_cost, ·): degree=-0.28  intra_degree=-0.15  community_len=+0.01  embeddedness=+0.60

## vote-greedy-seed_0_gated | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.405  mean rel-cost=0.597 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.26 (n=136)  [2-3]: HE=0.48 (n=34)  [3-7]: HE=0.50 (n=63)  [7-36]: HE=0.57 (n=67)
  HE by degree bin:       [1-2]: HE=0.17 (n=109)  [2-4]: HE=0.50 (n=65)  [4-9]: HE=0.52 (n=63)  [9-49]: HE=0.61 (n=63)
  corr(rel_cost, ·): degree=-0.44  intra_degree=-0.34  community_len=-0.03  embeddedness=+0.61

## vote-greedy-seed_0_gated | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.428  mean rel-cost=0.574 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.27 (n=136)  [2-3]: HE=0.49 (n=34)  [3-7]: HE=0.51 (n=63)  [7-36]: HE=0.65 (n=67)
  HE by degree bin:       [1-2]: HE=0.17 (n=109)  [2-4]: HE=0.51 (n=65)  [4-9]: HE=0.53 (n=63)  [9-49]: HE=0.70 (n=63)
  corr(rel_cost, ·): degree=-0.53  intra_degree=-0.44  community_len=-0.03  embeddedness=+0.57

## vote-greedy-seed_0_gated | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.870  budget=6
  feasible   (intra≤6): SR=1.000  (n=77)
  infeasible (intra>6): SR=0.435  (n=23)
  SR by intra-degree bin: [1-2]: 1.00 (n=50)  [2-6]: 1.00 (n=27)  [6-36]: 0.43 (n=23)
  corr(goal, ·): degree=-0.56  intra_degree=-0.68  community_len=-0.17  embeddedness=-0.16

## vote-greedy-seed_0_h256 | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.997  HE=0.317  mean rel-cost=0.687 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.34 (n=34)  [3-7]: HE=0.43 (n=63)  [7-36]: HE=0.41 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.42 (n=65)  [4-9]: HE=0.42 (n=63)  [9-49]: HE=0.46 (n=63)
  corr(rel_cost, ·): degree=-0.33  intra_degree=-0.22  community_len=+0.11  embeddedness=+0.59

## vote-greedy-seed_0_h256 | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.860  budget=6
  feasible   (intra≤6): SR=0.991  (n=222)
  infeasible (intra>6): SR=0.487  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.90 (n=63)  [7-36]: 0.46 (n=67)
  corr(goal, ·): degree=-0.48  intra_degree=-0.59  community_len=-0.16  embeddedness=-0.17

## vote-greedy-seed_0_h256 | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=1.000  HE=0.318  mean rel-cost=0.745 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.23 (n=136)  [2-3]: HE=0.37 (n=34)  [3-7]: HE=0.45 (n=63)  [7-36]: HE=0.36 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.41 (n=65)  [4-9]: HE=0.47 (n=63)  [9-49]: HE=0.41 (n=63)
  corr(rel_cost, ·): degree=-0.17  intra_degree=-0.03  community_len=+0.15  embeddedness=+0.62

## vote-greedy-seed_0_h256 | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.355  mean rel-cost=0.649 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.23 (n=136)  [2-3]: HE=0.37 (n=34)  [3-7]: HE=0.50 (n=63)  [7-36]: HE=0.48 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.44 (n=65)  [4-9]: HE=0.50 (n=63)  [9-49]: HE=0.53 (n=63)
  corr(rel_cost, ·): degree=-0.38  intra_degree=-0.26  community_len=+0.10  embeddedness=+0.65

## vote-greedy-seed_0_h256 | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.452  mean rel-cost=0.551 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.25 (n=136)  [2-3]: HE=0.49 (n=34)  [3-7]: HE=0.64 (n=63)  [7-36]: HE=0.66 (n=67)
  HE by degree bin:       [1-2]: HE=0.14 (n=109)  [2-4]: HE=0.52 (n=65)  [4-9]: HE=0.69 (n=63)  [9-49]: HE=0.68 (n=63)
  corr(rel_cost, ·): degree=-0.46  intra_degree=-0.39  community_len=-0.10  embeddedness=+0.50

## vote-greedy-seed_0_h256 | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.760  budget=6
  feasible   (intra≤6): SR=0.883  (n=77)
  infeasible (intra>6): SR=0.348  (n=23)
  SR by intra-degree bin: [1-2]: 0.94 (n=50)  [2-6]: 0.78 (n=27)  [6-36]: 0.35 (n=23)
  corr(goal, ·): degree=-0.42  intra_degree=-0.50  community_len=-0.10  embeddedness=-0.05

## vote-greedy-seed_0_h64 | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.943  HE=0.361  mean rel-cost=0.781 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.20 (n=136)  [2-3]: HE=0.34 (n=34)  [3-7]: HE=0.45 (n=63)  [7-36]: HE=0.60 (n=67)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.39 (n=65)  [4-9]: HE=0.54 (n=63)  [9-49]: HE=0.56 (n=63)
  corr(rel_cost, ·): degree=-0.23  intra_degree=-0.20  community_len=-0.30  embeddedness=+0.26

## vote-greedy-seed_0_h64 | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.890  budget=6
  feasible   (intra≤6): SR=0.955  (n=222)
  infeasible (intra>6): SR=0.705  (n=78)
  SR by intra-degree bin: [1-2]: 0.99 (n=136)  [2-3]: 0.97 (n=34)  [3-7]: 0.83 (n=63)  [7-36]: 0.70 (n=67)
  corr(goal, ·): degree=-0.27  intra_degree=-0.33  community_len=+0.05  embeddedness=-0.08

## vote-greedy-seed_0_h64 | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.953  HE=0.348  mean rel-cost=0.888 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.32 (n=34)  [3-7]: HE=0.41 (n=63)  [7-36]: HE=0.57 (n=67)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.41 (n=65)  [4-9]: HE=0.48 (n=63)  [9-49]: HE=0.54 (n=63)
  corr(rel_cost, ·): degree=-0.23  intra_degree=-0.20  community_len=-0.29  embeddedness=+0.27

## vote-greedy-seed_0_h64 | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.957  HE=0.383  mean rel-cost=0.760 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.35 (n=34)  [3-7]: HE=0.49 (n=63)  [7-36]: HE=0.63 (n=67)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.42 (n=65)  [4-9]: HE=0.56 (n=63)  [9-49]: HE=0.61 (n=63)
  corr(rel_cost, ·): degree=-0.26  intra_degree=-0.22  community_len=-0.26  embeddedness=+0.32

## vote-greedy-seed_0_h64 | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.973  HE=0.396  mean rel-cost=0.719 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.23 (n=136)  [2-3]: HE=0.38 (n=34)  [3-7]: HE=0.50 (n=63)  [7-36]: HE=0.65 (n=67)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.43 (n=65)  [4-9]: HE=0.58 (n=63)  [9-49]: HE=0.64 (n=63)
  corr(rel_cost, ·): degree=-0.34  intra_degree=-0.29  community_len=-0.21  embeddedness=+0.39

## vote-greedy-seed_0_h64 | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.880  budget=6
  feasible   (intra≤6): SR=0.961  (n=77)
  infeasible (intra>6): SR=0.609  (n=23)
  SR by intra-degree bin: [1-2]: 0.98 (n=50)  [2-6]: 0.93 (n=27)  [6-36]: 0.61 (n=23)
  corr(goal, ·): degree=-0.31  intra_degree=-0.37  community_len=+0.03  embeddedness=-0.02

## vote-greedy-seed_0_itdual | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.877  budget=6
  feasible   (intra≤6): SR=0.995  (n=222)
  infeasible (intra>6): SR=0.538  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.95 (n=63)  [7-36]: 0.49 (n=67)
  corr(goal, ·): degree=-0.49  intra_degree=-0.61  community_len=-0.14  embeddedness=-0.18

## vote-greedy-seed_0_itdual | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.391  mean rel-cost=0.609 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.24 (n=136)  [2-3]: HE=0.51 (n=34)  [3-7]: HE=0.54 (n=63)  [7-36]: HE=0.49 (n=67)
  HE by degree bin:       [1-2]: HE=0.14 (n=109)  [2-4]: HE=0.52 (n=65)  [4-9]: HE=0.54 (n=63)  [9-49]: HE=0.54 (n=63)
  corr(rel_cost, ·): degree=-0.37  intra_degree=-0.25  community_len=+0.02  embeddedness=+0.63

## vote-greedy-seed_0_itsingle | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.837  budget=6
  feasible   (intra≤6): SR=0.901  (n=222)
  infeasible (intra>6): SR=0.654  (n=78)
  SR by intra-degree bin: [1-2]: 0.93 (n=136)  [2-3]: 0.91 (n=34)  [3-7]: 0.78 (n=63)  [7-36]: 0.66 (n=67)
  corr(goal, ·): degree=-0.21  intra_degree=-0.28  community_len=+0.12  embeddedness=-0.14

## vote-greedy-seed_0_itsingle | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.897  HE=0.355  mean rel-cost=0.755 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.20 (n=136)  [2-3]: HE=0.34 (n=34)  [3-7]: HE=0.49 (n=63)  [7-36]: HE=0.55 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.37 (n=65)  [4-9]: HE=0.59 (n=63)  [9-49]: HE=0.52 (n=63)
  corr(rel_cost, ·): degree=-0.16  intra_degree=-0.09  community_len=-0.25  embeddedness=+0.31

## vote-greedy-seed_0_obj-budget | vote/greedy τ=0.5 β=None gc=1 [side-effects]

n=100  coverage=0.960  HE=0.291  mean rel-cost=0.942 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.18 (n=50)  [2-6]: HE=0.35 (n=27)  [6-36]: HE=0.46 (n=23)
  HE by degree bin:       [1-2]: HE=0.12 (n=44)  [2-3]: HE=0.38 (n=15)  [3-7]: HE=0.40 (n=16)  [7-49]: HE=0.46 (n=25)
  corr(rel_cost, ·): degree=-0.21  intra_degree=-0.16  community_len=-0.26  embeddedness=+0.39

## vote-greedy-seed_0_obj-f1 | vote/greedy τ=0.5 β=None gc=1 [side-effects]

n=100  coverage=0.920  HE=0.373  mean rel-cost=0.793 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.25 (n=50)  [2-6]: HE=0.47 (n=27)  [6-36]: HE=0.52 (n=23)
  HE by degree bin:       [1-2]: HE=0.19 (n=44)  [2-3]: HE=0.49 (n=15)  [3-7]: HE=0.53 (n=16)  [7-49]: HE=0.52 (n=25)
  corr(rel_cost, ·): degree=-0.14  intra_degree=-0.09  community_len=-0.24  embeddedness=+0.33

## vote-greedy-seed_0_obj-side_effects | vote/greedy τ=0.5 β=None gc=1 [side-effects]

n=100  coverage=1.000  HE=0.374  mean rel-cost=0.702 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.20 (n=50)  [2-6]: HE=0.45 (n=27)  [6-36]: HE=0.65 (n=23)
  HE by degree bin:       [1-2]: HE=0.15 (n=44)  [2-3]: HE=0.47 (n=15)  [3-7]: HE=0.50 (n=16)  [7-49]: HE=0.64 (n=25)
  corr(rel_cost, ·): degree=-0.45  intra_degree=-0.41  community_len=-0.58  embeddedness=+0.44

## vote-greedy-seed_0_obj-sr | vote/greedy τ=0.5 β=None gc=1 [side-effects]

n=100  coverage=1.000  HE=0.343  mean rel-cost=0.663 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.16 (n=50)  [2-6]: HE=0.49 (n=27)  [6-36]: HE=0.58 (n=23)
  HE by degree bin:       [1-2]: HE=0.09 (n=44)  [2-3]: HE=0.49 (n=15)  [3-7]: HE=0.54 (n=16)  [7-49]: HE=0.58 (n=25)
  corr(rel_cost, ·): degree=-0.46  intra_degree=-0.39  community_len=-0.13  embeddedness=+0.57

## vote-greedy-seed_0_remfirst | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.993  HE=0.328  mean rel-cost=0.670 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.37 (n=34)  [3-7]: HE=0.42 (n=63)  [7-36]: HE=0.44 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.44 (n=65)  [4-9]: HE=0.42 (n=63)  [9-49]: HE=0.49 (n=63)
  corr(rel_cost, ·): degree=-0.35  intra_degree=-0.25  community_len=+0.06  embeddedness=+0.54

## vote-greedy-seed_0_remfirst | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.863  budget=6
  feasible   (intra≤6): SR=0.991  (n=222)
  infeasible (intra>6): SR=0.500  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.89 (n=63)  [7-36]: 0.49 (n=67)
  corr(goal, ·): degree=-0.46  intra_degree=-0.58  community_len=-0.15  embeddedness=-0.19

## vote-greedy-seed_0_remfirst | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=1.000  HE=0.332  mean rel-cost=0.734 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.23 (n=136)  [2-3]: HE=0.41 (n=34)  [3-7]: HE=0.45 (n=63)  [7-36]: HE=0.39 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.44 (n=65)  [4-9]: HE=0.47 (n=63)  [9-49]: HE=0.45 (n=63)
  corr(rel_cost, ·): degree=-0.16  intra_degree=-0.02  community_len=+0.15  embeddedness=+0.61

## vote-greedy-seed_0_remfirst | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.365  mean rel-cost=0.636 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.23 (n=136)  [2-3]: HE=0.41 (n=34)  [3-7]: HE=0.50 (n=63)  [7-36]: HE=0.49 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.47 (n=65)  [4-9]: HE=0.50 (n=63)  [9-49]: HE=0.55 (n=63)
  corr(rel_cost, ·): degree=-0.39  intra_degree=-0.26  community_len=+0.09  embeddedness=+0.66

## vote-greedy-seed_0_remfirst | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.460  mean rel-cost=0.541 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.25 (n=136)  [2-3]: HE=0.51 (n=34)  [3-7]: HE=0.64 (n=63)  [7-36]: HE=0.68 (n=67)
  HE by degree bin:       [1-2]: HE=0.15 (n=109)  [2-4]: HE=0.53 (n=65)  [4-9]: HE=0.70 (n=63)  [9-49]: HE=0.69 (n=63)
  corr(rel_cost, ·): degree=-0.46  intra_degree=-0.40  community_len=-0.10  embeddedness=+0.50

## vote-greedy-seed_0_remfirst | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.720  budget=6
  feasible   (intra≤6): SR=0.805  (n=77)
  infeasible (intra>6): SR=0.435  (n=23)
  SR by intra-degree bin: [1-2]: 0.80 (n=50)  [2-6]: 0.81 (n=27)  [6-36]: 0.43 (n=23)
  corr(goal, ·): degree=-0.26  intra_degree=-0.34  community_len=+0.14  embeddedness=-0.03

## vote-greedy-seed_1 | ca-grqc/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.820  HE=0.189  mean rel-cost=0.777 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.17 (n=61)  [2-3]: HE=0.15 (n=22)  [3-6]: HE=0.24 (n=29)  [6-61]: HE=0.20 (n=38)
  HE by degree bin:       [1-2]: HE=0.10 (n=53)  [2-3]: HE=0.21 (n=25)  [3-7]: HE=0.27 (n=34)  [7-62]: HE=0.22 (n=38)
  corr(rel_cost, ·): degree=+0.09  intra_degree=+0.15  community_len=+0.12  embeddedness=+0.53

## vote-greedy-seed_1 | celegans/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.620  HE=0.327  mean rel-cost=0.473 (over successes)
  HE by intra-degree bin: [1-5]: HE=0.39 (n=89)  [5-8]: HE=0.28 (n=63)  [8-12]: HE=0.30 (n=78)  [12-70]: HE=0.32 (n=70)
  HE by degree bin:       [1-8]: HE=0.26 (n=84)  [8-12]: HE=0.33 (n=78)  [12-17]: HE=0.31 (n=67)  [17-134]: HE=0.43 (n=71)
  corr(rel_cost, ·): degree=-0.42  intra_degree=-0.21  community_len=+0.25  embeddedness=+0.81

## vote-greedy-seed_1 | email/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.580  HE=0.232  mean rel-cost=0.599 (over successes)
  HE by intra-degree bin: [1-6]: HE=0.26 (n=41)  [6-17]: HE=0.21 (n=35)  [17-26]: HE=0.28 (n=39)  [26-56]: HE=0.17 (n=35)
  HE by degree bin:       [1-8]: HE=0.13 (n=39)  [8-25]: HE=0.30 (n=36)  [25-43]: HE=0.30 (n=41)  [43-175]: HE=0.20 (n=34)
  corr(rel_cost, ·): degree=-0.51  intra_degree=-0.35  community_len=-0.27  embeddedness=+0.84

## vote-greedy-seed_1 | fb-75/louvain τ=0.5 β=1.0 gc=1 [node-hiding]

n=100  SR=0.630  budget=68
  feasible   (intra≤68): SR=0.641  (n=78)
  infeasible (intra>68): SR=0.591  (n=22)
  SR by intra-degree bin: [1-12]: 0.67 (n=27)  [12-30]: 0.84 (n=25)  [30-62]: 0.46 (n=24)  [62-241]: 0.54 (n=24)
  corr(goal, ·): degree=-0.18  intra_degree=-0.24  community_len=-0.07  embeddedness=+0.01

## vote-greedy-seed_1 | fb-75/louvain τ=0.5 β=None gc=1 [node-hiding]

n=100  coverage=0.590  HE=0.381  mean rel-cost=0.359 (over successes)
  HE by intra-degree bin: [1-14]: HE=0.43 (n=25)  [14-28]: HE=0.43 (n=25)  [28-62]: HE=0.39 (n=25)  [62-242]: HE=0.28 (n=25)
  HE by degree bin:       [1-20]: HE=0.40 (n=25)  [20-54]: HE=0.30 (n=25)  [54-104]: HE=0.39 (n=25)  [104-421]: HE=0.43 (n=25)
  corr(rel_cost, ·): degree=-0.32  intra_degree=-0.09  community_len=+0.29  embeddedness=+0.70

## vote-greedy-seed_1 | football/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.863  HE=0.340  mean rel-cost=0.607 (over successes)
  HE by intra-degree bin: [3-7]: HE=0.49 (n=79)  [7-8]: HE=0.29 (n=200)  [8-10]: HE=0.20 (n=21)
  HE by degree bin:       [7-10]: HE=0.36 (n=95)  [10-11]: HE=0.33 (n=180)  [11-12]: HE=0.35 (n=25)
  corr(rel_cost, ·): degree=+0.27  intra_degree=+0.79  community_len=-0.26  embeddedness=+0.76

## vote-greedy-seed_1 | kar/greedy τ=0.3 β=0.5 gc=log [node-hiding]

n=300  SR=0.520  budget=2
  feasible   (intra≤2): SR=1.000  (n=118)
  infeasible (intra>2): SR=0.209  (n=182)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 0.20 (n=88)  [3-4]: 0.00 (n=32)  [4-14]: 0.32 (n=62)
  corr(goal, ·): degree=-0.22  intra_degree=-0.47  community_len=+0.05  embeddedness=-0.43

## vote-greedy-seed_1 | kar/greedy τ=0.3 β=1.0 gc=log [node-hiding]

n=300  SR=0.920  budget=4
  feasible   (intra≤4): SR=1.000  (n=238)
  infeasible (intra>4): SR=0.613  (n=62)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 1.00 (n=32)  [4-14]: 0.61 (n=62)
  corr(goal, ·): degree=-0.56  intra_degree=-0.77  community_len=-0.34  embeddedness=-0.15

## vote-greedy-seed_1 | kar/greedy τ=0.3 β=2.0 gc=log [node-hiding]

n=300  SR=0.950  budget=9
  feasible   (intra≤9): SR=1.000  (n=283)
  infeasible (intra>9): SR=0.118  (n=17)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 1.00 (n=32)  [4-14]: 0.76 (n=62)
  corr(goal, ·): degree=-0.62  intra_degree=-0.80  community_len=-0.27  embeddedness=-0.08

## vote-greedy-seed_1 | kar/greedy τ=0.5 β=0.5 gc=log [node-hiding]

n=300  SR=0.633  budget=2
  feasible   (intra≤2): SR=1.000  (n=118)
  infeasible (intra>2): SR=0.396  (n=182)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 0.45 (n=88)  [3-4]: 0.00 (n=32)  [4-14]: 0.52 (n=62)
  corr(goal, ·): degree=-0.23  intra_degree=-0.46  community_len=+0.21  embeddedness=-0.39

## vote-greedy-seed_1 | kar/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.943  budget=4
  feasible   (intra≤4): SR=1.000  (n=238)
  infeasible (intra>4): SR=0.726  (n=62)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 1.00 (n=32)  [4-14]: 0.73 (n=62)
  corr(goal, ·): degree=-0.65  intra_degree=-0.84  community_len=-0.28  embeddedness=-0.09

## vote-greedy-seed_1 | kar/greedy τ=0.5 β=2.0 gc=log [node-hiding]

n=300  SR=0.950  budget=9
  feasible   (intra≤9): SR=1.000  (n=283)
  infeasible (intra>9): SR=0.118  (n=17)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 1.00 (n=32)  [4-14]: 0.76 (n=62)
  corr(goal, ·): degree=-0.62  intra_degree=-0.80  community_len=-0.27  embeddedness=-0.08

## vote-greedy-seed_1 | kar/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.326  mean rel-cost=0.674 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.27 (n=118)  [2-3]: HE=0.33 (n=88)  [3-4]: HE=0.00 (n=32)  [4-14]: HE=0.60 (n=62)
  HE by degree bin:       [1-2]: HE=0.20 (n=101)  [2-3]: HE=0.26 (n=58)  [3-5]: HE=0.34 (n=86)  [5-17]: HE=0.60 (n=55)
  corr(rel_cost, ·): degree=-0.42  intra_degree=-0.12  community_len=+0.07  embeddedness=+0.78

## vote-greedy-seed_1 | kar/greedy τ=0.8 β=0.5 gc=log [node-hiding]

n=300  SR=0.917  budget=2
  feasible   (intra≤2): SR=1.000  (n=118)
  infeasible (intra>2): SR=0.863  (n=182)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 0.91 (n=88)  [3-4]: 1.00 (n=32)  [4-14]: 0.73 (n=62)
  corr(goal, ·): degree=-0.50  intra_degree=-0.69  community_len=-0.35  embeddedness=-0.16

## vote-greedy-seed_1 | kar/greedy τ=0.8 β=1.0 gc=log [node-hiding]

n=300  SR=1.000  budget=4
  feasible   (intra≤4): SR=1.000  (n=238)
  infeasible (intra>4): SR=1.000  (n=62)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 1.00 (n=32)  [4-14]: 1.00 (n=62)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## vote-greedy-seed_1 | kar/greedy τ=0.8 β=2.0 gc=log [node-hiding]

n=300  SR=1.000  budget=9
  feasible   (intra≤9): SR=1.000  (n=283)
  infeasible (intra>9): SR=1.000  (n=17)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 1.00 (n=88)  [3-4]: 1.00 (n=32)  [4-14]: 1.00 (n=62)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## vote-greedy-seed_1 | lfr-mu0.1/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.293  mean rel-cost=0.708 (over successes)
  HE by intra-degree bin: [2-5]: HE=0.30 (n=41)  [5-7]: HE=0.27 (n=46)  [7-10]: HE=0.32 (n=34)  [10-45]: HE=0.29 (n=29)
  HE by degree bin:       [3-7]: HE=0.24 (n=60)  [7-8]: HE=0.38 (n=20)  [8-12]: HE=0.34 (n=32)  [12-51]: HE=0.29 (n=38)
  corr(rel_cost, ·): degree=-0.00  intra_degree=+0.07  community_len=-0.26  embeddedness=+0.41

## vote-greedy-seed_1 | lfr-mu0.2/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.570  mean rel-cost=0.430 (over successes)
  HE by intra-degree bin: [2-5]: HE=0.66 (n=56)  [5-6]: HE=0.51 (n=30)  [6-8]: HE=0.44 (n=34)  [8-35]: HE=0.60 (n=30)
  HE by degree bin:       [4-7]: HE=0.57 (n=56)  [7-8]: HE=0.54 (n=21)  [8-11]: HE=0.54 (n=44)  [11-50]: HE=0.64 (n=29)
  corr(rel_cost, ·): degree=-0.16  intra_degree=+0.01  community_len=-0.23  embeddedness=+0.47

## vote-greedy-seed_1 | lfr-mu0.3/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.658  mean rel-cost=0.342 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.74 (n=46)  [4-6]: HE=0.61 (n=44)  [6-8]: HE=0.57 (n=32)  [8-38]: HE=0.68 (n=28)
  HE by degree bin:       [3-7]: HE=0.65 (n=49)  [7-9]: HE=0.62 (n=41)  [9-11]: HE=0.69 (n=27)  [11-52]: HE=0.69 (n=33)
  corr(rel_cost, ·): degree=-0.11  intra_degree=+0.06  community_len=+0.17  embeddedness=+0.53

## vote-greedy-seed_1 | lfr-mu0.4/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.832  mean rel-cost=0.168 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.83 (n=50)  [3-5]: HE=0.82 (n=42)  [5-6]: HE=0.84 (n=25)  [6-25]: HE=0.84 (n=33)
  HE by degree bin:       [4-7]: HE=0.79 (n=43)  [7-9]: HE=0.83 (n=40)  [9-12]: HE=0.84 (n=37)  [12-52]: HE=0.89 (n=30)
  corr(rel_cost, ·): degree=-0.24  intra_degree=-0.02  community_len=+0.08  embeddedness=+0.44

## vote-greedy-seed_1 | lfr-mu0.5/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.847  mean rel-cost=0.153 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.83 (n=50)  [3-4]: HE=0.87 (n=32)  [4-6]: HE=0.82 (n=40)  [6-17]: HE=0.90 (n=28)
  HE by degree bin:       [4-7]: HE=0.79 (n=48)  [7-9]: HE=0.86 (n=46)  [9-11]: HE=0.88 (n=21)  [11-51]: HE=0.90 (n=35)
  corr(rel_cost, ·): degree=-0.48  intra_degree=-0.27  community_len=+0.09  embeddedness=+0.39

## vote-greedy-seed_1 | lfr-mu0.6/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.860  mean rel-cost=0.140 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.83 (n=63)  [3-4]: HE=0.88 (n=36)  [4-5]: HE=0.83 (n=18)  [5-26]: HE=0.90 (n=33)
  HE by degree bin:       [4-7]: HE=0.81 (n=56)  [7-8]: HE=0.85 (n=21)  [8-11]: HE=0.88 (n=38)  [11-49]: HE=0.93 (n=35)
  corr(rel_cost, ·): degree=-0.55  intra_degree=-0.32  community_len=+0.25  embeddedness=+0.44

## vote-greedy-seed_1 | lfr-mu0.7/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.865  mean rel-cost=0.135 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.84 (n=52)  [3-4]: HE=0.87 (n=27)  [4-5]: HE=0.86 (n=34)  [5-19]: HE=0.90 (n=37)
  HE by degree bin:       [4-7]: HE=0.82 (n=52)  [7-8]: HE=0.86 (n=27)  [8-11]: HE=0.88 (n=40)  [11-51]: HE=0.93 (n=31)
  corr(rel_cost, ·): degree=-0.59  intra_degree=-0.41  community_len=-0.03  embeddedness=+0.32

## vote-greedy-seed_1 | lfr-n100/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.649  mean rel-cost=0.351 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.71 (n=53)  [4-5]: HE=0.65 (n=34)  [5-6]: HE=0.68 (n=27)  [6-24]: HE=0.54 (n=36)
  HE by degree bin:       [4-6]: HE=0.68 (n=44)  [6-8]: HE=0.60 (n=38)  [8-10]: HE=0.65 (n=39)  [10-33]: HE=0.65 (n=29)
  corr(rel_cost, ·): degree=+0.08  intra_degree=+0.37  community_len=+0.19  embeddedness=+0.57

## vote-greedy-seed_1 | lfr-n1000/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.777  mean rel-cost=0.223 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.76 (n=61)  [4-5]: HE=0.77 (n=21)  [5-7]: HE=0.74 (n=37)  [7-25]: HE=0.86 (n=31)
  HE by degree bin:       [4-6]: HE=0.70 (n=39)  [6-8]: HE=0.73 (n=37)  [8-11]: HE=0.83 (n=41)  [11-31]: HE=0.86 (n=33)
  corr(rel_cost, ·): degree=-0.29  intra_degree=-0.16  community_len=+0.31  embeddedness=+0.32

## vote-greedy-seed_1 | lfr-n2000/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.802  mean rel-cost=0.198 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.80 (n=55)  [4-5]: HE=0.74 (n=21)  [5-8]: HE=0.77 (n=43)  [8-38]: HE=0.89 (n=31)
  HE by degree bin:       [4-7]: HE=0.74 (n=56)  [7-9]: HE=0.77 (n=25)  [9-14]: HE=0.84 (n=38)  [14-48]: HE=0.89 (n=31)
  corr(rel_cost, ·): degree=-0.35  intra_degree=-0.21  community_len=+0.04  embeddedness=+0.30

## vote-greedy-seed_1 | lfr-n250/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.577  mean rel-cost=0.423 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.73 (n=45)  [3-5]: HE=0.51 (n=54)  [5-6]: HE=0.61 (n=16)  [6-30]: HE=0.47 (n=35)
  HE by degree bin:       [4-6]: HE=0.57 (n=47)  [6-8]: HE=0.56 (n=39)  [8-10]: HE=0.59 (n=32)  [10-47]: HE=0.59 (n=32)
  corr(rel_cost, ·): degree=-0.04  intra_degree=+0.22  community_len=+0.16  embeddedness=+0.64

## vote-greedy-seed_1 | lfr-n500/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.658  mean rel-cost=0.342 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.74 (n=46)  [4-6]: HE=0.61 (n=44)  [6-8]: HE=0.57 (n=32)  [8-38]: HE=0.68 (n=28)
  HE by degree bin:       [3-7]: HE=0.65 (n=49)  [7-9]: HE=0.62 (n=41)  [9-11]: HE=0.69 (n=27)  [11-52]: HE=0.69 (n=33)
  corr(rel_cost, ·): degree=-0.11  intra_degree=+0.06  community_len=+0.17  embeddedness=+0.53

## vote-greedy-seed_1 | p2p/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.993  HE=0.551  mean rel-cost=0.446 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.30 (n=85)  [2-4]: HE=0.87 (n=30)  [4-12]: HE=0.88 (n=35)
  HE by degree bin:       [1-3]: HE=0.25 (n=76)  [3-11]: HE=0.83 (n=41)  [11-25]: HE=0.90 (n=33)
  corr(rel_cost, ·): degree=-0.78  intra_degree=-0.66  community_len=-0.14  embeddedness=+0.85

## vote-greedy-seed_1 | polb/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.770  HE=0.273  mean rel-cost=0.648 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.36 (n=103)  [4-6]: HE=0.20 (n=74)  [6-9]: HE=0.22 (n=54)  [9-23]: HE=0.26 (n=69)
  HE by degree bin:       [2-5]: HE=0.28 (n=123)  [5-7]: HE=0.18 (n=51)  [7-10]: HE=0.34 (n=52)  [10-25]: HE=0.28 (n=74)
  corr(rel_cost, ·): degree=-0.12  intra_degree=+0.02  community_len=+0.29  embeddedness=+0.53

## vote-greedy-seed_1 | polblogs/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.720  HE=0.276  mean rel-cost=0.617 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.19 (n=42)  [4-13]: HE=0.55 (n=37)  [13-38]: HE=0.27 (n=34)  [38-139]: HE=0.11 (n=37)
  HE by degree bin:       [1-4]: HE=0.16 (n=39)  [4-14]: HE=0.54 (n=44)  [14-40]: HE=0.25 (n=29)  [40-147]: HE=0.10 (n=38)
  corr(rel_cost, ·): degree=+0.13  intra_degree=+0.18  community_len=+0.06  embeddedness=+0.37

## vote-greedy-seed_1 | pow/greedy τ=0.3 β=0.5 gc=log [node-hiding]

n=300  SR=0.477  budget=1
  feasible   (intra≤1): SR=1.000  (n=95)
  infeasible (intra>1): SR=0.234  (n=205)
  SR by intra-degree bin: [1-2]: 0.66 (n=195)  [2-3]: 0.22 (n=51)  [3-11]: 0.06 (n=54)
  corr(goal, ·): degree=-0.55  intra_degree=-0.58  community_len=-0.10  embeddedness=-0.13

## vote-greedy-seed_1 | pow/greedy τ=0.3 β=1.0 gc=log [node-hiding]

n=300  SR=0.740  budget=2
  feasible   (intra≤2): SR=0.985  (n=195)
  infeasible (intra>2): SR=0.286  (n=105)
  SR by intra-degree bin: [1-2]: 0.98 (n=195)  [2-3]: 0.43 (n=51)  [3-11]: 0.15 (n=54)
  corr(goal, ·): degree=-0.67  intra_degree=-0.71  community_len=-0.00  embeddedness=-0.09

## vote-greedy-seed_1 | pow/greedy τ=0.3 β=2.0 gc=log [node-hiding]

n=300  SR=0.917  budget=5
  feasible   (intra≤5): SR=0.961  (n=279)
  infeasible (intra>5): SR=0.333  (n=21)
  SR by intra-degree bin: [1-2]: 1.00 (n=195)  [2-3]: 1.00 (n=51)  [3-11]: 0.54 (n=54)
  corr(goal, ·): degree=-0.58  intra_degree=-0.62  community_len=+0.03  embeddedness=-0.07

## vote-greedy-seed_1 | pow/greedy τ=0.5 β=0.5 gc=log [node-hiding]

n=300  SR=0.510  budget=1
  feasible   (intra≤1): SR=1.000  (n=95)
  infeasible (intra>1): SR=0.283  (n=205)
  SR by intra-degree bin: [1-2]: 0.70 (n=195)  [2-3]: 0.27 (n=51)  [3-11]: 0.06 (n=54)
  corr(goal, ·): degree=-0.56  intra_degree=-0.58  community_len=-0.04  embeddedness=-0.12

## vote-greedy-seed_1 | pow/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.750  budget=2
  feasible   (intra≤2): SR=0.985  (n=195)
  infeasible (intra>2): SR=0.314  (n=105)
  SR by intra-degree bin: [1-2]: 0.98 (n=195)  [2-3]: 0.49 (n=51)  [3-11]: 0.15 (n=54)
  corr(goal, ·): degree=-0.68  intra_degree=-0.71  community_len=-0.01  embeddedness=-0.08

## vote-greedy-seed_1 | pow/greedy τ=0.5 β=2.0 gc=log [node-hiding]

n=300  SR=0.927  budget=5
  feasible   (intra≤5): SR=0.964  (n=279)
  infeasible (intra>5): SR=0.429  (n=21)
  SR by intra-degree bin: [1-2]: 1.00 (n=195)  [2-3]: 1.00 (n=51)  [3-11]: 0.59 (n=54)
  corr(goal, ·): degree=-0.55  intra_degree=-0.58  community_len=+0.04  embeddedness=-0.06

## vote-greedy-seed_1 | pow/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.157  mean rel-cost=0.894 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.12 (n=195)  [2-3]: HE=0.27 (n=51)  [3-11]: HE=0.19 (n=54)
  HE by degree bin:       [1-2]: HE=0.10 (n=189)  [2-3]: HE=0.28 (n=54)  [3-12]: HE=0.22 (n=57)
  corr(rel_cost, ·): degree=-0.07  intra_degree=-0.00  community_len=-0.09  embeddedness=+0.37

## vote-greedy-seed_1 | pow/greedy τ=0.8 β=0.5 gc=log [node-hiding]

n=300  SR=0.560  budget=1
  feasible   (intra≤1): SR=1.000  (n=95)
  infeasible (intra>1): SR=0.356  (n=205)
  SR by intra-degree bin: [1-2]: 0.74 (n=195)  [2-3]: 0.37 (n=51)  [3-11]: 0.09 (n=54)
  corr(goal, ·): degree=-0.53  intra_degree=-0.57  community_len=-0.05  embeddedness=-0.14

## vote-greedy-seed_1 | pow/greedy τ=0.8 β=1.0 gc=log [node-hiding]

n=300  SR=0.790  budget=2
  feasible   (intra≤2): SR=0.990  (n=195)
  infeasible (intra>2): SR=0.419  (n=105)
  SR by intra-degree bin: [1-2]: 0.99 (n=195)  [2-3]: 0.59 (n=51)  [3-11]: 0.26 (n=54)
  corr(goal, ·): degree=-0.66  intra_degree=-0.68  community_len=+0.03  embeddedness=-0.07

## vote-greedy-seed_1 | pow/greedy τ=0.8 β=2.0 gc=log [node-hiding]

n=300  SR=0.937  budget=5
  feasible   (intra≤5): SR=0.971  (n=279)
  infeasible (intra>5): SR=0.476  (n=21)
  SR by intra-degree bin: [1-2]: 1.00 (n=195)  [2-3]: 1.00 (n=51)  [3-11]: 0.65 (n=54)
  corr(goal, ·): degree=-0.53  intra_degree=-0.56  community_len=+0.05  embeddedness=-0.06

## vote-greedy-seed_1 | vote/greedy τ=0.3 β=0.5 gc=log [node-hiding]

n=300  SR=0.787  budget=3
  feasible   (intra≤3): SR=1.000  (n=170)
  infeasible (intra>3): SR=0.508  (n=130)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.73 (n=63)  [7-36]: 0.30 (n=67)
  corr(goal, ·): degree=-0.53  intra_degree=-0.60  community_len=-0.09  embeddedness=-0.09

## vote-greedy-seed_1 | vote/greedy τ=0.3 β=1.0 gc=log [node-hiding]

n=300  SR=0.867  budget=6
  feasible   (intra≤6): SR=0.977  (n=222)
  infeasible (intra>6): SR=0.551  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.89 (n=63)  [7-36]: 0.51 (n=67)
  corr(goal, ·): degree=-0.58  intra_degree=-0.64  community_len=-0.02  embeddedness=-0.05

## vote-greedy-seed_1 | vote/greedy τ=0.3 β=2.0 gc=log [node-hiding]

n=300  SR=0.973  budget=13
  feasible   (intra≤13): SR=1.000  (n=266)
  infeasible (intra>13): SR=0.765  (n=34)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 1.00 (n=63)  [7-36]: 0.88 (n=67)
  corr(goal, ·): degree=-0.31  intra_degree=-0.37  community_len=+0.01  embeddedness=-0.06

## vote-greedy-seed_1 | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.370  mean rel-cost=0.632 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.41 (n=34)  [3-7]: HE=0.48 (n=63)  [7-36]: HE=0.55 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.45 (n=65)  [4-9]: HE=0.53 (n=63)  [9-49]: HE=0.57 (n=63)
  corr(rel_cost, ·): degree=-0.47  intra_degree=-0.39  community_len=-0.03  embeddedness=+0.58

## vote-greedy-seed_1 | vote/greedy τ=0.5 β=0.5 gc=log [node-hiding]

n=300  SR=0.823  budget=3
  feasible   (intra≤3): SR=1.000  (n=170)
  infeasible (intra>3): SR=0.592  (n=130)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.79 (n=63)  [7-36]: 0.40 (n=67)
  corr(goal, ·): degree=-0.44  intra_degree=-0.56  community_len=-0.12  embeddedness=-0.19

## vote-greedy-seed_1 | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.890  budget=6
  feasible   (intra≤6): SR=0.991  (n=222)
  infeasible (intra>6): SR=0.603  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.94 (n=63)  [7-36]: 0.57 (n=67)
  corr(goal, ·): degree=-0.50  intra_degree=-0.61  community_len=-0.06  embeddedness=-0.15

## vote-greedy-seed_1 | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.887  budget=6
  feasible   (intra≤6): SR=0.986  (n=222)
  infeasible (intra>6): SR=0.603  (n=78)
  SR by intra-degree bin: [1-2]: 0.99 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.94 (n=63)  [7-36]: 0.57 (n=67)
  corr(goal, ·): degree=-0.49  intra_degree=-0.59  community_len=-0.05  embeddedness=-0.12

## vote-greedy-seed_1 | vote/greedy τ=0.5 β=2.0 gc=log [node-hiding]

n=300  SR=0.973  budget=13
  feasible   (intra≤13): SR=1.000  (n=266)
  infeasible (intra>13): SR=0.765  (n=34)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 1.00 (n=63)  [7-36]: 0.88 (n=67)
  corr(goal, ·): degree=-0.31  intra_degree=-0.37  community_len=+0.01  embeddedness=-0.06

## vote-greedy-seed_1 | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=1.000  HE=0.340  mean rel-cost=0.691 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.23 (n=136)  [2-3]: HE=0.43 (n=34)  [3-7]: HE=0.43 (n=63)  [7-36]: HE=0.45 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.43 (n=65)  [4-9]: HE=0.48 (n=63)  [9-49]: HE=0.49 (n=63)
  corr(rel_cost, ·): degree=-0.28  intra_degree=-0.15  community_len=+0.06  embeddedness=+0.62

## vote-greedy-seed_1 | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.389  mean rel-cost=0.614 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.23 (n=136)  [2-3]: HE=0.43 (n=34)  [3-7]: HE=0.52 (n=63)  [7-36]: HE=0.57 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.46 (n=65)  [4-9]: HE=0.57 (n=63)  [9-49]: HE=0.60 (n=63)
  corr(rel_cost, ·): degree=-0.48  intra_degree=-0.38  community_len=-0.00  embeddedness=+0.63

## vote-greedy-seed_1 | vote/greedy τ=0.8 β=0.5 gc=log [node-hiding]

n=300  SR=0.840  budget=3
  feasible   (intra≤3): SR=1.000  (n=170)
  infeasible (intra>3): SR=0.631  (n=130)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.79 (n=63)  [7-36]: 0.48 (n=67)
  corr(goal, ·): degree=-0.37  intra_degree=-0.47  community_len=-0.09  embeddedness=-0.17

## vote-greedy-seed_1 | vote/greedy τ=0.8 β=1.0 gc=log [node-hiding]

n=300  SR=0.930  budget=6
  feasible   (intra≤6): SR=0.991  (n=222)
  infeasible (intra>6): SR=0.756  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.94 (n=63)  [7-36]: 0.75 (n=67)
  corr(goal, ·): degree=-0.35  intra_degree=-0.43  community_len=+0.03  embeddedness=-0.13

## vote-greedy-seed_1 | vote/greedy τ=0.8 β=2.0 gc=log [node-hiding]

n=300  SR=0.987  budget=13
  feasible   (intra≤13): SR=1.000  (n=266)
  infeasible (intra>13): SR=0.882  (n=34)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 1.00 (n=63)  [7-36]: 0.94 (n=67)
  corr(goal, ·): degree=-0.24  intra_degree=-0.28  community_len=+0.09  embeddedness=-0.03

## vote-greedy-seed_1 | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.418  mean rel-cost=0.584 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.24 (n=136)  [2-3]: HE=0.45 (n=34)  [3-7]: HE=0.53 (n=63)  [7-36]: HE=0.66 (n=67)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.49 (n=65)  [4-9]: HE=0.57 (n=63)  [9-49]: HE=0.70 (n=63)
  corr(rel_cost, ·): degree=-0.55  intra_degree=-0.47  community_len=-0.02  embeddedness=+0.59

## vote-greedy-seed_1 | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.870  budget=6
  feasible   (intra≤6): SR=1.000  (n=77)
  infeasible (intra>6): SR=0.435  (n=23)
  SR by intra-degree bin: [1-2]: 1.00 (n=50)  [2-6]: 1.00 (n=27)  [6-36]: 0.43 (n=23)
  corr(goal, ·): degree=-0.58  intra_degree=-0.68  community_len=-0.17  embeddedness=-0.11

## vote-greedy-seed_1 | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.727  HE=0.200  mean rel-cost=0.725 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.18 (n=166)  [3-7]: HE=0.23 (n=69)  [7-45]: HE=0.22 (n=65)
  HE by degree bin:       [1-2]: HE=0.10 (n=109)  [2-4]: HE=0.29 (n=65)  [4-9]: HE=0.29 (n=63)  [9-49]: HE=0.19 (n=63)
  corr(rel_cost, ·): degree=-0.40  intra_degree=-0.30  community_len=-0.07  embeddedness=+0.62

## vote-greedy-seed_1 | vote/walktrap τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.380  mean rel-cost=0.623 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.27 (n=175)  [3-6]: HE=0.62 (n=52)  [6-44]: HE=0.47 (n=73)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.47 (n=65)  [4-9]: HE=0.60 (n=63)  [9-49]: HE=0.50 (n=63)
  corr(rel_cost, ·): degree=-0.24  intra_degree=-0.07  community_len=+0.09  embeddedness=+0.68

## vote-greedy-seed_1 | words/greedy τ=0.3 β=0.5 gc=log [node-hiding]

n=300  SR=0.953  budget=3
  feasible   (intra≤3): SR=1.000  (n=178)
  infeasible (intra>3): SR=0.885  (n=122)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 0.94 (n=67)  [5-12]: 0.82 (n=55)
  corr(goal, ·): degree=-0.26  intra_degree=-0.37  community_len=-0.15  embeddedness=+0.01

## vote-greedy-seed_1 | words/greedy τ=0.3 β=1.0 gc=log [node-hiding]

n=300  SR=1.000  budget=7
  feasible   (intra≤7): SR=1.000  (n=274)
  infeasible (intra>7): SR=1.000  (n=26)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 1.00 (n=55)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## vote-greedy-seed_1 | words/greedy τ=0.3 β=2.0 gc=log [node-hiding]

n=300  SR=1.000  budget=15
  feasible   (intra≤15): SR=1.000  (n=300)
  infeasible (intra>15): SR=nan  (n=0)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 1.00 (n=55)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## vote-greedy-seed_1 | words/greedy τ=0.5 β=0.5 gc=log [node-hiding]

n=300  SR=0.983  budget=3
  feasible   (intra≤3): SR=1.000  (n=178)
  infeasible (intra>3): SR=0.959  (n=122)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 0.96 (n=67)  [5-12]: 0.96 (n=55)
  corr(goal, ·): degree=-0.21  intra_degree=-0.20  community_len=-0.11  embeddedness=+0.05

## vote-greedy-seed_1 | words/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=1.000  budget=7
  feasible   (intra≤7): SR=1.000  (n=274)
  infeasible (intra>7): SR=1.000  (n=26)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 1.00 (n=55)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## vote-greedy-seed_1 | words/greedy τ=0.5 β=2.0 gc=log [node-hiding]

n=300  SR=1.000  budget=15
  feasible   (intra≤15): SR=1.000  (n=300)
  infeasible (intra>15): SR=nan  (n=0)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 1.00 (n=55)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## vote-greedy-seed_1 | words/greedy τ=0.8 β=0.5 gc=log [node-hiding]

n=300  SR=1.000  budget=3
  feasible   (intra≤3): SR=1.000  (n=178)
  infeasible (intra>3): SR=1.000  (n=122)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 1.00 (n=55)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## vote-greedy-seed_1 | words/greedy τ=0.8 β=1.0 gc=log [node-hiding]

n=300  SR=1.000  budget=7
  feasible   (intra≤7): SR=1.000  (n=274)
  infeasible (intra>7): SR=1.000  (n=26)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 1.00 (n=55)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## vote-greedy-seed_1 | words/greedy τ=0.8 β=2.0 gc=log [node-hiding]

n=300  SR=1.000  budget=15
  feasible   (intra≤15): SR=1.000  (n=300)
  infeasible (intra>15): SR=nan  (n=0)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 1.00 (n=55)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## vote-greedy-seed_1 | words/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.833  HE=0.547  mean rel-cost=0.344 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.42 (n=110)  [2-3]: HE=0.71 (n=65)  [3-4]: HE=0.60 (n=53)  [4-16]: HE=0.56 (n=72)
  HE by degree bin:       [1-3]: HE=0.30 (n=83)  [3-6]: HE=0.68 (n=82)  [6-10]: HE=0.73 (n=68)  [10-49]: HE=0.51 (n=67)
  corr(rel_cost, ·): degree=-0.58  intra_degree=-0.55  community_len=-0.10  embeddedness=+0.75

## vote-greedy-seed_1_L1 | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.321  mean rel-cost=0.683 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.38 (n=34)  [3-7]: HE=0.43 (n=63)  [7-36]: HE=0.41 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.44 (n=65)  [4-9]: HE=0.42 (n=63)  [9-49]: HE=0.46 (n=63)
  corr(rel_cost, ·): degree=-0.35  intra_degree=-0.24  community_len=+0.10  embeddedness=+0.61

## vote-greedy-seed_1_L1 | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.857  budget=6
  feasible   (intra≤6): SR=0.991  (n=222)
  infeasible (intra>6): SR=0.474  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.90 (n=63)  [7-36]: 0.45 (n=67)
  corr(goal, ·): degree=-0.47  intra_degree=-0.59  community_len=-0.16  embeddedness=-0.19

## vote-greedy-seed_1_L1 | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=1.000  HE=0.317  mean rel-cost=0.739 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.41 (n=34)  [3-7]: HE=0.45 (n=63)  [7-36]: HE=0.34 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.43 (n=65)  [4-9]: HE=0.47 (n=63)  [9-49]: HE=0.39 (n=63)
  corr(rel_cost, ·): degree=-0.16  intra_degree=-0.02  community_len=+0.16  embeddedness=+0.62

## vote-greedy-seed_1_L1 | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.355  mean rel-cost=0.647 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.41 (n=34)  [3-7]: HE=0.50 (n=63)  [7-36]: HE=0.46 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.46 (n=65)  [4-9]: HE=0.50 (n=63)  [9-49]: HE=0.52 (n=63)
  corr(rel_cost, ·): degree=-0.38  intra_degree=-0.26  community_len=+0.10  embeddedness=+0.66

## vote-greedy-seed_1_L1 | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.452  mean rel-cost=0.549 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.24 (n=136)  [2-3]: HE=0.53 (n=34)  [3-7]: HE=0.64 (n=63)  [7-36]: HE=0.67 (n=67)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.54 (n=65)  [4-9]: HE=0.70 (n=63)  [9-49]: HE=0.67 (n=63)
  corr(rel_cost, ·): degree=-0.47  intra_degree=-0.40  community_len=-0.10  embeddedness=+0.50

## vote-greedy-seed_1_L1 | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.790  budget=6
  feasible   (intra≤6): SR=0.896  (n=77)
  infeasible (intra>6): SR=0.435  (n=23)
  SR by intra-degree bin: [1-2]: 0.94 (n=50)  [2-6]: 0.81 (n=27)  [6-36]: 0.43 (n=23)
  corr(goal, ·): degree=-0.39  intra_degree=-0.48  community_len=+0.04  embeddedness=-0.05

## vote-greedy-seed_1_L3 | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.990  HE=0.394  mean rel-cost=0.675 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.39 (n=34)  [3-7]: HE=0.50 (n=63)  [7-36]: HE=0.66 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.42 (n=65)  [4-9]: HE=0.57 (n=63)  [9-49]: HE=0.66 (n=63)
  corr(rel_cost, ·): degree=-0.35  intra_degree=-0.32  community_len=-0.26  embeddedness=+0.29

## vote-greedy-seed_1_L3 | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.917  budget=6
  feasible   (intra≤6): SR=0.973  (n=222)
  infeasible (intra>6): SR=0.756  (n=78)
  SR by intra-degree bin: [1-2]: 0.99 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.87 (n=63)  [7-36]: 0.76 (n=67)
  corr(goal, ·): degree=-0.24  intra_degree=-0.31  community_len=-0.02  embeddedness=-0.12

## vote-greedy-seed_1_L3 | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.993  HE=0.374  mean rel-cost=0.738 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.39 (n=34)  [3-7]: HE=0.47 (n=63)  [7-36]: HE=0.60 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.42 (n=65)  [4-9]: HE=0.55 (n=63)  [9-49]: HE=0.59 (n=63)
  corr(rel_cost, ·): degree=-0.28  intra_degree=-0.26  community_len=-0.22  embeddedness=+0.28

## vote-greedy-seed_1_L3 | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.997  HE=0.409  mean rel-cost=0.662 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.39 (n=34)  [3-7]: HE=0.52 (n=63)  [7-36]: HE=0.71 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.42 (n=65)  [4-9]: HE=0.58 (n=63)  [9-49]: HE=0.73 (n=63)
  corr(rel_cost, ·): degree=-0.41  intra_degree=-0.38  community_len=-0.25  embeddedness=+0.32

## vote-greedy-seed_1_L3 | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.997  HE=0.426  mean rel-cost=0.624 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.40 (n=34)  [3-7]: HE=0.52 (n=63)  [7-36]: HE=0.76 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.43 (n=65)  [4-9]: HE=0.60 (n=63)  [9-49]: HE=0.78 (n=63)
  corr(rel_cost, ·): degree=-0.52  intra_degree=-0.48  community_len=-0.23  embeddedness=+0.39

## vote-greedy-seed_1_L3 | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.910  budget=6
  feasible   (intra≤6): SR=0.974  (n=77)
  infeasible (intra>6): SR=0.696  (n=23)
  SR by intra-degree bin: [1-2]: 0.98 (n=50)  [2-6]: 0.96 (n=27)  [6-36]: 0.70 (n=23)
  corr(goal, ·): degree=-0.29  intra_degree=-0.34  community_len=-0.04  embeddedness=+0.04

## vote-greedy-seed_1_beta1.0 | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.947  HE=0.330  mean rel-cost=0.712 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.32 (n=34)  [3-7]: HE=0.42 (n=63)  [7-36]: HE=0.49 (n=67)
  HE by degree bin:       [1-2]: HE=0.16 (n=109)  [2-4]: HE=0.34 (n=65)  [4-9]: HE=0.47 (n=63)  [9-49]: HE=0.49 (n=63)
  corr(rel_cost, ·): degree=-0.16  intra_degree=-0.16  community_len=-0.27  embeddedness=+0.16

## vote-greedy-seed_1_beta1.0 | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.943  budget=6
  feasible   (intra≤6): SR=0.995  (n=222)
  infeasible (intra>6): SR=0.795  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.98 (n=63)  [7-36]: 0.76 (n=67)
  corr(goal, ·): degree=-0.41  intra_degree=-0.47  community_len=-0.07  embeddedness=-0.06

## vote-greedy-seed_1_beta1.0 | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.987  HE=0.345  mean rel-cost=0.772 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.32 (n=34)  [3-7]: HE=0.37 (n=63)  [7-36]: HE=0.60 (n=67)
  HE by degree bin:       [1-2]: HE=0.16 (n=109)  [2-4]: HE=0.31 (n=65)  [4-9]: HE=0.44 (n=63)  [9-49]: HE=0.62 (n=63)
  corr(rel_cost, ·): degree=-0.30  intra_degree=-0.25  community_len=-0.24  embeddedness=+0.31

## vote-greedy-seed_1_beta1.0 | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.997  HE=0.381  mean rel-cost=0.681 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.34 (n=34)  [3-7]: HE=0.48 (n=63)  [7-36]: HE=0.66 (n=67)
  HE by degree bin:       [1-2]: HE=0.16 (n=109)  [2-4]: HE=0.34 (n=65)  [4-9]: HE=0.53 (n=63)  [9-49]: HE=0.67 (n=63)
  corr(rel_cost, ·): degree=-0.42  intra_degree=-0.37  community_len=-0.28  embeddedness=+0.34

## vote-greedy-seed_1_beta1.0 | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.997  HE=0.412  mean rel-cost=0.632 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.23 (n=136)  [2-3]: HE=0.35 (n=34)  [3-7]: HE=0.48 (n=63)  [7-36]: HE=0.75 (n=67)
  HE by degree bin:       [1-2]: HE=0.16 (n=109)  [2-4]: HE=0.36 (n=65)  [4-9]: HE=0.53 (n=63)  [9-49]: HE=0.78 (n=63)
  corr(rel_cost, ·): degree=-0.56  intra_degree=-0.52  community_len=-0.22  embeddedness=+0.37

## vote-greedy-seed_1_beta1.0 | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.880  budget=6
  feasible   (intra≤6): SR=0.974  (n=77)
  infeasible (intra>6): SR=0.565  (n=23)
  SR by intra-degree bin: [1-2]: 0.96 (n=50)  [2-6]: 1.00 (n=27)  [6-36]: 0.57 (n=23)
  corr(goal, ·): degree=-0.56  intra_degree=-0.60  community_len=-0.05  embeddedness=+0.07

## vote-greedy-seed_1_enc-gcn | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.993  HE=0.339  mean rel-cost=0.846 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.19 (n=136)  [2-3]: HE=0.32 (n=34)  [3-7]: HE=0.46 (n=63)  [7-36]: HE=0.53 (n=67)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.35 (n=65)  [4-9]: HE=0.50 (n=63)  [9-49]: HE=0.52 (n=63)
  corr(rel_cost, ·): degree=-0.23  intra_degree=-0.21  community_len=-0.44  embeddedness=+0.20

## vote-greedy-seed_1_enc-gcn | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.837  budget=6
  feasible   (intra≤6): SR=0.937  (n=222)
  infeasible (intra>6): SR=0.551  (n=78)
  SR by intra-degree bin: [1-2]: 0.96 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.81 (n=63)  [7-36]: 0.52 (n=67)
  corr(goal, ·): degree=-0.49  intra_degree=-0.53  community_len=+0.15  embeddedness=-0.01

## vote-greedy-seed_1_enc-gcn | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.997  HE=0.307  mean rel-cost=0.867 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.20 (n=136)  [2-3]: HE=0.34 (n=34)  [3-7]: HE=0.39 (n=63)  [7-36]: HE=0.42 (n=67)
  HE by degree bin:       [1-2]: HE=0.15 (n=109)  [2-4]: HE=0.34 (n=65)  [4-9]: HE=0.45 (n=63)  [9-49]: HE=0.41 (n=63)
  corr(rel_cost, ·): degree=-0.16  intra_degree=-0.13  community_len=-0.33  embeddedness=+0.20

## vote-greedy-seed_1_enc-gcn | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.351  mean rel-cost=0.731 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.35 (n=34)  [3-7]: HE=0.47 (n=63)  [7-36]: HE=0.54 (n=67)
  HE by degree bin:       [1-2]: HE=0.15 (n=109)  [2-4]: HE=0.36 (n=65)  [4-9]: HE=0.53 (n=63)  [9-49]: HE=0.53 (n=63)
  corr(rel_cost, ·): degree=-0.27  intra_degree=-0.23  community_len=-0.32  embeddedness=+0.25

## vote-greedy-seed_1_enc-gcn | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.398  mean rel-cost=0.633 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.23 (n=136)  [2-3]: HE=0.35 (n=34)  [3-7]: HE=0.50 (n=63)  [7-36]: HE=0.66 (n=67)
  HE by degree bin:       [1-2]: HE=0.16 (n=109)  [2-4]: HE=0.38 (n=65)  [4-9]: HE=0.56 (n=63)  [9-49]: HE=0.67 (n=63)
  corr(rel_cost, ·): degree=-0.46  intra_degree=-0.41  community_len=-0.21  embeddedness=+0.41

## vote-greedy-seed_1_enc-gcn | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.800  budget=6
  feasible   (intra≤6): SR=0.935  (n=77)
  infeasible (intra>6): SR=0.348  (n=23)
  SR by intra-degree bin: [1-2]: 0.94 (n=50)  [2-6]: 0.93 (n=27)  [6-36]: 0.35 (n=23)
  corr(goal, ·): degree=-0.65  intra_degree=-0.67  community_len=+0.07  embeddedness=+0.06

## vote-greedy-seed_1_enc-sage | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.987  HE=0.361  mean rel-cost=0.652 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.20 (n=136)  [2-3]: HE=0.37 (n=34)  [3-7]: HE=0.46 (n=63)  [7-36]: HE=0.59 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.42 (n=65)  [4-9]: HE=0.54 (n=63)  [9-49]: HE=0.56 (n=63)
  corr(rel_cost, ·): degree=-0.38  intra_degree=-0.33  community_len=-0.05  embeddedness=+0.37

## vote-greedy-seed_1_enc-sage | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.913  budget=6
  feasible   (intra≤6): SR=0.986  (n=222)
  infeasible (intra>6): SR=0.705  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 0.94 (n=34)  [3-7]: 0.94 (n=63)  [7-36]: 0.70 (n=67)
  corr(goal, ·): degree=-0.33  intra_degree=-0.40  community_len=-0.01  embeddedness=-0.05

## vote-greedy-seed_1_enc-sage | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.993  HE=0.347  mean rel-cost=0.727 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.35 (n=34)  [3-7]: HE=0.41 (n=63)  [7-36]: HE=0.56 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.41 (n=65)  [4-9]: HE=0.49 (n=63)  [9-49]: HE=0.54 (n=63)
  corr(rel_cost, ·): degree=-0.24  intra_degree=-0.21  community_len=-0.09  embeddedness=+0.29

## vote-greedy-seed_1_enc-sage | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.997  HE=0.385  mean rel-cost=0.629 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.39 (n=34)  [3-7]: HE=0.51 (n=63)  [7-36]: HE=0.62 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.42 (n=65)  [4-9]: HE=0.59 (n=63)  [9-49]: HE=0.61 (n=63)
  corr(rel_cost, ·): degree=-0.43  intra_degree=-0.36  community_len=-0.03  embeddedness=+0.48

## vote-greedy-seed_1_enc-sage | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.411  mean rel-cost=0.599 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.41 (n=34)  [3-7]: HE=0.54 (n=63)  [7-36]: HE=0.67 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.44 (n=65)  [4-9]: HE=0.61 (n=63)  [9-49]: HE=0.68 (n=63)
  corr(rel_cost, ·): degree=-0.53  intra_degree=-0.46  community_len=-0.03  embeddedness=+0.51

## vote-greedy-seed_1_enc-sage | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.820  budget=6
  feasible   (intra≤6): SR=0.896  (n=77)
  infeasible (intra>6): SR=0.565  (n=23)
  SR by intra-degree bin: [1-2]: 0.88 (n=50)  [2-6]: 0.93 (n=27)  [6-36]: 0.57 (n=23)
  corr(goal, ·): degree=-0.25  intra_degree=-0.31  community_len=+0.09  embeddedness=-0.00

## vote-greedy-seed_1_gated | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.363  mean rel-cost=0.637 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.25 (n=136)  [2-3]: HE=0.46 (n=34)  [3-7]: HE=0.46 (n=63)  [7-36]: HE=0.45 (n=67)
  HE by degree bin:       [1-2]: HE=0.16 (n=109)  [2-4]: HE=0.49 (n=65)  [4-9]: HE=0.45 (n=63)  [9-49]: HE=0.49 (n=63)
  corr(rel_cost, ·): degree=-0.35  intra_degree=-0.24  community_len=-0.01  embeddedness=+0.56

## vote-greedy-seed_1_gated | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.867  budget=6
  feasible   (intra≤6): SR=0.995  (n=222)
  infeasible (intra>6): SR=0.500  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.94 (n=63)  [7-36]: 0.46 (n=67)
  corr(goal, ·): degree=-0.48  intra_degree=-0.60  community_len=-0.16  embeddedness=-0.17

## vote-greedy-seed_1_gated | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=1.000  HE=0.361  mean rel-cost=0.675 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.26 (n=136)  [2-3]: HE=0.48 (n=34)  [3-7]: HE=0.47 (n=63)  [7-36]: HE=0.40 (n=67)
  HE by degree bin:       [1-2]: HE=0.17 (n=109)  [2-4]: HE=0.48 (n=65)  [4-9]: HE=0.49 (n=63)  [9-49]: HE=0.45 (n=63)
  corr(rel_cost, ·): degree=-0.15  intra_degree=-0.00  community_len=+0.06  embeddedness=+0.59

## vote-greedy-seed_1_gated | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.402  mean rel-cost=0.598 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.26 (n=136)  [2-3]: HE=0.48 (n=34)  [3-7]: HE=0.53 (n=63)  [7-36]: HE=0.52 (n=67)
  HE by degree bin:       [1-2]: HE=0.17 (n=109)  [2-4]: HE=0.51 (n=65)  [4-9]: HE=0.53 (n=63)  [9-49]: HE=0.58 (n=63)
  corr(rel_cost, ·): degree=-0.40  intra_degree=-0.29  community_len=-0.00  embeddedness=+0.61

## vote-greedy-seed_1_gated | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.439  mean rel-cost=0.561 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.27 (n=136)  [2-3]: HE=0.50 (n=34)  [3-7]: HE=0.56 (n=63)  [7-36]: HE=0.64 (n=67)
  HE by degree bin:       [1-2]: HE=0.17 (n=109)  [2-4]: HE=0.53 (n=65)  [4-9]: HE=0.57 (n=63)  [9-49]: HE=0.69 (n=63)
  corr(rel_cost, ·): degree=-0.48  intra_degree=-0.40  community_len=-0.06  embeddedness=+0.55

## vote-greedy-seed_1_gated | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.830  budget=6
  feasible   (intra≤6): SR=0.987  (n=77)
  infeasible (intra>6): SR=0.304  (n=23)
  SR by intra-degree bin: [1-2]: 1.00 (n=50)  [2-6]: 0.96 (n=27)  [6-36]: 0.30 (n=23)
  corr(goal, ·): degree=-0.70  intra_degree=-0.77  community_len=-0.23  embeddedness=-0.06

## vote-greedy-seed_1_h256 | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.920  HE=0.352  mean rel-cost=0.814 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.33 (n=34)  [3-7]: HE=0.46 (n=63)  [7-36]: HE=0.54 (n=67)
  HE by degree bin:       [1-2]: HE=0.14 (n=109)  [2-4]: HE=0.37 (n=65)  [4-9]: HE=0.54 (n=63)  [9-49]: HE=0.51 (n=63)
  corr(rel_cost, ·): degree=-0.18  intra_degree=-0.13  community_len=-0.32  embeddedness=+0.29

## vote-greedy-seed_1_h256 | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.850  budget=6
  feasible   (intra≤6): SR=0.914  (n=222)
  infeasible (intra>6): SR=0.667  (n=78)
  SR by intra-degree bin: [1-2]: 0.96 (n=136)  [2-3]: 0.91 (n=34)  [3-7]: 0.79 (n=63)  [7-36]: 0.66 (n=67)
  corr(goal, ·): degree=-0.26  intra_degree=-0.30  community_len=+0.11  embeddedness=-0.12

## vote-greedy-seed_1_h256 | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.910  HE=0.327  mean rel-cost=0.880 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.29 (n=34)  [3-7]: HE=0.37 (n=63)  [7-36]: HE=0.52 (n=67)
  HE by degree bin:       [1-2]: HE=0.14 (n=109)  [2-4]: HE=0.37 (n=65)  [4-9]: HE=0.45 (n=63)  [9-49]: HE=0.48 (n=63)
  corr(rel_cost, ·): degree=-0.15  intra_degree=-0.11  community_len=-0.31  embeddedness=+0.23

## vote-greedy-seed_1_h256 | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.920  HE=0.372  mean rel-cost=0.777 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.34 (n=34)  [3-7]: HE=0.48 (n=63)  [7-36]: HE=0.59 (n=67)
  HE by degree bin:       [1-2]: HE=0.14 (n=109)  [2-4]: HE=0.39 (n=65)  [4-9]: HE=0.57 (n=63)  [9-49]: HE=0.56 (n=63)
  corr(rel_cost, ·): degree=-0.20  intra_degree=-0.14  community_len=-0.29  embeddedness=+0.33

## vote-greedy-seed_1_h256 | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.950  HE=0.393  mean rel-cost=0.728 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.24 (n=136)  [2-3]: HE=0.36 (n=34)  [3-7]: HE=0.50 (n=63)  [7-36]: HE=0.62 (n=67)
  HE by degree bin:       [1-2]: HE=0.14 (n=109)  [2-4]: HE=0.42 (n=65)  [4-9]: HE=0.58 (n=63)  [9-49]: HE=0.61 (n=63)
  corr(rel_cost, ·): degree=-0.27  intra_degree=-0.22  community_len=-0.25  embeddedness=+0.36

## vote-greedy-seed_1_h256 | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.800  budget=6
  feasible   (intra≤6): SR=0.870  (n=77)
  infeasible (intra>6): SR=0.565  (n=23)
  SR by intra-degree bin: [1-2]: 0.88 (n=50)  [2-6]: 0.85 (n=27)  [6-36]: 0.57 (n=23)
  corr(goal, ·): degree=-0.25  intra_degree=-0.26  community_len=+0.22  embeddedness=-0.06

## vote-greedy-seed_1_h64 | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.983  HE=0.287  mean rel-cost=0.756 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.18 (n=136)  [2-3]: HE=0.29 (n=34)  [3-7]: HE=0.40 (n=63)  [7-36]: HE=0.39 (n=67)
  HE by degree bin:       [1-2]: HE=0.09 (n=109)  [2-4]: HE=0.36 (n=65)  [4-9]: HE=0.40 (n=63)  [9-49]: HE=0.44 (n=63)
  corr(rel_cost, ·): degree=-0.28  intra_degree=-0.20  community_len=-0.07  embeddedness=+0.41

## vote-greedy-seed_1_h64 | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.833  budget=6
  feasible   (intra≤6): SR=0.973  (n=222)
  infeasible (intra>6): SR=0.436  (n=78)
  SR by intra-degree bin: [1-2]: 0.98 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.87 (n=63)  [7-36]: 0.42 (n=67)
  corr(goal, ·): degree=-0.44  intra_degree=-0.56  community_len=-0.13  embeddedness=-0.18

## vote-greedy-seed_1_h64 | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.993  HE=0.296  mean rel-cost=0.883 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.19 (n=136)  [2-3]: HE=0.33 (n=34)  [3-7]: HE=0.44 (n=63)  [7-36]: HE=0.35 (n=67)
  HE by degree bin:       [1-2]: HE=0.09 (n=109)  [2-4]: HE=0.37 (n=65)  [4-9]: HE=0.47 (n=63)  [9-49]: HE=0.40 (n=63)
  corr(rel_cost, ·): degree=-0.12  intra_degree=-0.02  community_len=-0.05  embeddedness=+0.38

## vote-greedy-seed_1_h64 | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.327  mean rel-cost=0.716 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.20 (n=136)  [2-3]: HE=0.33 (n=34)  [3-7]: HE=0.48 (n=63)  [7-36]: HE=0.45 (n=67)
  HE by degree bin:       [1-2]: HE=0.09 (n=109)  [2-4]: HE=0.39 (n=65)  [4-9]: HE=0.49 (n=63)  [9-49]: HE=0.50 (n=63)
  corr(rel_cost, ·): degree=-0.34  intra_degree=-0.24  community_len=-0.03  embeddedness=+0.58

## vote-greedy-seed_1_h64 | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.436  mean rel-cost=0.595 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.23 (n=136)  [2-3]: HE=0.43 (n=34)  [3-7]: HE=0.62 (n=63)  [7-36]: HE=0.69 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.47 (n=65)  [4-9]: HE=0.69 (n=63)  [9-49]: HE=0.69 (n=63)
  corr(rel_cost, ·): degree=-0.43  intra_degree=-0.38  community_len=-0.16  embeddedness=+0.45

## vote-greedy-seed_1_h64 | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.760  budget=6
  feasible   (intra≤6): SR=0.870  (n=77)
  infeasible (intra>6): SR=0.391  (n=23)
  SR by intra-degree bin: [1-2]: 0.92 (n=50)  [2-6]: 0.78 (n=27)  [6-36]: 0.39 (n=23)
  corr(goal, ·): degree=-0.38  intra_degree=-0.46  community_len=+0.03  embeddedness=+0.01

## vote-greedy-seed_1_itdual | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.857  budget=6
  feasible   (intra≤6): SR=0.991  (n=222)
  infeasible (intra>6): SR=0.474  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.92 (n=63)  [7-36]: 0.43 (n=67)
  corr(goal, ·): degree=-0.48  intra_degree=-0.61  community_len=-0.15  embeddedness=-0.20

## vote-greedy-seed_1_itdual | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.367  mean rel-cost=0.691 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.23 (n=136)  [2-3]: HE=0.45 (n=34)  [3-7]: HE=0.50 (n=63)  [7-36]: HE=0.48 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.47 (n=65)  [4-9]: HE=0.51 (n=63)  [9-49]: HE=0.54 (n=63)
  corr(rel_cost, ·): degree=-0.37  intra_degree=-0.28  community_len=-0.05  embeddedness=+0.58

## vote-greedy-seed_1_itsingle | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.907  budget=6
  feasible   (intra≤6): SR=0.977  (n=222)
  infeasible (intra>6): SR=0.705  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 0.97 (n=34)  [3-7]: 0.90 (n=63)  [7-36]: 0.69 (n=67)
  corr(goal, ·): degree=-0.38  intra_degree=-0.42  community_len=+0.07  embeddedness=-0.03

## vote-greedy-seed_1_itsingle | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.993  HE=0.375  mean rel-cost=0.726 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.23 (n=136)  [2-3]: HE=0.31 (n=34)  [3-7]: HE=0.45 (n=63)  [7-36]: HE=0.63 (n=67)
  HE by degree bin:       [1-2]: HE=0.15 (n=109)  [2-4]: HE=0.39 (n=65)  [4-9]: HE=0.49 (n=63)  [9-49]: HE=0.64 (n=63)
  corr(rel_cost, ·): degree=-0.40  intra_degree=-0.37  community_len=-0.42  embeddedness=+0.32

## vote-greedy-seed_1_remfirst | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.323  mean rel-cost=0.685 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.34 (n=34)  [3-7]: HE=0.42 (n=63)  [7-36]: HE=0.43 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.42 (n=65)  [4-9]: HE=0.42 (n=63)  [9-49]: HE=0.48 (n=63)
  corr(rel_cost, ·): degree=-0.34  intra_degree=-0.24  community_len=+0.08  embeddedness=+0.57

## vote-greedy-seed_1_remfirst | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.853  budget=6
  feasible   (intra≤6): SR=0.986  (n=222)
  infeasible (intra>6): SR=0.474  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 0.97 (n=34)  [3-7]: 0.90 (n=63)  [7-36]: 0.45 (n=67)
  corr(goal, ·): degree=-0.46  intra_degree=-0.58  community_len=-0.15  embeddedness=-0.18

## vote-greedy-seed_1_remfirst | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=1.000  HE=0.323  mean rel-cost=0.739 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.23 (n=136)  [2-3]: HE=0.36 (n=34)  [3-7]: HE=0.45 (n=63)  [7-36]: HE=0.37 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.41 (n=65)  [4-9]: HE=0.48 (n=63)  [9-49]: HE=0.42 (n=63)
  corr(rel_cost, ·): degree=-0.19  intra_degree=-0.06  community_len=+0.14  embeddedness=+0.61

## vote-greedy-seed_1_remfirst | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.364  mean rel-cost=0.638 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.23 (n=136)  [2-3]: HE=0.36 (n=34)  [3-7]: HE=0.50 (n=63)  [7-36]: HE=0.50 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.44 (n=65)  [4-9]: HE=0.51 (n=63)  [9-49]: HE=0.56 (n=63)
  corr(rel_cost, ·): degree=-0.42  intra_degree=-0.30  community_len=+0.09  embeddedness=+0.66

## vote-greedy-seed_1_remfirst | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.451  mean rel-cost=0.551 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.25 (n=136)  [2-3]: HE=0.48 (n=34)  [3-7]: HE=0.64 (n=63)  [7-36]: HE=0.66 (n=67)
  HE by degree bin:       [1-2]: HE=0.14 (n=109)  [2-4]: HE=0.52 (n=65)  [4-9]: HE=0.69 (n=63)  [9-49]: HE=0.67 (n=63)
  corr(rel_cost, ·): degree=-0.47  intra_degree=-0.41  community_len=-0.08  embeddedness=+0.51

## vote-greedy-seed_1_remfirst | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.780  budget=6
  feasible   (intra≤6): SR=0.896  (n=77)
  infeasible (intra>6): SR=0.391  (n=23)
  SR by intra-degree bin: [1-2]: 0.92 (n=50)  [2-6]: 0.85 (n=27)  [6-36]: 0.39 (n=23)
  corr(goal, ·): degree=-0.40  intra_degree=-0.49  community_len=+0.01  embeddedness=-0.06

## vote-greedy-seed_2 | ca-grqc/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.460  HE=0.136  mean rel-cost=0.861 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.12 (n=60)  [2-3]: HE=0.13 (n=21)  [3-6]: HE=0.16 (n=31)  [6-61]: HE=0.14 (n=38)
  HE by degree bin:       [1-2]: HE=0.08 (n=53)  [2-3]: HE=0.19 (n=25)  [3-7]: HE=0.21 (n=34)  [7-62]: HE=0.11 (n=38)
  corr(rel_cost, ·): degree=+0.15  intra_degree=+0.17  community_len=-0.08  embeddedness=+0.17

## vote-greedy-seed_2 | celegans/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.427  HE=0.228  mean rel-cost=0.549 (over successes)
  HE by intra-degree bin: [1-5]: HE=0.23 (n=93)  [5-8]: HE=0.25 (n=69)  [8-12]: HE=0.23 (n=72)  [12-44]: HE=0.20 (n=66)
  HE by degree bin:       [1-8]: HE=0.16 (n=84)  [8-12]: HE=0.21 (n=78)  [12-17]: HE=0.19 (n=67)  [17-134]: HE=0.37 (n=71)
  corr(rel_cost, ·): degree=-0.39  intra_degree=-0.26  community_len=-0.11  embeddedness=+0.58

## vote-greedy-seed_2 | email/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.287  HE=0.078  mean rel-cost=1.303 (over successes)
  HE by intra-degree bin: [1-6]: HE=0.09 (n=38)  [6-18]: HE=0.09 (n=42)  [18-27]: HE=0.08 (n=32)  [27-76]: HE=0.05 (n=38)
  HE by degree bin:       [1-8]: HE=0.05 (n=39)  [8-25]: HE=0.11 (n=36)  [25-43]: HE=0.06 (n=41)  [43-175]: HE=0.10 (n=34)
  corr(rel_cost, ·): degree=-0.32  intra_degree=-0.25  community_len=-0.43  embeddedness=+0.55

## vote-greedy-seed_2 | fb-75/louvain τ=0.5 β=1.0 gc=1 [node-hiding]

n=100  SR=0.430  budget=68
  feasible   (intra≤68): SR=0.500  (n=78)
  infeasible (intra>68): SR=0.182  (n=22)
  SR by intra-degree bin: [1-12]: 0.64 (n=25)  [12-30]: 0.50 (n=26)  [30-62]: 0.40 (n=25)  [62-242]: 0.17 (n=24)
  corr(goal, ·): degree=-0.23  intra_degree=-0.33  community_len=-0.35  embeddedness=-0.39

## vote-greedy-seed_2 | fb-75/louvain τ=0.5 β=None gc=1 [node-hiding]

n=100  coverage=0.410  HE=0.304  mean rel-cost=0.333 (over successes)
  HE by intra-degree bin: [1-12]: HE=0.42 (n=27)  [12-30]: HE=0.46 (n=23)  [30-67]: HE=0.29 (n=26)  [67-241]: HE=0.04 (n=24)
  HE by degree bin:       [1-20]: HE=0.35 (n=25)  [20-54]: HE=0.26 (n=25)  [54-104]: HE=0.45 (n=25)  [104-421]: HE=0.16 (n=25)
  corr(rel_cost, ·): degree=-0.31  intra_degree=-0.13  community_len=+0.29  embeddedness=+0.64

## vote-greedy-seed_2 | football/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.123  HE=0.038  mean rel-cost=0.818 (over successes)
  HE by intra-degree bin: [3-7]: HE=0.14 (n=79)  [7-8]: HE=0.00 (n=161)  [8-11]: HE=0.01 (n=60)
  HE by degree bin:       [7-10]: HE=0.08 (n=95)  [10-11]: HE=0.02 (n=180)  [11-12]: HE=0.00 (n=25)
  corr(rel_cost, ·): degree=+0.32  intra_degree=+0.53  community_len=-0.27  embeddedness=+0.45

## vote-greedy-seed_2 | kar/greedy τ=0.3 β=0.5 gc=log [node-hiding]

n=300  SR=0.503  budget=2
  feasible   (intra≤2): SR=0.898  (n=118)
  infeasible (intra>2): SR=0.247  (n=182)
  SR by intra-degree bin: [1-2]: 0.90 (n=118)  [2-3]: 0.36 (n=88)  [3-4]: 0.25 (n=32)  [4-14]: 0.08 (n=62)
  corr(goal, ·): degree=-0.48  intra_degree=-0.52  community_len=+0.45  embeddedness=-0.18

## vote-greedy-seed_2 | kar/greedy τ=0.3 β=1.0 gc=log [node-hiding]

n=300  SR=0.600  budget=4
  feasible   (intra≤4): SR=0.681  (n=238)
  infeasible (intra>4): SR=0.290  (n=62)
  SR by intra-degree bin: [1-2]: 0.90 (n=118)  [2-3]: 0.55 (n=88)  [3-4]: 0.25 (n=32)  [4-14]: 0.29 (n=62)
  corr(goal, ·): degree=-0.44  intra_degree=-0.50  community_len=+0.50  embeddedness=-0.22

## vote-greedy-seed_2 | kar/greedy τ=0.3 β=2.0 gc=log [node-hiding]

n=300  SR=0.727  budget=9
  feasible   (intra≤9): SR=0.770  (n=283)
  infeasible (intra>9): SR=0.000  (n=17)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 0.69 (n=88)  [3-4]: 0.25 (n=32)  [4-14]: 0.50 (n=62)
  corr(goal, ·): degree=-0.49  intra_degree=-0.55  community_len=+0.32  embeddedness=-0.23

## vote-greedy-seed_2 | kar/greedy τ=0.5 β=0.5 gc=log [node-hiding]

n=300  SR=0.503  budget=2
  feasible   (intra≤2): SR=0.898  (n=118)
  infeasible (intra>2): SR=0.247  (n=182)
  SR by intra-degree bin: [1-2]: 0.90 (n=118)  [2-3]: 0.36 (n=88)  [3-4]: 0.25 (n=32)  [4-14]: 0.08 (n=62)
  corr(goal, ·): degree=-0.48  intra_degree=-0.52  community_len=+0.45  embeddedness=-0.18

## vote-greedy-seed_2 | kar/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.600  budget=4
  feasible   (intra≤4): SR=0.681  (n=238)
  infeasible (intra>4): SR=0.290  (n=62)
  SR by intra-degree bin: [1-2]: 0.90 (n=118)  [2-3]: 0.55 (n=88)  [3-4]: 0.25 (n=32)  [4-14]: 0.29 (n=62)
  corr(goal, ·): degree=-0.44  intra_degree=-0.50  community_len=+0.50  embeddedness=-0.22

## vote-greedy-seed_2 | kar/greedy τ=0.5 β=2.0 gc=log [node-hiding]

n=300  SR=0.727  budget=9
  feasible   (intra≤9): SR=0.770  (n=283)
  infeasible (intra>9): SR=0.000  (n=17)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 0.69 (n=88)  [3-4]: 0.25 (n=32)  [4-14]: 0.50 (n=62)
  corr(goal, ·): degree=-0.49  intra_degree=-0.55  community_len=+0.32  embeddedness=-0.23

## vote-greedy-seed_2 | kar/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.920  HE=0.196  mean rel-cost=1.103 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.23 (n=118)  [2-3]: HE=0.19 (n=88)  [3-4]: HE=0.12 (n=32)  [4-14]: HE=0.18 (n=62)
  HE by degree bin:       [1-2]: HE=0.16 (n=101)  [2-3]: HE=0.28 (n=58)  [3-5]: HE=0.22 (n=86)  [5-17]: HE=0.15 (n=55)
  corr(rel_cost, ·): degree=-0.10  intra_degree=+0.03  community_len=-0.49  embeddedness=+0.51

## vote-greedy-seed_2 | kar/greedy τ=0.8 β=0.5 gc=log [node-hiding]

n=300  SR=0.577  budget=2
  feasible   (intra≤2): SR=0.898  (n=118)
  infeasible (intra>2): SR=0.368  (n=182)
  SR by intra-degree bin: [1-2]: 0.90 (n=118)  [2-3]: 0.47 (n=88)  [3-4]: 0.25 (n=32)  [4-14]: 0.29 (n=62)
  corr(goal, ·): degree=-0.46  intra_degree=-0.49  community_len=+0.35  embeddedness=-0.18

## vote-greedy-seed_2 | kar/greedy τ=0.8 β=1.0 gc=log [node-hiding]

n=300  SR=0.687  budget=4
  feasible   (intra≤4): SR=0.735  (n=238)
  infeasible (intra>4): SR=0.500  (n=62)
  SR by intra-degree bin: [1-2]: 0.90 (n=118)  [2-3]: 0.69 (n=88)  [3-4]: 0.25 (n=32)  [4-14]: 0.50 (n=62)
  corr(goal, ·): degree=-0.41  intra_degree=-0.48  community_len=+0.39  embeddedness=-0.30

## vote-greedy-seed_2 | kar/greedy τ=0.8 β=2.0 gc=log [node-hiding]

n=300  SR=0.760  budget=9
  feasible   (intra≤9): SR=0.770  (n=283)
  infeasible (intra>9): SR=0.588  (n=17)
  SR by intra-degree bin: [1-2]: 1.00 (n=118)  [2-3]: 0.69 (n=88)  [3-4]: 0.25 (n=32)  [4-14]: 0.66 (n=62)
  corr(goal, ·): degree=-0.35  intra_degree=-0.34  community_len=+0.42  embeddedness=-0.20

## vote-greedy-seed_2 | lfr-mu0.1/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.733  HE=0.334  mean rel-cost=0.625 (over successes)
  HE by intra-degree bin: [2-5]: HE=0.27 (n=41)  [5-7]: HE=0.23 (n=46)  [7-10]: HE=0.49 (n=34)  [10-45]: HE=0.40 (n=29)
  HE by degree bin:       [3-7]: HE=0.23 (n=60)  [7-8]: HE=0.41 (n=20)  [8-12]: HE=0.38 (n=32)  [12-51]: HE=0.42 (n=38)
  corr(rel_cost, ·): degree=-0.14  intra_degree=-0.15  community_len=-0.35  embeddedness=-0.00

## vote-greedy-seed_2 | lfr-mu0.2/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.960  HE=0.568  mean rel-cost=0.449 (over successes)
  HE by intra-degree bin: [2-5]: HE=0.55 (n=56)  [5-6]: HE=0.61 (n=30)  [6-8]: HE=0.52 (n=34)  [8-35]: HE=0.61 (n=30)
  HE by degree bin:       [4-7]: HE=0.52 (n=56)  [7-8]: HE=0.55 (n=21)  [8-11]: HE=0.58 (n=44)  [11-50]: HE=0.65 (n=29)
  corr(rel_cost, ·): degree=-0.10  intra_degree=-0.07  community_len=+0.04  embeddedness=+0.09

## vote-greedy-seed_2 | lfr-mu0.3/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.927  HE=0.558  mean rel-cost=0.449 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.64 (n=46)  [4-6]: HE=0.46 (n=44)  [6-8]: HE=0.50 (n=32)  [8-38]: HE=0.64 (n=28)
  HE by degree bin:       [3-7]: HE=0.54 (n=49)  [7-9]: HE=0.51 (n=41)  [9-11]: HE=0.60 (n=27)  [11-52]: HE=0.62 (n=33)
  corr(rel_cost, ·): degree=-0.12  intra_degree=-0.02  community_len=+0.31  embeddedness=+0.27

## vote-greedy-seed_2 | lfr-mu0.4/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.953  HE=0.715  mean rel-cost=0.278 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.76 (n=50)  [3-5]: HE=0.70 (n=42)  [5-6]: HE=0.67 (n=25)  [6-25]: HE=0.70 (n=33)
  HE by degree bin:       [4-7]: HE=0.66 (n=43)  [7-9]: HE=0.72 (n=40)  [9-12]: HE=0.70 (n=37)  [12-52]: HE=0.81 (n=30)
  corr(rel_cost, ·): degree=-0.05  intra_degree=+0.11  community_len=+0.11  embeddedness=+0.33

## vote-greedy-seed_2 | lfr-mu0.5/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.868  mean rel-cost=0.133 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.84 (n=50)  [3-4]: HE=0.87 (n=32)  [4-6]: HE=0.85 (n=40)  [6-17]: HE=0.94 (n=28)
  HE by degree bin:       [4-7]: HE=0.81 (n=48)  [7-9]: HE=0.86 (n=46)  [9-11]: HE=0.89 (n=21)  [11-51]: HE=0.94 (n=35)
  corr(rel_cost, ·): degree=-0.40  intra_degree=-0.32  community_len=-0.06  embeddedness=+0.16

## vote-greedy-seed_2 | lfr-mu0.6/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.853  mean rel-cost=0.147 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.83 (n=63)  [3-4]: HE=0.89 (n=36)  [4-5]: HE=0.85 (n=18)  [5-26]: HE=0.86 (n=33)
  HE by degree bin:       [4-7]: HE=0.80 (n=56)  [7-8]: HE=0.82 (n=21)  [8-11]: HE=0.88 (n=38)  [11-49]: HE=0.92 (n=35)
  corr(rel_cost, ·): degree=-0.33  intra_degree=-0.08  community_len=+0.28  embeddedness=+0.41

## vote-greedy-seed_2 | lfr-mu0.7/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.814  mean rel-cost=0.194 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.82 (n=52)  [3-4]: HE=0.83 (n=27)  [4-5]: HE=0.76 (n=34)  [5-19]: HE=0.84 (n=37)
  HE by degree bin:       [4-7]: HE=0.77 (n=52)  [7-8]: HE=0.83 (n=27)  [8-11]: HE=0.83 (n=40)  [11-51]: HE=0.86 (n=31)
  corr(rel_cost, ·): degree=-0.15  intra_degree=+0.01  community_len=+0.09  embeddedness=+0.22

## vote-greedy-seed_2 | lfr-n100/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.967  HE=0.372  mean rel-cost=0.718 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.48 (n=53)  [4-5]: HE=0.43 (n=34)  [5-6]: HE=0.38 (n=27)  [6-24]: HE=0.15 (n=36)
  HE by degree bin:       [4-6]: HE=0.46 (n=44)  [6-8]: HE=0.34 (n=38)  [8-10]: HE=0.33 (n=39)  [10-33]: HE=0.34 (n=29)
  corr(rel_cost, ·): degree=+0.06  intra_degree=+0.31  community_len=-0.02  embeddedness=+0.47

## vote-greedy-seed_2 | lfr-n1000/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.973  HE=0.719  mean rel-cost=0.292 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.69 (n=61)  [4-5]: HE=0.74 (n=21)  [5-7]: HE=0.66 (n=37)  [7-25]: HE=0.84 (n=31)
  HE by degree bin:       [4-6]: HE=0.60 (n=39)  [6-8]: HE=0.64 (n=37)  [8-11]: HE=0.79 (n=41)  [11-31]: HE=0.85 (n=33)
  corr(rel_cost, ·): degree=-0.28  intra_degree=-0.17  community_len=+0.32  embeddedness=+0.24

## vote-greedy-seed_2 | lfr-n2000/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.973  HE=0.773  mean rel-cost=0.218 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.76 (n=55)  [4-5]: HE=0.72 (n=21)  [5-8]: HE=0.74 (n=43)  [8-38]: HE=0.88 (n=31)
  HE by degree bin:       [4-7]: HE=0.70 (n=56)  [7-9]: HE=0.71 (n=25)  [9-14]: HE=0.83 (n=38)  [14-48]: HE=0.88 (n=31)
  corr(rel_cost, ·): degree=-0.15  intra_degree=-0.07  community_len=+0.03  embeddedness=+0.22

## vote-greedy-seed_2 | lfr-n250/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.813  HE=0.315  mean rel-cost=0.790 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.55 (n=45)  [3-5]: HE=0.27 (n=54)  [5-6]: HE=0.26 (n=16)  [6-30]: HE=0.11 (n=35)
  HE by degree bin:       [4-6]: HE=0.40 (n=47)  [6-8]: HE=0.33 (n=39)  [8-10]: HE=0.26 (n=32)  [10-47]: HE=0.23 (n=32)
  corr(rel_cost, ·): degree=+0.21  intra_degree=+0.42  community_len=+0.29  embeddedness=+0.54

## vote-greedy-seed_2 | lfr-n500/greedy τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.927  HE=0.558  mean rel-cost=0.449 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.64 (n=46)  [4-6]: HE=0.46 (n=44)  [6-8]: HE=0.50 (n=32)  [8-38]: HE=0.64 (n=28)
  HE by degree bin:       [3-7]: HE=0.54 (n=49)  [7-9]: HE=0.51 (n=41)  [9-11]: HE=0.60 (n=27)  [11-52]: HE=0.62 (n=33)
  corr(rel_cost, ·): degree=-0.12  intra_degree=-0.02  community_len=+0.31  embeddedness=+0.27

## vote-greedy-seed_2 | p2p/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.550  mean rel-cost=0.451 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.31 (n=86)  [2-5]: HE=0.86 (n=34)  [5-12]: HE=0.87 (n=30)
  HE by degree bin:       [1-3]: HE=0.25 (n=76)  [3-11]: HE=0.82 (n=41)  [11-25]: HE=0.91 (n=33)
  corr(rel_cost, ·): degree=-0.76  intra_degree=-0.64  community_len=-0.10  embeddedness=+0.81

## vote-greedy-seed_2 | polb/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.477  HE=0.150  mean rel-cost=0.860 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.26 (n=92)  [4-6]: HE=0.14 (n=78)  [6-9]: HE=0.12 (n=60)  [9-25]: HE=0.05 (n=70)
  HE by degree bin:       [2-5]: HE=0.22 (n=123)  [5-7]: HE=0.13 (n=51)  [7-10]: HE=0.17 (n=52)  [10-25]: HE=0.04 (n=74)
  corr(rel_cost, ·): degree=+0.07  intra_degree=+0.12  community_len=-0.27  embeddedness=+0.26

## vote-greedy-seed_2 | polblogs/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.520  HE=0.187  mean rel-cost=0.641 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.27 (n=43)  [4-13]: HE=0.22 (n=36)  [13-38]: HE=0.19 (n=34)  [38-139]: HE=0.06 (n=37)
  HE by degree bin:       [1-4]: HE=0.22 (n=39)  [4-14]: HE=0.26 (n=44)  [14-40]: HE=0.19 (n=29)  [40-147]: HE=0.06 (n=38)
  corr(rel_cost, ·): degree=-0.16  intra_degree=-0.14  community_len=-0.21  embeddedness=+0.21

## vote-greedy-seed_2 | pow/greedy τ=0.3 β=0.5 gc=log [node-hiding]

n=300  SR=0.200  budget=1
  feasible   (intra≤1): SR=0.305  (n=95)
  infeasible (intra>1): SR=0.151  (n=205)
  SR by intra-degree bin: [1-2]: 0.26 (n=195)  [2-3]: 0.10 (n=51)  [3-11]: 0.07 (n=54)
  corr(goal, ·): degree=-0.18  intra_degree=-0.21  community_len=+0.15  embeddedness=-0.13

## vote-greedy-seed_2 | pow/greedy τ=0.3 β=1.0 gc=log [node-hiding]

n=300  SR=0.510  budget=2
  feasible   (intra≤2): SR=0.667  (n=195)
  infeasible (intra>2): SR=0.219  (n=105)
  SR by intra-degree bin: [1-2]: 0.67 (n=195)  [2-3]: 0.31 (n=51)  [3-11]: 0.13 (n=54)
  corr(goal, ·): degree=-0.46  intra_degree=-0.48  community_len=-0.02  embeddedness=-0.11

## vote-greedy-seed_2 | pow/greedy τ=0.3 β=2.0 gc=log [node-hiding]

n=300  SR=0.617  budget=5
  feasible   (intra≤5): SR=0.652  (n=279)
  infeasible (intra>5): SR=0.143  (n=21)
  SR by intra-degree bin: [1-2]: 0.79 (n=195)  [2-3]: 0.37 (n=51)  [3-11]: 0.20 (n=54)
  corr(goal, ·): degree=-0.52  intra_degree=-0.53  community_len=+0.01  embeddedness=-0.07

## vote-greedy-seed_2 | pow/greedy τ=0.5 β=0.5 gc=log [node-hiding]

n=300  SR=0.227  budget=1
  feasible   (intra≤1): SR=0.337  (n=95)
  infeasible (intra>1): SR=0.176  (n=205)
  SR by intra-degree bin: [1-2]: 0.29 (n=195)  [2-3]: 0.14 (n=51)  [3-11]: 0.07 (n=54)
  corr(goal, ·): degree=-0.19  intra_degree=-0.22  community_len=+0.10  embeddedness=-0.16

## vote-greedy-seed_2 | pow/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.520  budget=2
  feasible   (intra≤2): SR=0.677  (n=195)
  infeasible (intra>2): SR=0.229  (n=105)
  SR by intra-degree bin: [1-2]: 0.68 (n=195)  [2-3]: 0.33 (n=51)  [3-11]: 0.13 (n=54)
  corr(goal, ·): degree=-0.46  intra_degree=-0.48  community_len=-0.04  embeddedness=-0.11

## vote-greedy-seed_2 | pow/greedy τ=0.5 β=2.0 gc=log [node-hiding]

n=300  SR=0.633  budget=5
  feasible   (intra≤5): SR=0.667  (n=279)
  infeasible (intra>5): SR=0.190  (n=21)
  SR by intra-degree bin: [1-2]: 0.81 (n=195)  [2-3]: 0.41 (n=51)  [3-11]: 0.22 (n=54)
  corr(goal, ·): degree=-0.50  intra_degree=-0.52  community_len=-0.01  embeddedness=-0.06

## vote-greedy-seed_2 | pow/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.787  HE=0.095  mean rel-cost=1.570 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.08 (n=195)  [2-3]: HE=0.16 (n=51)  [3-11]: HE=0.10 (n=54)
  HE by degree bin:       [1-2]: HE=0.06 (n=189)  [2-3]: HE=0.20 (n=54)  [3-12]: HE=0.11 (n=57)
  corr(rel_cost, ·): degree=-0.08  intra_degree=-0.06  community_len=-0.03  embeddedness=+0.20

## vote-greedy-seed_2 | pow/greedy τ=0.8 β=0.5 gc=log [node-hiding]

n=300  SR=0.310  budget=1
  feasible   (intra≤1): SR=0.421  (n=95)
  infeasible (intra>1): SR=0.259  (n=205)
  SR by intra-degree bin: [1-2]: 0.38 (n=195)  [2-3]: 0.22 (n=51)  [3-11]: 0.13 (n=54)
  corr(goal, ·): degree=-0.21  intra_degree=-0.23  community_len=+0.05  embeddedness=-0.12

## vote-greedy-seed_2 | pow/greedy τ=0.8 β=1.0 gc=log [node-hiding]

n=300  SR=0.607  budget=2
  feasible   (intra≤2): SR=0.749  (n=195)
  infeasible (intra>2): SR=0.343  (n=105)
  SR by intra-degree bin: [1-2]: 0.75 (n=195)  [2-3]: 0.47 (n=51)  [3-11]: 0.22 (n=54)
  corr(goal, ·): degree=-0.44  intra_degree=-0.46  community_len=+0.04  embeddedness=-0.09

## vote-greedy-seed_2 | pow/greedy τ=0.8 β=2.0 gc=log [node-hiding]

n=300  SR=0.727  budget=5
  feasible   (intra≤5): SR=0.767  (n=279)
  infeasible (intra>5): SR=0.190  (n=21)
  SR by intra-degree bin: [1-2]: 0.87 (n=195)  [2-3]: 0.61 (n=51)  [3-11]: 0.31 (n=54)
  corr(goal, ·): degree=-0.51  intra_degree=-0.54  community_len=+0.01  embeddedness=-0.09

## vote-greedy-seed_2 | vote/greedy τ=0.3 β=0.5 gc=log [node-hiding]

n=300  SR=0.813  budget=3
  feasible   (intra≤3): SR=0.900  (n=170)
  infeasible (intra>3): SR=0.700  (n=130)
  SR by intra-degree bin: [1-2]: 0.93 (n=136)  [2-3]: 0.76 (n=34)  [3-7]: 0.75 (n=63)  [7-36]: 0.66 (n=67)
  corr(goal, ·): degree=-0.18  intra_degree=-0.24  community_len=+0.09  embeddedness=-0.16

## vote-greedy-seed_2 | vote/greedy τ=0.3 β=1.0 gc=log [node-hiding]

n=300  SR=0.833  budget=6
  feasible   (intra≤6): SR=0.896  (n=222)
  infeasible (intra>6): SR=0.654  (n=78)
  SR by intra-degree bin: [1-2]: 0.93 (n=136)  [2-3]: 0.82 (n=34)  [3-7]: 0.81 (n=63)  [7-36]: 0.66 (n=67)
  corr(goal, ·): degree=-0.20  intra_degree=-0.27  community_len=+0.13  embeddedness=-0.19

## vote-greedy-seed_2 | vote/greedy τ=0.3 β=2.0 gc=log [node-hiding]

n=300  SR=0.843  budget=13
  feasible   (intra≤13): SR=0.906  (n=266)
  infeasible (intra>13): SR=0.353  (n=34)
  SR by intra-degree bin: [1-2]: 0.96 (n=136)  [2-3]: 0.91 (n=34)  [3-7]: 0.86 (n=63)  [7-36]: 0.57 (n=67)
  corr(goal, ·): degree=-0.37  intra_degree=-0.46  community_len=+0.03  embeddedness=-0.17

## vote-greedy-seed_2 | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.880  HE=0.372  mean rel-cost=0.684 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.37 (n=34)  [3-7]: HE=0.52 (n=63)  [7-36]: HE=0.56 (n=67)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.39 (n=65)  [4-9]: HE=0.61 (n=63)  [9-49]: HE=0.54 (n=63)
  corr(rel_cost, ·): degree=-0.18  intra_degree=-0.12  community_len=-0.23  embeddedness=+0.32

## vote-greedy-seed_2 | vote/greedy τ=0.5 β=0.5 gc=log [node-hiding]

n=300  SR=0.813  budget=3
  feasible   (intra≤3): SR=0.900  (n=170)
  infeasible (intra>3): SR=0.700  (n=130)
  SR by intra-degree bin: [1-2]: 0.93 (n=136)  [2-3]: 0.76 (n=34)  [3-7]: 0.75 (n=63)  [7-36]: 0.66 (n=67)
  corr(goal, ·): degree=-0.18  intra_degree=-0.24  community_len=+0.09  embeddedness=-0.16

## vote-greedy-seed_2 | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.833  budget=6
  feasible   (intra≤6): SR=0.896  (n=222)
  infeasible (intra>6): SR=0.654  (n=78)
  SR by intra-degree bin: [1-2]: 0.93 (n=136)  [2-3]: 0.82 (n=34)  [3-7]: 0.81 (n=63)  [7-36]: 0.66 (n=67)
  corr(goal, ·): degree=-0.20  intra_degree=-0.27  community_len=+0.13  embeddedness=-0.19

## vote-greedy-seed_2 | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.800  budget=6
  feasible   (intra≤6): SR=0.860  (n=222)
  infeasible (intra>6): SR=0.628  (n=78)
  SR by intra-degree bin: [1-2]: 0.89 (n=136)  [2-3]: 0.82 (n=34)  [3-7]: 0.78 (n=63)  [7-36]: 0.63 (n=67)
  corr(goal, ·): degree=-0.17  intra_degree=-0.23  community_len=+0.16  embeddedness=-0.14

## vote-greedy-seed_2 | vote/greedy τ=0.5 β=2.0 gc=log [node-hiding]

n=300  SR=0.847  budget=13
  feasible   (intra≤13): SR=0.906  (n=266)
  infeasible (intra>13): SR=0.382  (n=34)
  SR by intra-degree bin: [1-2]: 0.96 (n=136)  [2-3]: 0.91 (n=34)  [3-7]: 0.86 (n=63)  [7-36]: 0.58 (n=67)
  corr(goal, ·): degree=-0.36  intra_degree=-0.46  community_len=+0.04  embeddedness=-0.18

## vote-greedy-seed_2 | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.870  HE=0.342  mean rel-cost=0.737 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.37 (n=34)  [3-7]: HE=0.49 (n=63)  [7-36]: HE=0.45 (n=67)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.38 (n=65)  [4-9]: HE=0.59 (n=63)  [9-49]: HE=0.42 (n=63)
  corr(rel_cost, ·): degree=-0.09  intra_degree=-0.02  community_len=-0.20  embeddedness=+0.34

## vote-greedy-seed_2 | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.880  HE=0.375  mean rel-cost=0.681 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.37 (n=34)  [3-7]: HE=0.52 (n=63)  [7-36]: HE=0.57 (n=67)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.39 (n=65)  [4-9]: HE=0.61 (n=63)  [9-49]: HE=0.55 (n=63)
  corr(rel_cost, ·): degree=-0.18  intra_degree=-0.12  community_len=-0.24  embeddedness=+0.32

## vote-greedy-seed_2 | vote/greedy τ=0.8 β=0.5 gc=log [node-hiding]

n=300  SR=0.817  budget=3
  feasible   (intra≤3): SR=0.900  (n=170)
  infeasible (intra>3): SR=0.708  (n=130)
  SR by intra-degree bin: [1-2]: 0.93 (n=136)  [2-3]: 0.76 (n=34)  [3-7]: 0.76 (n=63)  [7-36]: 0.66 (n=67)
  corr(goal, ·): degree=-0.18  intra_degree=-0.24  community_len=+0.10  embeddedness=-0.17

## vote-greedy-seed_2 | vote/greedy τ=0.8 β=1.0 gc=log [node-hiding]

n=300  SR=0.843  budget=6
  feasible   (intra≤6): SR=0.896  (n=222)
  infeasible (intra>6): SR=0.692  (n=78)
  SR by intra-degree bin: [1-2]: 0.93 (n=136)  [2-3]: 0.82 (n=34)  [3-7]: 0.81 (n=63)  [7-36]: 0.70 (n=67)
  corr(goal, ·): degree=-0.17  intra_degree=-0.23  community_len=+0.15  embeddedness=-0.18

## vote-greedy-seed_2 | vote/greedy τ=0.8 β=2.0 gc=log [node-hiding]

n=300  SR=0.853  budget=13
  feasible   (intra≤13): SR=0.910  (n=266)
  infeasible (intra>13): SR=0.412  (n=34)
  SR by intra-degree bin: [1-2]: 0.96 (n=136)  [2-3]: 0.91 (n=34)  [3-7]: 0.87 (n=63)  [7-36]: 0.60 (n=67)
  corr(goal, ·): degree=-0.36  intra_degree=-0.45  community_len=+0.05  embeddedness=-0.17

## vote-greedy-seed_2 | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.913  HE=0.380  mean rel-cost=0.683 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.37 (n=34)  [3-7]: HE=0.52 (n=63)  [7-36]: HE=0.59 (n=67)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.39 (n=65)  [4-9]: HE=0.62 (n=63)  [9-49]: HE=0.57 (n=63)
  corr(rel_cost, ·): degree=-0.23  intra_degree=-0.19  community_len=-0.25  embeddedness=+0.31

## vote-greedy-seed_2 | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.780  budget=6
  feasible   (intra≤6): SR=0.831  (n=77)
  infeasible (intra>6): SR=0.609  (n=23)
  SR by intra-degree bin: [1-2]: 0.86 (n=50)  [2-6]: 0.78 (n=27)  [6-36]: 0.61 (n=23)
  corr(goal, ·): degree=-0.15  intra_degree=-0.20  community_len=+0.17  embeddedness=-0.10

## vote-greedy-seed_2 | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.647  HE=0.204  mean rel-cost=0.749 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.19 (n=167)  [3-6]: HE=0.35 (n=59)  [6-44]: HE=0.11 (n=74)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.29 (n=65)  [4-9]: HE=0.36 (n=63)  [9-49]: HE=0.11 (n=63)
  corr(rel_cost, ·): degree=-0.27  intra_degree=-0.23  community_len=-0.33  embeddedness=+0.34

## vote-greedy-seed_2 | vote/walktrap τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.993  HE=0.288  mean rel-cost=0.775 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.20 (n=175)  [3-6]: HE=0.46 (n=52)  [6-44]: HE=0.38 (n=73)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.36 (n=65)  [4-9]: HE=0.42 (n=63)  [9-49]: HE=0.41 (n=63)
  corr(rel_cost, ·): degree=-0.21  intra_degree=-0.14  community_len=-0.25  embeddedness=+0.36

## vote-greedy-seed_2 | words/greedy τ=0.3 β=0.5 gc=log [node-hiding]

n=300  SR=0.513  budget=3
  feasible   (intra≤3): SR=0.787  (n=178)
  infeasible (intra>3): SR=0.115  (n=122)
  SR by intra-degree bin: [1-2]: 0.91 (n=113)  [2-3]: 0.57 (n=65)  [3-5]: 0.21 (n=67)  [5-12]: 0.00 (n=55)
  corr(goal, ·): degree=-0.48  intra_degree=-0.66  community_len=-0.10  embeddedness=+0.02

## vote-greedy-seed_2 | words/greedy τ=0.3 β=1.0 gc=log [node-hiding]

n=300  SR=0.783  budget=7
  feasible   (intra≤7): SR=0.818  (n=274)
  infeasible (intra>7): SR=0.423  (n=26)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 0.95 (n=65)  [3-5]: 0.61 (n=67)  [5-12]: 0.35 (n=55)
  corr(goal, ·): degree=-0.50  intra_degree=-0.58  community_len=-0.03  embeddedness=+0.10

## vote-greedy-seed_2 | words/greedy τ=0.3 β=2.0 gc=log [node-hiding]

n=300  SR=0.907  budget=15
  feasible   (intra≤15): SR=0.907  (n=300)
  infeasible (intra>15): SR=nan  (n=0)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 0.93 (n=67)  [5-12]: 0.58 (n=55)
  corr(goal, ·): degree=-0.50  intra_degree=-0.49  community_len=+0.10  embeddedness=+0.16

## vote-greedy-seed_2 | words/greedy τ=0.5 β=0.5 gc=log [node-hiding]

n=300  SR=0.613  budget=3
  feasible   (intra≤3): SR=0.916  (n=178)
  infeasible (intra>3): SR=0.172  (n=122)
  SR by intra-degree bin: [1-2]: 0.96 (n=113)  [2-3]: 0.85 (n=65)  [3-5]: 0.31 (n=67)  [5-12]: 0.00 (n=55)
  corr(goal, ·): degree=-0.55  intra_degree=-0.71  community_len=-0.14  embeddedness=+0.08

## vote-greedy-seed_2 | words/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.837  budget=7
  feasible   (intra≤7): SR=0.869  (n=274)
  infeasible (intra>7): SR=0.500  (n=26)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 0.73 (n=67)  [5-12]: 0.44 (n=55)
  corr(goal, ·): degree=-0.46  intra_degree=-0.52  community_len=-0.05  embeddedness=+0.09

## vote-greedy-seed_2 | words/greedy τ=0.5 β=2.0 gc=log [node-hiding]

n=300  SR=0.950  budget=15
  feasible   (intra≤15): SR=0.950  (n=300)
  infeasible (intra>15): SR=nan  (n=0)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 0.93 (n=67)  [5-12]: 0.82 (n=55)
  corr(goal, ·): degree=-0.42  intra_degree=-0.33  community_len=+0.15  embeddedness=+0.14

## vote-greedy-seed_2 | words/greedy τ=0.8 β=0.5 gc=log [node-hiding]

n=300  SR=0.767  budget=3
  feasible   (intra≤3): SR=0.961  (n=178)
  infeasible (intra>3): SR=0.484  (n=122)
  SR by intra-degree bin: [1-2]: 0.96 (n=113)  [2-3]: 0.97 (n=65)  [3-5]: 0.64 (n=67)  [5-12]: 0.29 (n=55)
  corr(goal, ·): degree=-0.45  intra_degree=-0.54  community_len=-0.13  embeddedness=+0.05

## vote-greedy-seed_2 | words/greedy τ=0.8 β=1.0 gc=log [node-hiding]

n=300  SR=0.960  budget=7
  feasible   (intra≤7): SR=0.974  (n=274)
  infeasible (intra>7): SR=0.808  (n=26)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 0.78 (n=55)
  corr(goal, ·): degree=-0.32  intra_degree=-0.35  community_len=-0.15  embeddedness=+0.10

## vote-greedy-seed_2 | words/greedy τ=0.8 β=2.0 gc=log [node-hiding]

n=300  SR=1.000  budget=15
  feasible   (intra≤15): SR=1.000  (n=300)
  infeasible (intra>15): SR=nan  (n=0)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 1.00 (n=55)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## vote-greedy-seed_2 | words/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.650  HE=0.415  mean rel-cost=0.394 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.36 (n=120)  [2-3]: HE=0.50 (n=69)  [3-4]: HE=0.49 (n=37)  [4-14]: HE=0.38 (n=74)
  HE by degree bin:       [1-3]: HE=0.21 (n=83)  [3-6]: HE=0.51 (n=82)  [6-10]: HE=0.54 (n=68)  [10-49]: HE=0.43 (n=67)
  corr(rel_cost, ·): degree=-0.44  intra_degree=-0.38  community_len=+0.11  embeddedness=+0.63

## vote-greedy-seed_2_beta1.0 | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.927  HE=0.367  mean rel-cost=0.732 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.37 (n=34)  [3-7]: HE=0.51 (n=63)  [7-36]: HE=0.56 (n=67)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.38 (n=65)  [4-9]: HE=0.59 (n=63)  [9-49]: HE=0.55 (n=63)
  corr(rel_cost, ·): degree=-0.22  intra_degree=-0.15  community_len=-0.24  embeddedness=+0.37

## vote-greedy-seed_2_beta1.0 | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.870  budget=6
  feasible   (intra≤6): SR=0.941  (n=222)
  infeasible (intra>6): SR=0.667  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 0.91 (n=34)  [3-7]: 0.79 (n=63)  [7-36]: 0.66 (n=67)
  corr(goal, ·): degree=-0.28  intra_degree=-0.35  community_len=+0.06  embeddedness=-0.13

## vote-greedy-seed_2_beta1.0 | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.900  HE=0.354  mean rel-cost=0.790 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.37 (n=34)  [3-7]: HE=0.48 (n=63)  [7-36]: HE=0.52 (n=67)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.37 (n=65)  [4-9]: HE=0.57 (n=63)  [9-49]: HE=0.51 (n=63)
  corr(rel_cost, ·): degree=-0.17  intra_degree=-0.10  community_len=-0.23  embeddedness=+0.34

## vote-greedy-seed_2_beta1.0 | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.923  HE=0.370  mean rel-cost=0.724 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.37 (n=34)  [3-7]: HE=0.51 (n=63)  [7-36]: HE=0.57 (n=67)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.38 (n=65)  [4-9]: HE=0.59 (n=63)  [9-49]: HE=0.56 (n=63)
  corr(rel_cost, ·): degree=-0.22  intra_degree=-0.16  community_len=-0.24  embeddedness=+0.37

## vote-greedy-seed_2_beta1.0 | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.957  HE=0.375  mean rel-cost=0.731 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.37 (n=34)  [3-7]: HE=0.51 (n=63)  [7-36]: HE=0.59 (n=67)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.38 (n=65)  [4-9]: HE=0.60 (n=63)  [9-49]: HE=0.58 (n=63)
  corr(rel_cost, ·): degree=-0.31  intra_degree=-0.25  community_len=-0.28  embeddedness=+0.37

## vote-greedy-seed_2_beta1.0 | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.860  budget=6
  feasible   (intra≤6): SR=0.935  (n=77)
  infeasible (intra>6): SR=0.609  (n=23)
  SR by intra-degree bin: [1-2]: 1.00 (n=50)  [2-6]: 0.81 (n=27)  [6-36]: 0.61 (n=23)
  corr(goal, ·): degree=-0.29  intra_degree=-0.35  community_len=+0.03  embeddedness=-0.10

## vote-greedy-seed_2_gated | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.990  HE=0.381  mean rel-cost=0.620 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.25 (n=136)  [2-3]: HE=0.42 (n=34)  [3-7]: HE=0.48 (n=63)  [7-36]: HE=0.53 (n=67)
  HE by degree bin:       [1-2]: HE=0.16 (n=109)  [2-4]: HE=0.46 (n=65)  [4-9]: HE=0.52 (n=63)  [9-49]: HE=0.53 (n=63)
  corr(rel_cost, ·): degree=-0.33  intra_degree=-0.26  community_len=-0.04  embeddedness=+0.45

## vote-greedy-seed_2_gated | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.927  budget=6
  feasible   (intra≤6): SR=1.000  (n=222)
  infeasible (intra>6): SR=0.718  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.97 (n=63)  [7-36]: 0.70 (n=67)
  corr(goal, ·): degree=-0.41  intra_degree=-0.50  community_len=-0.02  embeddedness=-0.11

## vote-greedy-seed_2_gated | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.993  HE=0.384  mean rel-cost=0.649 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.26 (n=136)  [2-3]: HE=0.40 (n=34)  [3-7]: HE=0.43 (n=63)  [7-36]: HE=0.58 (n=67)
  HE by degree bin:       [1-2]: HE=0.17 (n=109)  [2-4]: HE=0.42 (n=65)  [4-9]: HE=0.50 (n=63)  [9-49]: HE=0.60 (n=63)
  corr(rel_cost, ·): degree=-0.27  intra_degree=-0.17  community_len=+0.01  embeddedness=+0.50

## vote-greedy-seed_2_gated | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.418  mean rel-cost=0.587 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.26 (n=136)  [2-3]: HE=0.42 (n=34)  [3-7]: HE=0.53 (n=63)  [7-36]: HE=0.62 (n=67)
  HE by degree bin:       [1-2]: HE=0.17 (n=109)  [2-4]: HE=0.47 (n=65)  [4-9]: HE=0.57 (n=63)  [9-49]: HE=0.65 (n=63)
  corr(rel_cost, ·): degree=-0.45  intra_degree=-0.36  community_len=-0.04  embeddedness=+0.55

## vote-greedy-seed_2_gated | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.439  mean rel-cost=0.564 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.27 (n=136)  [2-3]: HE=0.43 (n=34)  [3-7]: HE=0.53 (n=63)  [7-36]: HE=0.70 (n=67)
  HE by degree bin:       [1-2]: HE=0.17 (n=109)  [2-4]: HE=0.48 (n=65)  [4-9]: HE=0.57 (n=63)  [9-49]: HE=0.73 (n=63)
  corr(rel_cost, ·): degree=-0.54  intra_degree=-0.47  community_len=-0.06  embeddedness=+0.53

## vote-greedy-seed_2_gated | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.890  budget=6
  feasible   (intra≤6): SR=1.000  (n=77)
  infeasible (intra>6): SR=0.522  (n=23)
  SR by intra-degree bin: [1-2]: 1.00 (n=50)  [2-6]: 1.00 (n=27)  [6-36]: 0.52 (n=23)
  corr(goal, ·): degree=-0.63  intra_degree=-0.69  community_len=-0.13  embeddedness=-0.07

## vote-greedy-seed_2_itdual | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.867  budget=6
  feasible   (intra≤6): SR=0.991  (n=222)
  infeasible (intra>6): SR=0.513  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.90 (n=63)  [7-36]: 0.49 (n=67)
  corr(goal, ·): degree=-0.46  intra_degree=-0.58  community_len=-0.14  embeddedness=-0.18

## vote-greedy-seed_2_itdual | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.358  mean rel-cost=0.643 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.41 (n=34)  [3-7]: HE=0.50 (n=63)  [7-36]: HE=0.49 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.46 (n=65)  [4-9]: HE=0.50 (n=63)  [9-49]: HE=0.55 (n=63)
  corr(rel_cost, ·): degree=-0.41  intra_degree=-0.29  community_len=+0.10  embeddedness=+0.66

## vote-greedy-seed_2_itsingle | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.830  budget=6
  feasible   (intra≤6): SR=0.955  (n=222)
  infeasible (intra>6): SR=0.474  (n=78)
  SR by intra-degree bin: [1-2]: 0.99 (n=136)  [2-3]: 0.94 (n=34)  [3-7]: 0.84 (n=63)  [7-36]: 0.45 (n=67)
  corr(goal, ·): degree=-0.47  intra_degree=-0.53  community_len=+0.03  embeddedness=-0.02

## vote-greedy-seed_2_itsingle | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.927  HE=0.299  mean rel-cost=0.810 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.27 (n=34)  [3-7]: HE=0.34 (n=63)  [7-36]: HE=0.45 (n=67)
  HE by degree bin:       [1-2]: HE=0.15 (n=109)  [2-4]: HE=0.33 (n=65)  [4-9]: HE=0.38 (n=63)  [9-49]: HE=0.45 (n=63)
  corr(rel_cost, ·): degree=-0.14  intra_degree=-0.07  community_len=-0.34  embeddedness=+0.34

## vote-greedy-seed_2_remfirst | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.987  HE=0.322  mean rel-cost=0.675 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.38 (n=34)  [3-7]: HE=0.42 (n=63)  [7-36]: HE=0.43 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.44 (n=65)  [4-9]: HE=0.42 (n=63)  [9-49]: HE=0.47 (n=63)
  corr(rel_cost, ·): degree=-0.29  intra_degree=-0.20  community_len=+0.08  embeddedness=+0.52

## vote-greedy-seed_2_remfirst | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.867  budget=6
  feasible   (intra≤6): SR=0.991  (n=222)
  infeasible (intra>6): SR=0.513  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.90 (n=63)  [7-36]: 0.49 (n=67)
  corr(goal, ·): degree=-0.46  intra_degree=-0.58  community_len=-0.14  embeddedness=-0.18

## vote-greedy-seed_2_remfirst | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=1.000  HE=0.327  mean rel-cost=0.733 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.41 (n=34)  [3-7]: HE=0.45 (n=63)  [7-36]: HE=0.38 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.43 (n=65)  [4-9]: HE=0.47 (n=63)  [9-49]: HE=0.44 (n=63)
  corr(rel_cost, ·): degree=-0.18  intra_degree=-0.05  community_len=+0.13  embeddedness=+0.60

## vote-greedy-seed_2_remfirst | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.362  mean rel-cost=0.640 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.41 (n=34)  [3-7]: HE=0.50 (n=63)  [7-36]: HE=0.50 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.46 (n=65)  [4-9]: HE=0.50 (n=63)  [9-49]: HE=0.55 (n=63)
  corr(rel_cost, ·): degree=-0.40  intra_degree=-0.28  community_len=+0.09  embeddedness=+0.65

## vote-greedy-seed_2_remfirst | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.454  mean rel-cost=0.548 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.25 (n=136)  [2-3]: HE=0.51 (n=34)  [3-7]: HE=0.64 (n=63)  [7-36]: HE=0.67 (n=67)
  HE by degree bin:       [1-2]: HE=0.14 (n=109)  [2-4]: HE=0.53 (n=65)  [4-9]: HE=0.69 (n=63)  [9-49]: HE=0.68 (n=63)
  corr(rel_cost, ·): degree=-0.45  intra_degree=-0.39  community_len=-0.09  embeddedness=+0.50

## vote-greedy-seed_2_remfirst | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.740  budget=6
  feasible   (intra≤6): SR=0.844  (n=77)
  infeasible (intra>6): SR=0.391  (n=23)
  SR by intra-degree bin: [1-2]: 0.90 (n=50)  [2-6]: 0.74 (n=27)  [6-36]: 0.39 (n=23)
  corr(goal, ·): degree=-0.36  intra_degree=-0.44  community_len=+0.11  embeddedness=+0.03

## vote-greedy-seed_3 | vote/greedy τ=0.3 β=0.5 gc=log [node-hiding]

n=300  SR=0.797  budget=3
  feasible   (intra≤3): SR=0.900  (n=170)
  infeasible (intra>3): SR=0.662  (n=130)
  SR by intra-degree bin: [1-2]: 0.93 (n=136)  [2-3]: 0.76 (n=34)  [3-7]: 0.73 (n=63)  [7-36]: 0.60 (n=67)
  corr(goal, ·): degree=-0.27  intra_degree=-0.30  community_len=+0.11  embeddedness=-0.10

## vote-greedy-seed_3 | vote/greedy τ=0.3 β=1.0 gc=log [node-hiding]

n=300  SR=0.837  budget=6
  feasible   (intra≤6): SR=0.910  (n=222)
  infeasible (intra>6): SR=0.628  (n=78)
  SR by intra-degree bin: [1-2]: 0.94 (n=136)  [2-3]: 0.91 (n=34)  [3-7]: 0.81 (n=63)  [7-36]: 0.61 (n=67)
  corr(goal, ·): degree=-0.37  intra_degree=-0.40  community_len=+0.09  embeddedness=-0.13

## vote-greedy-seed_3 | vote/greedy τ=0.3 β=2.0 gc=log [node-hiding]

n=300  SR=0.900  budget=13
  feasible   (intra≤13): SR=0.944  (n=266)
  infeasible (intra>13): SR=0.559  (n=34)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 0.94 (n=34)  [3-7]: 0.87 (n=63)  [7-36]: 0.70 (n=67)
  corr(goal, ·): degree=-0.39  intra_degree=-0.45  community_len=+0.02  embeddedness=-0.11

## vote-greedy-seed_3 | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.910  HE=0.373  mean rel-cost=0.772 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.36 (n=34)  [3-7]: HE=0.52 (n=63)  [7-36]: HE=0.58 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.38 (n=65)  [4-9]: HE=0.60 (n=63)  [9-49]: HE=0.56 (n=63)
  corr(rel_cost, ·): degree=-0.21  intra_degree=-0.15  community_len=-0.26  embeddedness=+0.36

## vote-greedy-seed_3 | vote/greedy τ=0.5 β=0.5 gc=log [node-hiding]

n=300  SR=0.803  budget=3
  feasible   (intra≤3): SR=0.900  (n=170)
  infeasible (intra>3): SR=0.677  (n=130)
  SR by intra-degree bin: [1-2]: 0.93 (n=136)  [2-3]: 0.76 (n=34)  [3-7]: 0.73 (n=63)  [7-36]: 0.63 (n=67)
  corr(goal, ·): degree=-0.24  intra_degree=-0.27  community_len=+0.12  embeddedness=-0.12

## vote-greedy-seed_3 | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.850  budget=6
  feasible   (intra≤6): SR=0.910  (n=222)
  infeasible (intra>6): SR=0.679  (n=78)
  SR by intra-degree bin: [1-2]: 0.94 (n=136)  [2-3]: 0.91 (n=34)  [3-7]: 0.81 (n=63)  [7-36]: 0.67 (n=67)
  corr(goal, ·): degree=-0.22  intra_degree=-0.28  community_len=+0.10  embeddedness=-0.17

## vote-greedy-seed_3 | vote/greedy τ=0.5 β=2.0 gc=log [node-hiding]

n=300  SR=0.907  budget=13
  feasible   (intra≤13): SR=0.944  (n=266)
  infeasible (intra>13): SR=0.618  (n=34)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 0.94 (n=34)  [3-7]: 0.87 (n=63)  [7-36]: 0.73 (n=67)
  corr(goal, ·): degree=-0.27  intra_degree=-0.35  community_len=+0.04  embeddedness=-0.14

## vote-greedy-seed_3 | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.903  HE=0.357  mean rel-cost=0.809 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.36 (n=34)  [3-7]: HE=0.49 (n=63)  [7-36]: HE=0.54 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.38 (n=65)  [4-9]: HE=0.57 (n=63)  [9-49]: HE=0.53 (n=63)
  corr(rel_cost, ·): degree=-0.20  intra_degree=-0.13  community_len=-0.27  embeddedness=+0.36

## vote-greedy-seed_3 | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.910  HE=0.376  mean rel-cost=0.767 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.36 (n=34)  [3-7]: HE=0.52 (n=63)  [7-36]: HE=0.59 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.38 (n=65)  [4-9]: HE=0.60 (n=63)  [9-49]: HE=0.58 (n=63)
  corr(rel_cost, ·): degree=-0.22  intra_degree=-0.15  community_len=-0.27  embeddedness=+0.37

## vote-greedy-seed_3 | vote/greedy τ=0.8 β=0.5 gc=log [node-hiding]

n=300  SR=0.817  budget=3
  feasible   (intra≤3): SR=0.900  (n=170)
  infeasible (intra>3): SR=0.708  (n=130)
  SR by intra-degree bin: [1-2]: 0.93 (n=136)  [2-3]: 0.76 (n=34)  [3-7]: 0.76 (n=63)  [7-36]: 0.66 (n=67)
  corr(goal, ·): degree=-0.18  intra_degree=-0.24  community_len=+0.10  embeddedness=-0.17

## vote-greedy-seed_3 | vote/greedy τ=0.8 β=1.0 gc=log [node-hiding]

n=300  SR=0.857  budget=6
  feasible   (intra≤6): SR=0.910  (n=222)
  infeasible (intra>6): SR=0.705  (n=78)
  SR by intra-degree bin: [1-2]: 0.94 (n=136)  [2-3]: 0.91 (n=34)  [3-7]: 0.81 (n=63)  [7-36]: 0.70 (n=67)
  corr(goal, ·): degree=-0.18  intra_degree=-0.26  community_len=+0.10  embeddedness=-0.19

## vote-greedy-seed_3 | vote/greedy τ=0.8 β=2.0 gc=log [node-hiding]

n=300  SR=0.907  budget=13
  feasible   (intra≤13): SR=0.944  (n=266)
  infeasible (intra>13): SR=0.618  (n=34)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 0.94 (n=34)  [3-7]: 0.87 (n=63)  [7-36]: 0.73 (n=67)
  corr(goal, ·): degree=-0.27  intra_degree=-0.35  community_len=+0.04  embeddedness=-0.14

## vote-greedy-seed_3 | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.910  HE=0.388  mean rel-cost=0.743 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.37 (n=34)  [3-7]: HE=0.53 (n=63)  [7-36]: HE=0.61 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.40 (n=65)  [4-9]: HE=0.61 (n=63)  [9-49]: HE=0.61 (n=63)
  corr(rel_cost, ·): degree=-0.24  intra_degree=-0.17  community_len=-0.26  embeddedness=+0.38

## vote-greedy-seed_3 | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.820  budget=6
  feasible   (intra≤6): SR=0.896  (n=77)
  infeasible (intra>6): SR=0.565  (n=23)
  SR by intra-degree bin: [1-2]: 0.92 (n=50)  [2-6]: 0.85 (n=27)  [6-36]: 0.57 (n=23)
  corr(goal, ·): degree=-0.29  intra_degree=-0.31  community_len=+0.12  embeddedness=-0.11

## vote-greedy-seed_3 | vote/walktrap τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.987  HE=0.260  mean rel-cost=0.827 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.20 (n=175)  [3-6]: HE=0.45 (n=52)  [6-44]: HE=0.25 (n=73)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.36 (n=65)  [4-9]: HE=0.39 (n=63)  [9-49]: HE=0.30 (n=63)
  corr(rel_cost, ·): degree=+0.00  intra_degree=+0.13  community_len=-0.10  embeddedness=+0.42

## vote-greedy-seed_3_gated | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.374  mean rel-cost=0.628 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.25 (n=136)  [2-3]: HE=0.50 (n=34)  [3-7]: HE=0.47 (n=63)  [7-36]: HE=0.46 (n=67)
  HE by degree bin:       [1-2]: HE=0.16 (n=109)  [2-4]: HE=0.52 (n=65)  [4-9]: HE=0.48 (n=63)  [9-49]: HE=0.49 (n=63)
  corr(rel_cost, ·): degree=-0.36  intra_degree=-0.27  community_len=-0.05  embeddedness=+0.55

## vote-greedy-seed_3_gated | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.860  budget=6
  feasible   (intra≤6): SR=1.000  (n=222)
  infeasible (intra>6): SR=0.462  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.97 (n=63)  [7-36]: 0.40 (n=67)
  corr(goal, ·): degree=-0.62  intra_degree=-0.73  community_len=-0.14  embeddedness=-0.16

## vote-greedy-seed_3_gated | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=1.000  HE=0.356  mean rel-cost=0.670 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.26 (n=136)  [2-3]: HE=0.51 (n=34)  [3-7]: HE=0.47 (n=63)  [7-36]: HE=0.36 (n=67)
  HE by degree bin:       [1-2]: HE=0.17 (n=109)  [2-4]: HE=0.50 (n=65)  [4-9]: HE=0.48 (n=63)  [9-49]: HE=0.42 (n=63)
  corr(rel_cost, ·): degree=-0.17  intra_degree=-0.03  community_len=+0.04  embeddedness=+0.61

## vote-greedy-seed_3_gated | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.399  mean rel-cost=0.603 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.26 (n=136)  [2-3]: HE=0.51 (n=34)  [3-7]: HE=0.53 (n=63)  [7-36]: HE=0.49 (n=67)
  HE by degree bin:       [1-2]: HE=0.17 (n=109)  [2-4]: HE=0.52 (n=65)  [4-9]: HE=0.53 (n=63)  [9-49]: HE=0.54 (n=63)
  corr(rel_cost, ·): degree=-0.39  intra_degree=-0.27  community_len=-0.00  embeddedness=+0.62

## vote-greedy-seed_3_gated | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.418  mean rel-cost=0.584 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.27 (n=136)  [2-3]: HE=0.52 (n=34)  [3-7]: HE=0.53 (n=63)  [7-36]: HE=0.56 (n=67)
  HE by degree bin:       [1-2]: HE=0.17 (n=109)  [2-4]: HE=0.54 (n=65)  [4-9]: HE=0.54 (n=63)  [9-49]: HE=0.61 (n=63)
  corr(rel_cost, ·): degree=-0.45  intra_degree=-0.36  community_len=-0.02  embeddedness=+0.60

## vote-greedy-seed_3_gated | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.840  budget=6
  feasible   (intra≤6): SR=1.000  (n=77)
  infeasible (intra>6): SR=0.304  (n=23)
  SR by intra-degree bin: [1-2]: 1.00 (n=50)  [2-6]: 1.00 (n=27)  [6-36]: 0.30 (n=23)
  corr(goal, ·): degree=-0.72  intra_degree=-0.81  community_len=-0.21  embeddedness=-0.11

## vote-greedy-seed_3_itdual | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.873  budget=6
  feasible   (intra≤6): SR=1.000  (n=222)
  infeasible (intra>6): SR=0.513  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.97 (n=63)  [7-36]: 0.46 (n=67)
  corr(goal, ·): degree=-0.61  intra_degree=-0.72  community_len=-0.14  embeddedness=-0.16

## vote-greedy-seed_3_itdual | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.397  mean rel-cost=0.603 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.25 (n=136)  [2-3]: HE=0.51 (n=34)  [3-7]: HE=0.53 (n=63)  [7-36]: HE=0.51 (n=67)
  HE by degree bin:       [1-2]: HE=0.15 (n=109)  [2-4]: HE=0.51 (n=65)  [4-9]: HE=0.55 (n=63)  [9-49]: HE=0.55 (n=63)
  corr(rel_cost, ·): degree=-0.39  intra_degree=-0.28  community_len=+0.00  embeddedness=+0.63

## vote-greedy-seed_3_itsingle | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.897  budget=6
  feasible   (intra≤6): SR=0.955  (n=222)
  infeasible (intra>6): SR=0.731  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 0.97 (n=34)  [3-7]: 0.83 (n=63)  [7-36]: 0.72 (n=67)
  corr(goal, ·): degree=-0.34  intra_degree=-0.36  community_len=+0.06  embeddedness=+0.05

## vote-greedy-seed_3_itsingle | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.983  HE=0.347  mean rel-cost=0.776 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.20 (n=136)  [2-3]: HE=0.35 (n=34)  [3-7]: HE=0.41 (n=63)  [7-36]: HE=0.60 (n=67)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.35 (n=65)  [4-9]: HE=0.47 (n=63)  [9-49]: HE=0.60 (n=63)
  corr(rel_cost, ·): degree=-0.31  intra_degree=-0.27  community_len=-0.38  embeddedness=+0.27

## vote-greedy-seed_3_remfirst | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.993  HE=0.327  mean rel-cost=0.673 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.38 (n=34)  [3-7]: HE=0.42 (n=63)  [7-36]: HE=0.43 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.44 (n=65)  [4-9]: HE=0.42 (n=63)  [9-49]: HE=0.48 (n=63)
  corr(rel_cost, ·): degree=-0.35  intra_degree=-0.26  community_len=+0.08  embeddedness=+0.55

## vote-greedy-seed_3_remfirst | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.867  budget=6
  feasible   (intra≤6): SR=0.991  (n=222)
  infeasible (intra>6): SR=0.513  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.90 (n=63)  [7-36]: 0.49 (n=67)
  corr(goal, ·): degree=-0.46  intra_degree=-0.58  community_len=-0.14  embeddedness=-0.18

## vote-greedy-seed_3_remfirst | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=1.000  HE=0.332  mean rel-cost=0.720 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.23 (n=136)  [2-3]: HE=0.41 (n=34)  [3-7]: HE=0.45 (n=63)  [7-36]: HE=0.38 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.44 (n=65)  [4-9]: HE=0.48 (n=63)  [9-49]: HE=0.43 (n=63)
  corr(rel_cost, ·): degree=-0.22  intra_degree=-0.08  community_len=+0.15  embeddedness=+0.62

## vote-greedy-seed_3_remfirst | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.369  mean rel-cost=0.632 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.23 (n=136)  [2-3]: HE=0.41 (n=34)  [3-7]: HE=0.50 (n=63)  [7-36]: HE=0.50 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.47 (n=65)  [4-9]: HE=0.51 (n=63)  [9-49]: HE=0.56 (n=63)
  corr(rel_cost, ·): degree=-0.41  intra_degree=-0.30  community_len=+0.08  embeddedness=+0.65

## vote-greedy-seed_3_remfirst | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.453  mean rel-cost=0.548 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.25 (n=136)  [2-3]: HE=0.51 (n=34)  [3-7]: HE=0.64 (n=63)  [7-36]: HE=0.67 (n=67)
  HE by degree bin:       [1-2]: HE=0.14 (n=109)  [2-4]: HE=0.53 (n=65)  [4-9]: HE=0.69 (n=63)  [9-49]: HE=0.68 (n=63)
  corr(rel_cost, ·): degree=-0.48  intra_degree=-0.41  community_len=-0.10  embeddedness=+0.50

## vote-greedy-seed_3_remfirst | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.770  budget=6
  feasible   (intra≤6): SR=0.883  (n=77)
  infeasible (intra>6): SR=0.391  (n=23)
  SR by intra-degree bin: [1-2]: 0.90 (n=50)  [2-6]: 0.85 (n=27)  [6-36]: 0.39 (n=23)
  corr(goal, ·): degree=-0.48  intra_degree=-0.55  community_len=+0.04  embeddedness=-0.06

## vote-greedy-seed_4 | vote/greedy τ=0.3 β=0.5 gc=log [node-hiding]

n=300  SR=0.757  budget=3
  feasible   (intra≤3): SR=0.988  (n=170)
  infeasible (intra>3): SR=0.454  (n=130)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 0.94 (n=34)  [3-7]: 0.71 (n=63)  [7-36]: 0.21 (n=67)
  corr(goal, ·): degree=-0.56  intra_degree=-0.64  community_len=-0.12  embeddedness=-0.11

## vote-greedy-seed_4 | vote/greedy τ=0.3 β=1.0 gc=log [node-hiding]

n=300  SR=0.880  budget=6
  feasible   (intra≤6): SR=0.982  (n=222)
  infeasible (intra>6): SR=0.590  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.89 (n=63)  [7-36]: 0.57 (n=67)
  corr(goal, ·): degree=-0.51  intra_degree=-0.54  community_len=-0.00  embeddedness=+0.00

## vote-greedy-seed_4 | vote/greedy τ=0.3 β=2.0 gc=log [node-hiding]

n=300  SR=0.967  budget=13
  feasible   (intra≤13): SR=0.985  (n=266)
  infeasible (intra>13): SR=0.824  (n=34)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.97 (n=63)  [7-36]: 0.88 (n=67)
  corr(goal, ·): degree=-0.45  intra_degree=-0.39  community_len=+0.03  embeddedness=+0.11

## vote-greedy-seed_4 | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.993  HE=0.379  mean rel-cost=0.627 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.24 (n=136)  [2-3]: HE=0.42 (n=34)  [3-7]: HE=0.46 (n=63)  [7-36]: HE=0.56 (n=67)
  HE by degree bin:       [1-2]: HE=0.15 (n=109)  [2-4]: HE=0.45 (n=65)  [4-9]: HE=0.51 (n=63)  [9-49]: HE=0.57 (n=63)
  corr(rel_cost, ·): degree=-0.42  intra_degree=-0.36  community_len=-0.06  embeddedness=+0.45

## vote-greedy-seed_4 | vote/greedy τ=0.5 β=0.5 gc=log [node-hiding]

n=300  SR=0.817  budget=3
  feasible   (intra≤3): SR=0.988  (n=170)
  infeasible (intra>3): SR=0.592  (n=130)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 0.94 (n=34)  [3-7]: 0.79 (n=63)  [7-36]: 0.40 (n=67)
  corr(goal, ·): degree=-0.44  intra_degree=-0.56  community_len=-0.14  embeddedness=-0.21

## vote-greedy-seed_4 | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.923  budget=6
  feasible   (intra≤6): SR=0.991  (n=222)
  infeasible (intra>6): SR=0.731  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.94 (n=63)  [7-36]: 0.72 (n=67)
  corr(goal, ·): degree=-0.38  intra_degree=-0.47  community_len=-0.01  embeddedness=-0.12

## vote-greedy-seed_4 | vote/greedy τ=0.5 β=2.0 gc=log [node-hiding]

n=300  SR=0.987  budget=13
  feasible   (intra≤13): SR=0.996  (n=266)
  infeasible (intra>13): SR=0.912  (n=34)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 1.00 (n=63)  [7-36]: 0.94 (n=67)
  corr(goal, ·): degree=-0.21  intra_degree=-0.25  community_len=+0.05  embeddedness=-0.05

## vote-greedy-seed_4 | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.987  HE=0.378  mean rel-cost=0.659 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.25 (n=136)  [2-3]: HE=0.43 (n=34)  [3-7]: HE=0.42 (n=63)  [7-36]: HE=0.57 (n=67)
  HE by degree bin:       [1-2]: HE=0.16 (n=109)  [2-4]: HE=0.42 (n=65)  [4-9]: HE=0.50 (n=63)  [9-49]: HE=0.60 (n=63)
  corr(rel_cost, ·): degree=-0.28  intra_degree=-0.18  community_len=-0.01  embeddedness=+0.50

## vote-greedy-seed_4 | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.413  mean rel-cost=0.595 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.25 (n=136)  [2-3]: HE=0.43 (n=34)  [3-7]: HE=0.52 (n=63)  [7-36]: HE=0.64 (n=67)
  HE by degree bin:       [1-2]: HE=0.16 (n=109)  [2-4]: HE=0.45 (n=65)  [4-9]: HE=0.57 (n=63)  [9-49]: HE=0.67 (n=63)
  corr(rel_cost, ·): degree=-0.50  intra_degree=-0.42  community_len=-0.06  embeddedness=+0.55

## vote-greedy-seed_4 | vote/greedy τ=0.8 β=0.5 gc=log [node-hiding]

n=300  SR=0.827  budget=3
  feasible   (intra≤3): SR=0.988  (n=170)
  infeasible (intra>3): SR=0.615  (n=130)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 0.94 (n=34)  [3-7]: 0.81 (n=63)  [7-36]: 0.43 (n=67)
  corr(goal, ·): degree=-0.42  intra_degree=-0.54  community_len=-0.13  embeddedness=-0.20

## vote-greedy-seed_4 | vote/greedy τ=0.8 β=1.0 gc=log [node-hiding]

n=300  SR=0.963  budget=6
  feasible   (intra≤6): SR=0.991  (n=222)
  infeasible (intra>6): SR=0.885  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.94 (n=63)  [7-36]: 0.90 (n=67)
  corr(goal, ·): degree=-0.19  intra_degree=-0.24  community_len=+0.12  embeddedness=-0.07

## vote-greedy-seed_4 | vote/greedy τ=0.8 β=2.0 gc=log [node-hiding]

n=300  SR=0.990  budget=13
  feasible   (intra≤13): SR=1.000  (n=266)
  infeasible (intra>13): SR=0.912  (n=34)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 1.00 (n=63)  [7-36]: 0.96 (n=67)
  corr(goal, ·): degree=-0.21  intra_degree=-0.25  community_len=+0.07  embeddedness=-0.05

## vote-greedy-seed_4 | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.438  mean rel-cost=0.570 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.26 (n=136)  [2-3]: HE=0.43 (n=34)  [3-7]: HE=0.54 (n=63)  [7-36]: HE=0.70 (n=67)
  HE by degree bin:       [1-2]: HE=0.16 (n=109)  [2-4]: HE=0.49 (n=65)  [4-9]: HE=0.57 (n=63)  [9-49]: HE=0.73 (n=63)
  corr(rel_cost, ·): degree=-0.54  intra_degree=-0.47  community_len=-0.05  embeddedness=+0.53

## vote-greedy-seed_4 | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.870  budget=6
  feasible   (intra≤6): SR=0.974  (n=77)
  infeasible (intra>6): SR=0.522  (n=23)
  SR by intra-degree bin: [1-2]: 0.98 (n=50)  [2-6]: 0.96 (n=27)  [6-36]: 0.52 (n=23)
  corr(goal, ·): degree=-0.44  intra_degree=-0.52  community_len=-0.07  embeddedness=-0.05

## vote-greedy-seed_4 | vote/walktrap τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.362  mean rel-cost=0.644 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.26 (n=175)  [3-6]: HE=0.63 (n=52)  [6-44]: HE=0.41 (n=73)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.46 (n=65)  [4-9]: HE=0.58 (n=63)  [9-49]: HE=0.46 (n=63)
  corr(rel_cost, ·): degree=-0.20  intra_degree=-0.02  community_len=+0.09  embeddedness=+0.70

## vote-greedy-seed_4_gated | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.353  mean rel-cost=0.647 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.25 (n=136)  [2-3]: HE=0.44 (n=34)  [3-7]: HE=0.43 (n=63)  [7-36]: HE=0.43 (n=67)
  HE by degree bin:       [1-2]: HE=0.16 (n=109)  [2-4]: HE=0.47 (n=65)  [4-9]: HE=0.44 (n=63)  [9-49]: HE=0.47 (n=63)
  corr(rel_cost, ·): degree=-0.35  intra_degree=-0.24  community_len=+0.02  embeddedness=+0.57

## vote-greedy-seed_4_gated | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.867  budget=6
  feasible   (intra≤6): SR=0.995  (n=222)
  infeasible (intra>6): SR=0.500  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.94 (n=63)  [7-36]: 0.46 (n=67)
  corr(goal, ·): degree=-0.48  intra_degree=-0.60  community_len=-0.16  embeddedness=-0.19

## vote-greedy-seed_4_gated | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=1.000  HE=0.349  mean rel-cost=0.691 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.27 (n=136)  [2-3]: HE=0.45 (n=34)  [3-7]: HE=0.46 (n=63)  [7-36]: HE=0.36 (n=67)
  HE by degree bin:       [1-2]: HE=0.17 (n=109)  [2-4]: HE=0.47 (n=65)  [4-9]: HE=0.49 (n=63)  [9-49]: HE=0.41 (n=63)
  corr(rel_cost, ·): degree=-0.16  intra_degree=-0.02  community_len=+0.10  embeddedness=+0.60

## vote-greedy-seed_4_gated | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.389  mean rel-cost=0.611 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.27 (n=136)  [2-3]: HE=0.45 (n=34)  [3-7]: HE=0.52 (n=63)  [7-36]: HE=0.48 (n=67)
  HE by degree bin:       [1-2]: HE=0.17 (n=109)  [2-4]: HE=0.49 (n=65)  [4-9]: HE=0.53 (n=63)  [9-49]: HE=0.53 (n=63)
  corr(rel_cost, ·): degree=-0.38  intra_degree=-0.26  community_len=+0.04  embeddedness=+0.63

## vote-greedy-seed_4_gated | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.432  mean rel-cost=0.568 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.27 (n=136)  [2-3]: HE=0.47 (n=34)  [3-7]: HE=0.54 (n=63)  [7-36]: HE=0.63 (n=67)
  HE by degree bin:       [1-2]: HE=0.17 (n=109)  [2-4]: HE=0.51 (n=65)  [4-9]: HE=0.57 (n=63)  [9-49]: HE=0.67 (n=63)
  corr(rel_cost, ·): degree=-0.47  intra_degree=-0.39  community_len=-0.03  embeddedness=+0.55

## vote-greedy-seed_4_gated | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.850  budget=6
  feasible   (intra≤6): SR=0.987  (n=77)
  infeasible (intra>6): SR=0.391  (n=23)
  SR by intra-degree bin: [1-2]: 1.00 (n=50)  [2-6]: 0.96 (n=27)  [6-36]: 0.39 (n=23)
  corr(goal, ·): degree=-0.67  intra_degree=-0.76  community_len=-0.20  embeddedness=-0.11

## vote-greedy-seed_4_itdual | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.853  budget=6
  feasible   (intra≤6): SR=0.991  (n=222)
  infeasible (intra>6): SR=0.462  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.90 (n=63)  [7-36]: 0.43 (n=67)
  corr(goal, ·): degree=-0.57  intra_degree=-0.67  community_len=-0.16  embeddedness=-0.17

## vote-greedy-seed_4_itdual | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.356  mean rel-cost=0.644 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.41 (n=34)  [3-7]: HE=0.50 (n=63)  [7-36]: HE=0.48 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.46 (n=65)  [4-9]: HE=0.50 (n=63)  [9-49]: HE=0.53 (n=63)
  corr(rel_cost, ·): degree=-0.40  intra_degree=-0.28  community_len=+0.10  embeddedness=+0.67

## vote-greedy-seed_4_itsingle | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.843  budget=6
  feasible   (intra≤6): SR=0.955  (n=222)
  infeasible (intra>6): SR=0.526  (n=78)
  SR by intra-degree bin: [1-2]: 0.99 (n=136)  [2-3]: 0.97 (n=34)  [3-7]: 0.81 (n=63)  [7-36]: 0.51 (n=67)
  corr(goal, ·): degree=-0.50  intra_degree=-0.57  community_len=-0.01  embeddedness=-0.02

## vote-greedy-seed_4_itsingle | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.967  HE=0.330  mean rel-cost=0.791 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.30 (n=34)  [3-7]: HE=0.39 (n=63)  [7-36]: HE=0.50 (n=67)
  HE by degree bin:       [1-2]: HE=0.15 (n=109)  [2-4]: HE=0.37 (n=65)  [4-9]: HE=0.42 (n=63)  [9-49]: HE=0.51 (n=63)
  corr(rel_cost, ·): degree=-0.24  intra_degree=-0.19  community_len=-0.38  embeddedness=+0.30

## vote-greedy-seed_4_remfirst | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.997  HE=0.313  mean rel-cost=0.691 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.20 (n=136)  [2-3]: HE=0.38 (n=34)  [3-7]: HE=0.42 (n=63)  [7-36]: HE=0.41 (n=67)
  HE by degree bin:       [1-2]: HE=0.10 (n=109)  [2-4]: HE=0.44 (n=65)  [4-9]: HE=0.42 (n=63)  [9-49]: HE=0.45 (n=63)
  corr(rel_cost, ·): degree=-0.33  intra_degree=-0.23  community_len=+0.09  embeddedness=+0.56

## vote-greedy-seed_4_remfirst | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.857  budget=6
  feasible   (intra≤6): SR=0.991  (n=222)
  infeasible (intra>6): SR=0.474  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.90 (n=63)  [7-36]: 0.45 (n=67)
  corr(goal, ·): degree=-0.56  intra_degree=-0.67  community_len=-0.16  embeddedness=-0.17

## vote-greedy-seed_4_remfirst | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=1.000  HE=0.315  mean rel-cost=0.732 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.41 (n=34)  [3-7]: HE=0.44 (n=63)  [7-36]: HE=0.36 (n=67)
  HE by degree bin:       [1-2]: HE=0.10 (n=109)  [2-4]: HE=0.43 (n=65)  [4-9]: HE=0.47 (n=63)  [9-49]: HE=0.42 (n=63)
  corr(rel_cost, ·): degree=-0.21  intra_degree=-0.07  community_len=+0.16  embeddedness=+0.65

## vote-greedy-seed_4_remfirst | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.351  mean rel-cost=0.650 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.41 (n=34)  [3-7]: HE=0.50 (n=63)  [7-36]: HE=0.47 (n=67)
  HE by degree bin:       [1-2]: HE=0.10 (n=109)  [2-4]: HE=0.45 (n=65)  [4-9]: HE=0.50 (n=63)  [9-49]: HE=0.53 (n=63)
  corr(rel_cost, ·): degree=-0.40  intra_degree=-0.28  community_len=+0.11  embeddedness=+0.67

## vote-greedy-seed_4_remfirst | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.446  mean rel-cost=0.555 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.23 (n=136)  [2-3]: HE=0.51 (n=34)  [3-7]: HE=0.64 (n=63)  [7-36]: HE=0.66 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.53 (n=65)  [4-9]: HE=0.69 (n=63)  [9-49]: HE=0.67 (n=63)
  corr(rel_cost, ·): degree=-0.46  intra_degree=-0.40  community_len=-0.08  embeddedness=+0.51

## vote-greedy-seed_4_remfirst | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.760  budget=6
  feasible   (intra≤6): SR=0.896  (n=77)
  infeasible (intra>6): SR=0.304  (n=23)
  SR by intra-degree bin: [1-2]: 0.92 (n=50)  [2-6]: 0.85 (n=27)  [6-36]: 0.30 (n=23)
  corr(goal, ·): degree=-0.54  intra_degree=-0.60  community_len=-0.01  embeddedness=-0.01

## vote-greedy-seed_5 | vote/greedy τ=0.3 β=0.5 gc=log [node-hiding]

n=300  SR=0.873  budget=3
  feasible   (intra≤3): SR=0.988  (n=170)
  infeasible (intra>3): SR=0.723  (n=130)
  SR by intra-degree bin: [1-2]: 0.99 (n=136)  [2-3]: 0.97 (n=34)  [3-7]: 0.83 (n=63)  [7-36]: 0.63 (n=67)
  corr(goal, ·): degree=-0.39  intra_degree=-0.41  community_len=+0.08  embeddedness=+0.02

## vote-greedy-seed_5 | vote/greedy τ=0.3 β=1.0 gc=log [node-hiding]

n=300  SR=0.917  budget=6
  feasible   (intra≤6): SR=0.991  (n=222)
  infeasible (intra>6): SR=0.705  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.92 (n=63)  [7-36]: 0.70 (n=67)
  corr(goal, ·): degree=-0.35  intra_degree=-0.40  community_len=-0.01  embeddedness=-0.08

## vote-greedy-seed_5 | vote/greedy τ=0.3 β=2.0 gc=log [node-hiding]

n=300  SR=0.920  budget=13
  feasible   (intra≤13): SR=0.989  (n=266)
  infeasible (intra>13): SR=0.382  (n=34)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 1.00 (n=63)  [7-36]: 0.64 (n=67)
  corr(goal, ·): degree=-0.62  intra_degree=-0.70  community_len=-0.11  embeddedness=-0.11

## vote-greedy-seed_5 | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.997  HE=0.406  mean rel-cost=0.611 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.24 (n=136)  [2-3]: HE=0.38 (n=34)  [3-7]: HE=0.55 (n=63)  [7-36]: HE=0.62 (n=67)
  HE by degree bin:       [1-2]: HE=0.15 (n=109)  [2-4]: HE=0.46 (n=65)  [4-9]: HE=0.59 (n=63)  [9-49]: HE=0.62 (n=63)
  corr(rel_cost, ·): degree=-0.42  intra_degree=-0.37  community_len=-0.18  embeddedness=+0.41

## vote-greedy-seed_5 | vote/greedy τ=0.5 β=0.5 gc=log [node-hiding]

n=300  SR=0.893  budget=3
  feasible   (intra≤3): SR=0.994  (n=170)
  infeasible (intra>3): SR=0.762  (n=130)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 0.97 (n=34)  [3-7]: 0.86 (n=63)  [7-36]: 0.67 (n=67)
  corr(goal, ·): degree=-0.31  intra_degree=-0.39  community_len=+0.01  embeddedness=-0.11

## vote-greedy-seed_5 | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.920  budget=6
  feasible   (intra≤6): SR=0.991  (n=222)
  infeasible (intra>6): SR=0.718  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.92 (n=63)  [7-36]: 0.72 (n=67)
  corr(goal, ·): degree=-0.32  intra_degree=-0.39  community_len=-0.02  embeddedness=-0.10

## vote-greedy-seed_5 | vote/greedy τ=0.5 β=2.0 gc=log [node-hiding]

n=300  SR=0.933  budget=13
  feasible   (intra≤13): SR=0.989  (n=266)
  infeasible (intra>13): SR=0.500  (n=34)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 1.00 (n=63)  [7-36]: 0.70 (n=67)
  corr(goal, ·): degree=-0.43  intra_degree=-0.54  community_len=-0.11  embeddedness=-0.15

## vote-greedy-seed_5 | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.990  HE=0.374  mean rel-cost=0.683 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.25 (n=136)  [2-3]: HE=0.37 (n=34)  [3-7]: HE=0.51 (n=63)  [7-36]: HE=0.50 (n=67)
  HE by degree bin:       [1-2]: HE=0.15 (n=109)  [2-4]: HE=0.42 (n=65)  [4-9]: HE=0.59 (n=63)  [9-49]: HE=0.49 (n=63)
  corr(rel_cost, ·): degree=-0.15  intra_degree=-0.04  community_len=-0.09  embeddedness=+0.46

## vote-greedy-seed_5 | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.997  HE=0.421  mean rel-cost=0.595 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.25 (n=136)  [2-3]: HE=0.39 (n=34)  [3-7]: HE=0.57 (n=63)  [7-36]: HE=0.64 (n=67)
  HE by degree bin:       [1-2]: HE=0.15 (n=109)  [2-4]: HE=0.46 (n=65)  [4-9]: HE=0.62 (n=63)  [9-49]: HE=0.65 (n=63)
  corr(rel_cost, ·): degree=-0.44  intra_degree=-0.37  community_len=-0.13  embeddedness=+0.49

## vote-greedy-seed_5 | vote/greedy τ=0.8 β=0.5 gc=log [node-hiding]

n=300  SR=0.893  budget=3
  feasible   (intra≤3): SR=0.994  (n=170)
  infeasible (intra>3): SR=0.762  (n=130)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 0.97 (n=34)  [3-7]: 0.86 (n=63)  [7-36]: 0.67 (n=67)
  corr(goal, ·): degree=-0.31  intra_degree=-0.39  community_len=+0.01  embeddedness=-0.11

## vote-greedy-seed_5 | vote/greedy τ=0.8 β=1.0 gc=log [node-hiding]

n=300  SR=0.933  budget=6
  feasible   (intra≤6): SR=0.991  (n=222)
  infeasible (intra>6): SR=0.769  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.92 (n=63)  [7-36]: 0.78 (n=67)
  corr(goal, ·): degree=-0.27  intra_degree=-0.33  community_len=+0.01  embeddedness=-0.10

## vote-greedy-seed_5 | vote/greedy τ=0.8 β=2.0 gc=log [node-hiding]

n=300  SR=0.943  budget=13
  feasible   (intra≤13): SR=0.992  (n=266)
  infeasible (intra>13): SR=0.559  (n=34)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 1.00 (n=63)  [7-36]: 0.75 (n=67)
  corr(goal, ·): degree=-0.40  intra_degree=-0.51  community_len=-0.13  embeddedness=-0.15

## vote-greedy-seed_5 | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.442  mean rel-cost=0.573 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.26 (n=136)  [2-3]: HE=0.40 (n=34)  [3-7]: HE=0.57 (n=63)  [7-36]: HE=0.70 (n=67)
  HE by degree bin:       [1-2]: HE=0.15 (n=109)  [2-4]: HE=0.48 (n=65)  [4-9]: HE=0.63 (n=63)  [9-49]: HE=0.72 (n=63)
  corr(rel_cost, ·): degree=-0.53  intra_degree=-0.47  community_len=-0.13  embeddedness=+0.52

## vote-greedy-seed_5 | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.880  budget=6
  feasible   (intra≤6): SR=0.948  (n=77)
  infeasible (intra>6): SR=0.652  (n=23)
  SR by intra-degree bin: [1-2]: 0.96 (n=50)  [2-6]: 0.93 (n=27)  [6-36]: 0.65 (n=23)
  corr(goal, ·): degree=-0.25  intra_degree=-0.30  community_len=+0.02  embeddedness=+0.07

## vote-greedy-seed_5 | vote/walktrap τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.345  mean rel-cost=0.721 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.26 (n=175)  [3-6]: HE=0.58 (n=52)  [6-44]: HE=0.38 (n=73)
  HE by degree bin:       [1-2]: HE=0.14 (n=109)  [2-4]: HE=0.42 (n=65)  [4-9]: HE=0.55 (n=63)  [9-49]: HE=0.42 (n=63)
  corr(rel_cost, ·): degree=-0.25  intra_degree=-0.13  community_len=-0.10  embeddedness=+0.55

## vote-greedy-seed_5_gated | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.328  mean rel-cost=0.715 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.44 (n=34)  [3-7]: HE=0.44 (n=63)  [7-36]: HE=0.40 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.46 (n=65)  [4-9]: HE=0.44 (n=63)  [9-49]: HE=0.45 (n=63)
  corr(rel_cost, ·): degree=-0.32  intra_degree=-0.23  community_len=+0.13  embeddedness=+0.53

## vote-greedy-seed_5_gated | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.873  budget=6
  feasible   (intra≤6): SR=0.991  (n=222)
  infeasible (intra>6): SR=0.538  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.94 (n=63)  [7-36]: 0.49 (n=67)
  corr(goal, ·): degree=-0.47  intra_degree=-0.59  community_len=-0.13  embeddedness=-0.17

## vote-greedy-seed_5_gated | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=1.000  HE=0.328  mean rel-cost=0.783 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.46 (n=34)  [3-7]: HE=0.45 (n=63)  [7-36]: HE=0.36 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.45 (n=65)  [4-9]: HE=0.48 (n=63)  [9-49]: HE=0.42 (n=63)
  corr(rel_cost, ·): degree=-0.21  intra_degree=-0.11  community_len=+0.14  embeddedness=+0.53

## vote-greedy-seed_5_gated | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.366  mean rel-cost=0.677 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.46 (n=34)  [3-7]: HE=0.51 (n=63)  [7-36]: HE=0.47 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.48 (n=65)  [4-9]: HE=0.52 (n=63)  [9-49]: HE=0.54 (n=63)
  corr(rel_cost, ·): degree=-0.36  intra_degree=-0.27  community_len=+0.13  embeddedness=+0.56

## vote-greedy-seed_5_gated | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.423  mean rel-cost=0.615 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.23 (n=136)  [2-3]: HE=0.48 (n=34)  [3-7]: HE=0.57 (n=63)  [7-36]: HE=0.65 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.50 (n=65)  [4-9]: HE=0.64 (n=63)  [9-49]: HE=0.66 (n=63)
  corr(rel_cost, ·): degree=-0.44  intra_degree=-0.38  community_len=+0.04  embeddedness=+0.49

## vote-greedy-seed_5_gated | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.850  budget=6
  feasible   (intra≤6): SR=0.974  (n=77)
  infeasible (intra>6): SR=0.435  (n=23)
  SR by intra-degree bin: [1-2]: 1.00 (n=50)  [2-6]: 0.93 (n=27)  [6-36]: 0.43 (n=23)
  corr(goal, ·): degree=-0.53  intra_degree=-0.64  community_len=-0.16  embeddedness=-0.13

## vote-greedy-seed_5_itdual | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.860  budget=6
  feasible   (intra≤6): SR=0.995  (n=222)
  infeasible (intra>6): SR=0.474  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.92 (n=63)  [7-36]: 0.45 (n=67)
  corr(goal, ·): degree=-0.58  intra_degree=-0.68  community_len=-0.15  embeddedness=-0.16

## vote-greedy-seed_5_itdual | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.357  mean rel-cost=0.643 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.41 (n=34)  [3-7]: HE=0.50 (n=63)  [7-36]: HE=0.48 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.46 (n=65)  [4-9]: HE=0.50 (n=63)  [9-49]: HE=0.53 (n=63)
  corr(rel_cost, ·): degree=-0.39  intra_degree=-0.27  community_len=+0.09  embeddedness=+0.66

## vote-greedy-seed_5_itsingle | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.857  budget=6
  feasible   (intra≤6): SR=0.991  (n=222)
  infeasible (intra>6): SR=0.474  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.90 (n=63)  [7-36]: 0.45 (n=67)
  corr(goal, ·): degree=-0.57  intra_degree=-0.67  community_len=-0.16  embeddedness=-0.17

## vote-greedy-seed_5_itsingle | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.356  mean rel-cost=0.645 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.41 (n=34)  [3-7]: HE=0.50 (n=63)  [7-36]: HE=0.48 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.46 (n=65)  [4-9]: HE=0.50 (n=63)  [9-49]: HE=0.53 (n=63)
  corr(rel_cost, ·): degree=-0.39  intra_degree=-0.27  community_len=+0.10  embeddedness=+0.66

## vote-greedy-seed_5_remfirst | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.316  mean rel-cost=0.688 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.38 (n=34)  [3-7]: HE=0.42 (n=63)  [7-36]: HE=0.40 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.44 (n=65)  [4-9]: HE=0.42 (n=63)  [9-49]: HE=0.45 (n=63)
  corr(rel_cost, ·): degree=-0.33  intra_degree=-0.22  community_len=+0.10  embeddedness=+0.61

## vote-greedy-seed_5_remfirst | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.863  budget=6
  feasible   (intra≤6): SR=0.991  (n=222)
  infeasible (intra>6): SR=0.500  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.90 (n=63)  [7-36]: 0.48 (n=67)
  corr(goal, ·): degree=-0.47  intra_degree=-0.59  community_len=-0.15  embeddedness=-0.19

## vote-greedy-seed_5_remfirst | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=1.000  HE=0.316  mean rel-cost=0.741 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.41 (n=34)  [3-7]: HE=0.45 (n=63)  [7-36]: HE=0.34 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.43 (n=65)  [4-9]: HE=0.47 (n=63)  [9-49]: HE=0.40 (n=63)
  corr(rel_cost, ·): degree=-0.14  intra_degree=-0.00  community_len=+0.15  embeddedness=+0.62

## vote-greedy-seed_5_remfirst | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.356  mean rel-cost=0.645 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.41 (n=34)  [3-7]: HE=0.50 (n=63)  [7-36]: HE=0.48 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.46 (n=65)  [4-9]: HE=0.50 (n=63)  [9-49]: HE=0.53 (n=63)
  corr(rel_cost, ·): degree=-0.40  intra_degree=-0.28  community_len=+0.10  embeddedness=+0.66

## vote-greedy-seed_5_remfirst | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.441  mean rel-cost=0.561 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.23 (n=136)  [2-3]: HE=0.51 (n=34)  [3-7]: HE=0.64 (n=63)  [7-36]: HE=0.64 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.53 (n=65)  [4-9]: HE=0.69 (n=63)  [9-49]: HE=0.65 (n=63)
  corr(rel_cost, ·): degree=-0.45  intra_degree=-0.37  community_len=-0.07  embeddedness=+0.52

## vote-greedy-seed_5_remfirst | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.730  budget=6
  feasible   (intra≤6): SR=0.818  (n=77)
  infeasible (intra>6): SR=0.435  (n=23)
  SR by intra-degree bin: [1-2]: 0.86 (n=50)  [2-6]: 0.74 (n=27)  [6-36]: 0.43 (n=23)
  corr(goal, ·): degree=-0.30  intra_degree=-0.38  community_len=+0.19  embeddedness=+0.06

## vote-greedy-seed_6 | vote/greedy τ=0.3 β=0.5 gc=log [node-hiding]

n=300  SR=0.693  budget=3
  feasible   (intra≤3): SR=0.871  (n=170)
  infeasible (intra>3): SR=0.462  (n=130)
  SR by intra-degree bin: [1-2]: 0.91 (n=136)  [2-3]: 0.71 (n=34)  [3-7]: 0.56 (n=63)  [7-36]: 0.37 (n=67)
  corr(goal, ·): degree=-0.40  intra_degree=-0.44  community_len=+0.07  embeddedness=+0.02

## vote-greedy-seed_6 | vote/greedy τ=0.3 β=1.0 gc=log [node-hiding]

n=300  SR=0.730  budget=6
  feasible   (intra≤6): SR=0.869  (n=222)
  infeasible (intra>6): SR=0.333  (n=78)
  SR by intra-degree bin: [1-2]: 0.93 (n=136)  [2-3]: 0.79 (n=34)  [3-7]: 0.73 (n=63)  [7-36]: 0.28 (n=67)
  corr(goal, ·): degree=-0.59  intra_degree=-0.61  community_len=+0.05  embeddedness=-0.01

## vote-greedy-seed_6 | vote/greedy τ=0.3 β=2.0 gc=log [node-hiding]

n=300  SR=0.917  budget=13
  feasible   (intra≤13): SR=0.951  (n=266)
  infeasible (intra>13): SR=0.647  (n=34)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 0.94 (n=34)  [3-7]: 0.87 (n=63)  [7-36]: 0.78 (n=67)
  corr(goal, ·): degree=-0.45  intra_degree=-0.39  community_len=+0.08  embeddedness=+0.14

## vote-greedy-seed_6 | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.967  HE=0.342  mean rel-cost=0.840 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.31 (n=34)  [3-7]: HE=0.41 (n=63)  [7-36]: HE=0.56 (n=67)
  HE by degree bin:       [1-2]: HE=0.14 (n=109)  [2-4]: HE=0.36 (n=65)  [4-9]: HE=0.48 (n=63)  [9-49]: HE=0.53 (n=63)
  corr(rel_cost, ·): degree=-0.30  intra_degree=-0.28  community_len=-0.29  embeddedness=+0.23

## vote-greedy-seed_6 | vote/greedy τ=0.5 β=0.5 gc=log [node-hiding]

n=300  SR=0.730  budget=3
  feasible   (intra≤3): SR=0.888  (n=170)
  infeasible (intra>3): SR=0.523  (n=130)
  SR by intra-degree bin: [1-2]: 0.93 (n=136)  [2-3]: 0.74 (n=34)  [3-7]: 0.60 (n=63)  [7-36]: 0.45 (n=67)
  corr(goal, ·): degree=-0.34  intra_degree=-0.42  community_len=+0.01  embeddedness=-0.11

## vote-greedy-seed_6 | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.820  budget=6
  feasible   (intra≤6): SR=0.896  (n=222)
  infeasible (intra>6): SR=0.603  (n=78)
  SR by intra-degree bin: [1-2]: 0.95 (n=136)  [2-3]: 0.79 (n=34)  [3-7]: 0.83 (n=63)  [7-36]: 0.57 (n=67)
  corr(goal, ·): degree=-0.30  intra_degree=-0.40  community_len=+0.05  embeddedness=-0.20

## vote-greedy-seed_6 | vote/greedy τ=0.5 β=2.0 gc=log [node-hiding]

n=300  SR=0.970  budget=13
  feasible   (intra≤13): SR=0.974  (n=266)
  infeasible (intra>13): SR=0.941  (n=34)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 0.94 (n=34)  [3-7]: 0.94 (n=63)  [7-36]: 0.96 (n=67)
  corr(goal, ·): degree=-0.06  intra_degree=-0.08  community_len=+0.08  embeddedness=-0.06

## vote-greedy-seed_6 | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.977  HE=0.327  mean rel-cost=0.937 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.23 (n=136)  [2-3]: HE=0.28 (n=34)  [3-7]: HE=0.35 (n=63)  [7-36]: HE=0.53 (n=67)
  HE by degree bin:       [1-2]: HE=0.14 (n=109)  [2-4]: HE=0.39 (n=65)  [4-9]: HE=0.42 (n=63)  [9-49]: HE=0.49 (n=63)
  corr(rel_cost, ·): degree=-0.27  intra_degree=-0.24  community_len=-0.23  embeddedness=+0.27

## vote-greedy-seed_6 | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.980  HE=0.382  mean rel-cost=0.791 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.23 (n=136)  [2-3]: HE=0.32 (n=34)  [3-7]: HE=0.46 (n=63)  [7-36]: HE=0.64 (n=67)
  HE by degree bin:       [1-2]: HE=0.14 (n=109)  [2-4]: HE=0.41 (n=65)  [4-9]: HE=0.52 (n=63)  [9-49]: HE=0.63 (n=63)
  corr(rel_cost, ·): degree=-0.35  intra_degree=-0.32  community_len=-0.23  embeddedness=+0.33

## vote-greedy-seed_6 | vote/greedy τ=0.8 β=0.5 gc=log [node-hiding]

n=300  SR=0.747  budget=3
  feasible   (intra≤3): SR=0.894  (n=170)
  infeasible (intra>3): SR=0.554  (n=130)
  SR by intra-degree bin: [1-2]: 0.93 (n=136)  [2-3]: 0.76 (n=34)  [3-7]: 0.62 (n=63)  [7-36]: 0.49 (n=67)
  corr(goal, ·): degree=-0.31  intra_degree=-0.39  community_len=-0.00  embeddedness=-0.13

## vote-greedy-seed_6 | vote/greedy τ=0.8 β=1.0 gc=log [node-hiding]

n=300  SR=0.863  budget=6
  feasible   (intra≤6): SR=0.905  (n=222)
  infeasible (intra>6): SR=0.744  (n=78)
  SR by intra-degree bin: [1-2]: 0.95 (n=136)  [2-3]: 0.85 (n=34)  [3-7]: 0.83 (n=63)  [7-36]: 0.73 (n=67)
  corr(goal, ·): degree=-0.23  intra_degree=-0.31  community_len=+0.11  embeddedness=-0.19

## vote-greedy-seed_6 | vote/greedy τ=0.8 β=2.0 gc=log [node-hiding]

n=300  SR=0.977  budget=13
  feasible   (intra≤13): SR=0.977  (n=266)
  infeasible (intra>13): SR=0.971  (n=34)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 0.94 (n=34)  [3-7]: 0.94 (n=63)  [7-36]: 0.99 (n=67)
  corr(goal, ·): degree=-0.01  intra_degree=-0.03  community_len=+0.12  embeddedness=-0.06

## vote-greedy-seed_6 | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.980  HE=0.410  mean rel-cost=0.761 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.25 (n=136)  [2-3]: HE=0.34 (n=34)  [3-7]: HE=0.47 (n=63)  [7-36]: HE=0.71 (n=67)
  HE by degree bin:       [1-2]: HE=0.16 (n=109)  [2-4]: HE=0.42 (n=65)  [4-9]: HE=0.54 (n=63)  [9-49]: HE=0.71 (n=63)
  corr(rel_cost, ·): degree=-0.37  intra_degree=-0.33  community_len=-0.22  embeddedness=+0.34

## vote-greedy-seed_6 | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.660  budget=6
  feasible   (intra≤6): SR=0.740  (n=77)
  infeasible (intra>6): SR=0.391  (n=23)
  SR by intra-degree bin: [1-2]: 0.78 (n=50)  [2-6]: 0.67 (n=27)  [6-36]: 0.39 (n=23)
  corr(goal, ·): degree=-0.37  intra_degree=-0.39  community_len=-0.06  embeddedness=-0.13

## vote-greedy-seed_6 | vote/walktrap τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.993  HE=0.321  mean rel-cost=0.811 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.23 (n=175)  [3-6]: HE=0.58 (n=52)  [6-44]: HE=0.37 (n=73)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.38 (n=65)  [4-9]: HE=0.55 (n=63)  [9-49]: HE=0.40 (n=63)
  corr(rel_cost, ·): degree=-0.16  intra_degree=-0.07  community_len=-0.21  embeddedness=+0.40

## vote-greedy-seed_6_gated | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.315  mean rel-cost=0.685 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.37 (n=34)  [3-7]: HE=0.42 (n=63)  [7-36]: HE=0.41 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.43 (n=65)  [4-9]: HE=0.42 (n=63)  [9-49]: HE=0.46 (n=63)
  corr(rel_cost, ·): degree=-0.34  intra_degree=-0.22  community_len=+0.09  embeddedness=+0.64

## vote-greedy-seed_6_gated | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.857  budget=6
  feasible   (intra≤6): SR=0.995  (n=222)
  infeasible (intra>6): SR=0.462  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.92 (n=63)  [7-36]: 0.43 (n=67)
  corr(goal, ·): degree=-0.57  intra_degree=-0.68  community_len=-0.17  embeddedness=-0.17

## vote-greedy-seed_6_gated | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=1.000  HE=0.311  mean rel-cost=0.735 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.39 (n=34)  [3-7]: HE=0.44 (n=63)  [7-36]: HE=0.34 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.42 (n=65)  [4-9]: HE=0.47 (n=63)  [9-49]: HE=0.39 (n=63)
  corr(rel_cost, ·): degree=-0.15  intra_degree=-0.02  community_len=+0.15  embeddedness=+0.64

## vote-greedy-seed_6_gated | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.352  mean rel-cost=0.648 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.39 (n=34)  [3-7]: HE=0.49 (n=63)  [7-36]: HE=0.48 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.44 (n=65)  [4-9]: HE=0.50 (n=63)  [9-49]: HE=0.53 (n=63)
  corr(rel_cost, ·): degree=-0.39  intra_degree=-0.27  community_len=+0.09  embeddedness=+0.67

## vote-greedy-seed_6_gated | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.440  mean rel-cost=0.560 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.23 (n=136)  [2-3]: HE=0.49 (n=34)  [3-7]: HE=0.64 (n=63)  [7-36]: HE=0.64 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.52 (n=65)  [4-9]: HE=0.70 (n=63)  [9-49]: HE=0.65 (n=63)
  corr(rel_cost, ·): degree=-0.45  intra_degree=-0.37  community_len=-0.08  embeddedness=+0.52

## vote-greedy-seed_6_gated | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.850  budget=6
  feasible   (intra≤6): SR=0.987  (n=77)
  infeasible (intra>6): SR=0.391  (n=23)
  SR by intra-degree bin: [1-2]: 1.00 (n=50)  [2-6]: 0.96 (n=27)  [6-36]: 0.39 (n=23)
  corr(goal, ·): degree=-0.67  intra_degree=-0.76  community_len=-0.20  embeddedness=-0.11

## vote-greedy-seed_6_itdual | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.863  budget=6
  feasible   (intra≤6): SR=1.000  (n=222)
  infeasible (intra>6): SR=0.474  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.95 (n=63)  [7-36]: 0.43 (n=67)
  corr(goal, ·): degree=-0.49  intra_degree=-0.63  community_len=-0.16  embeddedness=-0.20

## vote-greedy-seed_6_itdual | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.394  mean rel-cost=0.606 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.26 (n=136)  [2-3]: HE=0.51 (n=34)  [3-7]: HE=0.54 (n=63)  [7-36]: HE=0.48 (n=67)
  HE by degree bin:       [1-2]: HE=0.16 (n=109)  [2-4]: HE=0.52 (n=65)  [4-9]: HE=0.53 (n=63)  [9-49]: HE=0.54 (n=63)
  corr(rel_cost, ·): degree=-0.35  intra_degree=-0.23  community_len=+0.01  embeddedness=+0.62

## vote-greedy-seed_6_itsingle | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.913  budget=6
  feasible   (intra≤6): SR=0.973  (n=222)
  infeasible (intra>6): SR=0.744  (n=78)
  SR by intra-degree bin: [1-2]: 0.99 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.90 (n=63)  [7-36]: 0.73 (n=67)
  corr(goal, ·): degree=-0.31  intra_degree=-0.36  community_len=+0.07  embeddedness=-0.03

## vote-greedy-seed_6_itsingle | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.990  HE=0.375  mean rel-cost=0.725 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.24 (n=136)  [2-3]: HE=0.32 (n=34)  [3-7]: HE=0.45 (n=63)  [7-36]: HE=0.60 (n=67)
  HE by degree bin:       [1-2]: HE=0.16 (n=109)  [2-4]: HE=0.39 (n=65)  [4-9]: HE=0.50 (n=63)  [9-49]: HE=0.61 (n=63)
  corr(rel_cost, ·): degree=-0.32  intra_degree=-0.27  community_len=-0.35  embeddedness=+0.33

## vote-greedy-seed_6_remfirst | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.327  mean rel-cost=0.674 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.38 (n=34)  [3-7]: HE=0.43 (n=63)  [7-36]: HE=0.42 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.44 (n=65)  [4-9]: HE=0.42 (n=63)  [9-49]: HE=0.47 (n=63)
  corr(rel_cost, ·): degree=-0.35  intra_degree=-0.24  community_len=+0.09  embeddedness=+0.63

## vote-greedy-seed_6_remfirst | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.857  budget=6
  feasible   (intra≤6): SR=0.991  (n=222)
  infeasible (intra>6): SR=0.474  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.90 (n=63)  [7-36]: 0.45 (n=67)
  corr(goal, ·): degree=-0.47  intra_degree=-0.60  community_len=-0.16  embeddedness=-0.18

## vote-greedy-seed_6_remfirst | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.997  HE=0.322  mean rel-cost=0.725 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.23 (n=136)  [2-3]: HE=0.41 (n=34)  [3-7]: HE=0.45 (n=63)  [7-36]: HE=0.34 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.43 (n=65)  [4-9]: HE=0.48 (n=63)  [9-49]: HE=0.39 (n=63)
  corr(rel_cost, ·): degree=-0.13  intra_degree=+0.00  community_len=+0.15  embeddedness=+0.63

## vote-greedy-seed_6_remfirst | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.361  mean rel-cost=0.639 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.23 (n=136)  [2-3]: HE=0.41 (n=34)  [3-7]: HE=0.50 (n=63)  [7-36]: HE=0.47 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.46 (n=65)  [4-9]: HE=0.51 (n=63)  [9-49]: HE=0.53 (n=63)
  corr(rel_cost, ·): degree=-0.38  intra_degree=-0.26  community_len=+0.09  embeddedness=+0.66

## vote-greedy-seed_6_remfirst | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.456  mean rel-cost=0.544 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.25 (n=136)  [2-3]: HE=0.53 (n=34)  [3-7]: HE=0.64 (n=63)  [7-36]: HE=0.67 (n=67)
  HE by degree bin:       [1-2]: HE=0.14 (n=109)  [2-4]: HE=0.54 (n=65)  [4-9]: HE=0.70 (n=63)  [9-49]: HE=0.67 (n=63)
  corr(rel_cost, ·): degree=-0.46  intra_degree=-0.39  community_len=-0.10  embeddedness=+0.50

## vote-greedy-seed_6_remfirst | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.840  budget=6
  feasible   (intra≤6): SR=0.974  (n=77)
  infeasible (intra>6): SR=0.391  (n=23)
  SR by intra-degree bin: [1-2]: 1.00 (n=50)  [2-6]: 0.93 (n=27)  [6-36]: 0.39 (n=23)
  corr(goal, ·): degree=-0.54  intra_degree=-0.64  community_len=-0.17  embeddedness=-0.10

## vote-greedy-seed_7 | vote/greedy τ=0.3 β=0.5 gc=log [node-hiding]

n=300  SR=0.743  budget=3
  feasible   (intra≤3): SR=0.871  (n=170)
  infeasible (intra>3): SR=0.577  (n=130)
  SR by intra-degree bin: [1-2]: 0.92 (n=136)  [2-3]: 0.68 (n=34)  [3-7]: 0.62 (n=63)  [7-36]: 0.54 (n=67)
  corr(goal, ·): degree=-0.27  intra_degree=-0.28  community_len=+0.10  embeddedness=+0.01

## vote-greedy-seed_7 | vote/greedy τ=0.3 β=1.0 gc=log [node-hiding]

n=300  SR=0.803  budget=6
  feasible   (intra≤6): SR=0.887  (n=222)
  infeasible (intra>6): SR=0.564  (n=78)
  SR by intra-degree bin: [1-2]: 0.95 (n=136)  [2-3]: 0.82 (n=34)  [3-7]: 0.76 (n=63)  [7-36]: 0.54 (n=67)
  corr(goal, ·): degree=-0.39  intra_degree=-0.40  community_len=+0.10  embeddedness=+0.01

## vote-greedy-seed_7 | vote/greedy τ=0.3 β=2.0 gc=log [node-hiding]

n=300  SR=0.913  budget=13
  feasible   (intra≤13): SR=0.962  (n=266)
  infeasible (intra>13): SR=0.529  (n=34)
  SR by intra-degree bin: [1-2]: 0.99 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.89 (n=63)  [7-36]: 0.73 (n=67)
  corr(goal, ·): degree=-0.40  intra_degree=-0.39  community_len=+0.02  embeddedness=+0.10

## vote-greedy-seed_7 | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.973  HE=0.364  mean rel-cost=0.821 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.33 (n=34)  [3-7]: HE=0.45 (n=63)  [7-36]: HE=0.60 (n=67)
  HE by degree bin:       [1-2]: HE=0.14 (n=109)  [2-4]: HE=0.36 (n=65)  [4-9]: HE=0.55 (n=63)  [9-49]: HE=0.58 (n=63)
  corr(rel_cost, ·): degree=-0.30  intra_degree=-0.28  community_len=-0.25  embeddedness=+0.23

## vote-greedy-seed_7 | vote/greedy τ=0.5 β=0.5 gc=log [node-hiding]

n=300  SR=0.777  budget=3
  feasible   (intra≤3): SR=0.882  (n=170)
  infeasible (intra>3): SR=0.638  (n=130)
  SR by intra-degree bin: [1-2]: 0.93 (n=136)  [2-3]: 0.71 (n=34)  [3-7]: 0.67 (n=63)  [7-36]: 0.61 (n=67)
  corr(goal, ·): degree=-0.21  intra_degree=-0.25  community_len=+0.09  embeddedness=-0.06

## vote-greedy-seed_7 | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.850  budget=6
  feasible   (intra≤6): SR=0.905  (n=222)
  infeasible (intra>6): SR=0.692  (n=78)
  SR by intra-degree bin: [1-2]: 0.95 (n=136)  [2-3]: 0.85 (n=34)  [3-7]: 0.81 (n=63)  [7-36]: 0.69 (n=67)
  corr(goal, ·): degree=-0.21  intra_degree=-0.25  community_len=+0.11  embeddedness=-0.07

## vote-greedy-seed_7 | vote/greedy τ=0.5 β=2.0 gc=log [node-hiding]

n=300  SR=0.953  budget=13
  feasible   (intra≤13): SR=0.981  (n=266)
  infeasible (intra>13): SR=0.735  (n=34)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.95 (n=63)  [7-36]: 0.84 (n=67)
  corr(goal, ·): degree=-0.23  intra_degree=-0.29  community_len=-0.05  embeddedness=-0.08

## vote-greedy-seed_7 | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.980  HE=0.341  mean rel-cost=0.880 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.34 (n=34)  [3-7]: HE=0.43 (n=63)  [7-36]: HE=0.50 (n=67)
  HE by degree bin:       [1-2]: HE=0.14 (n=109)  [2-4]: HE=0.37 (n=65)  [4-9]: HE=0.54 (n=63)  [9-49]: HE=0.47 (n=63)
  corr(rel_cost, ·): degree=-0.25  intra_degree=-0.20  community_len=-0.22  embeddedness=+0.28

## vote-greedy-seed_7 | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.983  HE=0.387  mean rel-cost=0.782 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.34 (n=34)  [3-7]: HE=0.49 (n=63)  [7-36]: HE=0.64 (n=67)
  HE by degree bin:       [1-2]: HE=0.14 (n=109)  [2-4]: HE=0.38 (n=65)  [4-9]: HE=0.59 (n=63)  [9-49]: HE=0.63 (n=63)
  corr(rel_cost, ·): degree=-0.34  intra_degree=-0.30  community_len=-0.22  embeddedness=+0.33

## vote-greedy-seed_7 | vote/greedy τ=0.8 β=0.5 gc=log [node-hiding]

n=300  SR=0.797  budget=3
  feasible   (intra≤3): SR=0.894  (n=170)
  infeasible (intra>3): SR=0.669  (n=130)
  SR by intra-degree bin: [1-2]: 0.94 (n=136)  [2-3]: 0.71 (n=34)  [3-7]: 0.71 (n=63)  [7-36]: 0.63 (n=67)
  corr(goal, ·): degree=-0.19  intra_degree=-0.24  community_len=+0.04  embeddedness=-0.13

## vote-greedy-seed_7 | vote/greedy τ=0.8 β=1.0 gc=log [node-hiding]

n=300  SR=0.883  budget=6
  feasible   (intra≤6): SR=0.919  (n=222)
  infeasible (intra>6): SR=0.782  (n=78)
  SR by intra-degree bin: [1-2]: 0.96 (n=136)  [2-3]: 0.85 (n=34)  [3-7]: 0.84 (n=63)  [7-36]: 0.79 (n=67)
  corr(goal, ·): degree=-0.11  intra_degree=-0.16  community_len=+0.11  embeddedness=-0.13

## vote-greedy-seed_7 | vote/greedy τ=0.8 β=2.0 gc=log [node-hiding]

n=300  SR=0.967  budget=13
  feasible   (intra≤13): SR=0.981  (n=266)
  infeasible (intra>13): SR=0.853  (n=34)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.95 (n=63)  [7-36]: 0.90 (n=67)
  corr(goal, ·): degree=-0.17  intra_degree=-0.21  community_len=-0.01  embeddedness=-0.06

## vote-greedy-seed_7 | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.990  HE=0.414  mean rel-cost=0.740 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.24 (n=136)  [2-3]: HE=0.34 (n=34)  [3-7]: HE=0.51 (n=63)  [7-36]: HE=0.72 (n=67)
  HE by degree bin:       [1-2]: HE=0.14 (n=109)  [2-4]: HE=0.41 (n=65)  [4-9]: HE=0.59 (n=63)  [9-49]: HE=0.72 (n=63)
  corr(rel_cost, ·): degree=-0.40  intra_degree=-0.36  community_len=-0.20  embeddedness=+0.35

## vote-greedy-seed_7 | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.810  budget=6
  feasible   (intra≤6): SR=0.883  (n=77)
  infeasible (intra>6): SR=0.565  (n=23)
  SR by intra-degree bin: [1-2]: 0.92 (n=50)  [2-6]: 0.81 (n=27)  [6-36]: 0.57 (n=23)
  corr(goal, ·): degree=-0.29  intra_degree=-0.29  community_len=+0.11  embeddedness=+0.01

## vote-greedy-seed_7 | vote/walktrap τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.997  HE=0.357  mean rel-cost=0.722 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.23 (n=175)  [3-6]: HE=0.64 (n=52)  [6-44]: HE=0.46 (n=73)
  HE by degree bin:       [1-2]: HE=0.10 (n=109)  [2-4]: HE=0.43 (n=65)  [4-9]: HE=0.60 (n=63)  [9-49]: HE=0.49 (n=63)
  corr(rel_cost, ·): degree=-0.25  intra_degree=-0.14  community_len=-0.21  embeddedness=+0.43

## vote-greedy-seed_7_gated | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.357  mean rel-cost=0.643 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.25 (n=136)  [2-3]: HE=0.46 (n=34)  [3-7]: HE=0.45 (n=63)  [7-36]: HE=0.44 (n=67)
  HE by degree bin:       [1-2]: HE=0.15 (n=109)  [2-4]: HE=0.49 (n=65)  [4-9]: HE=0.45 (n=63)  [9-49]: HE=0.49 (n=63)
  corr(rel_cost, ·): degree=-0.34  intra_degree=-0.23  community_len=+0.01  embeddedness=+0.58

## vote-greedy-seed_7_gated | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.873  budget=6
  feasible   (intra≤6): SR=0.995  (n=222)
  infeasible (intra>6): SR=0.526  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.95 (n=63)  [7-36]: 0.48 (n=67)
  corr(goal, ·): degree=-0.48  intra_degree=-0.61  community_len=-0.14  embeddedness=-0.18

## vote-greedy-seed_7_gated | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=1.000  HE=0.353  mean rel-cost=0.682 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.26 (n=136)  [2-3]: HE=0.49 (n=34)  [3-7]: HE=0.47 (n=63)  [7-36]: HE=0.37 (n=67)
  HE by degree bin:       [1-2]: HE=0.16 (n=109)  [2-4]: HE=0.49 (n=65)  [4-9]: HE=0.49 (n=63)  [9-49]: HE=0.42 (n=63)
  corr(rel_cost, ·): degree=-0.14  intra_degree=-0.00  community_len=+0.07  embeddedness=+0.61

## vote-greedy-seed_7_gated | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.392  mean rel-cost=0.608 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.26 (n=136)  [2-3]: HE=0.49 (n=34)  [3-7]: HE=0.53 (n=63)  [7-36]: HE=0.48 (n=67)
  HE by degree bin:       [1-2]: HE=0.16 (n=109)  [2-4]: HE=0.51 (n=65)  [4-9]: HE=0.53 (n=63)  [9-49]: HE=0.54 (n=63)
  corr(rel_cost, ·): degree=-0.35  intra_degree=-0.23  community_len=+0.03  embeddedness=+0.64

## vote-greedy-seed_7_gated | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.439  mean rel-cost=0.561 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.26 (n=136)  [2-3]: HE=0.51 (n=34)  [3-7]: HE=0.57 (n=63)  [7-36]: HE=0.64 (n=67)
  HE by degree bin:       [1-2]: HE=0.16 (n=109)  [2-4]: HE=0.53 (n=65)  [4-9]: HE=0.60 (n=63)  [9-49]: HE=0.67 (n=63)
  corr(rel_cost, ·): degree=-0.46  intra_degree=-0.38  community_len=-0.05  embeddedness=+0.55

## vote-greedy-seed_7_gated | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.860  budget=6
  feasible   (intra≤6): SR=0.987  (n=77)
  infeasible (intra>6): SR=0.435  (n=23)
  SR by intra-degree bin: [1-2]: 1.00 (n=50)  [2-6]: 0.96 (n=27)  [6-36]: 0.43 (n=23)
  corr(goal, ·): degree=-0.55  intra_degree=-0.66  community_len=-0.19  embeddedness=-0.14

## vote-greedy-seed_7_itdual | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.873  budget=6
  feasible   (intra≤6): SR=0.995  (n=222)
  infeasible (intra>6): SR=0.526  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.95 (n=63)  [7-36]: 0.48 (n=67)
  corr(goal, ·): degree=-0.52  intra_degree=-0.63  community_len=-0.12  embeddedness=-0.16

## vote-greedy-seed_7_itdual | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.407  mean rel-cost=0.602 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.26 (n=136)  [2-3]: HE=0.52 (n=34)  [3-7]: HE=0.53 (n=63)  [7-36]: HE=0.53 (n=67)
  HE by degree bin:       [1-2]: HE=0.17 (n=109)  [2-4]: HE=0.52 (n=65)  [4-9]: HE=0.54 (n=63)  [9-49]: HE=0.57 (n=63)
  corr(rel_cost, ·): degree=-0.38  intra_degree=-0.28  community_len=-0.04  embeddedness=+0.59

## vote-greedy-seed_7_itsingle | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.893  budget=6
  feasible   (intra≤6): SR=0.959  (n=222)
  infeasible (intra>6): SR=0.705  (n=78)
  SR by intra-degree bin: [1-2]: 0.99 (n=136)  [2-3]: 0.97 (n=34)  [3-7]: 0.87 (n=63)  [7-36]: 0.69 (n=67)
  corr(goal, ·): degree=-0.39  intra_degree=-0.43  community_len=+0.11  embeddedness=+0.03

## vote-greedy-seed_7_itsingle | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.993  HE=0.349  mean rel-cost=0.764 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.20 (n=136)  [2-3]: HE=0.29 (n=34)  [3-7]: HE=0.44 (n=63)  [7-36]: HE=0.59 (n=67)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.33 (n=65)  [4-9]: HE=0.51 (n=63)  [9-49]: HE=0.58 (n=63)
  corr(rel_cost, ·): degree=-0.34  intra_degree=-0.30  community_len=-0.40  embeddedness=+0.32

## vote-greedy-seed_7_remfirst | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.993  HE=0.319  mean rel-cost=0.684 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.38 (n=34)  [3-7]: HE=0.42 (n=63)  [7-36]: HE=0.41 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.44 (n=65)  [4-9]: HE=0.42 (n=63)  [9-49]: HE=0.46 (n=63)
  corr(rel_cost, ·): degree=-0.32  intra_degree=-0.22  community_len=+0.09  embeddedness=+0.54

## vote-greedy-seed_7_remfirst | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.853  budget=6
  feasible   (intra≤6): SR=0.991  (n=222)
  infeasible (intra>6): SR=0.462  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.90 (n=63)  [7-36]: 0.43 (n=67)
  corr(goal, ·): degree=-0.48  intra_degree=-0.60  community_len=-0.16  embeddedness=-0.17

## vote-greedy-seed_7_remfirst | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=1.000  HE=0.324  mean rel-cost=0.731 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.41 (n=34)  [3-7]: HE=0.45 (n=63)  [7-36]: HE=0.37 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.43 (n=65)  [4-9]: HE=0.48 (n=63)  [9-49]: HE=0.42 (n=63)
  corr(rel_cost, ·): degree=-0.20  intra_degree=-0.06  community_len=+0.14  embeddedness=+0.61

## vote-greedy-seed_7_remfirst | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.360  mean rel-cost=0.642 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.41 (n=34)  [3-7]: HE=0.50 (n=63)  [7-36]: HE=0.49 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.46 (n=65)  [4-9]: HE=0.50 (n=63)  [9-49]: HE=0.54 (n=63)
  corr(rel_cost, ·): degree=-0.41  intra_degree=-0.29  community_len=+0.09  embeddedness=+0.65

## vote-greedy-seed_7_remfirst | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.444  mean rel-cost=0.558 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.24 (n=136)  [2-3]: HE=0.51 (n=34)  [3-7]: HE=0.63 (n=63)  [7-36]: HE=0.66 (n=67)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.53 (n=65)  [4-9]: HE=0.68 (n=63)  [9-49]: HE=0.66 (n=63)
  corr(rel_cost, ·): degree=-0.47  intra_degree=-0.39  community_len=-0.08  embeddedness=+0.52

## vote-greedy-seed_7_remfirst | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.700  budget=6
  feasible   (intra≤6): SR=0.818  (n=77)
  infeasible (intra>6): SR=0.304  (n=23)
  SR by intra-degree bin: [1-2]: 0.86 (n=50)  [2-6]: 0.74 (n=27)  [6-36]: 0.30 (n=23)
  corr(goal, ·): degree=-0.45  intra_degree=-0.50  community_len=+0.17  embeddedness=+0.11

## vote-greedy-seed_90 | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.910  HE=0.267  mean rel-cost=0.976 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.14 (n=136)  [2-3]: HE=0.30 (n=34)  [3-7]: HE=0.36 (n=63)  [7-36]: HE=0.42 (n=67)
  HE by degree bin:       [1-2]: HE=0.06 (n=109)  [2-4]: HE=0.29 (n=65)  [4-9]: HE=0.42 (n=63)  [9-49]: HE=0.44 (n=63)
  corr(rel_cost, ·): degree=-0.23  intra_degree=-0.16  community_len=-0.37  embeddedness=+0.39

## vote-greedy-seed_90 | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.827  budget=6
  feasible   (intra≤6): SR=0.905  (n=222)
  infeasible (intra>6): SR=0.603  (n=78)
  SR by intra-degree bin: [1-2]: 0.98 (n=136)  [2-3]: 0.76 (n=34)  [3-7]: 0.78 (n=63)  [7-36]: 0.60 (n=67)
  corr(goal, ·): degree=-0.33  intra_degree=-0.39  community_len=+0.13  embeddedness=-0.15

## vote-greedy-seed_90 | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.893  HE=0.254  mean rel-cost=1.137 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.14 (n=136)  [2-3]: HE=0.30 (n=34)  [3-7]: HE=0.30 (n=63)  [7-36]: HE=0.41 (n=67)
  HE by degree bin:       [1-2]: HE=0.06 (n=109)  [2-4]: HE=0.30 (n=65)  [4-9]: HE=0.35 (n=63)  [9-49]: HE=0.44 (n=63)
  corr(rel_cost, ·): degree=-0.22  intra_degree=-0.17  community_len=-0.42  embeddedness=+0.29

## vote-greedy-seed_90 | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.910  HE=0.289  mean rel-cost=0.950 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.14 (n=136)  [2-3]: HE=0.31 (n=34)  [3-7]: HE=0.37 (n=63)  [7-36]: HE=0.50 (n=67)
  HE by degree bin:       [1-2]: HE=0.06 (n=109)  [2-4]: HE=0.30 (n=65)  [4-9]: HE=0.45 (n=63)  [9-49]: HE=0.51 (n=63)
  corr(rel_cost, ·): degree=-0.25  intra_degree=-0.18  community_len=-0.37  embeddedness=+0.39

## vote-greedy-seed_90 | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.927  HE=0.297  mean rel-cost=0.932 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.15 (n=136)  [2-3]: HE=0.31 (n=34)  [3-7]: HE=0.40 (n=63)  [7-36]: HE=0.51 (n=67)
  HE by degree bin:       [1-2]: HE=0.06 (n=109)  [2-4]: HE=0.30 (n=65)  [4-9]: HE=0.47 (n=63)  [9-49]: HE=0.52 (n=63)
  corr(rel_cost, ·): degree=-0.30  intra_degree=-0.23  community_len=-0.39  embeddedness=+0.40

## vote-greedy-seed_90 | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.810  budget=6
  feasible   (intra≤6): SR=0.909  (n=77)
  infeasible (intra>6): SR=0.478  (n=23)
  SR by intra-degree bin: [1-2]: 0.98 (n=50)  [2-6]: 0.78 (n=27)  [6-36]: 0.48 (n=23)
  corr(goal, ·): degree=-0.46  intra_degree=-0.50  community_len=+0.06  embeddedness=-0.08

## vote-greedy-seed_90 | vote/greedy τ=0.5 β=1.0 gc=log [side-effects]

n=100  SR=0.810  budget=6
  feasible   (intra≤6): SR=0.909  (n=77)
  infeasible (intra>6): SR=0.478  (n=23)
  SR by intra-degree bin: [1-2]: 0.98 (n=50)  [2-6]: 0.78 (n=27)  [6-36]: 0.48 (n=23)
  corr(goal, ·): degree=-0.46  intra_degree=-0.50  community_len=+0.06  embeddedness=-0.08

## vote-greedy-seed_90 | words/greedy τ=0.5 β=None gc=1 [node-hiding]

n=100  coverage=1.000  HE=0.469  mean rel-cost=0.587 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.30 (n=39)  [2-3]: HE=0.65 (n=23)  [3-5]: HE=0.49 (n=17)  [5-11]: HE=0.57 (n=21)
  HE by degree bin:       [1-3]: HE=0.26 (n=30)  [3-6]: HE=0.54 (n=26)  [6-10]: HE=0.54 (n=19)  [10-49]: HE=0.59 (n=25)
  corr(rel_cost, ·): degree=-0.29  intra_degree=-0.28  community_len=-0.10  embeddedness=+0.50

## vote-greedy-seed_90_gated | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.314  mean rel-cost=0.686 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.38 (n=34)  [3-7]: HE=0.43 (n=63)  [7-36]: HE=0.40 (n=67)
  HE by degree bin:       [1-2]: HE=0.10 (n=109)  [2-4]: HE=0.44 (n=65)  [4-9]: HE=0.42 (n=63)  [9-49]: HE=0.45 (n=63)
  corr(rel_cost, ·): degree=-0.34  intra_degree=-0.23  community_len=+0.12  embeddedness=+0.64

## vote-greedy-seed_90_gated | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.873  budget=6
  feasible   (intra≤6): SR=0.995  (n=222)
  infeasible (intra>6): SR=0.526  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.92 (n=63)  [7-36]: 0.51 (n=67)
  corr(goal, ·): degree=-0.46  intra_degree=-0.58  community_len=-0.15  embeddedness=-0.18

## vote-greedy-seed_90_gated | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=1.000  HE=0.311  mean rel-cost=0.740 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.41 (n=34)  [3-7]: HE=0.45 (n=63)  [7-36]: HE=0.32 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.43 (n=65)  [4-9]: HE=0.48 (n=63)  [9-49]: HE=0.38 (n=63)
  corr(rel_cost, ·): degree=-0.11  intra_degree=+0.02  community_len=+0.18  embeddedness=+0.64

## vote-greedy-seed_90_gated | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.355  mean rel-cost=0.645 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.41 (n=34)  [3-7]: HE=0.50 (n=63)  [7-36]: HE=0.48 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.46 (n=65)  [4-9]: HE=0.50 (n=63)  [9-49]: HE=0.53 (n=63)
  corr(rel_cost, ·): degree=-0.39  intra_degree=-0.28  community_len=+0.11  embeddedness=+0.67

## vote-greedy-seed_90_gated | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.449  mean rel-cost=0.551 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.24 (n=136)  [2-3]: HE=0.51 (n=34)  [3-7]: HE=0.64 (n=63)  [7-36]: HE=0.66 (n=67)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.53 (n=65)  [4-9]: HE=0.69 (n=63)  [9-49]: HE=0.68 (n=63)
  corr(rel_cost, ·): degree=-0.47  intra_degree=-0.41  community_len=-0.08  embeddedness=+0.51

## vote-greedy-seed_90_gated | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.860  budget=6
  feasible   (intra≤6): SR=0.987  (n=77)
  infeasible (intra>6): SR=0.435  (n=23)
  SR by intra-degree bin: [1-2]: 1.00 (n=50)  [2-6]: 0.96 (n=27)  [6-36]: 0.43 (n=23)
  corr(goal, ·): degree=-0.55  intra_degree=-0.66  community_len=-0.19  embeddedness=-0.14

## vote-greedy-seed_90_remfirst | vote/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.327  mean rel-cost=0.678 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.38 (n=34)  [3-7]: HE=0.42 (n=63)  [7-36]: HE=0.43 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.44 (n=65)  [4-9]: HE=0.42 (n=63)  [9-49]: HE=0.49 (n=63)
  corr(rel_cost, ·): degree=-0.35  intra_degree=-0.25  community_len=+0.09  embeddedness=+0.59

## vote-greedy-seed_90_remfirst | vote/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.863  budget=6
  feasible   (intra≤6): SR=0.991  (n=222)
  infeasible (intra>6): SR=0.500  (n=78)
  SR by intra-degree bin: [1-2]: 1.00 (n=136)  [2-3]: 1.00 (n=34)  [3-7]: 0.90 (n=63)  [7-36]: 0.48 (n=67)
  corr(goal, ·): degree=-0.47  intra_degree=-0.59  community_len=-0.15  embeddedness=-0.19

## vote-greedy-seed_90_remfirst | vote/greedy τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.997  HE=0.325  mean rel-cost=0.723 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.23 (n=136)  [2-3]: HE=0.41 (n=34)  [3-7]: HE=0.45 (n=63)  [7-36]: HE=0.37 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.43 (n=65)  [4-9]: HE=0.47 (n=63)  [9-49]: HE=0.42 (n=63)
  corr(rel_cost, ·): degree=-0.18  intra_degree=-0.04  community_len=+0.14  embeddedness=+0.62

## vote-greedy-seed_90_remfirst | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.361  mean rel-cost=0.641 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.23 (n=136)  [2-3]: HE=0.41 (n=34)  [3-7]: HE=0.50 (n=63)  [7-36]: HE=0.48 (n=67)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.46 (n=65)  [4-9]: HE=0.50 (n=63)  [9-49]: HE=0.54 (n=63)
  corr(rel_cost, ·): degree=-0.39  intra_degree=-0.27  community_len=+0.09  embeddedness=+0.65

## vote-greedy-seed_90_remfirst | vote/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.455  mean rel-cost=0.546 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.25 (n=136)  [2-3]: HE=0.51 (n=34)  [3-7]: HE=0.64 (n=63)  [7-36]: HE=0.66 (n=67)
  HE by degree bin:       [1-2]: HE=0.15 (n=109)  [2-4]: HE=0.53 (n=65)  [4-9]: HE=0.69 (n=63)  [9-49]: HE=0.68 (n=63)
  corr(rel_cost, ·): degree=-0.46  intra_degree=-0.39  community_len=-0.09  embeddedness=+0.50

## vote-greedy-seed_90_remfirst | vote/greedy τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.810  budget=6
  feasible   (intra≤6): SR=0.922  (n=77)
  infeasible (intra>6): SR=0.435  (n=23)
  SR by intra-degree bin: [1-2]: 0.94 (n=50)  [2-6]: 0.89 (n=27)  [6-36]: 0.43 (n=23)
  corr(goal, ·): degree=-0.43  intra_degree=-0.52  community_len=-0.02  embeddedness=-0.05

## vote-louvain-seed_0 | ca-grqc/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.713  HE=0.247  mean rel-cost=0.749 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.19 (n=60)  [2-3]: HE=0.26 (n=24)  [3-6]: HE=0.27 (n=28)  [6-61]: HE=0.32 (n=38)
  HE by degree bin:       [1-2]: HE=0.13 (n=53)  [2-3]: HE=0.28 (n=25)  [3-7]: HE=0.36 (n=34)  [7-62]: HE=0.28 (n=38)
  corr(rel_cost, ·): degree=+0.06  intra_degree=+0.08  community_len=-0.00  embeddedness=+0.23

## vote-louvain-seed_0 | celegans/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.563  HE=0.346  mean rel-cost=0.482 (over successes)
  HE by intra-degree bin: [1-5]: HE=0.34 (n=97)  [5-8]: HE=0.44 (n=73)  [8-12]: HE=0.35 (n=57)  [12-61]: HE=0.25 (n=73)
  HE by degree bin:       [1-8]: HE=0.22 (n=84)  [8-12]: HE=0.41 (n=78)  [12-17]: HE=0.34 (n=67)  [17-134]: HE=0.44 (n=71)
  corr(rel_cost, ·): degree=-0.41  intra_degree=-0.28  community_len=-0.05  embeddedness=+0.64

## vote-louvain-seed_0 | email/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.553  HE=0.315  mean rel-cost=0.511 (over successes)
  HE by intra-degree bin: [1-6]: HE=0.25 (n=41)  [6-16]: HE=0.25 (n=35)  [16-27]: HE=0.33 (n=36)  [27-58]: HE=0.43 (n=38)
  HE by degree bin:       [1-8]: HE=0.19 (n=39)  [8-25]: HE=0.28 (n=36)  [25-43]: HE=0.33 (n=41)  [43-175]: HE=0.47 (n=34)
  corr(rel_cost, ·): degree=-0.40  intra_degree=-0.31  community_len=-0.36  embeddedness=+0.59

## vote-louvain-seed_0 | fb-ego/louvain τ=0.5 β=None gc=1 [node-hiding]

n=60  coverage=0.583  HE=0.089  mean rel-cost=0.864 (over successes)
  HE by intra-degree bin: [2-13]: HE=0.12 (n=16)  [13-26]: HE=0.07 (n=14)  [26-68]: HE=0.04 (n=15)  [68-206]: HE=0.12 (n=15)
  HE by degree bin:       [2-14]: HE=0.07 (n=16)  [14-28]: HE=0.13 (n=14)  [28-71]: HE=0.02 (n=16)  [71-222]: HE=0.15 (n=14)
  corr(rel_cost, ·): degree=-0.03  intra_degree=+0.01  community_len=+0.02  embeddedness=+0.49

## vote-louvain-seed_0 | football/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.603  HE=0.159  mean rel-cost=0.842 (over successes)
  HE by intra-degree bin: [3-7]: HE=0.31 (n=87)  [7-8]: HE=0.11 (n=175)  [8-9]: HE=0.04 (n=38)
  HE by degree bin:       [7-10]: HE=0.19 (n=95)  [10-11]: HE=0.13 (n=180)  [11-12]: HE=0.25 (n=25)
  corr(rel_cost, ·): degree=+0.20  intra_degree=+0.51  community_len=-0.30  embeddedness=+0.49

## vote-louvain-seed_0 | lfr-mu0.1/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.733  HE=0.165  mean rel-cost=0.835 (over successes)
  HE by intra-degree bin: [3-5]: HE=0.27 (n=40)  [5-7]: HE=0.15 (n=47)  [7-10]: HE=0.14 (n=34)  [10-46]: HE=0.09 (n=29)
  HE by degree bin:       [3-7]: HE=0.19 (n=60)  [7-8]: HE=0.23 (n=20)  [8-12]: HE=0.11 (n=32)  [12-51]: HE=0.13 (n=38)
  corr(rel_cost, ·): degree=-0.01  intra_degree=+0.07  community_len=-0.40  embeddedness=+0.51

## vote-louvain-seed_0 | lfr-mu0.2/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.667  HE=0.215  mean rel-cost=0.719 (over successes)
  HE by intra-degree bin: [1-5]: HE=0.31 (n=59)  [5-6]: HE=0.16 (n=31)  [6-8]: HE=0.13 (n=32)  [8-36]: HE=0.18 (n=28)
  HE by degree bin:       [4-7]: HE=0.28 (n=56)  [7-8]: HE=0.22 (n=21)  [8-11]: HE=0.14 (n=44)  [11-50]: HE=0.20 (n=29)
  corr(rel_cost, ·): degree=+0.19  intra_degree=+0.31  community_len=-0.13  embeddedness=+0.52

## vote-louvain-seed_0 | lfr-mu0.3/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.640  HE=0.320  mean rel-cost=0.521 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.54 (n=54)  [4-5]: HE=0.24 (n=26)  [5-7]: HE=0.21 (n=34)  [7-35]: HE=0.15 (n=36)
  HE by degree bin:       [3-7]: HE=0.37 (n=49)  [7-9]: HE=0.36 (n=41)  [9-11]: HE=0.32 (n=27)  [11-52]: HE=0.19 (n=33)
  corr(rel_cost, ·): degree=-0.10  intra_degree=+0.07  community_len=-0.16  embeddedness=+0.58

## vote-louvain-seed_0 | lfr-mu0.4/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.700  HE=0.530  mean rel-cost=0.245 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.70 (n=57)  [3-4]: HE=0.56 (n=29)  [4-6]: HE=0.43 (n=36)  [6-25]: HE=0.28 (n=28)
  HE by degree bin:       [4-7]: HE=0.63 (n=43)  [7-9]: HE=0.54 (n=40)  [9-12]: HE=0.49 (n=37)  [12-52]: HE=0.42 (n=30)
  corr(rel_cost, ·): degree=-0.02  intra_degree=+0.21  community_len=-0.03  embeddedness=+0.53

## vote-louvain-seed_0 | lfr-mu0.5/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.927  HE=0.807  mean rel-cost=0.129 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.84 (n=72)  [3-4]: HE=0.85 (n=29)  [4-5]: HE=0.63 (n=17)  [5-19]: HE=0.79 (n=32)
  HE by degree bin:       [4-7]: HE=0.75 (n=48)  [7-9]: HE=0.86 (n=46)  [9-11]: HE=0.81 (n=21)  [11-51]: HE=0.81 (n=35)
  corr(rel_cost, ·): degree=-0.55  intra_degree=-0.39  community_len=-0.07  embeddedness=+0.27

## vote-louvain-seed_0 | lfr-mu0.6/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.987  HE=0.866  mean rel-cost=0.122 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.84 (n=40)  [2-4]: HE=0.85 (n=59)  [4-5]: HE=0.85 (n=18)  [5-16]: HE=0.93 (n=33)
  HE by degree bin:       [4-7]: HE=0.83 (n=56)  [7-8]: HE=0.88 (n=21)  [8-11]: HE=0.87 (n=38)  [11-49]: HE=0.91 (n=35)
  corr(rel_cost, ·): degree=-0.81  intra_degree=-0.73  community_len=-0.22  embeddedness=+0.20

## vote-louvain-seed_0 | lfr-mu0.7/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.993  HE=0.871  mean rel-cost=0.123 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.84 (n=39)  [2-3]: HE=0.87 (n=46)  [3-5]: HE=0.87 (n=45)  [5-19]: HE=0.94 (n=20)
  HE by degree bin:       [4-7]: HE=0.83 (n=52)  [7-8]: HE=0.87 (n=27)  [8-11]: HE=0.87 (n=40)  [11-51]: HE=0.94 (n=31)
  corr(rel_cost, ·): degree=-0.73  intra_degree=-0.60  community_len=-0.15  embeddedness=+0.25

## vote-louvain-seed_0 | lfr-n100/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.613  HE=0.428  mean rel-cost=0.302 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.58 (n=40)  [3-5]: HE=0.40 (n=65)  [5-6]: HE=0.40 (n=26)  [6-18]: HE=0.25 (n=19)
  HE by degree bin:       [4-6]: HE=0.52 (n=44)  [6-8]: HE=0.32 (n=38)  [8-10]: HE=0.50 (n=39)  [10-33]: HE=0.33 (n=29)
  corr(rel_cost, ·): degree=-0.16  intra_degree=+0.12  community_len=+0.26  embeddedness=+0.51

## vote-louvain-seed_0 | lfr-n1000/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.620  HE=0.244  mean rel-cost=0.659 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.38 (n=59)  [4-5]: HE=0.18 (n=25)  [5-7]: HE=0.11 (n=35)  [7-17]: HE=0.18 (n=31)
  HE by degree bin:       [4-6]: HE=0.37 (n=39)  [6-8]: HE=0.25 (n=37)  [8-11]: HE=0.16 (n=41)  [11-31]: HE=0.20 (n=33)
  corr(rel_cost, ·): degree=-0.05  intra_degree=+0.08  community_len=-0.08  embeddedness=+0.44

## vote-louvain-seed_0 | lfr-n2000/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.553  HE=0.263  mean rel-cost=0.559 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.41 (n=51)  [4-6]: HE=0.21 (n=24)  [6-8]: HE=0.23 (n=41)  [8-32]: HE=0.11 (n=34)
  HE by degree bin:       [4-7]: HE=0.37 (n=56)  [7-9]: HE=0.17 (n=25)  [9-14]: HE=0.28 (n=38)  [14-48]: HE=0.13 (n=31)
  corr(rel_cost, ·): degree=+0.17  intra_degree=+0.23  community_len=-0.09  embeddedness=+0.35

## vote-louvain-seed_0 | lfr-n250/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.580  HE=0.289  mean rel-cost=0.545 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.50 (n=38)  [3-4]: HE=0.31 (n=38)  [4-6]: HE=0.15 (n=38)  [6-30]: HE=0.19 (n=36)
  HE by degree bin:       [4-6]: HE=0.30 (n=47)  [6-8]: HE=0.31 (n=39)  [8-10]: HE=0.38 (n=32)  [10-47]: HE=0.16 (n=32)
  corr(rel_cost, ·): degree=-0.06  intra_degree=+0.12  community_len=-0.05  embeddedness=+0.59

## vote-louvain-seed_0 | lfr-n500/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.507  HE=0.268  mean rel-cost=0.488 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.43 (n=56)  [4-5]: HE=0.23 (n=28)  [5-7]: HE=0.12 (n=33)  [7-35]: HE=0.18 (n=33)
  HE by degree bin:       [3-7]: HE=0.30 (n=49)  [7-9]: HE=0.27 (n=41)  [9-11]: HE=0.26 (n=27)  [11-52]: HE=0.23 (n=33)
  corr(rel_cost, ·): degree=-0.05  intra_degree=+0.14  community_len=-0.08  embeddedness=+0.61

## vote-louvain-seed_0 | p2p/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.993  HE=0.548  mean rel-cost=0.449 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.34 (n=91)  [2-5]: HE=0.88 (n=31)  [5-13]: HE=0.86 (n=28)
  HE by degree bin:       [1-3]: HE=0.25 (n=76)  [3-11]: HE=0.82 (n=41)  [11-25]: HE=0.90 (n=33)
  corr(rel_cost, ·): degree=-0.77  intra_degree=-0.62  community_len=-0.19  embeddedness=+0.81

## vote-louvain-seed_0 | polb/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.613  HE=0.264  mean rel-cost=0.616 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.36 (n=101)  [4-6]: HE=0.24 (n=71)  [6-9]: HE=0.22 (n=61)  [9-23]: HE=0.18 (n=67)
  HE by degree bin:       [2-5]: HE=0.31 (n=123)  [5-7]: HE=0.20 (n=51)  [7-10]: HE=0.31 (n=52)  [10-25]: HE=0.20 (n=74)
  corr(rel_cost, ·): degree=-0.21  intra_degree=-0.08  community_len=-0.28  embeddedness=+0.39

## vote-louvain-seed_0 | polblogs/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.593  HE=0.210  mean rel-cost=0.658 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.17 (n=42)  [4-13]: HE=0.34 (n=37)  [13-38]: HE=0.21 (n=34)  [38-138]: HE=0.13 (n=37)
  HE by degree bin:       [1-4]: HE=0.16 (n=39)  [4-14]: HE=0.30 (n=44)  [14-40]: HE=0.24 (n=29)  [40-147]: HE=0.13 (n=38)
  corr(rel_cost, ·): degree=-0.14  intra_degree=-0.11  community_len=-0.14  embeddedness=+0.35

## vote-louvain-seed_0 | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.920  HE=0.353  mean rel-cost=0.807 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.22 (n=136)  [2-3]: HE=0.32 (n=34)  [3-7]: HE=0.46 (n=63)  [7-36]: HE=0.55 (n=67)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.37 (n=65)  [4-9]: HE=0.53 (n=63)  [9-49]: HE=0.54 (n=63)
  corr(rel_cost, ·): degree=-0.23  intra_degree=-0.17  community_len=-0.29  embeddedness=+0.36

## vote-louvain-seed_0 | vote/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.657  HE=0.212  mean rel-cost=0.778 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.19 (n=168)  [3-7]: HE=0.28 (n=62)  [7-46]: HE=0.21 (n=70)
  HE by degree bin:       [1-2]: HE=0.09 (n=109)  [2-4]: HE=0.30 (n=65)  [4-9]: HE=0.33 (n=63)  [9-49]: HE=0.22 (n=63)
  corr(rel_cost, ·): degree=-0.31  intra_degree=-0.24  community_len=-0.26  embeddedness=+0.44

## vote-louvain-seed_0 | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.687  budget=6
  feasible   (intra≤6): SR=0.796  (n=221)
  infeasible (intra>6): SR=0.380  (n=79)
  SR by intra-degree bin: [1-3]: 0.83 (n=173)  [3-7]: 0.68 (n=59)  [7-42]: 0.34 (n=68)
  corr(goal, ·): degree=-0.44  intra_degree=-0.45  community_len=-0.02  embeddedness=-0.02

## vote-louvain-seed_0 | vote/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.723  HE=0.211  mean rel-cost=0.897 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-3]: HE=0.19 (n=168)  [3-7]: HE=0.32 (n=65)  [7-44]: HE=0.15 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.30 (n=65)  [4-9]: HE=0.34 (n=63)  [9-49]: HE=0.18 (n=63)
  corr(rel_cost, ·): degree=-0.21  intra_degree=-0.15  community_len=-0.19  embeddedness=+0.39

## vote-louvain-seed_0 | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.743  HE=0.250  mean rel-cost=0.780 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.16 (n=130)  [2-3]: HE=0.35 (n=38)  [3-7]: HE=0.36 (n=67)  [7-39]: HE=0.26 (n=65)
  HE by degree bin:       [1-2]: HE=0.09 (n=109)  [2-4]: HE=0.34 (n=65)  [4-9]: HE=0.43 (n=63)  [9-49]: HE=0.26 (n=63)
  corr(rel_cost, ·): degree=-0.41  intra_degree=-0.35  community_len=+0.00  embeddedness=+0.49

## vote-louvain-seed_0 | vote/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.717  HE=0.313  mean rel-cost=0.610 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.26 (n=169)  [3-6]: HE=0.44 (n=57)  [6-41]: HE=0.35 (n=74)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.42 (n=65)  [4-9]: HE=0.49 (n=63)  [9-49]: HE=0.37 (n=63)
  corr(rel_cost, ·): degree=-0.53  intra_degree=-0.48  community_len=-0.06  embeddedness=+0.43

## vote-louvain-seed_0 | vote/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.810  budget=6
  feasible   (intra≤6): SR=0.910  (n=78)
  infeasible (intra>6): SR=0.455  (n=22)
  SR by intra-degree bin: [1-2]: 0.94 (n=54)  [2-6]: 0.83 (n=24)  [6-44]: 0.45 (n=22)
  corr(goal, ·): degree=-0.49  intra_degree=-0.55  community_len=-0.15  embeddedness=-0.07

## vote-louvain-seed_0 | vote/walktrap τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.368  mean rel-cost=0.791 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.23 (n=175)  [3-6]: HE=0.62 (n=52)  [6-44]: HE=0.51 (n=73)
  HE by degree bin:       [1-2]: HE=0.08 (n=109)  [2-4]: HE=0.46 (n=65)  [4-9]: HE=0.61 (n=63)  [9-49]: HE=0.53 (n=63)
  corr(rel_cost, ·): degree=-0.32  intra_degree=-0.24  community_len=-0.15  embeddedness=+0.41

## vote-louvain-seed_0 | words/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.763  HE=0.496  mean rel-cost=0.377 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.38 (n=102)  [2-3]: HE=0.61 (n=92)  [3-4]: HE=0.48 (n=44)  [4-15]: HE=0.53 (n=62)
  HE by degree bin:       [1-3]: HE=0.27 (n=83)  [3-6]: HE=0.63 (n=82)  [6-10]: HE=0.53 (n=68)  [10-49]: HE=0.58 (n=67)
  corr(rel_cost, ·): degree=-0.49  intra_degree=-0.47  community_len=+0.19  embeddedness=+0.71

## vote-louvain-seed_0_beta1.0 | vote/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.620  HE=0.172  mean rel-cost=0.972 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.15 (n=168)  [3-6]: HE=0.27 (n=57)  [6-43]: HE=0.14 (n=75)
  HE by degree bin:       [1-2]: HE=0.05 (n=109)  [2-4]: HE=0.26 (n=65)  [4-9]: HE=0.32 (n=63)  [9-49]: HE=0.14 (n=63)
  corr(rel_cost, ·): degree=-0.37  intra_degree=-0.31  community_len=-0.23  embeddedness=+0.42

## vote-louvain-seed_0_beta1.0 | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.613  budget=6
  feasible   (intra≤6): SR=0.710  (n=224)
  infeasible (intra>6): SR=0.329  (n=76)
  SR by intra-degree bin: [1-3]: 0.75 (n=171)  [3-7]: 0.59 (n=64)  [7-44]: 0.28 (n=65)
  corr(goal, ·): degree=-0.36  intra_degree=-0.39  community_len=-0.06  embeddedness=-0.09

## vote-louvain-seed_0_beta1.0 | vote/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.723  HE=0.187  mean rel-cost=0.971 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-3]: HE=0.19 (n=174)  [3-6]: HE=0.21 (n=54)  [6-43]: HE=0.17 (n=72)
  HE by degree bin:       [1-2]: HE=0.08 (n=109)  [2-4]: HE=0.27 (n=65)  [4-9]: HE=0.32 (n=63)  [9-49]: HE=0.16 (n=63)
  corr(rel_cost, ·): degree=-0.22  intra_degree=-0.14  community_len=-0.14  embeddedness=+0.47

## vote-louvain-seed_0_beta1.0 | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.650  HE=0.228  mean rel-cost=0.832 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.06 (n=75)  [2-3]: HE=0.31 (n=97)  [3-6]: HE=0.34 (n=54)  [6-33]: HE=0.21 (n=74)
  HE by degree bin:       [1-2]: HE=0.10 (n=109)  [2-4]: HE=0.31 (n=65)  [4-9]: HE=0.34 (n=63)  [9-49]: HE=0.25 (n=63)
  corr(rel_cost, ·): degree=-0.42  intra_degree=-0.36  community_len=-0.10  embeddedness=+0.51

## vote-louvain-seed_0_beta1.0 | vote/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.663  HE=0.262  mean rel-cost=0.696 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.23 (n=177)  [3-6]: HE=0.38 (n=48)  [6-43]: HE=0.25 (n=75)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.34 (n=65)  [4-9]: HE=0.41 (n=63)  [9-49]: HE=0.28 (n=63)
  corr(rel_cost, ·): degree=-0.49  intra_degree=-0.42  community_len=-0.04  embeddedness=+0.47

## vote-louvain-seed_0_beta1.0 | vote/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.810  budget=6
  feasible   (intra≤6): SR=0.934  (n=76)
  infeasible (intra>6): SR=0.417  (n=24)
  SR by intra-degree bin: [1-2]: 0.98 (n=52)  [2-6]: 0.83 (n=24)  [6-44]: 0.42 (n=24)
  corr(goal, ·): degree=-0.58  intra_degree=-0.61  community_len=-0.04  embeddedness=-0.05

## vote-louvain-seed_0_gated | vote/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.697  HE=0.185  mean rel-cost=0.753 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.18 (n=169)  [3-7]: HE=0.23 (n=62)  [7-42]: HE=0.16 (n=69)
  HE by degree bin:       [1-2]: HE=0.10 (n=109)  [2-4]: HE=0.26 (n=65)  [4-9]: HE=0.25 (n=63)  [9-49]: HE=0.18 (n=63)
  corr(rel_cost, ·): degree=-0.38  intra_degree=-0.26  community_len=+0.09  embeddedness=+0.59

## vote-louvain-seed_0_gated | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.743  budget=6
  feasible   (intra≤6): SR=0.865  (n=229)
  infeasible (intra>6): SR=0.352  (n=71)
  SR by intra-degree bin: [1-3]: 0.91 (n=169)  [3-6]: 0.73 (n=60)  [6-42]: 0.35 (n=71)
  corr(goal, ·): degree=-0.47  intra_degree=-0.53  community_len=-0.14  embeddedness=-0.07

## vote-louvain-seed_0_gated | vote/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.837  HE=0.207  mean rel-cost=0.793 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-3]: HE=0.19 (n=172)  [3-7]: HE=0.29 (n=66)  [7-44]: HE=0.16 (n=62)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.24 (n=65)  [4-9]: HE=0.35 (n=63)  [9-49]: HE=0.21 (n=63)
  corr(rel_cost, ·): degree=-0.16  intra_degree=-0.05  community_len=-0.01  embeddedness=+0.57

## vote-louvain-seed_0_gated | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.773  HE=0.248  mean rel-cost=0.683 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.23 (n=169)  [3-7]: HE=0.38 (n=62)  [7-43]: HE=0.18 (n=69)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.37 (n=65)  [4-9]: HE=0.35 (n=63)  [9-49]: HE=0.22 (n=63)
  corr(rel_cost, ·): degree=-0.32  intra_degree=-0.23  community_len=+0.00  embeddedness=+0.54

## vote-louvain-seed_0_gated | vote/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.763  HE=0.277  mean rel-cost=0.637 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.23 (n=166)  [3-6]: HE=0.43 (n=61)  [6-42]: HE=0.26 (n=73)
  HE by degree bin:       [1-2]: HE=0.14 (n=109)  [2-4]: HE=0.35 (n=65)  [4-9]: HE=0.42 (n=63)  [9-49]: HE=0.30 (n=63)
  corr(rel_cost, ·): degree=-0.56  intra_degree=-0.49  community_len=+0.03  embeddedness=+0.54

## vote-louvain-seed_0_gated | vote/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.840  budget=6
  feasible   (intra≤6): SR=0.974  (n=78)
  infeasible (intra>6): SR=0.364  (n=22)
  SR by intra-degree bin: [1-2]: 1.00 (n=51)  [2-5]: 0.92 (n=24)  [5-42]: 0.44 (n=25)
  corr(goal, ·): degree=-0.64  intra_degree=-0.73  community_len=-0.17  embeddedness=-0.04

## vote-louvain-seed_0_itdual | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.717  budget=6
  feasible   (intra≤6): SR=0.863  (n=227)
  infeasible (intra>6): SR=0.260  (n=73)
  SR by intra-degree bin: [1-3]: 0.91 (n=170)  [3-6]: 0.72 (n=57)  [6-45]: 0.26 (n=73)
  corr(goal, ·): degree=-0.56  intra_degree=-0.58  community_len=-0.17  embeddedness=-0.05

## vote-louvain-seed_0_itdual | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.693  HE=0.216  mean rel-cost=0.774 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.21 (n=168)  [3-6]: HE=0.30 (n=57)  [6-43]: HE=0.17 (n=75)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.32 (n=65)  [4-9]: HE=0.33 (n=63)  [9-49]: HE=0.18 (n=63)
  corr(rel_cost, ·): degree=-0.41  intra_degree=-0.33  community_len=-0.20  embeddedness=+0.46

## vote-louvain-seed_0_itsingle | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.633  budget=6
  feasible   (intra≤6): SR=0.739  (n=222)
  infeasible (intra>6): SR=0.333  (n=78)
  SR by intra-degree bin: [1-2]: 0.76 (n=125)  [2-3]: 0.80 (n=49)  [3-7]: 0.66 (n=65)  [7-40]: 0.21 (n=61)
  corr(goal, ·): degree=-0.40  intra_degree=-0.43  community_len=+0.10  embeddedness=-0.03

## vote-louvain-seed_0_itsingle | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.663  HE=0.209  mean rel-cost=0.917 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.18 (n=166)  [3-6]: HE=0.31 (n=59)  [6-42]: HE=0.20 (n=75)
  HE by degree bin:       [1-2]: HE=0.08 (n=109)  [2-4]: HE=0.27 (n=65)  [4-9]: HE=0.39 (n=63)  [9-49]: HE=0.19 (n=63)
  corr(rel_cost, ·): degree=-0.29  intra_degree=-0.25  community_len=-0.15  embeddedness=+0.35

## vote-louvain-seed_0_obj-budget | vote/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.740  budget=6
  feasible   (intra≤6): SR=0.870  (n=77)
  infeasible (intra>6): SR=0.304  (n=23)
  SR by intra-degree bin: [1-3]: 0.90 (n=62)  [3-6]: 0.73 (n=15)  [6-45]: 0.30 (n=23)
  corr(goal, ·): degree=-0.49  intra_degree=-0.51  community_len=+0.10  embeddedness=+0.03

## vote-louvain-seed_0_obj-budget | vote/louvain τ=0.5 β=None gc=1 [side-effects]

n=100  coverage=0.660  HE=0.182  mean rel-cost=0.952 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.16 (n=65)  [3-6]: HE=0.20 (n=11)  [6-34]: HE=0.24 (n=24)
  HE by degree bin:       [1-2]: HE=0.09 (n=44)  [2-3]: HE=0.27 (n=15)  [3-7]: HE=0.31 (n=16)  [7-49]: HE=0.21 (n=25)
  corr(rel_cost, ·): degree=-0.37  intra_degree=-0.34  community_len=-0.00  embeddedness=+0.39

## vote-louvain-seed_0_obj-f1 | vote/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.780  budget=6
  feasible   (intra≤6): SR=0.909  (n=77)
  infeasible (intra>6): SR=0.348  (n=23)
  SR by intra-degree bin: [1-2]: 0.96 (n=50)  [2-5]: 0.84 (n=25)  [5-41]: 0.36 (n=25)
  corr(goal, ·): degree=-0.53  intra_degree=-0.57  community_len=-0.04  embeddedness=+0.04

## vote-louvain-seed_0_obj-f1 | vote/louvain τ=0.5 β=None gc=1 [side-effects]

n=100  coverage=0.570  HE=0.169  mean rel-cost=0.816 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.19 (n=63)  [3-6]: HE=0.21 (n=15)  [6-44]: HE=0.09 (n=22)
  HE by degree bin:       [1-2]: HE=0.12 (n=44)  [2-3]: HE=0.31 (n=15)  [3-7]: HE=0.24 (n=16)  [7-49]: HE=0.12 (n=25)
  corr(rel_cost, ·): degree=-0.37  intra_degree=-0.32  community_len=-0.32  embeddedness=+0.48

## vote-louvain-seed_0_obj-side_effects | vote/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.790  budget=6
  feasible   (intra≤6): SR=0.907  (n=75)
  infeasible (intra>6): SR=0.440  (n=25)
  SR by intra-degree bin: [1-3]: 0.94 (n=63)  [3-6]: 0.75 (n=12)  [6-43]: 0.44 (n=25)
  corr(goal, ·): degree=-0.56  intra_degree=-0.58  community_len=+0.09  embeddedness=+0.10

## vote-louvain-seed_0_obj-side_effects | vote/louvain τ=0.5 β=None gc=1 [side-effects]

n=100  coverage=0.650  HE=0.168  mean rel-cost=0.987 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.09 (n=50)  [2-6]: HE=0.26 (n=26)  [6-45]: HE=0.22 (n=24)
  HE by degree bin:       [1-2]: HE=0.07 (n=44)  [2-3]: HE=0.18 (n=15)  [3-7]: HE=0.30 (n=16)  [7-49]: HE=0.25 (n=25)
  corr(rel_cost, ·): degree=-0.45  intra_degree=-0.40  community_len=-0.20  embeddedness=+0.44

## vote-louvain-seed_0_obj-sr | vote/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.630  budget=6
  feasible   (intra≤6): SR=0.800  (n=75)
  infeasible (intra>6): SR=0.120  (n=25)
  SR by intra-degree bin: [1-3]: 0.80 (n=64)  [3-6]: 0.82 (n=11)  [6-42]: 0.12 (n=25)
  corr(goal, ·): degree=-0.50  intra_degree=-0.52  community_len=+0.15  embeddedness=+0.05

## vote-louvain-seed_0_obj-sr | vote/louvain τ=0.5 β=None gc=1 [side-effects]

n=100  coverage=0.740  HE=0.212  mean rel-cost=0.776 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.17 (n=51)  [2-6]: HE=0.19 (n=25)  [6-44]: HE=0.32 (n=24)
  HE by degree bin:       [1-2]: HE=0.14 (n=44)  [2-3]: HE=0.20 (n=15)  [3-7]: HE=0.28 (n=16)  [7-49]: HE=0.31 (n=25)
  corr(rel_cost, ·): degree=-0.27  intra_degree=-0.24  community_len=-0.30  embeddedness=+0.30

## vote-louvain-seed_0_remfirst | vote/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.793  HE=0.192  mean rel-cost=0.760 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.17 (n=171)  [3-7]: HE=0.33 (n=62)  [7-43]: HE=0.12 (n=67)
  HE by degree bin:       [1-2]: HE=0.08 (n=109)  [2-4]: HE=0.26 (n=65)  [4-9]: HE=0.34 (n=63)  [9-49]: HE=0.17 (n=63)
  corr(rel_cost, ·): degree=-0.35  intra_degree=-0.22  community_len=+0.06  embeddedness=+0.69

## vote-louvain-seed_0_remfirst | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.740  budget=6
  feasible   (intra≤6): SR=0.883  (n=223)
  infeasible (intra>6): SR=0.325  (n=77)
  SR by intra-degree bin: [1-3]: 0.94 (n=171)  [3-7]: 0.68 (n=60)  [7-44]: 0.30 (n=69)
  corr(goal, ·): degree=-0.55  intra_degree=-0.57  community_len=-0.16  embeddedness=-0.03

## vote-louvain-seed_0_remfirst | vote/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.833  HE=0.209  mean rel-cost=0.830 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-3]: HE=0.18 (n=173)  [3-6]: HE=0.31 (n=52)  [6-44]: HE=0.20 (n=75)
  HE by degree bin:       [1-2]: HE=0.09 (n=109)  [2-4]: HE=0.28 (n=65)  [4-9]: HE=0.30 (n=63)  [9-49]: HE=0.25 (n=63)
  corr(rel_cost, ·): degree=-0.09  intra_degree=-0.01  community_len=+0.06  embeddedness=+0.44

## vote-louvain-seed_0_remfirst | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.760  HE=0.198  mean rel-cost=0.740 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.17 (n=166)  [3-6]: HE=0.27 (n=60)  [6-44]: HE=0.20 (n=74)
  HE by degree bin:       [1-2]: HE=0.10 (n=109)  [2-4]: HE=0.24 (n=65)  [4-9]: HE=0.30 (n=63)  [9-49]: HE=0.22 (n=63)
  corr(rel_cost, ·): degree=-0.44  intra_degree=-0.33  community_len=+0.06  embeddedness=+0.63

## vote-louvain-seed_0_remfirst | vote/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.747  HE=0.270  mean rel-cost=0.639 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.20 (n=165)  [3-6]: HE=0.42 (n=60)  [6-46]: HE=0.30 (n=75)
  HE by degree bin:       [1-2]: HE=0.10 (n=109)  [2-4]: HE=0.34 (n=65)  [4-9]: HE=0.45 (n=63)  [9-49]: HE=0.31 (n=63)
  corr(rel_cost, ·): degree=-0.56  intra_degree=-0.48  community_len=-0.01  embeddedness=+0.54

## vote-louvain-seed_0_remfirst | vote/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.800  budget=6
  feasible   (intra≤6): SR=0.947  (n=76)
  infeasible (intra>6): SR=0.333  (n=24)
  SR by intra-degree bin: [1-2]: 0.96 (n=52)  [2-6]: 0.92 (n=24)  [6-43]: 0.33 (n=24)
  corr(goal, ·): degree=-0.57  intra_degree=-0.62  community_len=-0.08  embeddedness=-0.05

## vote-louvain-seed_1 | ca-grqc/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.640  HE=0.233  mean rel-cost=0.850 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.16 (n=62)  [2-3]: HE=0.24 (n=22)  [3-6]: HE=0.28 (n=28)  [6-61]: HE=0.31 (n=38)
  HE by degree bin:       [1-2]: HE=0.08 (n=53)  [2-3]: HE=0.28 (n=25)  [3-7]: HE=0.37 (n=34)  [7-62]: HE=0.29 (n=38)
  corr(rel_cost, ·): degree=+0.00  intra_degree=+0.02  community_len=+0.07  embeddedness=+0.17

## vote-louvain-seed_1 | celegans/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.530  HE=0.323  mean rel-cost=0.502 (over successes)
  HE by intra-degree bin: [1-5]: HE=0.34 (n=86)  [5-8]: HE=0.37 (n=77)  [8-13]: HE=0.23 (n=70)  [13-58]: HE=0.35 (n=67)
  HE by degree bin:       [1-8]: HE=0.25 (n=84)  [8-12]: HE=0.32 (n=78)  [12-17]: HE=0.28 (n=67)  [17-134]: HE=0.46 (n=71)
  corr(rel_cost, ·): degree=-0.36  intra_degree=-0.29  community_len=-0.15  embeddedness=+0.53

## vote-louvain-seed_1 | email/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.513  HE=0.171  mean rel-cost=0.824 (over successes)
  HE by intra-degree bin: [1-6]: HE=0.16 (n=40)  [6-18]: HE=0.23 (n=39)  [18-26]: HE=0.18 (n=35)  [26-75]: HE=0.11 (n=36)
  HE by degree bin:       [1-8]: HE=0.12 (n=39)  [8-25]: HE=0.18 (n=36)  [25-43]: HE=0.19 (n=41)  [43-175]: HE=0.18 (n=34)
  corr(rel_cost, ·): degree=-0.45  intra_degree=-0.34  community_len=-0.35  embeddedness=+0.70

## vote-louvain-seed_1 | football/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.617  HE=0.209  mean rel-cost=0.785 (over successes)
  HE by intra-degree bin: [3-7]: HE=0.41 (n=79)  [7-8]: HE=0.14 (n=147)  [8-11]: HE=0.13 (n=74)
  HE by degree bin:       [7-10]: HE=0.25 (n=95)  [10-11]: HE=0.19 (n=180)  [11-12]: HE=0.20 (n=25)
  corr(rel_cost, ·): degree=+0.15  intra_degree=+0.36  community_len=-0.33  embeddedness=+0.34

## vote-louvain-seed_1 | lfr-mu0.1/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.787  HE=0.152  mean rel-cost=0.869 (over successes)
  HE by intra-degree bin: [3-5]: HE=0.21 (n=40)  [5-7]: HE=0.15 (n=47)  [7-10]: HE=0.16 (n=34)  [10-46]: HE=0.07 (n=29)
  HE by degree bin:       [3-7]: HE=0.16 (n=60)  [7-8]: HE=0.18 (n=20)  [8-12]: HE=0.15 (n=32)  [12-51]: HE=0.13 (n=38)
  corr(rel_cost, ·): degree=+0.01  intra_degree=+0.11  community_len=-0.36  embeddedness=+0.59

## vote-louvain-seed_1 | lfr-mu0.2/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.693  HE=0.251  mean rel-cost=0.658 (over successes)
  HE by intra-degree bin: [1-5]: HE=0.38 (n=59)  [5-6]: HE=0.22 (n=31)  [6-8]: HE=0.15 (n=31)  [8-36]: HE=0.12 (n=29)
  HE by degree bin:       [4-7]: HE=0.34 (n=56)  [7-8]: HE=0.23 (n=21)  [8-11]: HE=0.22 (n=44)  [11-50]: HE=0.13 (n=29)
  corr(rel_cost, ·): degree=+0.16  intra_degree=+0.30  community_len=-0.10  embeddedness=+0.58

## vote-louvain-seed_1 | lfr-mu0.3/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.647  HE=0.338  mean rel-cost=0.505 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.51 (n=54)  [4-5]: HE=0.26 (n=31)  [5-7]: HE=0.18 (n=28)  [7-35]: HE=0.27 (n=37)
  HE by degree bin:       [3-7]: HE=0.38 (n=49)  [7-9]: HE=0.30 (n=41)  [9-11]: HE=0.40 (n=27)  [11-52]: HE=0.26 (n=33)
  corr(rel_cost, ·): degree=-0.08  intra_degree=+0.05  community_len=-0.29  embeddedness=+0.47

## vote-louvain-seed_1 | lfr-mu0.4/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.720  HE=0.551  mean rel-cost=0.240 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.71 (n=49)  [3-4]: HE=0.61 (n=27)  [4-6]: HE=0.52 (n=39)  [6-26]: HE=0.31 (n=35)
  HE by degree bin:       [4-7]: HE=0.64 (n=43)  [7-9]: HE=0.57 (n=40)  [9-12]: HE=0.50 (n=37)  [12-52]: HE=0.46 (n=30)
  corr(rel_cost, ·): degree=+0.07  intra_degree=+0.20  community_len=-0.35  embeddedness=+0.33

## vote-louvain-seed_1 | lfr-mu0.5/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.893  HE=0.763  mean rel-cost=0.145 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.83 (n=54)  [3-4]: HE=0.77 (n=34)  [4-5]: HE=0.71 (n=27)  [5-25]: HE=0.69 (n=35)
  HE by degree bin:       [4-7]: HE=0.74 (n=48)  [7-9]: HE=0.80 (n=46)  [9-11]: HE=0.80 (n=21)  [11-51]: HE=0.73 (n=35)
  corr(rel_cost, ·): degree=-0.49  intra_degree=-0.28  community_len=+0.09  embeddedness=+0.44

## vote-louvain-seed_1 | lfr-mu0.6/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.973  HE=0.850  mean rel-cost=0.126 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.82 (n=75)  [3-4]: HE=nan (n=0)  [4-4]: HE=0.88 (n=38)  [4-15]: HE=0.87 (n=37)
  HE by degree bin:       [4-7]: HE=0.80 (n=56)  [7-8]: HE=0.86 (n=21)  [8-11]: HE=0.89 (n=38)  [11-49]: HE=0.88 (n=35)
  corr(rel_cost, ·): degree=-0.75  intra_degree=-0.63  community_len=-0.01  embeddedness=+0.26

## vote-louvain-seed_1 | lfr-mu0.7/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.987  HE=0.866  mean rel-cost=0.123 (over successes)
  HE by intra-degree bin: [2-3]: HE=0.84 (n=75)  [3-4]: HE=nan (n=0)  [4-5]: HE=0.89 (n=46)  [5-14]: HE=0.89 (n=29)
  HE by degree bin:       [4-7]: HE=0.81 (n=52)  [7-8]: HE=0.88 (n=27)  [8-11]: HE=0.89 (n=40)  [11-51]: HE=0.91 (n=31)
  corr(rel_cost, ·): degree=-0.75  intra_degree=-0.60  community_len=+0.08  embeddedness=+0.33

## vote-louvain-seed_1 | lfr-n100/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.560  HE=0.394  mean rel-cost=0.297 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.52 (n=57)  [4-5]: HE=0.42 (n=32)  [5-7]: HE=0.30 (n=42)  [7-24]: HE=0.19 (n=19)
  HE by degree bin:       [4-6]: HE=0.50 (n=44)  [6-8]: HE=0.32 (n=38)  [8-10]: HE=0.43 (n=39)  [10-33]: HE=0.29 (n=29)
  corr(rel_cost, ·): degree=-0.10  intra_degree=+0.16  community_len=+0.03  embeddedness=+0.50

## vote-louvain-seed_1 | lfr-n1000/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.620  HE=0.265  mean rel-cost=0.601 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.37 (n=60)  [4-5]: HE=0.24 (n=24)  [5-7]: HE=0.18 (n=37)  [7-19]: HE=0.18 (n=29)
  HE by degree bin:       [4-6]: HE=0.35 (n=39)  [6-8]: HE=0.28 (n=37)  [8-11]: HE=0.20 (n=41)  [11-31]: HE=0.23 (n=33)
  corr(rel_cost, ·): degree=-0.09  intra_degree=+0.06  community_len=-0.05  embeddedness=+0.52

## vote-louvain-seed_1 | lfr-n2000/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.553  HE=0.262  mean rel-cost=0.563 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.39 (n=50)  [4-5]: HE=0.25 (n=26)  [5-8]: HE=0.23 (n=40)  [8-32]: HE=0.12 (n=34)
  HE by degree bin:       [4-7]: HE=0.36 (n=56)  [7-9]: HE=0.20 (n=25)  [9-14]: HE=0.27 (n=38)  [14-48]: HE=0.13 (n=31)
  corr(rel_cost, ·): degree=+0.19  intra_degree=+0.28  community_len=-0.21  embeddedness=+0.41

## vote-louvain-seed_1 | lfr-n250/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.600  HE=0.295  mean rel-cost=0.512 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.36 (n=70)  [4-5]: HE=0.28 (n=28)  [5-6]: HE=0.22 (n=15)  [6-30]: HE=0.22 (n=37)
  HE by degree bin:       [4-6]: HE=0.30 (n=47)  [6-8]: HE=0.26 (n=39)  [8-10]: HE=0.36 (n=32)  [10-47]: HE=0.26 (n=32)
  corr(rel_cost, ·): degree=+0.02  intra_degree=+0.20  community_len=-0.08  embeddedness=+0.56

## vote-louvain-seed_1 | lfr-n500/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.667  HE=0.353  mean rel-cost=0.481 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.62 (n=55)  [4-5]: HE=0.24 (n=27)  [5-8]: HE=0.20 (n=30)  [8-36]: HE=0.17 (n=38)
  HE by degree bin:       [3-7]: HE=0.43 (n=49)  [7-9]: HE=0.42 (n=41)  [9-11]: HE=0.31 (n=27)  [11-52]: HE=0.19 (n=33)
  corr(rel_cost, ·): degree=-0.07  intra_degree=+0.08  community_len=-0.31  embeddedness=+0.55

## vote-louvain-seed_1 | p2p/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.980  HE=0.542  mean rel-cost=0.447 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.33 (n=90)  [2-4]: HE=0.87 (n=23)  [4-13]: HE=0.84 (n=37)
  HE by degree bin:       [1-3]: HE=0.25 (n=76)  [3-11]: HE=0.82 (n=41)  [11-25]: HE=0.87 (n=33)
  corr(rel_cost, ·): degree=-0.78  intra_degree=-0.64  community_len=-0.23  embeddedness=+0.82

## vote-louvain-seed_1 | polb/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.610  HE=0.252  mean rel-cost=0.647 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.35 (n=92)  [4-6]: HE=0.26 (n=77)  [6-9]: HE=0.23 (n=61)  [9-25]: HE=0.14 (n=70)
  HE by degree bin:       [2-5]: HE=0.31 (n=123)  [5-7]: HE=0.30 (n=51)  [7-10]: HE=0.25 (n=52)  [10-25]: HE=0.13 (n=74)
  corr(rel_cost, ·): degree=-0.10  intra_degree=-0.02  community_len=-0.25  embeddedness=+0.28

## vote-louvain-seed_1 | polblogs/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.460  HE=0.158  mean rel-cost=0.721 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.19 (n=43)  [4-13]: HE=0.24 (n=36)  [13-38]: HE=0.13 (n=34)  [38-139]: HE=0.07 (n=37)
  HE by degree bin:       [1-4]: HE=0.15 (n=39)  [4-14]: HE=0.26 (n=44)  [14-40]: HE=0.13 (n=29)  [40-147]: HE=0.07 (n=38)
  corr(rel_cost, ·): degree=-0.17  intra_degree=-0.14  community_len=-0.05  embeddedness=+0.29

## vote-louvain-seed_1 | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.927  HE=0.322  mean rel-cost=0.895 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.20 (n=136)  [2-3]: HE=0.27 (n=34)  [3-7]: HE=0.40 (n=63)  [7-36]: HE=0.51 (n=67)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.34 (n=65)  [4-9]: HE=0.47 (n=63)  [9-49]: HE=0.52 (n=63)
  corr(rel_cost, ·): degree=-0.24  intra_degree=-0.19  community_len=-0.25  embeddedness=+0.34

## vote-louvain-seed_1 | vote/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.580  HE=0.165  mean rel-cost=0.929 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.14 (n=168)  [3-6]: HE=0.26 (n=59)  [6-44]: HE=0.15 (n=73)
  HE by degree bin:       [1-2]: HE=0.07 (n=109)  [2-4]: HE=0.19 (n=65)  [4-9]: HE=0.31 (n=63)  [9-49]: HE=0.16 (n=63)
  corr(rel_cost, ·): degree=-0.36  intra_degree=-0.30  community_len=-0.21  embeddedness=+0.44

## vote-louvain-seed_1 | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.617  budget=6
  feasible   (intra≤6): SR=0.698  (n=225)
  infeasible (intra>6): SR=0.373  (n=75)
  SR by intra-degree bin: [1-2]: 0.73 (n=75)  [2-3]: 0.74 (n=91)  [3-6]: 0.59 (n=59)  [6-45]: 0.37 (n=75)
  corr(goal, ·): degree=-0.32  intra_degree=-0.33  community_len=+0.14  embeddedness=-0.05

## vote-louvain-seed_1 | vote/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.747  HE=0.207  mean rel-cost=1.136 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-3]: HE=0.17 (n=167)  [3-7]: HE=0.35 (n=72)  [7-42]: HE=0.14 (n=61)
  HE by degree bin:       [1-2]: HE=0.09 (n=109)  [2-4]: HE=0.25 (n=65)  [4-9]: HE=0.38 (n=63)  [9-49]: HE=0.19 (n=63)
  corr(rel_cost, ·): degree=-0.17  intra_degree=-0.13  community_len=-0.15  embeddedness=+0.33

## vote-louvain-seed_1 | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.633  HE=0.205  mean rel-cost=0.803 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.15 (n=125)  [2-3]: HE=0.33 (n=43)  [3-6]: HE=0.27 (n=60)  [6-40]: HE=0.18 (n=72)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.26 (n=65)  [4-9]: HE=0.34 (n=63)  [9-49]: HE=0.18 (n=63)
  corr(rel_cost, ·): degree=-0.37  intra_degree=-0.31  community_len=-0.18  embeddedness=+0.46

## vote-louvain-seed_1 | vote/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.687  HE=0.267  mean rel-cost=0.687 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.22 (n=170)  [3-6]: HE=0.39 (n=56)  [6-44]: HE=0.29 (n=74)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.32 (n=65)  [4-9]: HE=0.40 (n=63)  [9-49]: HE=0.32 (n=63)
  corr(rel_cost, ·): degree=-0.51  intra_degree=-0.45  community_len=-0.06  embeddedness=+0.44

## vote-louvain-seed_1 | vote/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.730  budget=6
  feasible   (intra≤6): SR=0.855  (n=76)
  infeasible (intra>6): SR=0.333  (n=24)
  SR by intra-degree bin: [1-3]: 0.88 (n=65)  [3-6]: 0.73 (n=11)  [6-46]: 0.33 (n=24)
  corr(goal, ·): degree=-0.44  intra_degree=-0.47  community_len=+0.03  embeddedness=-0.10

## vote-louvain-seed_1 | vote/walktrap τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.348  mean rel-cost=0.963 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.22 (n=175)  [3-6]: HE=0.57 (n=52)  [6-44]: HE=0.50 (n=73)
  HE by degree bin:       [1-2]: HE=0.07 (n=109)  [2-4]: HE=0.40 (n=65)  [4-9]: HE=0.59 (n=63)  [9-49]: HE=0.54 (n=63)
  corr(rel_cost, ·): degree=-0.30  intra_degree=-0.23  community_len=-0.13  embeddedness=+0.38

## vote-louvain-seed_1 | words/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.747  HE=0.474  mean rel-cost=0.411 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.40 (n=120)  [2-3]: HE=0.67 (n=54)  [3-4]: HE=0.46 (n=61)  [4-13]: HE=0.46 (n=65)
  HE by degree bin:       [1-3]: HE=0.30 (n=83)  [3-6]: HE=0.55 (n=82)  [6-10]: HE=0.60 (n=68)  [10-49]: HE=0.48 (n=67)
  corr(rel_cost, ·): degree=-0.45  intra_degree=-0.42  community_len=+0.05  embeddedness=+0.65

## vote-louvain-seed_1_beta1.0 | vote/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.733  HE=0.158  mean rel-cost=0.791 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.12 (n=135)  [2-3]: HE=0.25 (n=38)  [3-6]: HE=0.24 (n=53)  [6-42]: HE=0.13 (n=74)
  HE by degree bin:       [1-2]: HE=0.07 (n=109)  [2-4]: HE=0.23 (n=65)  [4-9]: HE=0.22 (n=63)  [9-49]: HE=0.17 (n=63)
  corr(rel_cost, ·): degree=-0.37  intra_degree=-0.24  community_len=+0.12  embeddedness=+0.65

## vote-louvain-seed_1_beta1.0 | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.713  budget=6
  feasible   (intra≤6): SR=0.861  (n=223)
  infeasible (intra>6): SR=0.286  (n=77)
  SR by intra-degree bin: [1-3]: 0.89 (n=167)  [3-7]: 0.72 (n=65)  [7-46]: 0.26 (n=68)
  corr(goal, ·): degree=-0.53  intra_degree=-0.53  community_len=-0.03  embeddedness=+0.04

## vote-louvain-seed_1_beta1.0 | vote/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.787  HE=0.180  mean rel-cost=0.882 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-3]: HE=0.19 (n=172)  [3-6]: HE=0.23 (n=53)  [6-41]: HE=0.13 (n=75)
  HE by degree bin:       [1-2]: HE=0.10 (n=109)  [2-4]: HE=0.23 (n=65)  [4-9]: HE=0.27 (n=63)  [9-49]: HE=0.17 (n=63)
  corr(rel_cost, ·): degree=+0.01  intra_degree=+0.09  community_len=+0.14  embeddedness=+0.45

## vote-louvain-seed_1_beta1.0 | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.743  HE=0.202  mean rel-cost=0.734 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.18 (n=164)  [3-6]: HE=0.38 (n=61)  [6-32]: HE=0.11 (n=75)
  HE by degree bin:       [1-2]: HE=0.09 (n=109)  [2-4]: HE=0.29 (n=65)  [4-9]: HE=0.38 (n=63)  [9-49]: HE=0.13 (n=63)
  corr(rel_cost, ·): degree=-0.42  intra_degree=-0.35  community_len=-0.02  embeddedness=+0.52

## vote-louvain-seed_1_beta1.0 | vote/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.763  HE=0.290  mean rel-cost=0.623 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.20 (n=131)  [2-3]: HE=0.41 (n=41)  [3-7]: HE=0.43 (n=65)  [7-43]: HE=0.25 (n=63)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.43 (n=65)  [4-9]: HE=0.45 (n=63)  [9-49]: HE=0.27 (n=63)
  corr(rel_cost, ·): degree=-0.57  intra_degree=-0.51  community_len=+0.06  embeddedness=+0.52

## vote-louvain-seed_1_beta1.0 | vote/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.720  budget=6
  feasible   (intra≤6): SR=0.831  (n=77)
  infeasible (intra>6): SR=0.348  (n=23)
  SR by intra-degree bin: [1-2]: 0.79 (n=53)  [2-6]: 0.92 (n=24)  [6-46]: 0.35 (n=23)
  corr(goal, ·): degree=-0.40  intra_degree=-0.43  community_len=-0.10  embeddedness=-0.12

## vote-louvain-seed_1_gated | vote/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.737  HE=0.204  mean rel-cost=0.728 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.16 (n=127)  [2-3]: HE=0.27 (n=37)  [3-7]: HE=0.33 (n=71)  [7-40]: HE=0.12 (n=65)
  HE by degree bin:       [1-2]: HE=0.09 (n=109)  [2-4]: HE=0.31 (n=65)  [4-9]: HE=0.34 (n=63)  [9-49]: HE=0.15 (n=63)
  corr(rel_cost, ·): degree=-0.31  intra_degree=-0.21  community_len=+0.08  embeddedness=+0.64

## vote-louvain-seed_1_gated | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.733  budget=6
  feasible   (intra≤6): SR=0.888  (n=224)
  infeasible (intra>6): SR=0.276  (n=76)
  SR by intra-degree bin: [1-3]: 0.92 (n=169)  [3-7]: 0.74 (n=66)  [7-45]: 0.23 (n=65)
  corr(goal, ·): degree=-0.60  intra_degree=-0.61  community_len=-0.27  embeddedness=+0.03

## vote-louvain-seed_1_gated | vote/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.837  HE=0.220  mean rel-cost=0.807 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-3]: HE=0.20 (n=166)  [3-6]: HE=0.35 (n=61)  [6-45]: HE=0.17 (n=73)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.27 (n=65)  [4-9]: HE=0.38 (n=63)  [9-49]: HE=0.18 (n=63)
  corr(rel_cost, ·): degree=-0.05  intra_degree=+0.08  community_len=+0.03  embeddedness=+0.52

## vote-louvain-seed_1_gated | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.763  HE=0.218  mean rel-cost=0.720 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.20 (n=168)  [3-7]: HE=0.30 (n=66)  [7-44]: HE=0.18 (n=66)
  HE by degree bin:       [1-2]: HE=0.10 (n=109)  [2-4]: HE=0.31 (n=65)  [4-9]: HE=0.34 (n=63)  [9-49]: HE=0.20 (n=63)
  corr(rel_cost, ·): degree=-0.41  intra_degree=-0.31  community_len=-0.04  embeddedness=+0.58

## vote-louvain-seed_1_gated | vote/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.753  HE=0.296  mean rel-cost=0.607 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.23 (n=170)  [3-6]: HE=0.49 (n=57)  [6-44]: HE=0.29 (n=73)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.38 (n=65)  [4-9]: HE=0.47 (n=63)  [9-49]: HE=0.32 (n=63)
  corr(rel_cost, ·): degree=-0.60  intra_degree=-0.53  community_len=-0.02  embeddedness=+0.52

## vote-louvain-seed_1_gated | vote/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.810  budget=6
  feasible   (intra≤6): SR=0.987  (n=76)
  infeasible (intra>6): SR=0.250  (n=24)
  SR by intra-degree bin: [1-3]: 0.98 (n=63)  [3-4]: 1.00 (n=12)  [4-38]: 0.28 (n=25)
  corr(goal, ·): degree=-0.78  intra_degree=-0.83  community_len=-0.19  embeddedness=-0.02

## vote-louvain-seed_1_itdual | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.727  budget=6
  feasible   (intra≤6): SR=0.859  (n=227)
  infeasible (intra>6): SR=0.315  (n=73)
  SR by intra-degree bin: [1-3]: 0.90 (n=172)  [3-6]: 0.75 (n=55)  [6-43]: 0.32 (n=73)
  corr(goal, ·): degree=-0.54  intra_degree=-0.57  community_len=-0.21  embeddedness=-0.03

## vote-louvain-seed_1_itdual | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.787  HE=0.233  mean rel-cost=0.706 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.18 (n=165)  [3-6]: HE=0.34 (n=60)  [6-35]: HE=0.26 (n=75)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.26 (n=65)  [4-9]: HE=0.35 (n=63)  [9-49]: HE=0.29 (n=63)
  corr(rel_cost, ·): degree=-0.44  intra_degree=-0.32  community_len=+0.01  embeddedness=+0.64

## vote-louvain-seed_1_itsingle | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.677  budget=6
  feasible   (intra≤6): SR=0.843  (n=223)
  infeasible (intra>6): SR=0.195  (n=77)
  SR by intra-degree bin: [1-3]: 0.86 (n=173)  [3-7]: 0.71 (n=59)  [7-45]: 0.19 (n=68)
  corr(goal, ·): degree=-0.56  intra_degree=-0.57  community_len=-0.21  embeddedness=+0.02

## vote-louvain-seed_1_itsingle | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.750  HE=0.189  mean rel-cost=0.748 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.18 (n=166)  [3-7]: HE=0.24 (n=68)  [7-43]: HE=0.15 (n=66)
  HE by degree bin:       [1-2]: HE=0.10 (n=109)  [2-4]: HE=0.27 (n=65)  [4-9]: HE=0.28 (n=63)  [9-49]: HE=0.17 (n=63)
  corr(rel_cost, ·): degree=-0.46  intra_degree=-0.36  community_len=+0.05  embeddedness=+0.56

## vote-louvain-seed_1_remfirst | vote/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.727  HE=0.179  mean rel-cost=0.754 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.17 (n=176)  [3-6]: HE=0.24 (n=52)  [6-42]: HE=0.15 (n=72)
  HE by degree bin:       [1-2]: HE=0.07 (n=109)  [2-4]: HE=0.24 (n=65)  [4-9]: HE=0.31 (n=63)  [9-49]: HE=0.17 (n=63)
  corr(rel_cost, ·): degree=-0.47  intra_degree=-0.34  community_len=+0.16  embeddedness=+0.64

## vote-louvain-seed_1_remfirst | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.703  budget=6
  feasible   (intra≤6): SR=0.864  (n=221)
  infeasible (intra>6): SR=0.253  (n=79)
  SR by intra-degree bin: [1-2]: 0.94 (n=127)  [2-3]: 0.76 (n=42)  [3-7]: 0.69 (n=64)  [7-38]: 0.22 (n=67)
  corr(goal, ·): degree=-0.55  intra_degree=-0.60  community_len=-0.17  embeddedness=+0.02

## vote-louvain-seed_1_remfirst | vote/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.723  HE=0.214  mean rel-cost=0.753 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-3]: HE=0.19 (n=168)  [3-7]: HE=0.29 (n=69)  [7-32]: HE=0.19 (n=63)
  HE by degree bin:       [1-2]: HE=0.09 (n=109)  [2-4]: HE=0.30 (n=65)  [4-9]: HE=0.34 (n=63)  [9-49]: HE=0.22 (n=63)
  corr(rel_cost, ·): degree=-0.08  intra_degree=+0.01  community_len=+0.01  embeddedness=+0.41

## vote-louvain-seed_1_remfirst | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.797  HE=0.215  mean rel-cost=0.730 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.20 (n=168)  [3-7]: HE=0.36 (n=63)  [7-43]: HE=0.13 (n=69)
  HE by degree bin:       [1-2]: HE=0.09 (n=109)  [2-4]: HE=0.32 (n=65)  [4-9]: HE=0.37 (n=63)  [9-49]: HE=0.17 (n=63)
  corr(rel_cost, ·): degree=-0.42  intra_degree=-0.33  community_len=+0.10  embeddedness=+0.57

## vote-louvain-seed_1_remfirst | vote/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.803  HE=0.334  mean rel-cost=0.594 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.26 (n=167)  [3-7]: HE=0.42 (n=70)  [7-39]: HE=0.44 (n=63)
  HE by degree bin:       [1-2]: HE=0.14 (n=109)  [2-4]: HE=0.41 (n=65)  [4-9]: HE=0.46 (n=63)  [9-49]: HE=0.46 (n=63)
  corr(rel_cost, ·): degree=-0.53  intra_degree=-0.48  community_len=+0.04  embeddedness=+0.46

## vote-louvain-seed_1_remfirst | vote/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.460  budget=6
  feasible   (intra≤6): SR=0.513  (n=76)
  infeasible (intra>6): SR=0.292  (n=24)
  SR by intra-degree bin: [1-2]: 0.42 (n=50)  [2-6]: 0.69 (n=26)  [6-43]: 0.29 (n=24)
  corr(goal, ·): degree=-0.04  intra_degree=-0.13  community_len=-0.36  embeddedness=-0.33

## vote-louvain-seed_2 | ca-grqc/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.807  HE=0.176  mean rel-cost=0.782 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.15 (n=60)  [2-3]: HE=0.12 (n=23)  [3-6]: HE=0.20 (n=29)  [6-61]: HE=0.24 (n=38)
  HE by degree bin:       [1-2]: HE=0.08 (n=53)  [2-3]: HE=0.17 (n=25)  [3-7]: HE=0.26 (n=34)  [7-62]: HE=0.25 (n=38)
  corr(rel_cost, ·): degree=-0.03  intra_degree=+0.01  community_len=+0.15  embeddedness=+0.44

## vote-louvain-seed_2 | celegans/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.620  HE=0.316  mean rel-cost=0.490 (over successes)
  HE by intra-degree bin: [1-5]: HE=0.37 (n=101)  [5-8]: HE=0.30 (n=52)  [8-13]: HE=0.31 (n=85)  [13-89]: HE=0.24 (n=62)
  HE by degree bin:       [1-8]: HE=0.22 (n=84)  [8-12]: HE=0.28 (n=78)  [12-17]: HE=0.34 (n=67)  [17-134]: HE=0.44 (n=71)
  corr(rel_cost, ·): degree=-0.44  intra_degree=-0.21  community_len=+0.14  embeddedness=+0.71

## vote-louvain-seed_2 | email/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.553  HE=0.228  mean rel-cost=0.588 (over successes)
  HE by intra-degree bin: [1-6]: HE=0.17 (n=40)  [6-17]: HE=0.29 (n=36)  [17-27]: HE=0.30 (n=39)  [27-66]: HE=0.15 (n=35)
  HE by degree bin:       [1-8]: HE=0.08 (n=39)  [8-25]: HE=0.34 (n=36)  [25-43]: HE=0.25 (n=41)  [43-175]: HE=0.25 (n=34)
  corr(rel_cost, ·): degree=-0.40  intra_degree=-0.29  community_len=-0.33  embeddedness=+0.71

## vote-louvain-seed_2 | football/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.837  HE=0.334  mean rel-cost=0.601 (over successes)
  HE by intra-degree bin: [3-7]: HE=0.46 (n=87)  [7-8]: HE=0.30 (n=175)  [8-9]: HE=0.21 (n=38)
  HE by degree bin:       [7-10]: HE=0.33 (n=95)  [10-11]: HE=0.32 (n=180)  [11-12]: HE=0.44 (n=25)
  corr(rel_cost, ·): degree=+0.18  intra_degree=+0.66  community_len=-0.15  embeddedness=+0.67

## vote-louvain-seed_2 | lfr-mu0.1/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.953  HE=0.203  mean rel-cost=0.787 (over successes)
  HE by intra-degree bin: [3-5]: HE=0.25 (n=40)  [5-7]: HE=0.20 (n=47)  [7-10]: HE=0.17 (n=34)  [10-46]: HE=0.17 (n=29)
  HE by degree bin:       [3-7]: HE=0.19 (n=60)  [7-8]: HE=0.21 (n=20)  [8-12]: HE=0.23 (n=32)  [12-51]: HE=0.20 (n=38)
  corr(rel_cost, ·): degree=+0.01  intra_degree=+0.17  community_len=-0.05  embeddedness=+0.92

## vote-louvain-seed_2 | lfr-mu0.2/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.927  HE=0.379  mean rel-cost=0.591 (over successes)
  HE by intra-degree bin: [1-5]: HE=0.49 (n=59)  [5-6]: HE=0.31 (n=31)  [6-8]: HE=0.32 (n=32)  [8-36]: HE=0.28 (n=28)
  HE by degree bin:       [4-7]: HE=0.43 (n=56)  [7-8]: HE=0.38 (n=21)  [8-11]: HE=0.35 (n=44)  [11-50]: HE=0.33 (n=29)
  corr(rel_cost, ·): degree=+0.15  intra_degree=+0.35  community_len=+0.01  embeddedness=+0.90

## vote-louvain-seed_2 | lfr-mu0.3/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.747  HE=0.414  mean rel-cost=0.446 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.52 (n=56)  [4-5]: HE=0.43 (n=24)  [5-7]: HE=0.31 (n=33)  [7-36]: HE=0.33 (n=37)
  HE by degree bin:       [3-7]: HE=0.47 (n=49)  [7-9]: HE=0.36 (n=41)  [9-11]: HE=0.39 (n=27)  [11-52]: HE=0.42 (n=33)
  corr(rel_cost, ·): degree=+0.05  intra_degree=+0.32  community_len=+0.18  embeddedness=+0.78

## vote-louvain-seed_2 | lfr-mu0.4/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.820  HE=0.621  mean rel-cost=0.242 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.76 (n=50)  [3-4]: HE=0.66 (n=32)  [4-6]: HE=0.55 (n=37)  [6-24]: HE=0.45 (n=31)
  HE by degree bin:       [4-7]: HE=0.69 (n=43)  [7-9]: HE=0.64 (n=40)  [9-12]: HE=0.53 (n=37)  [12-52]: HE=0.60 (n=30)
  corr(rel_cost, ·): degree=-0.04  intra_degree=+0.19  community_len=-0.04  embeddedness=+0.58

## vote-louvain-seed_2 | lfr-mu0.5/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.827  HE=0.693  mean rel-cost=0.162 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.77 (n=64)  [3-4]: HE=0.65 (n=21)  [4-6]: HE=0.61 (n=38)  [6-22]: HE=0.67 (n=27)
  HE by degree bin:       [4-7]: HE=0.66 (n=48)  [7-9]: HE=0.76 (n=46)  [9-11]: HE=0.65 (n=21)  [11-51]: HE=0.68 (n=35)
  corr(rel_cost, ·): degree=-0.46  intra_degree=-0.29  community_len=-0.02  embeddedness=+0.32

## vote-louvain-seed_2 | lfr-mu0.6/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.973  HE=0.853  mean rel-cost=0.124 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.84 (n=39)  [2-4]: HE=0.87 (n=65)  [4-5]: HE=0.78 (n=23)  [5-21]: HE=0.90 (n=23)
  HE by degree bin:       [4-7]: HE=0.83 (n=56)  [7-8]: HE=0.79 (n=21)  [8-11]: HE=0.87 (n=38)  [11-49]: HE=0.91 (n=35)
  corr(rel_cost, ·): degree=-0.76  intra_degree=-0.59  community_len=-0.15  embeddedness=+0.21

## vote-louvain-seed_2 | lfr-mu0.7/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.880  mean rel-cost=0.120 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.85 (n=61)  [3-4]: HE=0.89 (n=52)  [4-16]: HE=0.92 (n=37)
  HE by degree bin:       [4-7]: HE=0.83 (n=52)  [7-8]: HE=0.88 (n=27)  [8-11]: HE=0.90 (n=40)  [11-51]: HE=0.94 (n=31)
  corr(rel_cost, ·): degree=-0.80  intra_degree=-0.68  community_len=-0.09  embeddedness=+0.36

## vote-louvain-seed_2 | lfr-n100/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.647  HE=0.444  mean rel-cost=0.314 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.64 (n=61)  [4-5]: HE=0.45 (n=31)  [5-6]: HE=0.23 (n=24)  [6-20]: HE=0.24 (n=34)
  HE by degree bin:       [4-6]: HE=0.53 (n=44)  [6-8]: HE=0.47 (n=38)  [8-10]: HE=0.42 (n=39)  [10-33]: HE=0.31 (n=29)
  corr(rel_cost, ·): degree=-0.04  intra_degree=+0.30  community_len=+0.27  embeddedness=+0.66

## vote-louvain-seed_2 | lfr-n1000/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.853  HE=0.441  mean rel-cost=0.483 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.53 (n=61)  [4-5]: HE=0.41 (n=27)  [5-7]: HE=0.38 (n=33)  [7-19]: HE=0.34 (n=29)
  HE by degree bin:       [4-6]: HE=0.45 (n=39)  [6-8]: HE=0.50 (n=37)  [8-11]: HE=0.42 (n=41)  [11-31]: HE=0.39 (n=33)
  corr(rel_cost, ·): degree=-0.10  intra_degree=+0.16  community_len=+0.06  embeddedness=+0.77

## vote-louvain-seed_2 | lfr-n2000/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.853  HE=0.476  mean rel-cost=0.442 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.60 (n=51)  [4-5]: HE=0.44 (n=26)  [5-8]: HE=0.43 (n=40)  [8-32]: HE=0.38 (n=33)
  HE by degree bin:       [4-7]: HE=0.52 (n=56)  [7-9]: HE=0.45 (n=25)  [9-14]: HE=0.49 (n=38)  [14-48]: HE=0.40 (n=31)
  corr(rel_cost, ·): degree=+0.12  intra_degree=+0.25  community_len=-0.11  embeddedness=+0.62

## vote-louvain-seed_2 | lfr-n250/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.753  HE=0.420  mean rel-cost=0.443 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.51 (n=75)  [4-4]: HE=nan (n=0)  [4-6]: HE=0.31 (n=40)  [6-30]: HE=0.34 (n=35)
  HE by degree bin:       [4-6]: HE=0.41 (n=47)  [6-8]: HE=0.38 (n=39)  [8-10]: HE=0.53 (n=32)  [10-47]: HE=0.38 (n=32)
  corr(rel_cost, ·): degree=-0.17  intra_degree=+0.08  community_len=+0.22  embeddedness=+0.77

## vote-louvain-seed_2 | lfr-n500/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.747  HE=0.406  mean rel-cost=0.457 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.50 (n=54)  [4-5]: HE=0.44 (n=30)  [5-7]: HE=0.36 (n=30)  [7-35]: HE=0.28 (n=36)
  HE by degree bin:       [3-7]: HE=0.40 (n=49)  [7-9]: HE=0.45 (n=41)  [9-11]: HE=0.44 (n=27)  [11-52]: HE=0.34 (n=33)
  corr(rel_cost, ·): degree=+0.03  intra_degree=+0.26  community_len=+0.04  embeddedness=+0.81

## vote-louvain-seed_2 | p2p/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.993  HE=0.544  mean rel-cost=0.452 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.33 (n=88)  [2-4]: HE=0.85 (n=27)  [4-13]: HE=0.85 (n=35)
  HE by degree bin:       [1-3]: HE=0.25 (n=76)  [3-11]: HE=0.82 (n=41)  [11-25]: HE=0.88 (n=33)
  corr(rel_cost, ·): degree=-0.76  intra_degree=-0.61  community_len=-0.03  embeddedness=+0.82

## vote-louvain-seed_2 | polb/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.757  HE=0.196  mean rel-cost=0.741 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.37 (n=92)  [4-6]: HE=0.12 (n=78)  [6-9]: HE=0.10 (n=60)  [9-25]: HE=0.14 (n=70)
  HE by degree bin:       [2-5]: HE=0.23 (n=123)  [5-7]: HE=0.14 (n=51)  [7-10]: HE=0.24 (n=52)  [10-25]: HE=0.15 (n=74)
  corr(rel_cost, ·): degree=-0.07  intra_degree=+0.08  community_len=+0.21  embeddedness=+0.65

## vote-louvain-seed_2 | polblogs/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.847  HE=0.105  mean rel-cost=0.875 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.15 (n=43)  [4-13]: HE=0.12 (n=36)  [13-38]: HE=0.06 (n=34)  [38-139]: HE=0.09 (n=37)
  HE by degree bin:       [1-4]: HE=0.10 (n=39)  [4-14]: HE=0.13 (n=44)  [14-40]: HE=0.10 (n=29)  [40-147]: HE=0.09 (n=38)
  corr(rel_cost, ·): degree=-0.08  intra_degree=+0.01  community_len=+0.53  embeddedness=+0.86

## vote-louvain-seed_2 | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.340  mean rel-cost=0.660 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.20 (n=136)  [2-3]: HE=0.37 (n=34)  [3-7]: HE=0.48 (n=63)  [7-36]: HE=0.47 (n=67)
  HE by degree bin:       [1-2]: HE=0.09 (n=109)  [2-4]: HE=0.44 (n=65)  [4-9]: HE=0.48 (n=63)  [9-49]: HE=0.53 (n=63)
  corr(rel_cost, ·): degree=-0.40  intra_degree=-0.28  community_len=+0.13  embeddedness=+0.68

## vote-louvain-seed_2 | vote/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.773  HE=0.163  mean rel-cost=0.794 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.15 (n=169)  [3-7]: HE=0.24 (n=63)  [7-44]: HE=0.12 (n=68)
  HE by degree bin:       [1-2]: HE=0.07 (n=109)  [2-4]: HE=0.24 (n=65)  [4-9]: HE=0.27 (n=63)  [9-49]: HE=0.14 (n=63)
  corr(rel_cost, ·): degree=-0.30  intra_degree=-0.19  community_len=+0.08  embeddedness=+0.70

## vote-louvain-seed_2 | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.740  budget=6
  feasible   (intra≤6): SR=0.883  (n=230)
  infeasible (intra>6): SR=0.271  (n=70)
  SR by intra-degree bin: [1-3]: 0.92 (n=173)  [3-6]: 0.75 (n=57)  [6-40]: 0.27 (n=70)
  corr(goal, ·): degree=-0.50  intra_degree=-0.55  community_len=-0.05  embeddedness=+0.02

## vote-louvain-seed_2 | vote/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.847  HE=0.203  mean rel-cost=0.829 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-3]: HE=0.20 (n=170)  [3-7]: HE=0.31 (n=69)  [7-40]: HE=0.09 (n=61)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.25 (n=65)  [4-9]: HE=0.38 (n=63)  [9-49]: HE=0.14 (n=63)
  corr(rel_cost, ·): degree=-0.04  intra_degree=+0.09  community_len=+0.08  embeddedness=+0.55

## vote-louvain-seed_2 | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.760  HE=0.199  mean rel-cost=0.741 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.17 (n=165)  [3-6]: HE=0.37 (n=60)  [6-46]: HE=0.13 (n=75)
  HE by degree bin:       [1-2]: HE=0.09 (n=109)  [2-4]: HE=0.26 (n=65)  [4-9]: HE=0.37 (n=63)  [9-49]: HE=0.15 (n=63)
  corr(rel_cost, ·): degree=-0.38  intra_degree=-0.28  community_len=-0.04  embeddedness=+0.61

## vote-louvain-seed_2 | vote/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.773  HE=0.321  mean rel-cost=0.587 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.09 (n=75)  [2-3]: HE=0.37 (n=96)  [3-7]: HE=0.45 (n=63)  [7-38]: HE=0.39 (n=66)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.41 (n=65)  [4-9]: HE=0.46 (n=63)  [9-49]: HE=0.43 (n=63)
  corr(rel_cost, ·): degree=-0.59  intra_degree=-0.54  community_len=+0.17  embeddedness=+0.54

## vote-louvain-seed_2 | vote/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.830  budget=6
  feasible   (intra≤6): SR=0.974  (n=77)
  infeasible (intra>6): SR=0.348  (n=23)
  SR by intra-degree bin: [1-3]: 0.98 (n=63)  [3-6]: 0.93 (n=14)  [6-44]: 0.35 (n=23)
  corr(goal, ·): degree=-0.59  intra_degree=-0.64  community_len=-0.21  embeddedness=-0.02

## vote-louvain-seed_2 | vote/walktrap τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.348  mean rel-cost=0.652 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.24 (n=175)  [3-6]: HE=0.61 (n=52)  [6-44]: HE=0.41 (n=73)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.42 (n=65)  [4-9]: HE=0.56 (n=63)  [9-49]: HE=0.47 (n=63)
  corr(rel_cost, ·): degree=-0.26  intra_degree=-0.09  community_len=+0.10  embeddedness=+0.71

## vote-louvain-seed_2 | words/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.807  HE=0.522  mean rel-cost=0.353 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.39 (n=100)  [2-3]: HE=0.58 (n=55)  [3-5]: HE=0.65 (n=89)  [5-18]: HE=0.50 (n=56)
  HE by degree bin:       [1-3]: HE=0.30 (n=83)  [3-6]: HE=0.65 (n=82)  [6-10]: HE=0.59 (n=68)  [10-49]: HE=0.58 (n=67)
  corr(rel_cost, ·): degree=-0.56  intra_degree=-0.52  community_len=+0.03  embeddedness=+0.73

## vote-louvain-seed_2_beta1.0 | vote/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.690  HE=0.244  mean rel-cost=0.689 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.23 (n=172)  [3-6]: HE=0.33 (n=62)  [6-34]: HE=0.20 (n=66)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.35 (n=65)  [4-9]: HE=0.37 (n=63)  [9-49]: HE=0.22 (n=63)
  corr(rel_cost, ·): degree=-0.39  intra_degree=-0.32  community_len=-0.26  embeddedness=+0.45

## vote-louvain-seed_2_beta1.0 | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.700  budget=6
  feasible   (intra≤6): SR=0.796  (n=225)
  infeasible (intra>6): SR=0.413  (n=75)
  SR by intra-degree bin: [1-3]: 0.85 (n=168)  [3-6]: 0.63 (n=57)  [6-41]: 0.41 (n=75)
  corr(goal, ·): degree=-0.47  intra_degree=-0.46  community_len=-0.13  embeddedness=+0.16

## vote-louvain-seed_2_beta1.0 | vote/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.803  HE=0.240  mean rel-cost=0.841 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-3]: HE=0.21 (n=173)  [3-7]: HE=0.32 (n=59)  [7-45]: HE=0.24 (n=68)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.34 (n=65)  [4-9]: HE=0.33 (n=63)  [9-49]: HE=0.26 (n=63)
  corr(rel_cost, ·): degree=-0.20  intra_degree=-0.13  community_len=-0.33  embeddedness=+0.36

## vote-louvain-seed_2_beta1.0 | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.710  HE=0.246  mean rel-cost=0.712 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.21 (n=169)  [3-6]: HE=0.30 (n=59)  [6-30]: HE=0.29 (n=72)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.34 (n=65)  [4-9]: HE=0.32 (n=63)  [9-49]: HE=0.32 (n=63)
  corr(rel_cost, ·): degree=-0.47  intra_degree=-0.42  community_len=-0.26  embeddedness=+0.47

## vote-louvain-seed_2_beta1.0 | vote/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.790  HE=0.356  mean rel-cost=0.579 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.29 (n=173)  [3-7]: HE=0.48 (n=60)  [7-39]: HE=0.41 (n=67)
  HE by degree bin:       [1-2]: HE=0.14 (n=109)  [2-4]: HE=0.49 (n=65)  [4-9]: HE=0.53 (n=63)  [9-49]: HE=0.43 (n=63)
  corr(rel_cost, ·): degree=-0.54  intra_degree=-0.49  community_len=-0.08  embeddedness=+0.46

## vote-louvain-seed_2_beta1.0 | vote/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.860  budget=6
  feasible   (intra≤6): SR=0.961  (n=76)
  infeasible (intra>6): SR=0.542  (n=24)
  SR by intra-degree bin: [1-3]: 0.98 (n=64)  [3-6]: 0.83 (n=12)  [6-43]: 0.54 (n=24)
  corr(goal, ·): degree=-0.60  intra_degree=-0.64  community_len=-0.06  embeddedness=+0.07

## vote-louvain-seed_2_gated | vote/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.723  HE=0.151  mean rel-cost=0.794 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.13 (n=171)  [3-6]: HE=0.22 (n=54)  [6-40]: HE=0.14 (n=75)
  HE by degree bin:       [1-2]: HE=0.06 (n=109)  [2-4]: HE=0.21 (n=65)  [4-9]: HE=0.21 (n=63)  [9-49]: HE=0.18 (n=63)
  corr(rel_cost, ·): degree=-0.38  intra_degree=-0.28  community_len=+0.03  embeddedness=+0.54

## vote-louvain-seed_2_gated | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.750  budget=6
  feasible   (intra≤6): SR=0.903  (n=226)
  infeasible (intra>6): SR=0.284  (n=74)
  SR by intra-degree bin: [1-3]: 0.95 (n=165)  [3-6]: 0.79 (n=61)  [6-36]: 0.28 (n=74)
  corr(goal, ·): degree=-0.56  intra_degree=-0.60  community_len=-0.16  embeddedness=-0.06

## vote-louvain-seed_2_gated | vote/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.867  HE=0.200  mean rel-cost=0.846 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-3]: HE=0.19 (n=167)  [3-7]: HE=0.29 (n=65)  [7-43]: HE=0.13 (n=68)
  HE by degree bin:       [1-2]: HE=0.10 (n=109)  [2-4]: HE=0.29 (n=65)  [4-9]: HE=0.31 (n=63)  [9-49]: HE=0.17 (n=63)
  corr(rel_cost, ·): degree=+0.04  intra_degree=+0.12  community_len=+0.16  embeddedness=+0.53

## vote-louvain-seed_2_gated | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.780  HE=0.206  mean rel-cost=0.735 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.19 (n=169)  [3-6]: HE=0.28 (n=56)  [6-44]: HE=0.18 (n=75)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.26 (n=65)  [4-9]: HE=0.34 (n=63)  [9-49]: HE=0.18 (n=63)
  corr(rel_cost, ·): degree=-0.40  intra_degree=-0.30  community_len=+0.04  embeddedness=+0.62

## vote-louvain-seed_2_gated | vote/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.727  HE=0.237  mean rel-cost=0.673 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.20 (n=130)  [2-3]: HE=0.27 (n=37)  [3-6]: HE=0.34 (n=58)  [6-45]: HE=0.20 (n=75)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.32 (n=65)  [4-9]: HE=0.36 (n=63)  [9-49]: HE=0.21 (n=63)
  corr(rel_cost, ·): degree=-0.56  intra_degree=-0.48  community_len=+0.01  embeddedness=+0.56

## vote-louvain-seed_2_gated | vote/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.870  budget=6
  feasible   (intra≤6): SR=0.987  (n=78)
  infeasible (intra>6): SR=0.455  (n=22)
  SR by intra-degree bin: [1-2]: 1.00 (n=50)  [2-6]: 0.96 (n=28)  [6-43]: 0.45 (n=22)
  corr(goal, ·): degree=-0.55  intra_degree=-0.63  community_len=-0.24  embeddedness=-0.09

## vote-louvain-seed_2_itdual | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.720  budget=6
  feasible   (intra≤6): SR=0.883  (n=223)
  infeasible (intra>6): SR=0.247  (n=77)
  SR by intra-degree bin: [1-3]: 0.93 (n=167)  [3-7]: 0.69 (n=65)  [7-42]: 0.24 (n=68)
  corr(goal, ·): degree=-0.54  intra_degree=-0.56  community_len=-0.10  embeddedness=+0.00

## vote-louvain-seed_2_itdual | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.753  HE=0.177  mean rel-cost=0.765 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.13 (n=125)  [2-3]: HE=0.22 (n=42)  [3-6]: HE=0.28 (n=60)  [6-42]: HE=0.14 (n=73)
  HE by degree bin:       [1-2]: HE=0.07 (n=109)  [2-4]: HE=0.29 (n=65)  [4-9]: HE=0.24 (n=63)  [9-49]: HE=0.19 (n=63)
  corr(rel_cost, ·): degree=-0.54  intra_degree=-0.43  community_len=+0.10  embeddedness=+0.66

## vote-louvain-seed_2_itsingle | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.690  budget=6
  feasible   (intra≤6): SR=0.832  (n=226)
  infeasible (intra>6): SR=0.257  (n=74)
  SR by intra-degree bin: [1-2]: 0.99 (n=75)  [2-3]: 0.80 (n=94)  [3-6]: 0.68 (n=57)  [6-43]: 0.26 (n=74)
  corr(goal, ·): degree=-0.54  intra_degree=-0.55  community_len=-0.16  embeddedness=+0.04

## vote-louvain-seed_2_itsingle | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.810  HE=0.205  mean rel-cost=0.748 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.07 (n=75)  [2-3]: HE=0.24 (n=95)  [3-7]: HE=0.32 (n=64)  [7-46]: HE=0.20 (n=66)
  HE by degree bin:       [1-2]: HE=0.08 (n=109)  [2-4]: HE=0.27 (n=65)  [4-9]: HE=0.37 (n=63)  [9-49]: HE=0.19 (n=63)
  corr(rel_cost, ·): degree=-0.45  intra_degree=-0.35  community_len=-0.13  embeddedness=+0.59

## vote-louvain-seed_2_remfirst | vote/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.683  HE=0.159  mean rel-cost=0.775 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.13 (n=164)  [3-6]: HE=0.25 (n=62)  [6-39]: HE=0.15 (n=74)
  HE by degree bin:       [1-2]: HE=0.10 (n=109)  [2-4]: HE=0.18 (n=65)  [4-9]: HE=0.25 (n=63)  [9-49]: HE=0.15 (n=63)
  corr(rel_cost, ·): degree=-0.41  intra_degree=-0.33  community_len=+0.03  embeddedness=+0.46

## vote-louvain-seed_2_remfirst | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.710  budget=6
  feasible   (intra≤6): SR=0.894  (n=217)
  infeasible (intra>6): SR=0.229  (n=83)
  SR by intra-degree bin: [1-3]: 0.89 (n=171)  [3-7]: 0.77 (n=61)  [7-44]: 0.19 (n=68)
  corr(goal, ·): degree=-0.58  intra_degree=-0.59  community_len=-0.10  embeddedness=+0.01

## vote-louvain-seed_2_remfirst | vote/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.717  HE=0.162  mean rel-cost=0.866 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.13 (n=128)  [2-3]: HE=0.29 (n=43)  [3-7]: HE=0.18 (n=62)  [7-44]: HE=0.13 (n=67)
  HE by degree bin:       [1-2]: HE=0.07 (n=109)  [2-4]: HE=0.28 (n=65)  [4-9]: HE=0.22 (n=63)  [9-49]: HE=0.14 (n=63)
  corr(rel_cost, ·): degree=-0.08  intra_degree=-0.02  community_len=-0.07  embeddedness=+0.36

## vote-louvain-seed_2_remfirst | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.780  HE=0.215  mean rel-cost=0.730 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.20 (n=168)  [3-6]: HE=0.27 (n=58)  [6-40]: HE=0.19 (n=74)
  HE by degree bin:       [1-2]: HE=0.09 (n=109)  [2-4]: HE=0.31 (n=65)  [4-9]: HE=0.33 (n=63)  [9-49]: HE=0.21 (n=63)
  corr(rel_cost, ·): degree=-0.39  intra_degree=-0.31  community_len=-0.00  embeddedness=+0.50

## vote-louvain-seed_2_remfirst | vote/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.880  HE=0.459  mean rel-cost=0.479 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.29 (n=166)  [3-6]: HE=0.63 (n=65)  [6-41]: HE=0.70 (n=69)
  HE by degree bin:       [1-2]: HE=0.16 (n=109)  [2-4]: HE=0.52 (n=65)  [4-9]: HE=0.66 (n=63)  [9-49]: HE=0.71 (n=63)
  corr(rel_cost, ·): degree=-0.58  intra_degree=-0.51  community_len=-0.10  embeddedness=+0.49

## vote-louvain-seed_2_remfirst | vote/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.530  budget=6
  feasible   (intra≤6): SR=0.618  (n=76)
  infeasible (intra>6): SR=0.250  (n=24)
  SR by intra-degree bin: [1-3]: 0.62 (n=64)  [3-6]: 0.58 (n=12)  [6-45]: 0.25 (n=24)
  corr(goal, ·): degree=-0.26  intra_degree=-0.31  community_len=-0.06  embeddedness=-0.19

## vote-louvain-seed_3 | ca-grqc/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.680  HE=0.246  mean rel-cost=0.786 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.16 (n=61)  [2-3]: HE=0.41 (n=23)  [3-6]: HE=0.18 (n=28)  [6-58]: HE=0.34 (n=38)
  HE by degree bin:       [1-2]: HE=0.10 (n=53)  [2-3]: HE=0.40 (n=25)  [3-7]: HE=0.28 (n=34)  [7-62]: HE=0.32 (n=38)
  corr(rel_cost, ·): degree=+0.06  intra_degree=+0.10  community_len=+0.07  embeddedness=+0.30

## vote-louvain-seed_3 | celegans/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.530  HE=0.311  mean rel-cost=0.514 (over successes)
  HE by intra-degree bin: [1-5]: HE=0.26 (n=82)  [5-8]: HE=0.40 (n=86)  [8-12]: HE=0.32 (n=65)  [12-56]: HE=0.25 (n=67)
  HE by degree bin:       [1-8]: HE=0.25 (n=84)  [8-12]: HE=0.29 (n=78)  [12-17]: HE=0.28 (n=67)  [17-134]: HE=0.43 (n=71)
  corr(rel_cost, ·): degree=-0.38  intra_degree=-0.28  community_len=+0.06  embeddedness=+0.67

## vote-louvain-seed_3 | email/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.467  HE=0.175  mean rel-cost=0.731 (over successes)
  HE by intra-degree bin: [1-5]: HE=0.21 (n=38)  [5-18]: HE=0.17 (n=37)  [18-26]: HE=0.18 (n=38)  [26-67]: HE=0.14 (n=37)
  HE by degree bin:       [1-8]: HE=0.15 (n=39)  [8-25]: HE=0.20 (n=36)  [25-43]: HE=0.16 (n=41)  [43-175]: HE=0.20 (n=34)
  corr(rel_cost, ·): degree=-0.40  intra_degree=-0.28  community_len=-0.23  embeddedness=+0.68

## vote-louvain-seed_3 | football/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.633  HE=0.172  mean rel-cost=0.837 (over successes)
  HE by intra-degree bin: [3-7]: HE=0.36 (n=85)  [7-8]: HE=0.10 (n=160)  [8-10]: HE=0.09 (n=55)
  HE by degree bin:       [7-10]: HE=0.21 (n=95)  [10-11]: HE=0.15 (n=180)  [11-12]: HE=0.15 (n=25)
  corr(rel_cost, ·): degree=+0.22  intra_degree=+0.47  community_len=-0.25  embeddedness=+0.44

## vote-louvain-seed_3 | lfr-mu0.1/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.787  HE=0.166  mean rel-cost=0.853 (over successes)
  HE by intra-degree bin: [3-5]: HE=0.25 (n=40)  [5-7]: HE=0.14 (n=47)  [7-10]: HE=0.15 (n=34)  [10-46]: HE=0.10 (n=29)
  HE by degree bin:       [3-7]: HE=0.18 (n=60)  [7-8]: HE=0.20 (n=20)  [8-12]: HE=0.15 (n=32)  [12-51]: HE=0.14 (n=38)
  corr(rel_cost, ·): degree=-0.04  intra_degree=+0.04  community_len=-0.36  embeddedness=+0.52

## vote-louvain-seed_3 | lfr-mu0.2/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.620  HE=0.217  mean rel-cost=0.682 (over successes)
  HE by intra-degree bin: [1-5]: HE=0.36 (n=59)  [5-6]: HE=0.13 (n=31)  [6-8]: HE=0.11 (n=32)  [8-36]: HE=0.14 (n=28)
  HE by degree bin:       [4-7]: HE=0.30 (n=56)  [7-8]: HE=0.21 (n=21)  [8-11]: HE=0.16 (n=44)  [11-50]: HE=0.14 (n=29)
  corr(rel_cost, ·): degree=+0.20  intra_degree=+0.31  community_len=+0.02  embeddedness=+0.53

## vote-louvain-seed_3 | lfr-mu0.3/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.633  HE=0.351  mean rel-cost=0.485 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.54 (n=55)  [4-5]: HE=0.23 (n=27)  [5-7]: HE=0.27 (n=34)  [7-35]: HE=0.23 (n=34)
  HE by degree bin:       [3-7]: HE=0.34 (n=49)  [7-9]: HE=0.40 (n=41)  [9-11]: HE=0.38 (n=27)  [11-52]: HE=0.28 (n=33)
  corr(rel_cost, ·): degree=-0.03  intra_degree=+0.15  community_len=-0.27  embeddedness=+0.58

## vote-louvain-seed_3 | lfr-mu0.4/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.727  HE=0.568  mean rel-cost=0.218 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.72 (n=48)  [3-4]: HE=0.51 (n=30)  [4-6]: HE=0.55 (n=44)  [6-24]: HE=0.38 (n=28)
  HE by degree bin:       [4-7]: HE=0.67 (n=43)  [7-9]: HE=0.56 (n=40)  [9-12]: HE=0.55 (n=37)  [12-52]: HE=0.46 (n=30)
  corr(rel_cost, ·): degree=+0.08  intra_degree=+0.25  community_len=-0.18  embeddedness=+0.43

## vote-louvain-seed_3 | lfr-mu0.5/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.913  HE=0.790  mean rel-cost=0.136 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.78 (n=75)  [3-4]: HE=nan (n=0)  [4-5]: HE=0.82 (n=40)  [5-19]: HE=0.78 (n=35)
  HE by degree bin:       [4-7]: HE=0.74 (n=48)  [7-9]: HE=0.79 (n=46)  [9-11]: HE=0.82 (n=21)  [11-51]: HE=0.84 (n=35)
  corr(rel_cost, ·): degree=-0.56  intra_degree=-0.43  community_len=+0.03  embeddedness=+0.17

## vote-louvain-seed_3 | lfr-mu0.6/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.953  HE=0.834  mean rel-cost=0.125 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.83 (n=84)  [3-4]: HE=0.88 (n=32)  [4-15]: HE=0.79 (n=34)
  HE by degree bin:       [4-7]: HE=0.80 (n=56)  [7-8]: HE=0.88 (n=21)  [8-11]: HE=0.87 (n=38)  [11-49]: HE=0.83 (n=35)
  corr(rel_cost, ·): degree=-0.75  intra_degree=-0.62  community_len=-0.10  embeddedness=+0.22

## vote-louvain-seed_3 | lfr-mu0.7/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.973  HE=0.856  mean rel-cost=0.121 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.85 (n=65)  [3-4]: HE=0.89 (n=42)  [4-5]: HE=0.75 (n=13)  [5-15]: HE=0.87 (n=30)
  HE by degree bin:       [4-7]: HE=0.83 (n=52)  [7-8]: HE=0.84 (n=27)  [8-11]: HE=0.83 (n=40)  [11-51]: HE=0.94 (n=31)
  corr(rel_cost, ·): degree=-0.79  intra_degree=-0.66  community_len=+0.10  embeddedness=+0.12

## vote-louvain-seed_3 | lfr-n100/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.687  HE=0.453  mean rel-cost=0.343 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.67 (n=39)  [3-5]: HE=0.46 (n=54)  [5-6]: HE=0.37 (n=29)  [6-21]: HE=0.22 (n=28)
  HE by degree bin:       [4-6]: HE=0.52 (n=44)  [6-8]: HE=0.51 (n=38)  [8-10]: HE=0.48 (n=39)  [10-33]: HE=0.25 (n=29)
  corr(rel_cost, ·): degree=-0.03  intra_degree=+0.23  community_len=+0.25  embeddedness=+0.53

## vote-louvain-seed_3 | lfr-n1000/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.667  HE=0.302  mean rel-cost=0.571 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.43 (n=61)  [4-5]: HE=0.25 (n=25)  [5-7]: HE=0.18 (n=32)  [7-19]: HE=0.22 (n=32)
  HE by degree bin:       [4-6]: HE=0.41 (n=39)  [6-8]: HE=0.30 (n=37)  [8-11]: HE=0.24 (n=41)  [11-31]: HE=0.26 (n=33)
  corr(rel_cost, ·): degree=-0.03  intra_degree=+0.11  community_len=-0.20  embeddedness=+0.45

## vote-louvain-seed_3 | lfr-n2000/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.567  HE=0.268  mean rel-cost=0.557 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.42 (n=50)  [4-5]: HE=0.23 (n=28)  [5-8]: HE=0.23 (n=38)  [8-32]: HE=0.11 (n=34)
  HE by degree bin:       [4-7]: HE=0.36 (n=56)  [7-9]: HE=0.21 (n=25)  [9-14]: HE=0.27 (n=38)  [14-48]: HE=0.14 (n=31)
  corr(rel_cost, ·): degree=+0.18  intra_degree=+0.24  community_len=-0.21  embeddedness=+0.33

## vote-louvain-seed_3 | lfr-n250/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.573  HE=0.281  mean rel-cost=0.522 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.41 (n=74)  [4-5]: HE=0.21 (n=24)  [5-6]: HE=0.20 (n=18)  [6-30]: HE=0.10 (n=34)
  HE by degree bin:       [4-6]: HE=0.36 (n=47)  [6-8]: HE=0.23 (n=39)  [8-10]: HE=0.37 (n=32)  [10-47]: HE=0.15 (n=32)
  corr(rel_cost, ·): degree=+0.06  intra_degree=+0.21  community_len=-0.06  embeddedness=+0.51

## vote-louvain-seed_3 | lfr-n500/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.547  HE=0.273  mean rel-cost=0.535 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.42 (n=56)  [4-5]: HE=0.20 (n=23)  [5-7]: HE=0.20 (n=35)  [7-36]: HE=0.16 (n=36)
  HE by degree bin:       [3-7]: HE=0.30 (n=49)  [7-9]: HE=0.33 (n=41)  [9-11]: HE=0.20 (n=27)  [11-52]: HE=0.23 (n=33)
  corr(rel_cost, ·): degree=-0.05  intra_degree=+0.11  community_len=-0.14  embeddedness=+0.57

## vote-louvain-seed_3 | p2p/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.551  mean rel-cost=0.449 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.37 (n=96)  [2-4]: HE=0.89 (n=23)  [4-12]: HE=0.87 (n=31)
  HE by degree bin:       [1-3]: HE=0.25 (n=76)  [3-11]: HE=0.82 (n=41)  [11-25]: HE=0.91 (n=33)
  corr(rel_cost, ·): degree=-0.76  intra_degree=-0.56  community_len=+0.01  embeddedness=+0.83

## vote-louvain-seed_3 | polb/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.547  HE=0.188  mean rel-cost=0.721 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.30 (n=92)  [4-6]: HE=0.12 (n=78)  [6-9]: HE=0.21 (n=60)  [9-25]: HE=0.11 (n=70)
  HE by degree bin:       [2-5]: HE=0.24 (n=123)  [5-7]: HE=0.16 (n=51)  [7-10]: HE=0.24 (n=52)  [10-25]: HE=0.09 (n=74)
  corr(rel_cost, ·): degree=-0.02  intra_degree=+0.06  community_len=-0.21  embeddedness=+0.35

## vote-louvain-seed_3 | polblogs/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.567  HE=0.192  mean rel-cost=0.766 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.20 (n=43)  [4-13]: HE=0.28 (n=36)  [13-38]: HE=0.16 (n=34)  [38-139]: HE=0.13 (n=37)
  HE by degree bin:       [1-4]: HE=0.17 (n=39)  [4-14]: HE=0.26 (n=44)  [14-40]: HE=0.20 (n=29)  [40-147]: HE=0.13 (n=38)
  corr(rel_cost, ·): degree=-0.14  intra_degree=-0.12  community_len=-0.25  embeddedness=+0.16

## vote-louvain-seed_3 | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.933  HE=0.341  mean rel-cost=0.843 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.19 (n=136)  [2-3]: HE=0.32 (n=34)  [3-7]: HE=0.45 (n=63)  [7-36]: HE=0.56 (n=67)
  HE by degree bin:       [1-2]: HE=0.10 (n=109)  [2-4]: HE=0.37 (n=65)  [4-9]: HE=0.52 (n=63)  [9-49]: HE=0.55 (n=63)
  corr(rel_cost, ·): degree=-0.26  intra_degree=-0.19  community_len=-0.23  embeddedness=+0.39

## vote-louvain-seed_3 | vote/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.613  HE=0.169  mean rel-cost=0.892 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.14 (n=170)  [3-6]: HE=0.27 (n=57)  [6-46]: HE=0.16 (n=73)
  HE by degree bin:       [1-2]: HE=0.08 (n=109)  [2-4]: HE=0.21 (n=65)  [4-9]: HE=0.29 (n=63)  [9-49]: HE=0.16 (n=63)
  corr(rel_cost, ·): degree=-0.34  intra_degree=-0.27  community_len=-0.23  embeddedness=+0.44

## vote-louvain-seed_3 | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.643  budget=6
  feasible   (intra≤6): SR=0.758  (n=223)
  infeasible (intra>6): SR=0.312  (n=77)
  SR by intra-degree bin: [1-3]: 0.80 (n=163)  [3-7]: 0.63 (n=71)  [7-44]: 0.27 (n=66)
  corr(goal, ·): degree=-0.42  intra_degree=-0.45  community_len=-0.03  embeddedness=-0.12

## vote-louvain-seed_3 | vote/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.730  HE=0.184  mean rel-cost=0.950 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.08 (n=75)  [2-3]: HE=0.24 (n=99)  [3-7]: HE=0.26 (n=62)  [7-43]: HE=0.14 (n=64)
  HE by degree bin:       [1-2]: HE=0.07 (n=109)  [2-4]: HE=0.26 (n=65)  [4-9]: HE=0.33 (n=63)  [9-49]: HE=0.15 (n=63)
  corr(rel_cost, ·): degree=-0.24  intra_degree=-0.16  community_len=+0.02  embeddedness=+0.46

## vote-louvain-seed_3 | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.690  HE=0.215  mean rel-cost=0.811 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.20 (n=167)  [3-7]: HE=0.35 (n=66)  [7-41]: HE=0.12 (n=67)
  HE by degree bin:       [1-2]: HE=0.10 (n=109)  [2-4]: HE=0.33 (n=65)  [4-9]: HE=0.36 (n=63)  [9-49]: HE=0.15 (n=63)
  corr(rel_cost, ·): degree=-0.37  intra_degree=-0.31  community_len=-0.09  embeddedness=+0.45

## vote-louvain-seed_3 | vote/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.700  HE=0.306  mean rel-cost=0.598 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.08 (n=75)  [2-3]: HE=0.39 (n=96)  [3-7]: HE=0.40 (n=61)  [7-46]: HE=0.36 (n=68)
  HE by degree bin:       [1-2]: HE=0.14 (n=109)  [2-4]: HE=0.39 (n=65)  [4-9]: HE=0.47 (n=63)  [9-49]: HE=0.34 (n=63)
  corr(rel_cost, ·): degree=-0.53  intra_degree=-0.47  community_len=-0.12  embeddedness=+0.42

## vote-louvain-seed_3 | vote/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.760  budget=6
  feasible   (intra≤6): SR=0.896  (n=77)
  infeasible (intra>6): SR=0.304  (n=23)
  SR by intra-degree bin: [1-2]: 0.92 (n=52)  [2-6]: 0.84 (n=25)  [6-44]: 0.30 (n=23)
  corr(goal, ·): degree=-0.48  intra_degree=-0.51  community_len=+0.07  embeddedness=-0.09

## vote-louvain-seed_3 | vote/walktrap τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.993  HE=0.366  mean rel-cost=0.739 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.21 (n=175)  [3-6]: HE=0.66 (n=52)  [6-44]: HE=0.53 (n=73)
  HE by degree bin:       [1-2]: HE=0.06 (n=109)  [2-4]: HE=0.43 (n=65)  [4-9]: HE=0.64 (n=63)  [9-49]: HE=0.55 (n=63)
  corr(rel_cost, ·): degree=-0.30  intra_degree=-0.21  community_len=-0.21  embeddedness=+0.40

## vote-louvain-seed_3 | words/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.813  HE=0.562  mean rel-cost=0.333 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.43 (n=98)  [2-3]: HE=0.66 (n=69)  [3-5]: HE=0.68 (n=81)  [5-19]: HE=0.51 (n=52)
  HE by degree bin:       [1-3]: HE=0.34 (n=83)  [3-6]: HE=0.72 (n=82)  [6-10]: HE=0.68 (n=68)  [10-49]: HE=0.53 (n=67)
  corr(rel_cost, ·): degree=-0.47  intra_degree=-0.45  community_len=+0.01  embeddedness=+0.64

## vote-louvain-seed_3_gated | vote/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.737  HE=0.170  mean rel-cost=0.777 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.12 (n=127)  [2-3]: HE=0.28 (n=41)  [3-7]: HE=0.25 (n=65)  [7-43]: HE=0.11 (n=67)
  HE by degree bin:       [1-2]: HE=0.09 (n=109)  [2-4]: HE=0.25 (n=65)  [4-9]: HE=0.27 (n=63)  [9-49]: HE=0.13 (n=63)
  corr(rel_cost, ·): degree=-0.35  intra_degree=-0.25  community_len=+0.09  embeddedness=+0.66

## vote-louvain-seed_3_gated | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.737  budget=6
  feasible   (intra≤6): SR=0.860  (n=229)
  infeasible (intra>6): SR=0.338  (n=71)
  SR by intra-degree bin: [1-3]: 0.94 (n=166)  [3-6]: 0.65 (n=63)  [6-40]: 0.34 (n=71)
  corr(goal, ·): degree=-0.54  intra_degree=-0.58  community_len=-0.08  embeddedness=+0.02

## vote-louvain-seed_3_gated | vote/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.833  HE=0.205  mean rel-cost=0.815 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.15 (n=125)  [2-3]: HE=0.25 (n=50)  [3-7]: HE=0.30 (n=62)  [7-41]: HE=0.20 (n=63)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.23 (n=65)  [4-9]: HE=0.31 (n=63)  [9-49]: HE=0.24 (n=63)
  corr(rel_cost, ·): degree=-0.09  intra_degree=+0.04  community_len=-0.01  embeddedness=+0.54

## vote-louvain-seed_3_gated | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.757  HE=0.233  mean rel-cost=0.692 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.21 (n=174)  [3-6]: HE=0.35 (n=51)  [6-45]: HE=0.20 (n=75)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.30 (n=65)  [4-9]: HE=0.35 (n=63)  [9-49]: HE=0.23 (n=63)
  corr(rel_cost, ·): degree=-0.43  intra_degree=-0.32  community_len=-0.05  embeddedness=+0.58

## vote-louvain-seed_3_gated | vote/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.760  HE=0.317  mean rel-cost=0.583 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.26 (n=169)  [3-6]: HE=0.47 (n=57)  [6-44]: HE=0.34 (n=74)
  HE by degree bin:       [1-2]: HE=0.15 (n=109)  [2-4]: HE=0.37 (n=65)  [4-9]: HE=0.49 (n=63)  [9-49]: HE=0.38 (n=63)
  corr(rel_cost, ·): degree=-0.61  intra_degree=-0.53  community_len=+0.05  embeddedness=+0.53

## vote-louvain-seed_3_gated | vote/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.860  budget=6
  feasible   (intra≤6): SR=1.000  (n=77)
  infeasible (intra>6): SR=0.391  (n=23)
  SR by intra-degree bin: [1-3]: 1.00 (n=65)  [3-5]: 1.00 (n=11)  [5-31]: 0.42 (n=24)
  corr(goal, ·): degree=-0.70  intra_degree=-0.75  community_len=-0.11  embeddedness=+0.05

## vote-louvain-seed_3_itdual | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.727  budget=6
  feasible   (intra≤6): SR=0.862  (n=224)
  infeasible (intra>6): SR=0.329  (n=76)
  SR by intra-degree bin: [1-3]: 0.90 (n=173)  [3-7]: 0.67 (n=60)  [7-45]: 0.33 (n=67)
  corr(goal, ·): degree=-0.50  intra_degree=-0.52  community_len=-0.17  embeddedness=-0.00

## vote-louvain-seed_3_itdual | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.747  HE=0.204  mean rel-cost=0.772 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.16 (n=166)  [3-7]: HE=0.35 (n=69)  [7-44]: HE=0.16 (n=65)
  HE by degree bin:       [1-2]: HE=0.08 (n=109)  [2-4]: HE=0.26 (n=65)  [4-9]: HE=0.36 (n=63)  [9-49]: HE=0.21 (n=63)
  corr(rel_cost, ·): degree=-0.42  intra_degree=-0.34  community_len=-0.08  embeddedness=+0.52

## vote-louvain-seed_3_itsingle | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.653  budget=6
  feasible   (intra≤6): SR=0.771  (n=227)
  infeasible (intra>6): SR=0.288  (n=73)
  SR by intra-degree bin: [1-2]: 0.87 (n=129)  [2-3]: 0.67 (n=42)  [3-6]: 0.62 (n=56)  [6-44]: 0.29 (n=73)
  corr(goal, ·): degree=-0.45  intra_degree=-0.45  community_len=+0.06  embeddedness=+0.08

## vote-louvain-seed_3_itsingle | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.690  HE=0.218  mean rel-cost=0.889 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.20 (n=161)  [3-7]: HE=0.27 (n=70)  [7-45]: HE=0.20 (n=69)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.29 (n=65)  [4-9]: HE=0.34 (n=63)  [9-49]: HE=0.19 (n=63)
  corr(rel_cost, ·): degree=-0.25  intra_degree=-0.21  community_len=-0.38  embeddedness=+0.30

## vote-louvain-seed_3_remfirst | vote/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.803  HE=0.201  mean rel-cost=0.759 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.16 (n=164)  [3-7]: HE=0.32 (n=68)  [7-43]: HE=0.17 (n=68)
  HE by degree bin:       [1-2]: HE=0.07 (n=109)  [2-4]: HE=0.32 (n=65)  [4-9]: HE=0.33 (n=63)  [9-49]: HE=0.18 (n=63)
  corr(rel_cost, ·): degree=-0.29  intra_degree=-0.20  community_len=+0.08  embeddedness=+0.56

## vote-louvain-seed_3_remfirst | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.783  budget=6
  feasible   (intra≤6): SR=0.924  (n=225)
  infeasible (intra>6): SR=0.360  (n=75)
  SR by intra-degree bin: [1-3]: 0.97 (n=163)  [3-6]: 0.81 (n=62)  [6-37]: 0.36 (n=75)
  corr(goal, ·): degree=-0.54  intra_degree=-0.57  community_len=-0.18  embeddedness=+0.04

## vote-louvain-seed_3_remfirst | vote/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.850  HE=0.210  mean rel-cost=0.829 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-3]: HE=0.20 (n=168)  [3-6]: HE=0.36 (n=57)  [6-42]: HE=0.12 (n=75)
  HE by degree bin:       [1-2]: HE=0.09 (n=109)  [2-4]: HE=0.32 (n=65)  [4-9]: HE=0.38 (n=63)  [9-49]: HE=0.13 (n=63)
  corr(rel_cost, ·): degree=-0.05  intra_degree=+0.07  community_len=+0.17  embeddedness=+0.61

## vote-louvain-seed_3_remfirst | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.747  HE=0.215  mean rel-cost=0.715 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.17 (n=170)  [3-6]: HE=0.32 (n=57)  [6-45]: HE=0.23 (n=73)
  HE by degree bin:       [1-2]: HE=0.09 (n=109)  [2-4]: HE=0.27 (n=65)  [4-9]: HE=0.33 (n=63)  [9-49]: HE=0.25 (n=63)
  corr(rel_cost, ·): degree=-0.48  intra_degree=-0.38  community_len=-0.05  embeddedness=+0.60

## vote-louvain-seed_3_remfirst | vote/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.827  HE=0.398  mean rel-cost=0.520 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=125)  [2-3]: HE=0.47 (n=48)  [3-7]: HE=0.56 (n=60)  [7-43]: HE=0.54 (n=67)
  HE by degree bin:       [1-2]: HE=0.16 (n=109)  [2-4]: HE=0.46 (n=65)  [4-9]: HE=0.63 (n=63)  [9-49]: HE=0.53 (n=63)
  corr(rel_cost, ·): degree=-0.57  intra_degree=-0.52  community_len=+0.05  embeddedness=+0.44

## vote-louvain-seed_3_remfirst | vote/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.820  budget=6
  feasible   (intra≤6): SR=0.974  (n=77)
  infeasible (intra>6): SR=0.304  (n=23)
  SR by intra-degree bin: [1-2]: 0.98 (n=50)  [2-6]: 0.96 (n=27)  [6-44]: 0.30 (n=23)
  corr(goal, ·): degree=-0.60  intra_degree=-0.64  community_len=-0.29  embeddedness=-0.01

## vote-louvain-seed_4 | ca-grqc/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.613  HE=0.181  mean rel-cost=1.041 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.12 (n=59)  [2-3]: HE=0.21 (n=25)  [3-6]: HE=0.13 (n=28)  [6-61]: HE=0.30 (n=38)
  HE by degree bin:       [1-2]: HE=0.07 (n=53)  [2-3]: HE=0.20 (n=25)  [3-7]: HE=0.22 (n=34)  [7-62]: HE=0.30 (n=38)
  corr(rel_cost, ·): degree=-0.01  intra_degree=+0.01  community_len=-0.08  embeddedness=+0.27

## vote-louvain-seed_4 | celegans/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.543  HE=0.302  mean rel-cost=0.489 (over successes)
  HE by intra-degree bin: [1-5]: HE=0.32 (n=85)  [5-9]: HE=0.33 (n=77)  [9-13]: HE=0.27 (n=66)  [13-89]: HE=0.29 (n=72)
  HE by degree bin:       [1-8]: HE=0.20 (n=84)  [8-12]: HE=0.31 (n=78)  [12-17]: HE=0.31 (n=67)  [17-134]: HE=0.40 (n=71)
  corr(rel_cost, ·): degree=-0.45  intra_degree=-0.31  community_len=-0.03  embeddedness=+0.60

## vote-louvain-seed_4 | email/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.487  HE=0.212  mean rel-cost=0.629 (over successes)
  HE by intra-degree bin: [1-5]: HE=0.25 (n=38)  [5-18]: HE=0.23 (n=37)  [18-26]: HE=0.18 (n=39)  [26-59]: HE=0.19 (n=36)
  HE by degree bin:       [1-8]: HE=0.17 (n=39)  [8-25]: HE=0.29 (n=36)  [25-43]: HE=0.17 (n=41)  [43-175]: HE=0.23 (n=34)
  corr(rel_cost, ·): degree=-0.44  intra_degree=-0.33  community_len=-0.26  embeddedness=+0.65

## vote-louvain-seed_4 | football/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.547  HE=0.070  mean rel-cost=1.097 (over successes)
  HE by intra-degree bin: [3-7]: HE=0.19 (n=85)  [7-8]: HE=0.02 (n=179)  [8-10]: HE=0.02 (n=36)
  HE by degree bin:       [7-10]: HE=0.11 (n=95)  [10-11]: HE=0.05 (n=180)  [11-12]: HE=0.07 (n=25)
  corr(rel_cost, ·): degree=+0.22  intra_degree=+0.59  community_len=-0.07  embeddedness=+0.57

## vote-louvain-seed_4 | lfr-mu0.1/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.707  HE=0.093  mean rel-cost=0.989 (over successes)
  HE by intra-degree bin: [3-5]: HE=0.16 (n=40)  [5-7]: HE=0.07 (n=47)  [7-10]: HE=0.08 (n=34)  [10-46]: HE=0.05 (n=29)
  HE by degree bin:       [3-7]: HE=0.10 (n=60)  [7-8]: HE=0.09 (n=20)  [8-12]: HE=0.12 (n=32)  [12-51]: HE=0.06 (n=38)
  corr(rel_cost, ·): degree=-0.07  intra_degree=+0.00  community_len=-0.49  embeddedness=+0.43

## vote-louvain-seed_4 | lfr-mu0.2/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.540  HE=0.130  mean rel-cost=0.859 (over successes)
  HE by intra-degree bin: [1-5]: HE=0.24 (n=59)  [5-6]: HE=0.09 (n=31)  [6-8]: HE=0.04 (n=32)  [8-36]: HE=0.05 (n=28)
  HE by degree bin:       [4-7]: HE=0.22 (n=56)  [7-8]: HE=0.10 (n=21)  [8-11]: HE=0.09 (n=44)  [11-50]: HE=0.05 (n=29)
  corr(rel_cost, ·): degree=+0.22  intra_degree=+0.34  community_len=-0.14  embeddedness=+0.50

## vote-louvain-seed_4 | lfr-mu0.3/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.493  HE=0.247  mean rel-cost=0.535 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.40 (n=55)  [4-5]: HE=0.13 (n=25)  [5-7]: HE=0.23 (n=34)  [7-35]: HE=0.11 (n=36)
  HE by degree bin:       [3-7]: HE=0.25 (n=49)  [7-9]: HE=0.26 (n=41)  [9-11]: HE=0.27 (n=27)  [11-52]: HE=0.21 (n=33)
  corr(rel_cost, ·): degree=-0.05  intra_degree=+0.10  community_len=-0.17  embeddedness=+0.52

## vote-louvain-seed_4 | lfr-mu0.4/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.773  HE=0.580  mean rel-cost=0.250 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.73 (n=57)  [3-4]: HE=0.57 (n=29)  [4-6]: HE=0.49 (n=32)  [6-25]: HE=0.41 (n=32)
  HE by degree bin:       [4-7]: HE=0.66 (n=43)  [7-9]: HE=0.64 (n=40)  [9-12]: HE=0.42 (n=37)  [12-52]: HE=0.59 (n=30)
  corr(rel_cost, ·): degree=-0.08  intra_degree=+0.24  community_len=+0.02  embeddedness=+0.64

## vote-louvain-seed_4 | lfr-mu0.5/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.927  HE=0.808  mean rel-cost=0.128 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.80 (n=75)  [3-4]: HE=nan (n=0)  [4-5]: HE=0.86 (n=49)  [5-19]: HE=0.74 (n=26)
  HE by degree bin:       [4-7]: HE=0.75 (n=48)  [7-9]: HE=0.85 (n=46)  [9-11]: HE=0.82 (n=21)  [11-51]: HE=0.82 (n=35)
  corr(rel_cost, ·): degree=-0.51  intra_degree=-0.40  community_len=-0.06  embeddedness=+0.12

## vote-louvain-seed_4 | lfr-mu0.6/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.987  HE=0.865  mean rel-cost=0.123 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.84 (n=64)  [3-4]: HE=0.87 (n=44)  [4-5]: HE=0.88 (n=16)  [5-16]: HE=0.90 (n=26)
  HE by degree bin:       [4-7]: HE=0.83 (n=56)  [7-8]: HE=0.88 (n=21)  [8-11]: HE=0.87 (n=38)  [11-49]: HE=0.91 (n=35)
  corr(rel_cost, ·): degree=-0.76  intra_degree=-0.65  community_len=-0.12  embeddedness=+0.19

## vote-louvain-seed_4 | lfr-mu0.7/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.993  HE=0.873  mean rel-cost=0.121 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.86 (n=78)  [3-5]: HE=0.87 (n=51)  [5-13]: HE=0.94 (n=21)
  HE by degree bin:       [4-7]: HE=0.83 (n=52)  [7-8]: HE=0.88 (n=27)  [8-11]: HE=0.87 (n=40)  [11-51]: HE=0.94 (n=31)
  corr(rel_cost, ·): degree=-0.79  intra_degree=-0.67  community_len=-0.06  embeddedness=+0.26

## vote-louvain-seed_4 | lfr-n100/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.600  HE=0.401  mean rel-cost=0.337 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.53 (n=70)  [4-5]: HE=0.36 (n=22)  [5-6]: HE=0.29 (n=25)  [6-22]: HE=0.24 (n=33)
  HE by degree bin:       [4-6]: HE=0.46 (n=44)  [6-8]: HE=0.36 (n=38)  [8-10]: HE=0.48 (n=39)  [10-33]: HE=0.26 (n=29)
  corr(rel_cost, ·): degree=+0.06  intra_degree=+0.34  community_len=+0.20  embeddedness=+0.54

## vote-louvain-seed_4 | lfr-n1000/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.520  HE=0.174  mean rel-cost=0.751 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.28 (n=60)  [4-5]: HE=0.19 (n=26)  [5-7]: HE=0.03 (n=35)  [7-19]: HE=0.10 (n=29)
  HE by degree bin:       [4-6]: HE=0.23 (n=39)  [6-8]: HE=0.24 (n=37)  [8-11]: HE=0.12 (n=41)  [11-31]: HE=0.10 (n=33)
  corr(rel_cost, ·): degree=-0.08  intra_degree=+0.07  community_len=+0.03  embeddedness=+0.43

## vote-louvain-seed_4 | lfr-n2000/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.547  HE=0.219  mean rel-cost=0.666 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.34 (n=50)  [4-5]: HE=0.21 (n=28)  [5-8]: HE=0.17 (n=38)  [8-32]: HE=0.10 (n=34)
  HE by degree bin:       [4-7]: HE=0.29 (n=56)  [7-9]: HE=0.17 (n=25)  [9-14]: HE=0.26 (n=38)  [14-48]: HE=0.09 (n=31)
  corr(rel_cost, ·): degree=+0.13  intra_degree=+0.23  community_len=-0.05  embeddedness=+0.48

## vote-louvain-seed_4 | lfr-n250/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.553  HE=0.260  mean rel-cost=0.561 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.38 (n=70)  [4-5]: HE=0.23 (n=27)  [5-6]: HE=0.14 (n=16)  [6-29]: HE=0.11 (n=37)
  HE by degree bin:       [4-6]: HE=0.28 (n=47)  [6-8]: HE=0.28 (n=39)  [8-10]: HE=0.31 (n=32)  [10-47]: HE=0.15 (n=32)
  corr(rel_cost, ·): degree=+0.08  intra_degree=+0.24  community_len=-0.11  embeddedness=+0.56

## vote-louvain-seed_4 | lfr-n500/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.533  HE=0.227  mean rel-cost=0.621 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.37 (n=57)  [4-5]: HE=0.17 (n=27)  [5-7]: HE=0.13 (n=33)  [7-35]: HE=0.12 (n=33)
  HE by degree bin:       [3-7]: HE=0.26 (n=49)  [7-9]: HE=0.23 (n=41)  [9-11]: HE=0.29 (n=27)  [11-52]: HE=0.12 (n=33)
  corr(rel_cost, ·): degree=-0.03  intra_degree=+0.13  community_len=-0.05  embeddedness=+0.51

## vote-louvain-seed_4 | p2p/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.987  HE=0.551  mean rel-cost=0.442 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.34 (n=91)  [2-5]: HE=0.85 (n=21)  [5-12]: HE=0.88 (n=38)
  HE by degree bin:       [1-3]: HE=0.25 (n=76)  [3-11]: HE=0.83 (n=41)  [11-25]: HE=0.90 (n=33)
  corr(rel_cost, ·): degree=-0.78  intra_degree=-0.65  community_len=-0.08  embeddedness=+0.83

## vote-louvain-seed_4 | polb/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.523  HE=0.172  mean rel-cost=0.788 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.27 (n=101)  [4-6]: HE=0.14 (n=71)  [6-9]: HE=0.13 (n=61)  [9-23]: HE=0.09 (n=67)
  HE by degree bin:       [2-5]: HE=0.23 (n=123)  [5-7]: HE=0.08 (n=51)  [7-10]: HE=0.20 (n=52)  [10-25]: HE=0.12 (n=74)
  corr(rel_cost, ·): degree=-0.04  intra_degree=+0.09  community_len=-0.22  embeddedness=+0.41

## vote-louvain-seed_4 | polblogs/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.633  HE=0.286  mean rel-cost=0.549 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.24 (n=43)  [4-13]: HE=0.41 (n=36)  [13-38]: HE=0.26 (n=34)  [38-139]: HE=0.24 (n=37)
  HE by degree bin:       [1-4]: HE=0.26 (n=39)  [4-14]: HE=0.35 (n=44)  [14-40]: HE=0.28 (n=29)  [40-147]: HE=0.24 (n=38)
  corr(rel_cost, ·): degree=-0.19  intra_degree=-0.17  community_len=-0.24  embeddedness=+0.20

## vote-louvain-seed_4 | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.947  HE=0.365  mean rel-cost=0.759 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.30 (n=34)  [3-7]: HE=0.49 (n=63)  [7-36]: HE=0.59 (n=67)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.37 (n=65)  [4-9]: HE=0.57 (n=63)  [9-49]: HE=0.56 (n=63)
  corr(rel_cost, ·): degree=-0.21  intra_degree=-0.15  community_len=-0.24  embeddedness=+0.30

## vote-louvain-seed_4 | vote/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.677  HE=0.218  mean rel-cost=0.804 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.18 (n=168)  [3-6]: HE=0.33 (n=58)  [6-42]: HE=0.21 (n=74)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.25 (n=65)  [4-9]: HE=0.36 (n=63)  [9-49]: HE=0.21 (n=63)
  corr(rel_cost, ·): degree=-0.32  intra_degree=-0.26  community_len=-0.27  embeddedness=+0.38

## vote-louvain-seed_4 | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.680  budget=6
  feasible   (intra≤6): SR=0.778  (n=221)
  infeasible (intra>6): SR=0.405  (n=79)
  SR by intra-degree bin: [1-3]: 0.82 (n=171)  [3-7]: 0.66 (n=62)  [7-46]: 0.33 (n=67)
  corr(goal, ·): degree=-0.43  intra_degree=-0.44  community_len=-0.12  embeddedness=+0.11

## vote-louvain-seed_4 | vote/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.733  HE=0.177  mean rel-cost=0.979 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-3]: HE=0.19 (n=170)  [3-6]: HE=0.22 (n=56)  [6-44]: HE=0.12 (n=74)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.23 (n=65)  [4-9]: HE=0.26 (n=63)  [9-49]: HE=0.12 (n=63)
  corr(rel_cost, ·): degree=-0.14  intra_degree=-0.09  community_len=-0.28  embeddedness=+0.32

## vote-louvain-seed_4 | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.697  HE=0.206  mean rel-cost=0.855 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.17 (n=127)  [2-3]: HE=0.29 (n=44)  [3-7]: HE=0.26 (n=61)  [7-45]: HE=0.17 (n=68)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.30 (n=65)  [4-9]: HE=0.29 (n=63)  [9-49]: HE=0.18 (n=63)
  corr(rel_cost, ·): degree=-0.35  intra_degree=-0.30  community_len=-0.09  embeddedness=+0.37

## vote-louvain-seed_4 | vote/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.757  HE=0.302  mean rel-cost=0.707 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.24 (n=169)  [3-6]: HE=0.38 (n=58)  [6-40]: HE=0.38 (n=73)
  HE by degree bin:       [1-2]: HE=0.14 (n=109)  [2-4]: HE=0.35 (n=65)  [4-9]: HE=0.39 (n=63)  [9-49]: HE=0.43 (n=63)
  corr(rel_cost, ·): degree=-0.41  intra_degree=-0.37  community_len=-0.21  embeddedness=+0.36

## vote-louvain-seed_4 | vote/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.840  budget=6
  feasible   (intra≤6): SR=0.974  (n=76)
  infeasible (intra>6): SR=0.417  (n=24)
  SR by intra-degree bin: [1-3]: 0.98 (n=66)  [3-5]: 0.90 (n=10)  [5-43]: 0.42 (n=24)
  corr(goal, ·): degree=-0.59  intra_degree=-0.63  community_len=-0.16  embeddedness=+0.02

## vote-louvain-seed_4 | vote/walktrap τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.311  mean rel-cost=0.737 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.21 (n=175)  [3-6]: HE=0.55 (n=52)  [6-44]: HE=0.39 (n=73)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.32 (n=65)  [4-9]: HE=0.54 (n=63)  [9-49]: HE=0.42 (n=63)
  corr(rel_cost, ·): degree=-0.21  intra_degree=-0.08  community_len=-0.10  embeddedness=+0.52

## vote-louvain-seed_4 | words/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.810  HE=0.535  mean rel-cost=0.352 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.44 (n=111)  [2-3]: HE=0.70 (n=64)  [3-4]: HE=0.57 (n=50)  [4-15]: HE=0.52 (n=75)
  HE by degree bin:       [1-3]: HE=0.33 (n=83)  [3-6]: HE=0.61 (n=82)  [6-10]: HE=0.64 (n=68)  [10-49]: HE=0.59 (n=67)
  corr(rel_cost, ·): degree=-0.51  intra_degree=-0.50  community_len=+0.03  embeddedness=+0.69

## vote-louvain-seed_4_gated | vote/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.813  HE=0.200  mean rel-cost=0.754 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.19 (n=172)  [3-7]: HE=0.25 (n=62)  [7-44]: HE=0.18 (n=66)
  HE by degree bin:       [1-2]: HE=0.09 (n=109)  [2-4]: HE=0.28 (n=65)  [4-9]: HE=0.30 (n=63)  [9-49]: HE=0.20 (n=63)
  corr(rel_cost, ·): degree=-0.37  intra_degree=-0.25  community_len=+0.01  embeddedness=+0.68

## vote-louvain-seed_4_gated | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.730  budget=6
  feasible   (intra≤6): SR=0.888  (n=223)
  infeasible (intra>6): SR=0.273  (n=77)
  SR by intra-degree bin: [1-3]: 0.92 (n=165)  [3-7]: 0.73 (n=70)  [7-45]: 0.25 (n=65)
  corr(goal, ·): degree=-0.55  intra_degree=-0.57  community_len=-0.19  embeddedness=+0.03

## vote-louvain-seed_4_gated | vote/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.793  HE=0.177  mean rel-cost=0.847 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-3]: HE=0.17 (n=166)  [3-6]: HE=0.26 (n=60)  [6-43]: HE=0.12 (n=74)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.23 (n=65)  [4-9]: HE=0.28 (n=63)  [9-49]: HE=0.14 (n=63)
  corr(rel_cost, ·): degree=-0.14  intra_degree=-0.01  community_len=+0.05  embeddedness=+0.56

## vote-louvain-seed_4_gated | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.767  HE=0.201  mean rel-cost=0.738 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.15 (n=162)  [3-6]: HE=0.34 (n=64)  [6-32]: HE=0.19 (n=74)
  HE by degree bin:       [1-2]: HE=0.06 (n=109)  [2-4]: HE=0.28 (n=65)  [4-9]: HE=0.33 (n=63)  [9-49]: HE=0.23 (n=63)
  corr(rel_cost, ·): degree=-0.42  intra_degree=-0.33  community_len=+0.03  embeddedness=+0.64

## vote-louvain-seed_4_gated | vote/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.777  HE=0.309  mean rel-cost=0.602 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.27 (n=172)  [3-6]: HE=0.45 (n=55)  [6-44]: HE=0.30 (n=73)
  HE by degree bin:       [1-2]: HE=0.15 (n=109)  [2-4]: HE=0.43 (n=65)  [4-9]: HE=0.44 (n=63)  [9-49]: HE=0.33 (n=63)
  corr(rel_cost, ·): degree=-0.62  intra_degree=-0.57  community_len=-0.09  embeddedness=+0.42

## vote-louvain-seed_4_gated | vote/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.850  budget=6
  feasible   (intra≤6): SR=0.987  (n=78)
  infeasible (intra>6): SR=0.364  (n=22)
  SR by intra-degree bin: [1-2]: 1.00 (n=51)  [2-5]: 0.96 (n=24)  [5-43]: 0.44 (n=25)
  corr(goal, ·): degree=-0.63  intra_degree=-0.71  community_len=-0.04  embeddedness=-0.04

## vote-louvain-seed_4_itdual | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.647  budget=6
  feasible   (intra≤6): SR=0.795  (n=224)
  infeasible (intra>6): SR=0.211  (n=76)
  SR by intra-degree bin: [1-3]: 0.85 (n=170)  [3-7]: 0.58 (n=65)  [7-44]: 0.18 (n=65)
  corr(goal, ·): degree=-0.51  intra_degree=-0.52  community_len=-0.02  embeddedness=+0.03

## vote-louvain-seed_4_itdual | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.677  HE=0.199  mean rel-cost=0.918 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.20 (n=168)  [3-6]: HE=0.23 (n=58)  [6-43]: HE=0.17 (n=74)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.31 (n=65)  [4-9]: HE=0.27 (n=63)  [9-49]: HE=0.17 (n=63)
  corr(rel_cost, ·): degree=-0.28  intra_degree=-0.22  community_len=-0.36  embeddedness=+0.35

## vote-louvain-seed_4_itsingle | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.647  budget=6
  feasible   (intra≤6): SR=0.770  (n=222)
  infeasible (intra>6): SR=0.295  (n=78)
  SR by intra-degree bin: [1-2]: 0.85 (n=123)  [2-3]: 0.78 (n=50)  [3-7]: 0.53 (n=62)  [7-43]: 0.26 (n=65)
  corr(goal, ·): degree=-0.42  intra_degree=-0.44  community_len=+0.07  embeddedness=+0.03

## vote-louvain-seed_4_itsingle | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.663  HE=0.181  mean rel-cost=0.953 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.05 (n=75)  [2-3]: HE=0.25 (n=96)  [3-7]: HE=0.26 (n=61)  [7-46]: HE=0.16 (n=68)
  HE by degree bin:       [1-2]: HE=0.08 (n=109)  [2-4]: HE=0.24 (n=65)  [4-9]: HE=0.30 (n=63)  [9-49]: HE=0.18 (n=63)
  corr(rel_cost, ·): degree=-0.26  intra_degree=-0.22  community_len=-0.17  embeddedness=+0.28

## vote-louvain-seed_4_remfirst | vote/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.760  HE=0.191  mean rel-cost=0.750 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.20 (n=176)  [3-7]: HE=0.21 (n=55)  [7-45]: HE=0.16 (n=69)
  HE by degree bin:       [1-2]: HE=0.10 (n=109)  [2-4]: HE=0.32 (n=65)  [4-9]: HE=0.23 (n=63)  [9-49]: HE=0.17 (n=63)
  corr(rel_cost, ·): degree=-0.34  intra_degree=-0.24  community_len=+0.05  embeddedness=+0.57

## vote-louvain-seed_4_remfirst | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.723  budget=6
  feasible   (intra≤6): SR=0.868  (n=228)
  infeasible (intra>6): SR=0.264  (n=72)
  SR by intra-degree bin: [1-3]: 0.92 (n=166)  [3-6]: 0.74 (n=62)  [6-41]: 0.26 (n=72)
  corr(goal, ·): degree=-0.54  intra_degree=-0.58  community_len=-0.12  embeddedness=+0.02

## vote-louvain-seed_4_remfirst | vote/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.863  HE=0.192  mean rel-cost=0.847 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-3]: HE=0.17 (n=168)  [3-7]: HE=0.29 (n=63)  [7-48]: HE=0.14 (n=69)
  HE by degree bin:       [1-2]: HE=0.08 (n=109)  [2-4]: HE=0.24 (n=65)  [4-9]: HE=0.34 (n=63)  [9-49]: HE=0.18 (n=63)
  corr(rel_cost, ·): degree=+0.02  intra_degree=+0.14  community_len=+0.06  embeddedness=+0.60

## vote-louvain-seed_4_remfirst | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.777  HE=0.221  mean rel-cost=0.715 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.20 (n=171)  [3-6]: HE=0.31 (n=55)  [6-43]: HE=0.22 (n=74)
  HE by degree bin:       [1-2]: HE=0.09 (n=109)  [2-4]: HE=0.29 (n=65)  [4-9]: HE=0.37 (n=63)  [9-49]: HE=0.22 (n=63)
  corr(rel_cost, ·): degree=-0.43  intra_degree=-0.31  community_len=+0.06  embeddedness=+0.67

## vote-louvain-seed_4_remfirst | vote/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.823  HE=0.362  mean rel-cost=0.560 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.28 (n=170)  [3-6]: HE=0.46 (n=57)  [6-35]: HE=0.49 (n=73)
  HE by degree bin:       [1-2]: HE=0.15 (n=109)  [2-4]: HE=0.42 (n=65)  [4-9]: HE=0.47 (n=63)  [9-49]: HE=0.57 (n=63)
  corr(rel_cost, ·): degree=-0.60  intra_degree=-0.54  community_len=+0.18  embeddedness=+0.57

## vote-louvain-seed_4_remfirst | vote/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.860  budget=6
  feasible   (intra≤6): SR=1.000  (n=77)
  infeasible (intra>6): SR=0.391  (n=23)
  SR by intra-degree bin: [1-2]: 1.00 (n=50)  [2-5]: 1.00 (n=25)  [5-43]: 0.44 (n=25)
  corr(goal, ·): degree=-0.66  intra_degree=-0.73  community_len=-0.27  embeddedness=-0.07

## vote-louvain-seed_5 | ca-grqc/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.607  HE=0.183  mean rel-cost=1.011 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.14 (n=61)  [2-3]: HE=0.17 (n=21)  [3-6]: HE=0.23 (n=35)  [6-61]: HE=0.23 (n=33)
  HE by degree bin:       [1-2]: HE=0.07 (n=53)  [2-3]: HE=0.24 (n=25)  [3-7]: HE=0.24 (n=34)  [7-62]: HE=0.25 (n=38)
  corr(rel_cost, ·): degree=+0.04  intra_degree=+0.07  community_len=+0.02  embeddedness=+0.38

## vote-louvain-seed_5 | celegans/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.583  HE=0.366  mean rel-cost=0.430 (over successes)
  HE by intra-degree bin: [1-5]: HE=0.39 (n=107)  [5-8]: HE=0.41 (n=65)  [8-12]: HE=0.35 (n=64)  [12-66]: HE=0.31 (n=64)
  HE by degree bin:       [1-8]: HE=0.26 (n=84)  [8-12]: HE=0.40 (n=78)  [12-17]: HE=0.34 (n=67)  [17-134]: HE=0.47 (n=71)
  corr(rel_cost, ·): degree=-0.36  intra_degree=-0.22  community_len=+0.04  embeddedness=+0.59

## vote-louvain-seed_5 | email/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.353  HE=0.155  mean rel-cost=0.801 (over successes)
  HE by intra-degree bin: [1-6]: HE=0.15 (n=41)  [6-17]: HE=0.21 (n=36)  [17-26]: HE=0.15 (n=35)  [26-56]: HE=0.11 (n=38)
  HE by degree bin:       [1-8]: HE=0.10 (n=39)  [8-25]: HE=0.20 (n=36)  [25-43]: HE=0.16 (n=41)  [43-175]: HE=0.17 (n=34)
  corr(rel_cost, ·): degree=-0.39  intra_degree=-0.24  community_len=-0.50  embeddedness=+0.68

## vote-louvain-seed_5 | football/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.517  HE=0.160  mean rel-cost=0.828 (over successes)
  HE by intra-degree bin: [3-7]: HE=0.35 (n=87)  [7-8]: HE=0.09 (n=175)  [8-9]: HE=0.07 (n=38)
  HE by degree bin:       [7-10]: HE=0.23 (n=95)  [10-11]: HE=0.13 (n=180)  [11-12]: HE=0.10 (n=25)
  corr(rel_cost, ·): degree=+0.12  intra_degree=+0.42  community_len=-0.23  embeddedness=+0.43

## vote-louvain-seed_5 | lfr-mu0.1/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.747  HE=0.166  mean rel-cost=0.816 (over successes)
  HE by intra-degree bin: [3-5]: HE=0.23 (n=40)  [5-7]: HE=0.15 (n=47)  [7-10]: HE=0.15 (n=34)  [10-46]: HE=0.12 (n=29)
  HE by degree bin:       [3-7]: HE=0.16 (n=60)  [7-8]: HE=0.22 (n=20)  [8-12]: HE=0.16 (n=32)  [12-51]: HE=0.15 (n=38)
  corr(rel_cost, ·): degree=+0.09  intra_degree=+0.15  community_len=-0.42  embeddedness=+0.38

## vote-louvain-seed_5 | lfr-mu0.2/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.613  HE=0.200  mean rel-cost=0.721 (over successes)
  HE by intra-degree bin: [1-5]: HE=0.31 (n=59)  [5-6]: HE=0.17 (n=31)  [6-8]: HE=0.10 (n=32)  [8-36]: HE=0.12 (n=28)
  HE by degree bin:       [4-7]: HE=0.28 (n=56)  [7-8]: HE=0.21 (n=21)  [8-11]: HE=0.16 (n=44)  [11-50]: HE=0.10 (n=29)
  corr(rel_cost, ·): degree=+0.18  intra_degree=+0.31  community_len=-0.21  embeddedness=+0.53

## vote-louvain-seed_5 | lfr-mu0.3/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.613  HE=0.294  mean rel-cost=0.536 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.38 (n=55)  [4-5]: HE=0.25 (n=28)  [5-7]: HE=0.28 (n=31)  [7-36]: HE=0.21 (n=36)
  HE by degree bin:       [3-7]: HE=0.24 (n=49)  [7-9]: HE=0.29 (n=41)  [9-11]: HE=0.37 (n=27)  [11-52]: HE=0.30 (n=33)
  corr(rel_cost, ·): degree=-0.12  intra_degree=+0.06  community_len=-0.25  embeddedness=+0.54

## vote-louvain-seed_5 | lfr-mu0.4/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.633  HE=0.469  mean rel-cost=0.260 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.64 (n=56)  [3-4]: HE=0.40 (n=28)  [4-6]: HE=0.48 (n=36)  [6-25]: HE=0.20 (n=30)
  HE by degree bin:       [4-7]: HE=0.62 (n=43)  [7-9]: HE=0.46 (n=40)  [9-12]: HE=0.42 (n=37)  [12-52]: HE=0.31 (n=30)
  corr(rel_cost, ·): degree=+0.08  intra_degree=+0.23  community_len=-0.15  embeddedness=+0.36

## vote-louvain-seed_5 | lfr-mu0.5/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.853  HE=0.734  mean rel-cost=0.140 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.76 (n=65)  [3-4]: HE=0.71 (n=33)  [4-5]: HE=0.81 (n=23)  [5-25]: HE=0.63 (n=29)
  HE by degree bin:       [4-7]: HE=0.71 (n=48)  [7-9]: HE=0.78 (n=46)  [9-11]: HE=0.68 (n=21)  [11-51]: HE=0.74 (n=35)
  corr(rel_cost, ·): degree=-0.39  intra_degree=-0.21  community_len=+0.06  embeddedness=+0.42

## vote-louvain-seed_5 | lfr-mu0.6/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.960  HE=0.841  mean rel-cost=0.124 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.85 (n=75)  [3-4]: HE=nan (n=0)  [4-5]: HE=0.87 (n=52)  [5-16]: HE=0.74 (n=23)
  HE by degree bin:       [4-7]: HE=0.81 (n=56)  [7-8]: HE=0.87 (n=21)  [8-11]: HE=0.85 (n=38)  [11-49]: HE=0.86 (n=35)
  corr(rel_cost, ·): degree=-0.79  intra_degree=-0.57  community_len=+0.04  embeddedness=+0.40

## vote-louvain-seed_5 | lfr-mu0.7/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.993  HE=0.873  mean rel-cost=0.121 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.85 (n=38)  [2-3]: HE=0.87 (n=47)  [3-5]: HE=0.89 (n=48)  [5-18]: HE=0.89 (n=17)
  HE by degree bin:       [4-7]: HE=0.83 (n=52)  [7-8]: HE=0.88 (n=27)  [8-11]: HE=0.87 (n=40)  [11-51]: HE=0.94 (n=31)
  corr(rel_cost, ·): degree=-0.78  intra_degree=-0.57  community_len=-0.03  embeddedness=+0.37

## vote-louvain-seed_5 | lfr-n100/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.687  HE=0.464  mean rel-cost=0.324 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.59 (n=59)  [4-5]: HE=0.37 (n=23)  [5-7]: HE=0.43 (n=46)  [7-24]: HE=0.29 (n=22)
  HE by degree bin:       [4-6]: HE=0.48 (n=44)  [6-8]: HE=0.51 (n=38)  [8-10]: HE=0.46 (n=39)  [10-33]: HE=0.38 (n=29)
  corr(rel_cost, ·): degree=-0.18  intra_degree=+0.10  community_len=+0.07  embeddedness=+0.52

## vote-louvain-seed_5 | lfr-n1000/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.573  HE=0.247  mean rel-cost=0.596 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.35 (n=61)  [4-5]: HE=0.18 (n=24)  [5-7]: HE=0.17 (n=36)  [7-20]: HE=0.19 (n=29)
  HE by degree bin:       [4-6]: HE=0.31 (n=39)  [6-8]: HE=0.34 (n=37)  [8-11]: HE=0.16 (n=41)  [11-31]: HE=0.19 (n=33)
  corr(rel_cost, ·): degree=+0.04  intra_degree=+0.15  community_len=-0.15  embeddedness=+0.43

## vote-louvain-seed_5 | lfr-n2000/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.447  HE=0.221  mean rel-cost=0.580 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.38 (n=52)  [4-5]: HE=0.24 (n=25)  [5-8]: HE=0.11 (n=38)  [8-32]: HE=0.10 (n=35)
  HE by degree bin:       [4-7]: HE=0.33 (n=56)  [7-9]: HE=0.11 (n=25)  [9-14]: HE=0.26 (n=38)  [14-48]: HE=0.06 (n=31)
  corr(rel_cost, ·): degree=+0.20  intra_degree=+0.27  community_len=-0.11  embeddedness=+0.37

## vote-louvain-seed_5 | lfr-n250/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.533  HE=0.271  mean rel-cost=0.516 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.44 (n=39)  [3-5]: HE=0.30 (n=60)  [5-7]: HE=0.12 (n=13)  [7-30]: HE=0.11 (n=38)
  HE by degree bin:       [4-6]: HE=0.33 (n=47)  [6-8]: HE=0.28 (n=39)  [8-10]: HE=0.30 (n=32)  [10-47]: HE=0.14 (n=32)
  corr(rel_cost, ·): degree=-0.14  intra_degree=+0.03  community_len=-0.21  embeddedness=+0.50

## vote-louvain-seed_5 | lfr-n500/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.553  HE=0.282  mean rel-cost=0.501 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.49 (n=55)  [4-5]: HE=0.23 (n=28)  [5-7]: HE=0.16 (n=33)  [7-35]: HE=0.12 (n=34)
  HE by degree bin:       [3-7]: HE=0.33 (n=49)  [7-9]: HE=0.34 (n=41)  [9-11]: HE=0.22 (n=27)  [11-52]: HE=0.20 (n=33)
  corr(rel_cost, ·): degree=-0.02  intra_degree=+0.17  community_len=-0.05  embeddedness=+0.59

## vote-louvain-seed_5 | p2p/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.993  HE=0.548  mean rel-cost=0.448 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.34 (n=92)  [2-5]: HE=0.89 (n=31)  [5-12]: HE=0.85 (n=27)
  HE by degree bin:       [1-3]: HE=0.25 (n=76)  [3-11]: HE=0.82 (n=41)  [11-25]: HE=0.90 (n=33)
  corr(rel_cost, ·): degree=-0.76  intra_degree=-0.62  community_len=-0.01  embeddedness=+0.83

## vote-louvain-seed_5 | polb/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.607  HE=0.275  mean rel-cost=0.604 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.33 (n=92)  [4-6]: HE=0.28 (n=78)  [6-9]: HE=0.21 (n=60)  [9-25]: HE=0.26 (n=70)
  HE by degree bin:       [2-5]: HE=0.31 (n=123)  [5-7]: HE=0.27 (n=51)  [7-10]: HE=0.27 (n=52)  [10-25]: HE=0.23 (n=74)
  corr(rel_cost, ·): degree=-0.23  intra_degree=-0.18  community_len=-0.42  embeddedness=+0.14

## vote-louvain-seed_5 | polblogs/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.613  HE=0.261  mean rel-cost=0.580 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.24 (n=43)  [4-13]: HE=0.40 (n=36)  [13-38]: HE=0.26 (n=34)  [38-139]: HE=0.16 (n=37)
  HE by degree bin:       [1-4]: HE=0.25 (n=39)  [4-14]: HE=0.37 (n=44)  [14-40]: HE=0.26 (n=29)  [40-147]: HE=0.15 (n=38)
  corr(rel_cost, ·): degree=-0.13  intra_degree=-0.12  community_len=-0.42  embeddedness=-0.00

## vote-louvain-seed_5 | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.990  HE=0.370  mean rel-cost=0.741 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.21 (n=136)  [2-3]: HE=0.32 (n=34)  [3-7]: HE=0.46 (n=63)  [7-36]: HE=0.63 (n=67)
  HE by degree bin:       [1-2]: HE=0.14 (n=109)  [2-4]: HE=0.37 (n=65)  [4-9]: HE=0.49 (n=63)  [9-49]: HE=0.64 (n=63)
  corr(rel_cost, ·): degree=-0.35  intra_degree=-0.31  community_len=-0.41  embeddedness=+0.31

## vote-louvain-seed_5 | vote/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.597  HE=0.159  mean rel-cost=0.967 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.13 (n=170)  [3-6]: HE=0.19 (n=55)  [6-44]: HE=0.20 (n=75)
  HE by degree bin:       [1-2]: HE=0.08 (n=109)  [2-4]: HE=0.19 (n=65)  [4-9]: HE=0.21 (n=63)  [9-49]: HE=0.21 (n=63)
  corr(rel_cost, ·): degree=-0.25  intra_degree=-0.20  community_len=-0.37  embeddedness=+0.29

## vote-louvain-seed_5 | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.657  budget=6
  feasible   (intra≤6): SR=0.785  (n=223)
  infeasible (intra>6): SR=0.286  (n=77)
  SR by intra-degree bin: [1-3]: 0.82 (n=169)  [3-7]: 0.62 (n=69)  [7-35]: 0.26 (n=62)
  corr(goal, ·): degree=-0.44  intra_degree=-0.46  community_len=+0.12  embeddedness=+0.03

## vote-louvain-seed_5 | vote/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.737  HE=0.203  mean rel-cost=1.055 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.14 (n=131)  [2-3]: HE=0.27 (n=34)  [3-6]: HE=0.31 (n=64)  [6-34]: HE=0.19 (n=71)
  HE by degree bin:       [1-2]: HE=0.10 (n=109)  [2-4]: HE=0.25 (n=65)  [4-9]: HE=0.31 (n=63)  [9-49]: HE=0.23 (n=63)
  corr(rel_cost, ·): degree=-0.18  intra_degree=-0.14  community_len=-0.27  embeddedness=+0.30

## vote-louvain-seed_5 | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.670  HE=0.205  mean rel-cost=0.944 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.16 (n=165)  [3-6]: HE=0.28 (n=61)  [6-32]: HE=0.24 (n=74)
  HE by degree bin:       [1-2]: HE=0.10 (n=109)  [2-4]: HE=0.26 (n=65)  [4-9]: HE=0.26 (n=63)  [9-49]: HE=0.28 (n=63)
  corr(rel_cost, ·): degree=-0.27  intra_degree=-0.24  community_len=-0.34  embeddedness=+0.30

## vote-louvain-seed_5 | vote/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.797  HE=0.379  mean rel-cost=0.613 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.29 (n=172)  [3-7]: HE=0.54 (n=72)  [7-26]: HE=0.44 (n=56)
  HE by degree bin:       [1-2]: HE=0.17 (n=109)  [2-4]: HE=0.41 (n=65)  [4-9]: HE=0.55 (n=63)  [9-49]: HE=0.54 (n=63)
  corr(rel_cost, ·): degree=-0.32  intra_degree=-0.29  community_len=-0.21  embeddedness=+0.34

## vote-louvain-seed_5 | vote/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.730  budget=6
  feasible   (intra≤6): SR=0.882  (n=76)
  infeasible (intra>6): SR=0.250  (n=24)
  SR by intra-degree bin: [1-3]: 0.92 (n=62)  [3-6]: 0.71 (n=14)  [6-44]: 0.25 (n=24)
  corr(goal, ·): degree=-0.59  intra_degree=-0.62  community_len=+0.06  embeddedness=-0.04

## vote-louvain-seed_5 | vote/walktrap τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.987  HE=0.321  mean rel-cost=0.794 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.22 (n=175)  [3-6]: HE=0.60 (n=52)  [6-44]: HE=0.37 (n=73)
  HE by degree bin:       [1-2]: HE=0.10 (n=109)  [2-4]: HE=0.40 (n=65)  [4-9]: HE=0.56 (n=63)  [9-49]: HE=0.38 (n=63)
  corr(rel_cost, ·): degree=-0.12  intra_degree=-0.04  community_len=-0.31  embeddedness=+0.32

## vote-louvain-seed_5 | words/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.780  HE=0.527  mean rel-cost=0.359 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.36 (n=98)  [2-4]: HE=0.58 (n=122)  [4-5]: HE=0.70 (n=44)  [5-14]: HE=0.59 (n=36)
  HE by degree bin:       [1-3]: HE=0.26 (n=83)  [3-6]: HE=0.59 (n=82)  [6-10]: HE=0.66 (n=68)  [10-49]: HE=0.65 (n=67)
  corr(rel_cost, ·): degree=-0.44  intra_degree=-0.47  community_len=+0.06  embeddedness=+0.60

## vote-louvain-seed_5_gated | vote/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.753  HE=0.168  mean rel-cost=0.778 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.16 (n=169)  [3-7]: HE=0.23 (n=64)  [7-44]: HE=0.13 (n=67)
  HE by degree bin:       [1-2]: HE=0.07 (n=109)  [2-4]: HE=0.26 (n=65)  [4-9]: HE=0.25 (n=63)  [9-49]: HE=0.15 (n=63)
  corr(rel_cost, ·): degree=-0.35  intra_degree=-0.24  community_len=+0.06  embeddedness=+0.61

## vote-louvain-seed_5_gated | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.707  budget=6
  feasible   (intra≤6): SR=0.871  (n=224)
  infeasible (intra>6): SR=0.224  (n=76)
  SR by intra-degree bin: [1-3]: 0.90 (n=170)  [3-7]: 0.71 (n=62)  [7-44]: 0.22 (n=68)
  corr(goal, ·): degree=-0.57  intra_degree=-0.57  community_len=-0.12  embeddedness=+0.00

## vote-louvain-seed_5_gated | vote/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.843  HE=0.198  mean rel-cost=0.835 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-3]: HE=0.18 (n=166)  [3-7]: HE=0.29 (n=68)  [7-46]: HE=0.15 (n=66)
  HE by degree bin:       [1-2]: HE=0.10 (n=109)  [2-4]: HE=0.24 (n=65)  [4-9]: HE=0.35 (n=63)  [9-49]: HE=0.17 (n=63)
  corr(rel_cost, ·): degree=-0.12  intra_degree=-0.01  community_len=+0.04  embeddedness=+0.53

## vote-louvain-seed_5_gated | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.767  HE=0.196  mean rel-cost=0.746 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.17 (n=174)  [3-6]: HE=0.31 (n=52)  [6-44]: HE=0.18 (n=74)
  HE by degree bin:       [1-2]: HE=0.09 (n=109)  [2-4]: HE=0.28 (n=65)  [4-9]: HE=0.30 (n=63)  [9-49]: HE=0.20 (n=63)
  corr(rel_cost, ·): degree=-0.47  intra_degree=-0.36  community_len=-0.01  embeddedness=+0.63

## vote-louvain-seed_5_gated | vote/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.843  HE=0.397  mean rel-cost=0.529 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.27 (n=167)  [3-7]: HE=0.55 (n=69)  [7-32]: HE=0.58 (n=64)
  HE by degree bin:       [1-2]: HE=0.14 (n=109)  [2-4]: HE=0.48 (n=65)  [4-9]: HE=0.51 (n=63)  [9-49]: HE=0.64 (n=63)
  corr(rel_cost, ·): degree=-0.63  intra_degree=-0.60  community_len=+0.06  embeddedness=+0.53

## vote-louvain-seed_5_gated | vote/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.790  budget=6
  feasible   (intra≤6): SR=0.974  (n=76)
  infeasible (intra>6): SR=0.208  (n=24)
  SR by intra-degree bin: [1-3]: 0.98 (n=64)  [3-6]: 0.92 (n=12)  [6-45]: 0.21 (n=24)
  corr(goal, ·): degree=-0.71  intra_degree=-0.74  community_len=-0.15  embeddedness=-0.05

## vote-louvain-seed_5_itdual | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.700  budget=6
  feasible   (intra≤6): SR=0.860  (n=221)
  infeasible (intra>6): SR=0.253  (n=79)
  SR by intra-degree bin: [1-2]: 0.94 (n=125)  [2-3]: 0.88 (n=43)  [3-7]: 0.59 (n=69)  [7-44]: 0.22 (n=63)
  corr(goal, ·): degree=-0.51  intra_degree=-0.52  community_len=-0.16  embeddedness=+0.08

## vote-louvain-seed_5_itdual | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.737  HE=0.189  mean rel-cost=0.743 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.17 (n=168)  [3-6]: HE=0.31 (n=58)  [6-45]: HE=0.13 (n=74)
  HE by degree bin:       [1-2]: HE=0.10 (n=109)  [2-4]: HE=0.25 (n=65)  [4-9]: HE=0.31 (n=63)  [9-49]: HE=0.17 (n=63)
  corr(rel_cost, ·): degree=-0.46  intra_degree=-0.36  community_len=-0.02  embeddedness=+0.63

## vote-louvain-seed_5_itsingle | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.737  budget=6
  feasible   (intra≤6): SR=0.875  (n=224)
  infeasible (intra>6): SR=0.329  (n=76)
  SR by intra-degree bin: [1-3]: 0.94 (n=167)  [3-7]: 0.66 (n=68)  [7-43]: 0.29 (n=65)
  corr(goal, ·): degree=-0.53  intra_degree=-0.58  community_len=-0.12  embeddedness=-0.01

## vote-louvain-seed_5_itsingle | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.767  HE=0.258  mean rel-cost=0.663 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.22 (n=172)  [3-6]: HE=0.35 (n=59)  [6-43]: HE=0.28 (n=69)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.32 (n=65)  [4-9]: HE=0.39 (n=63)  [9-49]: HE=0.30 (n=63)
  corr(rel_cost, ·): degree=-0.42  intra_degree=-0.31  community_len=+0.04  embeddedness=+0.53

## vote-louvain-seed_5_remfirst | vote/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.740  HE=0.177  mean rel-cost=0.764 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.18 (n=171)  [3-6]: HE=0.19 (n=56)  [6-39]: HE=0.16 (n=73)
  HE by degree bin:       [1-2]: HE=0.08 (n=109)  [2-4]: HE=0.28 (n=65)  [4-9]: HE=0.25 (n=63)  [9-49]: HE=0.17 (n=63)
  corr(rel_cost, ·): degree=-0.40  intra_degree=-0.29  community_len=+0.09  embeddedness=+0.65

## vote-louvain-seed_5_remfirst | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.703  budget=6
  feasible   (intra≤6): SR=0.865  (n=222)
  infeasible (intra>6): SR=0.244  (n=78)
  SR by intra-degree bin: [1-3]: 0.90 (n=168)  [3-7]: 0.68 (n=65)  [7-44]: 0.22 (n=67)
  corr(goal, ·): degree=-0.56  intra_degree=-0.59  community_len=-0.17  embeddedness=-0.06

## vote-louvain-seed_5_remfirst | vote/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.810  HE=0.192  mean rel-cost=0.848 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-3]: HE=0.17 (n=168)  [3-7]: HE=0.30 (n=65)  [7-45]: HE=0.15 (n=67)
  HE by degree bin:       [1-2]: HE=0.10 (n=109)  [2-4]: HE=0.23 (n=65)  [4-9]: HE=0.32 (n=63)  [9-49]: HE=0.18 (n=63)
  corr(rel_cost, ·): degree=-0.07  intra_degree=+0.01  community_len=+0.10  embeddedness=+0.44

## vote-louvain-seed_5_remfirst | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.707  HE=0.176  mean rel-cost=0.760 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.12 (n=126)  [2-3]: HE=0.31 (n=42)  [3-7]: HE=0.27 (n=68)  [7-45]: HE=0.10 (n=64)
  HE by degree bin:       [1-2]: HE=0.07 (n=109)  [2-4]: HE=0.26 (n=65)  [4-9]: HE=0.34 (n=63)  [9-49]: HE=0.10 (n=63)
  corr(rel_cost, ·): degree=-0.39  intra_degree=-0.30  community_len=+0.01  embeddedness=+0.56

## vote-louvain-seed_5_remfirst | vote/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.817  HE=0.378  mean rel-cost=0.538 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.29 (n=173)  [3-7]: HE=0.51 (n=63)  [7-35]: HE=0.49 (n=64)
  HE by degree bin:       [1-2]: HE=0.15 (n=109)  [2-4]: HE=0.43 (n=65)  [4-9]: HE=0.59 (n=63)  [9-49]: HE=0.51 (n=63)
  corr(rel_cost, ·): degree=-0.59  intra_degree=-0.56  community_len=+0.19  embeddedness=+0.51

## vote-louvain-seed_5_remfirst | vote/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.320  budget=6
  feasible   (intra≤6): SR=0.368  (n=76)
  infeasible (intra>6): SR=0.167  (n=24)
  SR by intra-degree bin: [1-3]: 0.30 (n=66)  [3-6]: 0.80 (n=10)  [6-45]: 0.17 (n=24)
  corr(goal, ·): degree=-0.12  intra_degree=-0.16  community_len=-0.03  embeddedness=-0.29

## vote-louvain-seed_6 | ca-grqc/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.847  HE=0.212  mean rel-cost=0.749 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.14 (n=62)  [2-3]: HE=0.27 (n=23)  [3-5]: HE=0.27 (n=28)  [5-61]: HE=0.26 (n=37)
  HE by degree bin:       [1-2]: HE=0.06 (n=53)  [2-3]: HE=0.33 (n=25)  [3-7]: HE=0.31 (n=34)  [7-62]: HE=0.26 (n=38)
  corr(rel_cost, ·): degree=-0.01  intra_degree=+0.04  community_len=-0.12  embeddedness=+0.46

## vote-louvain-seed_6 | celegans/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.630  HE=0.329  mean rel-cost=0.478 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.39 (n=77)  [4-8]: HE=0.35 (n=73)  [8-12]: HE=0.28 (n=84)  [12-54]: HE=0.28 (n=66)
  HE by degree bin:       [1-8]: HE=0.26 (n=84)  [8-12]: HE=0.36 (n=78)  [12-17]: HE=0.30 (n=67)  [17-134]: HE=0.40 (n=71)
  corr(rel_cost, ·): degree=-0.41  intra_degree=-0.13  community_len=+0.32  embeddedness=+0.81

## vote-louvain-seed_6 | email/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.433  HE=0.155  mean rel-cost=0.675 (over successes)
  HE by intra-degree bin: [1-6]: HE=0.19 (n=42)  [6-17]: HE=0.23 (n=34)  [17-27]: HE=0.13 (n=39)  [27-72]: HE=0.07 (n=35)
  HE by degree bin:       [1-8]: HE=0.13 (n=39)  [8-25]: HE=0.22 (n=36)  [25-43]: HE=0.12 (n=41)  [43-175]: HE=0.15 (n=34)
  corr(rel_cost, ·): degree=-0.42  intra_degree=-0.30  community_len=-0.40  embeddedness=+0.67

## vote-louvain-seed_6 | football/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.820  HE=0.320  mean rel-cost=0.610 (over successes)
  HE by intra-degree bin: [3-7]: HE=0.53 (n=77)  [7-8]: HE=0.29 (n=165)  [8-11]: HE=0.14 (n=58)
  HE by degree bin:       [7-10]: HE=0.36 (n=95)  [10-11]: HE=0.29 (n=180)  [11-12]: HE=0.38 (n=25)
  corr(rel_cost, ·): degree=+0.27  intra_degree=+0.79  community_len=+0.05  embeddedness=+0.76

## vote-louvain-seed_6 | lfr-mu0.1/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.947  HE=0.213  mean rel-cost=0.775 (over successes)
  HE by intra-degree bin: [3-5]: HE=0.30 (n=40)  [5-7]: HE=0.21 (n=47)  [7-10]: HE=0.17 (n=34)  [10-46]: HE=0.15 (n=29)
  HE by degree bin:       [3-7]: HE=0.22 (n=60)  [7-8]: HE=0.21 (n=20)  [8-12]: HE=0.23 (n=32)  [12-51]: HE=0.19 (n=38)
  corr(rel_cost, ·): degree=+0.03  intra_degree=+0.19  community_len=-0.01  embeddedness=+0.94

## vote-louvain-seed_6 | lfr-mu0.2/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.920  HE=0.366  mean rel-cost=0.602 (over successes)
  HE by intra-degree bin: [1-5]: HE=0.49 (n=59)  [5-6]: HE=0.30 (n=31)  [6-8]: HE=0.27 (n=32)  [8-36]: HE=0.28 (n=28)
  HE by degree bin:       [4-7]: HE=0.42 (n=56)  [7-8]: HE=0.35 (n=21)  [8-11]: HE=0.35 (n=44)  [11-50]: HE=0.29 (n=29)
  corr(rel_cost, ·): degree=+0.13  intra_degree=+0.33  community_len=+0.04  embeddedness=+0.84

## vote-louvain-seed_6 | lfr-mu0.3/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.760  HE=0.431  mean rel-cost=0.433 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.54 (n=53)  [4-5]: HE=0.45 (n=31)  [5-8]: HE=0.34 (n=28)  [8-35]: HE=0.33 (n=38)
  HE by degree bin:       [3-7]: HE=0.40 (n=49)  [7-9]: HE=0.49 (n=41)  [9-11]: HE=0.47 (n=27)  [11-52]: HE=0.37 (n=33)
  corr(rel_cost, ·): degree=-0.01  intra_degree=+0.19  community_len=-0.13  embeddedness=+0.66

## vote-louvain-seed_6 | lfr-mu0.4/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.747  HE=0.572  mean rel-cost=0.234 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.72 (n=57)  [3-4]: HE=0.61 (n=25)  [4-6]: HE=0.47 (n=38)  [6-27]: HE=0.38 (n=30)
  HE by degree bin:       [4-7]: HE=0.69 (n=43)  [7-9]: HE=0.54 (n=40)  [9-12]: HE=0.48 (n=37)  [12-52]: HE=0.57 (n=30)
  corr(rel_cost, ·): degree=+0.10  intra_degree=+0.30  community_len=+0.10  embeddedness=+0.55

## vote-louvain-seed_6 | lfr-mu0.5/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.807  HE=0.682  mean rel-cost=0.155 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.77 (n=62)  [3-4]: HE=0.65 (n=37)  [4-5]: HE=0.67 (n=16)  [5-20]: HE=0.56 (n=35)
  HE by degree bin:       [4-7]: HE=0.70 (n=48)  [7-9]: HE=0.67 (n=46)  [9-11]: HE=0.74 (n=21)  [11-51]: HE=0.63 (n=35)
  corr(rel_cost, ·): degree=-0.43  intra_degree=-0.21  community_len=-0.05  embeddedness=+0.38

## vote-louvain-seed_6 | lfr-mu0.6/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.953  HE=0.832  mean rel-cost=0.127 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.83 (n=74)  [3-4]: HE=0.85 (n=23)  [4-5]: HE=0.83 (n=19)  [5-13]: HE=0.84 (n=34)
  HE by degree bin:       [4-7]: HE=0.83 (n=56)  [7-8]: HE=0.73 (n=21)  [8-11]: HE=0.87 (n=38)  [11-49]: HE=0.85 (n=35)
  corr(rel_cost, ·): degree=-0.72  intra_degree=-0.51  community_len=-0.04  embeddedness=+0.34

## vote-louvain-seed_6 | lfr-mu0.7/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.980  HE=0.864  mean rel-cost=0.119 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.83 (n=75)  [3-4]: HE=nan (n=0)  [4-5]: HE=0.87 (n=49)  [5-15]: HE=0.94 (n=26)
  HE by degree bin:       [4-7]: HE=0.78 (n=52)  [7-8]: HE=0.88 (n=27)  [8-11]: HE=0.90 (n=40)  [11-51]: HE=0.94 (n=31)
  corr(rel_cost, ·): degree=-0.80  intra_degree=-0.69  community_len=-0.01  embeddedness=+0.30

## vote-louvain-seed_6 | lfr-n100/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.713  HE=0.457  mean rel-cost=0.360 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.68 (n=39)  [3-5]: HE=0.42 (n=45)  [5-6]: HE=0.40 (n=34)  [6-19]: HE=0.29 (n=32)
  HE by degree bin:       [4-6]: HE=0.49 (n=44)  [6-8]: HE=0.47 (n=38)  [8-10]: HE=0.43 (n=39)  [10-33]: HE=0.43 (n=29)
  corr(rel_cost, ·): degree=-0.07  intra_degree=+0.26  community_len=+0.24  embeddedness=+0.62

## vote-louvain-seed_6 | lfr-n1000/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.820  HE=0.423  mean rel-cost=0.484 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.49 (n=60)  [4-5]: HE=0.42 (n=26)  [5-7]: HE=0.34 (n=35)  [7-18]: HE=0.40 (n=29)
  HE by degree bin:       [4-6]: HE=0.44 (n=39)  [6-8]: HE=0.44 (n=37)  [8-11]: HE=0.42 (n=41)  [11-31]: HE=0.40 (n=33)
  corr(rel_cost, ·): degree=-0.11  intra_degree=+0.15  community_len=+0.11  embeddedness=+0.76

## vote-louvain-seed_6 | lfr-n2000/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.793  HE=0.436  mean rel-cost=0.451 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.52 (n=50)  [4-5]: HE=0.40 (n=28)  [5-8]: HE=0.45 (n=36)  [8-32]: HE=0.32 (n=36)
  HE by degree bin:       [4-7]: HE=0.47 (n=56)  [7-9]: HE=0.38 (n=25)  [9-14]: HE=0.50 (n=38)  [14-48]: HE=0.35 (n=31)
  corr(rel_cost, ·): degree=+0.16  intra_degree=+0.26  community_len=-0.05  embeddedness=+0.51

## vote-louvain-seed_6 | lfr-n250/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.860  HE=0.462  mean rel-cost=0.463 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.62 (n=39)  [3-4]: HE=0.43 (n=36)  [4-6]: HE=0.43 (n=38)  [6-29]: HE=0.36 (n=37)
  HE by degree bin:       [4-6]: HE=0.41 (n=47)  [6-8]: HE=0.47 (n=39)  [8-10]: HE=0.54 (n=32)  [10-47]: HE=0.44 (n=32)
  corr(rel_cost, ·): degree=-0.03  intra_degree=+0.24  community_len=+0.11  embeddedness=+0.76

## vote-louvain-seed_6 | lfr-n500/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.733  HE=0.393  mean rel-cost=0.464 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.55 (n=53)  [4-5]: HE=0.31 (n=33)  [5-7]: HE=0.38 (n=30)  [7-35]: HE=0.25 (n=34)
  HE by degree bin:       [3-7]: HE=0.43 (n=49)  [7-9]: HE=0.39 (n=41)  [9-11]: HE=0.35 (n=27)  [11-52]: HE=0.38 (n=33)
  corr(rel_cost, ·): degree=-0.06  intra_degree=+0.20  community_len=+0.17  embeddedness=+0.82

## vote-louvain-seed_6 | p2p/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.987  HE=0.542  mean rel-cost=0.451 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.31 (n=85)  [2-4]: HE=0.85 (n=28)  [4-11]: HE=0.85 (n=37)
  HE by degree bin:       [1-3]: HE=0.25 (n=76)  [3-11]: HE=0.82 (n=41)  [11-25]: HE=0.87 (n=33)
  corr(rel_cost, ·): degree=-0.76  intra_degree=-0.63  community_len=-0.02  embeddedness=+0.82

## vote-louvain-seed_6 | polb/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.763  HE=0.200  mean rel-cost=0.738 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.33 (n=92)  [4-6]: HE=0.14 (n=78)  [6-9]: HE=0.20 (n=60)  [9-25]: HE=0.10 (n=70)
  HE by degree bin:       [2-5]: HE=0.25 (n=123)  [5-7]: HE=0.20 (n=51)  [7-10]: HE=0.22 (n=52)  [10-25]: HE=0.10 (n=74)
  corr(rel_cost, ·): degree=-0.03  intra_degree=+0.11  community_len=+0.21  embeddedness=+0.60

## vote-louvain-seed_6 | polblogs/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.847  HE=0.099  mean rel-cost=0.883 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.10 (n=42)  [4-13]: HE=0.11 (n=37)  [13-38]: HE=0.09 (n=34)  [38-139]: HE=0.10 (n=37)
  HE by degree bin:       [1-4]: HE=0.10 (n=39)  [4-14]: HE=0.09 (n=44)  [14-40]: HE=0.12 (n=29)  [40-147]: HE=0.10 (n=38)
  corr(rel_cost, ·): degree=-0.09  intra_degree=-0.03  community_len=-0.20  embeddedness=+0.11

## vote-louvain-seed_6 | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.331  mean rel-cost=0.670 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.20 (n=136)  [2-3]: HE=0.38 (n=34)  [3-7]: HE=0.46 (n=63)  [7-36]: HE=0.45 (n=67)
  HE by degree bin:       [1-2]: HE=0.10 (n=109)  [2-4]: HE=0.45 (n=65)  [4-9]: HE=0.45 (n=63)  [9-49]: HE=0.50 (n=63)
  corr(rel_cost, ·): degree=-0.37  intra_degree=-0.27  community_len=+0.05  embeddedness=+0.61

## vote-louvain-seed_6 | vote/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.753  HE=0.160  mean rel-cost=0.787 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.18 (n=174)  [3-6]: HE=0.19 (n=52)  [6-45]: HE=0.10 (n=74)
  HE by degree bin:       [1-2]: HE=0.10 (n=109)  [2-4]: HE=0.22 (n=65)  [4-9]: HE=0.25 (n=63)  [9-49]: HE=0.11 (n=63)
  corr(rel_cost, ·): degree=-0.39  intra_degree=-0.26  community_len=+0.05  embeddedness=+0.67

## vote-louvain-seed_6 | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.703  budget=6
  feasible   (intra≤6): SR=0.863  (n=226)
  infeasible (intra>6): SR=0.216  (n=74)
  SR by intra-degree bin: [1-3]: 0.90 (n=169)  [3-6]: 0.75 (n=57)  [6-44]: 0.22 (n=74)
  corr(goal, ·): degree=-0.50  intra_degree=-0.54  community_len=-0.24  embeddedness=-0.03

## vote-louvain-seed_6 | vote/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.840  HE=0.176  mean rel-cost=0.863 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-3]: HE=0.17 (n=167)  [3-7]: HE=0.22 (n=67)  [7-44]: HE=0.14 (n=66)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.23 (n=65)  [4-9]: HE=0.25 (n=63)  [9-49]: HE=0.16 (n=63)
  corr(rel_cost, ·): degree=-0.01  intra_degree=+0.10  community_len=+0.06  embeddedness=+0.60

## vote-louvain-seed_6 | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.773  HE=0.212  mean rel-cost=0.727 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.21 (n=168)  [3-6]: HE=0.29 (n=57)  [6-46]: HE=0.17 (n=75)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.28 (n=65)  [4-9]: HE=0.32 (n=63)  [9-49]: HE=0.19 (n=63)
  corr(rel_cost, ·): degree=-0.43  intra_degree=-0.32  community_len=-0.02  embeddedness=+0.61

## vote-louvain-seed_6 | vote/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.817  HE=0.343  mean rel-cost=0.580 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.25 (n=168)  [3-6]: HE=0.46 (n=59)  [6-41]: HE=0.45 (n=73)
  HE by degree bin:       [1-2]: HE=0.14 (n=109)  [2-4]: HE=0.39 (n=65)  [4-9]: HE=0.49 (n=63)  [9-49]: HE=0.49 (n=63)
  corr(rel_cost, ·): degree=-0.59  intra_degree=-0.51  community_len=+0.07  embeddedness=+0.59

## vote-louvain-seed_6 | vote/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.790  budget=6
  feasible   (intra≤6): SR=0.960  (n=75)
  infeasible (intra>6): SR=0.280  (n=25)
  SR by intra-degree bin: [1-2]: 1.00 (n=51)  [2-6]: 0.88 (n=24)  [6-44]: 0.28 (n=25)
  corr(goal, ·): degree=-0.64  intra_degree=-0.66  community_len=-0.09  embeddedness=-0.01

## vote-louvain-seed_6 | vote/walktrap τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.353  mean rel-cost=0.647 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.25 (n=175)  [3-6]: HE=0.61 (n=52)  [6-44]: HE=0.41 (n=73)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.43 (n=65)  [4-9]: HE=0.56 (n=63)  [9-49]: HE=0.47 (n=63)
  corr(rel_cost, ·): degree=-0.27  intra_degree=-0.10  community_len=+0.15  embeddedness=+0.74

## vote-louvain-seed_6 | words/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.800  HE=0.513  mean rel-cost=0.359 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.42 (n=104)  [2-3]: HE=0.61 (n=63)  [3-4]: HE=0.60 (n=61)  [4-16]: HE=0.50 (n=72)
  HE by degree bin:       [1-3]: HE=0.28 (n=83)  [3-6]: HE=0.60 (n=82)  [6-10]: HE=0.62 (n=68)  [10-49]: HE=0.59 (n=67)
  corr(rel_cost, ·): degree=-0.55  intra_degree=-0.45  community_len=+0.06  embeddedness=+0.76

## vote-louvain-seed_6_gated | vote/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.747  HE=0.179  mean rel-cost=0.761 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.18 (n=171)  [3-7]: HE=0.24 (n=63)  [7-46]: HE=0.13 (n=66)
  HE by degree bin:       [1-2]: HE=0.08 (n=109)  [2-4]: HE=0.27 (n=65)  [4-9]: HE=0.27 (n=63)  [9-49]: HE=0.16 (n=63)
  corr(rel_cost, ·): degree=-0.34  intra_degree=-0.23  community_len=+0.05  embeddedness=+0.67

## vote-louvain-seed_6_gated | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.740  budget=6
  feasible   (intra≤6): SR=0.919  (n=222)
  infeasible (intra>6): SR=0.231  (n=78)
  SR by intra-degree bin: [1-3]: 0.93 (n=172)  [3-7]: 0.81 (n=59)  [7-43]: 0.20 (n=69)
  corr(goal, ·): degree=-0.56  intra_degree=-0.60  community_len=-0.15  embeddedness=-0.02

## vote-louvain-seed_6_gated | vote/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.847  HE=0.197  mean rel-cost=0.824 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-3]: HE=0.18 (n=168)  [3-7]: HE=0.29 (n=68)  [7-46]: HE=0.15 (n=64)
  HE by degree bin:       [1-2]: HE=0.09 (n=109)  [2-4]: HE=0.23 (n=65)  [4-9]: HE=0.34 (n=63)  [9-49]: HE=0.20 (n=63)
  corr(rel_cost, ·): degree=-0.14  intra_degree=-0.04  community_len=-0.01  embeddedness=+0.54

## vote-louvain-seed_6_gated | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.740  HE=0.200  mean rel-cost=0.730 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.14 (n=130)  [2-3]: HE=0.29 (n=37)  [3-7]: HE=0.32 (n=68)  [7-34]: HE=0.14 (n=65)
  HE by degree bin:       [1-2]: HE=0.09 (n=109)  [2-4]: HE=0.31 (n=65)  [4-9]: HE=0.30 (n=63)  [9-49]: HE=0.17 (n=63)
  corr(rel_cost, ·): degree=-0.48  intra_degree=-0.37  community_len=+0.18  embeddedness=+0.63

## vote-louvain-seed_6_gated | vote/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.780  HE=0.316  mean rel-cost=0.595 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.26 (n=172)  [3-6]: HE=0.42 (n=57)  [6-37]: HE=0.37 (n=71)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.44 (n=65)  [4-9]: HE=0.42 (n=63)  [9-49]: HE=0.40 (n=63)
  corr(rel_cost, ·): degree=-0.60  intra_degree=-0.54  community_len=-0.03  embeddedness=+0.52

## vote-louvain-seed_6_gated | vote/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.810  budget=6
  feasible   (intra≤6): SR=1.000  (n=75)
  infeasible (intra>6): SR=0.240  (n=25)
  SR by intra-degree bin: [1-3]: 1.00 (n=63)  [3-6]: 1.00 (n=12)  [6-44]: 0.24 (n=25)
  corr(goal, ·): degree=-0.78  intra_degree=-0.81  community_len=-0.14  embeddedness=-0.07

## vote-louvain-seed_6_itdual | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.763  budget=6
  feasible   (intra≤6): SR=0.890  (n=227)
  infeasible (intra>6): SR=0.370  (n=73)
  SR by intra-degree bin: [1-3]: 0.93 (n=167)  [3-6]: 0.78 (n=60)  [6-42]: 0.37 (n=73)
  corr(goal, ·): degree=-0.52  intra_degree=-0.54  community_len=-0.20  embeddedness=+0.08

## vote-louvain-seed_6_itdual | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.750  HE=0.202  mean rel-cost=0.731 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.18 (n=173)  [3-7]: HE=0.32 (n=63)  [7-41]: HE=0.15 (n=64)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.25 (n=65)  [4-9]: HE=0.34 (n=63)  [9-49]: HE=0.17 (n=63)
  corr(rel_cost, ·): degree=-0.41  intra_degree=-0.30  community_len=+0.02  embeddedness=+0.65

## vote-louvain-seed_6_itsingle | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.677  budget=6
  feasible   (intra≤6): SR=0.865  (n=223)
  infeasible (intra>6): SR=0.130  (n=77)
  SR by intra-degree bin: [1-3]: 0.93 (n=168)  [3-7]: 0.59 (n=66)  [7-44]: 0.12 (n=66)
  corr(goal, ·): degree=-0.60  intra_degree=-0.61  community_len=-0.22  embeddedness=-0.03

## vote-louvain-seed_6_itsingle | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.753  HE=0.184  mean rel-cost=0.756 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.08 (n=75)  [2-3]: HE=0.26 (n=91)  [3-7]: HE=0.26 (n=67)  [7-43]: HE=0.12 (n=67)
  HE by degree bin:       [1-2]: HE=0.09 (n=109)  [2-4]: HE=0.26 (n=65)  [4-9]: HE=0.30 (n=63)  [9-49]: HE=0.15 (n=63)
  corr(rel_cost, ·): degree=-0.37  intra_degree=-0.27  community_len=+0.05  embeddedness=+0.65

## vote-louvain-seed_6_remfirst | vote/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.757  HE=0.167  mean rel-cost=0.780 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.16 (n=166)  [3-7]: HE=0.25 (n=68)  [7-45]: HE=0.10 (n=66)
  HE by degree bin:       [1-2]: HE=0.10 (n=109)  [2-4]: HE=0.22 (n=65)  [4-9]: HE=0.28 (n=63)  [9-49]: HE=0.12 (n=63)
  corr(rel_cost, ·): degree=-0.40  intra_degree=-0.28  community_len=+0.02  embeddedness=+0.63

## vote-louvain-seed_6_remfirst | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.727  budget=6
  feasible   (intra≤6): SR=0.892  (n=222)
  infeasible (intra>6): SR=0.256  (n=78)
  SR by intra-degree bin: [1-2]: 0.97 (n=128)  [2-3]: 0.88 (n=32)  [3-7]: 0.69 (n=72)  [7-43]: 0.24 (n=68)
  corr(goal, ·): degree=-0.59  intra_degree=-0.59  community_len=-0.14  embeddedness=+0.02

## vote-louvain-seed_6_remfirst | vote/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.790  HE=0.150  mean rel-cost=0.903 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.15 (n=131)  [2-3]: HE=0.18 (n=41)  [3-6]: HE=0.25 (n=53)  [6-43]: HE=0.07 (n=75)
  HE by degree bin:       [1-2]: HE=0.09 (n=109)  [2-4]: HE=0.22 (n=65)  [4-9]: HE=0.24 (n=63)  [9-49]: HE=0.09 (n=63)
  corr(rel_cost, ·): degree=-0.07  intra_degree=+0.05  community_len=+0.23  embeddedness=+0.53

## vote-louvain-seed_6_remfirst | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.763  HE=0.200  mean rel-cost=0.738 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.17 (n=171)  [3-7]: HE=0.36 (n=64)  [7-43]: HE=0.13 (n=65)
  HE by degree bin:       [1-2]: HE=0.08 (n=109)  [2-4]: HE=0.28 (n=65)  [4-9]: HE=0.36 (n=63)  [9-49]: HE=0.16 (n=63)
  corr(rel_cost, ·): degree=-0.48  intra_degree=-0.38  community_len=+0.03  embeddedness=+0.57

## vote-louvain-seed_6_remfirst | vote/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.810  HE=0.327  mean rel-cost=0.597 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.25 (n=165)  [3-7]: HE=0.38 (n=69)  [7-33]: HE=0.46 (n=66)
  HE by degree bin:       [1-2]: HE=0.14 (n=109)  [2-4]: HE=0.40 (n=65)  [4-9]: HE=0.44 (n=63)  [9-49]: HE=0.45 (n=63)
  corr(rel_cost, ·): degree=-0.52  intra_degree=-0.46  community_len=+0.03  embeddedness=+0.52

## vote-louvain-seed_6_remfirst | vote/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.830  budget=6
  feasible   (intra≤6): SR=1.000  (n=78)
  infeasible (intra>6): SR=0.227  (n=22)
  SR by intra-degree bin: [1-2]: 1.00 (n=53)  [2-6]: 1.00 (n=25)  [6-44]: 0.23 (n=22)
  corr(goal, ·): degree=-0.73  intra_degree=-0.78  community_len=-0.19  embeddedness=-0.08

## vote-louvain-seed_7 | ca-grqc/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.793  HE=0.254  mean rel-cost=0.685 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.15 (n=59)  [2-3]: HE=0.34 (n=25)  [3-6]: HE=0.34 (n=36)  [6-61]: HE=0.29 (n=30)
  HE by degree bin:       [1-2]: HE=0.09 (n=53)  [2-3]: HE=0.36 (n=25)  [3-7]: HE=0.34 (n=34)  [7-62]: HE=0.32 (n=38)
  corr(rel_cost, ·): degree=+0.21  intra_degree=+0.24  community_len=-0.07  embeddedness=+0.27

## vote-louvain-seed_7 | celegans/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.553  HE=0.340  mean rel-cost=0.408 (over successes)
  HE by intra-degree bin: [1-5]: HE=0.39 (n=90)  [5-8]: HE=0.30 (n=63)  [8-12]: HE=0.31 (n=78)  [12-41]: HE=0.35 (n=69)
  HE by degree bin:       [1-8]: HE=0.26 (n=84)  [8-12]: HE=0.35 (n=78)  [12-17]: HE=0.30 (n=67)  [17-134]: HE=0.46 (n=71)
  corr(rel_cost, ·): degree=-0.37  intra_degree=-0.28  community_len=-0.22  embeddedness=+0.57

## vote-louvain-seed_7 | email/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.493  HE=0.187  mean rel-cost=0.641 (over successes)
  HE by intra-degree bin: [1-6]: HE=0.21 (n=41)  [6-17]: HE=0.12 (n=35)  [17-29]: HE=0.18 (n=40)  [29-71]: HE=0.24 (n=34)
  HE by degree bin:       [1-8]: HE=0.09 (n=39)  [8-25]: HE=0.25 (n=36)  [25-43]: HE=0.13 (n=41)  [43-175]: HE=0.29 (n=34)
  corr(rel_cost, ·): degree=-0.48  intra_degree=-0.40  community_len=-0.23  embeddedness=+0.70

## vote-louvain-seed_7 | football/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.690  HE=0.174  mean rel-cost=0.813 (over successes)
  HE by intra-degree bin: [3-7]: HE=0.34 (n=85)  [7-8]: HE=0.13 (n=179)  [8-10]: HE=0.02 (n=36)
  HE by degree bin:       [7-10]: HE=0.20 (n=95)  [10-11]: HE=0.16 (n=180)  [11-12]: HE=0.16 (n=25)
  corr(rel_cost, ·): degree=+0.17  intra_degree=+0.50  community_len=-0.35  embeddedness=+0.49

## vote-louvain-seed_7 | lfr-mu0.1/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.773  HE=0.116  mean rel-cost=0.947 (over successes)
  HE by intra-degree bin: [3-5]: HE=0.17 (n=40)  [5-7]: HE=0.10 (n=47)  [7-10]: HE=0.12 (n=34)  [10-46]: HE=0.06 (n=29)
  HE by degree bin:       [3-7]: HE=0.13 (n=60)  [7-8]: HE=0.12 (n=20)  [8-12]: HE=0.12 (n=32)  [12-51]: HE=0.10 (n=38)
  corr(rel_cost, ·): degree=-0.11  intra_degree=-0.03  community_len=-0.39  embeddedness=+0.50

## vote-louvain-seed_7 | lfr-mu0.2/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.633  HE=0.146  mean rel-cost=0.826 (over successes)
  HE by intra-degree bin: [1-5]: HE=0.27 (n=59)  [5-6]: HE=0.07 (n=31)  [6-8]: HE=0.07 (n=32)  [8-36]: HE=0.05 (n=28)
  HE by degree bin:       [4-7]: HE=0.24 (n=56)  [7-8]: HE=0.16 (n=21)  [8-11]: HE=0.09 (n=44)  [11-50]: HE=0.05 (n=29)
  corr(rel_cost, ·): degree=+0.21  intra_degree=+0.32  community_len=-0.13  embeddedness=+0.45

## vote-louvain-seed_7 | lfr-mu0.3/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.493  HE=0.235  mean rel-cost=0.565 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.43 (n=55)  [4-5]: HE=0.14 (n=26)  [5-7]: HE=0.13 (n=34)  [7-35]: HE=0.10 (n=35)
  HE by degree bin:       [3-7]: HE=0.30 (n=49)  [7-9]: HE=0.28 (n=41)  [9-11]: HE=0.18 (n=27)  [11-52]: HE=0.13 (n=33)
  corr(rel_cost, ·): degree=+0.03  intra_degree=+0.20  community_len=-0.23  embeddedness=+0.54

## vote-louvain-seed_7 | lfr-mu0.4/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.633  HE=0.460  mean rel-cost=0.274 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.54 (n=55)  [3-4]: HE=0.57 (n=32)  [4-6]: HE=0.43 (n=34)  [6-27]: HE=0.21 (n=29)
  HE by degree bin:       [4-7]: HE=0.51 (n=43)  [7-9]: HE=0.60 (n=40)  [9-12]: HE=0.37 (n=37)  [12-52]: HE=0.30 (n=30)
  corr(rel_cost, ·): degree=-0.05  intra_degree=+0.14  community_len=-0.31  embeddedness=+0.45

## vote-louvain-seed_7 | lfr-mu0.5/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.840  HE=0.707  mean rel-cost=0.159 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.82 (n=48)  [3-4]: HE=0.66 (n=39)  [4-6]: HE=0.61 (n=40)  [6-24]: HE=0.71 (n=23)
  HE by degree bin:       [4-7]: HE=0.67 (n=48)  [7-9]: HE=0.80 (n=46)  [9-11]: HE=0.73 (n=21)  [11-51]: HE=0.62 (n=35)
  corr(rel_cost, ·): degree=-0.43  intra_degree=-0.29  community_len=+0.04  embeddedness=+0.35

## vote-louvain-seed_7 | lfr-mu0.6/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.993  HE=0.872  mean rel-cost=0.123 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.84 (n=41)  [2-3]: HE=0.85 (n=42)  [3-4]: HE=0.88 (n=34)  [4-10]: HE=0.93 (n=33)
  HE by degree bin:       [4-7]: HE=0.83 (n=56)  [7-8]: HE=0.83 (n=21)  [8-11]: HE=0.90 (n=38)  [11-49]: HE=0.94 (n=35)
  corr(rel_cost, ·): degree=-0.78  intra_degree=-0.64  community_len=+0.07  embeddedness=+0.30

## vote-louvain-seed_7 | lfr-mu0.7/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=1.000  HE=0.880  mean rel-cost=0.120 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.84 (n=43)  [2-3]: HE=0.87 (n=43)  [3-4]: HE=0.89 (n=29)  [4-15]: HE=0.92 (n=35)
  HE by degree bin:       [4-7]: HE=0.83 (n=52)  [7-8]: HE=0.88 (n=27)  [8-11]: HE=0.89 (n=40)  [11-51]: HE=0.94 (n=31)
  corr(rel_cost, ·): degree=-0.79  intra_degree=-0.65  community_len=+0.15  embeddedness=+0.27

## vote-louvain-seed_7 | lfr-n100/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.533  HE=0.377  mean rel-cost=0.292 (over successes)
  HE by intra-degree bin: [2-3]: HE=0.55 (n=42)  [3-4]: HE=0.37 (n=35)  [4-6]: HE=0.35 (n=47)  [6-18]: HE=0.15 (n=26)
  HE by degree bin:       [4-6]: HE=0.43 (n=44)  [6-8]: HE=0.38 (n=38)  [8-10]: HE=0.47 (n=39)  [10-33]: HE=0.17 (n=29)
  corr(rel_cost, ·): degree=-0.15  intra_degree=+0.18  community_len=+0.31  embeddedness=+0.59

## vote-louvain-seed_7 | lfr-n1000/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.580  HE=0.216  mean rel-cost=0.695 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.33 (n=60)  [4-5]: HE=0.20 (n=23)  [5-7]: HE=0.08 (n=38)  [7-18]: HE=0.17 (n=29)
  HE by degree bin:       [4-6]: HE=0.34 (n=39)  [6-8]: HE=0.22 (n=37)  [8-11]: HE=0.13 (n=41)  [11-31]: HE=0.17 (n=33)
  corr(rel_cost, ·): degree=-0.00  intra_degree=+0.16  community_len=-0.09  embeddedness=+0.48

## vote-louvain-seed_7 | lfr-n2000/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.513  HE=0.210  mean rel-cost=0.693 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.32 (n=50)  [4-5]: HE=0.25 (n=27)  [5-8]: HE=0.13 (n=39)  [8-32]: HE=0.11 (n=34)
  HE by degree bin:       [4-7]: HE=0.31 (n=56)  [7-9]: HE=0.15 (n=25)  [9-14]: HE=0.23 (n=38)  [14-48]: HE=0.06 (n=31)
  corr(rel_cost, ·): degree=+0.05  intra_degree=+0.16  community_len=-0.16  embeddedness=+0.48

## vote-louvain-seed_7 | lfr-n250/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.547  HE=0.261  mean rel-cost=0.550 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.48 (n=39)  [3-4]: HE=0.28 (n=36)  [4-6]: HE=0.18 (n=38)  [6-29]: HE=0.10 (n=37)
  HE by degree bin:       [4-6]: HE=0.34 (n=47)  [6-8]: HE=0.30 (n=39)  [8-10]: HE=0.27 (n=32)  [10-47]: HE=0.09 (n=32)
  corr(rel_cost, ·): degree=-0.00  intra_degree=+0.16  community_len=-0.02  embeddedness=+0.52

## vote-louvain-seed_7 | lfr-n500/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.553  HE=0.261  mean rel-cost=0.564 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.40 (n=57)  [4-5]: HE=0.24 (n=24)  [5-7]: HE=0.21 (n=33)  [7-35]: HE=0.10 (n=36)
  HE by degree bin:       [3-7]: HE=0.32 (n=49)  [7-9]: HE=0.29 (n=41)  [9-11]: HE=0.25 (n=27)  [11-52]: HE=0.15 (n=33)
  corr(rel_cost, ·): degree=+0.00  intra_degree=+0.15  community_len=-0.25  embeddedness=+0.54

## vote-louvain-seed_7 | p2p/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.980  HE=0.542  mean rel-cost=0.447 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.34 (n=91)  [2-5]: HE=0.89 (n=31)  [5-12]: HE=0.82 (n=28)
  HE by degree bin:       [1-3]: HE=0.25 (n=76)  [3-11]: HE=0.82 (n=41)  [11-25]: HE=0.87 (n=33)
  corr(rel_cost, ·): degree=-0.76  intra_degree=-0.63  community_len=-0.01  embeddedness=+0.83

## vote-louvain-seed_7 | polb/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.567  HE=0.151  mean rel-cost=0.775 (over successes)
  HE by intra-degree bin: [2-4]: HE=0.29 (n=92)  [4-6]: HE=0.05 (n=78)  [6-9]: HE=0.10 (n=60)  [9-25]: HE=0.12 (n=70)
  HE by degree bin:       [2-5]: HE=0.20 (n=123)  [5-7]: HE=0.08 (n=51)  [7-10]: HE=0.16 (n=52)  [10-25]: HE=0.10 (n=74)
  corr(rel_cost, ·): degree=-0.12  intra_degree=-0.04  community_len=-0.10  embeddedness=+0.40

## vote-louvain-seed_7 | polblogs/louvain τ=0.5 β=None gc=1 [node-hiding]

n=150  coverage=0.613  HE=0.165  mean rel-cost=0.742 (over successes)
  HE by intra-degree bin: [1-4]: HE=0.10 (n=43)  [4-13]: HE=0.18 (n=36)  [13-38]: HE=0.26 (n=34)  [38-139]: HE=0.13 (n=37)
  HE by degree bin:       [1-4]: HE=0.07 (n=39)  [4-14]: HE=0.23 (n=44)  [14-40]: HE=0.24 (n=29)  [40-147]: HE=0.13 (n=38)
  corr(rel_cost, ·): degree=-0.28  intra_degree=-0.24  community_len=+0.09  embeddedness=+0.33

## vote-louvain-seed_7 | vote/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.913  HE=0.344  mean rel-cost=0.665 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.19 (n=136)  [2-3]: HE=0.31 (n=34)  [3-7]: HE=0.45 (n=63)  [7-36]: HE=0.57 (n=67)
  HE by degree bin:       [1-2]: HE=0.09 (n=109)  [2-4]: HE=0.38 (n=65)  [4-9]: HE=0.53 (n=63)  [9-49]: HE=0.56 (n=63)
  corr(rel_cost, ·): degree=-0.16  intra_degree=-0.07  community_len=-0.09  embeddedness=+0.39

## vote-louvain-seed_7 | vote/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.697  HE=0.186  mean rel-cost=0.749 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.16 (n=171)  [3-6]: HE=0.30 (n=55)  [6-42]: HE=0.16 (n=74)
  HE by degree bin:       [1-2]: HE=0.10 (n=109)  [2-4]: HE=0.23 (n=65)  [4-9]: HE=0.34 (n=63)  [9-49]: HE=0.14 (n=63)
  corr(rel_cost, ·): degree=-0.46  intra_degree=-0.38  community_len=+0.08  embeddedness=+0.53

## vote-louvain-seed_7 | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.723  budget=6
  feasible   (intra≤6): SR=0.872  (n=219)
  infeasible (intra>6): SR=0.321  (n=81)
  SR by intra-degree bin: [1-3]: 0.91 (n=167)  [3-7]: 0.71 (n=66)  [7-44]: 0.27 (n=67)
  corr(goal, ·): degree=-0.55  intra_degree=-0.54  community_len=-0.14  embeddedness=+0.11

## vote-louvain-seed_7 | vote/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.783  HE=0.177  mean rel-cost=0.843 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.11 (n=125)  [2-3]: HE=0.28 (n=45)  [3-7]: HE=0.27 (n=62)  [7-44]: HE=0.16 (n=68)
  HE by degree bin:       [1-2]: HE=0.07 (n=109)  [2-4]: HE=0.24 (n=65)  [4-9]: HE=0.31 (n=63)  [9-49]: HE=0.18 (n=63)
  corr(rel_cost, ·): degree=-0.11  intra_degree=-0.02  community_len=+0.09  embeddedness=+0.49

## vote-louvain-seed_7 | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.693  HE=0.188  mean rel-cost=0.734 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.10 (n=124)  [2-3]: HE=0.31 (n=47)  [3-7]: HE=0.30 (n=63)  [7-45]: HE=0.16 (n=66)
  HE by degree bin:       [1-2]: HE=0.06 (n=109)  [2-4]: HE=0.27 (n=65)  [4-9]: HE=0.33 (n=63)  [9-49]: HE=0.19 (n=63)
  corr(rel_cost, ·): degree=-0.43  intra_degree=-0.35  community_len=-0.08  embeddedness=+0.52

## vote-louvain-seed_7 | vote/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.767  HE=0.335  mean rel-cost=0.563 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.20 (n=129)  [2-3]: HE=0.36 (n=41)  [3-7]: HE=0.52 (n=62)  [7-38]: HE=0.41 (n=68)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.37 (n=65)  [4-9]: HE=0.52 (n=63)  [9-49]: HE=0.47 (n=63)
  corr(rel_cost, ·): degree=-0.56  intra_degree=-0.51  community_len=+0.15  embeddedness=+0.49

## vote-louvain-seed_7 | vote/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.810  budget=6
  feasible   (intra≤6): SR=0.961  (n=76)
  infeasible (intra>6): SR=0.333  (n=24)
  SR by intra-degree bin: [1-2]: 0.98 (n=52)  [2-6]: 0.92 (n=24)  [6-45]: 0.33 (n=24)
  corr(goal, ·): degree=-0.61  intra_degree=-0.61  community_len=-0.03  embeddedness=+0.10

## vote-louvain-seed_7 | vote/walktrap τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.343  mean rel-cost=0.704 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.21 (n=175)  [3-6]: HE=0.61 (n=52)  [6-44]: HE=0.48 (n=73)
  HE by degree bin:       [1-2]: HE=0.07 (n=109)  [2-4]: HE=0.37 (n=65)  [4-9]: HE=0.61 (n=63)  [9-49]: HE=0.51 (n=63)
  corr(rel_cost, ·): degree=-0.23  intra_degree=-0.11  community_len=-0.20  embeddedness=+0.46

## vote-louvain-seed_7 | words/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.810  HE=0.536  mean rel-cost=0.339 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.49 (n=121)  [2-3]: HE=0.59 (n=74)  [3-4]: HE=0.67 (n=38)  [4-12]: HE=0.48 (n=67)
  HE by degree bin:       [1-3]: HE=0.32 (n=83)  [3-6]: HE=0.61 (n=82)  [6-10]: HE=0.66 (n=68)  [10-49]: HE=0.59 (n=67)
  corr(rel_cost, ·): degree=-0.53  intra_degree=-0.44  community_len=+0.09  embeddedness=+0.75

## vote-louvain-seed_7_gated | vote/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.730  HE=0.172  mean rel-cost=0.774 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.17 (n=171)  [3-6]: HE=0.25 (n=56)  [6-41]: HE=0.12 (n=73)
  HE by degree bin:       [1-2]: HE=0.08 (n=109)  [2-4]: HE=0.26 (n=65)  [4-9]: HE=0.26 (n=63)  [9-49]: HE=0.14 (n=63)
  corr(rel_cost, ·): degree=-0.36  intra_degree=-0.27  community_len=-0.01  embeddedness=+0.44

## vote-louvain-seed_7_gated | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.693  budget=6
  feasible   (intra≤6): SR=0.852  (n=223)
  infeasible (intra>6): SR=0.234  (n=77)
  SR by intra-degree bin: [1-3]: 0.90 (n=168)  [3-7]: 0.64 (n=66)  [7-44]: 0.21 (n=66)
  corr(goal, ·): degree=-0.56  intra_degree=-0.57  community_len=-0.11  embeddedness=+0.04

## vote-louvain-seed_7_gated | vote/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.760  HE=0.181  mean rel-cost=0.827 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-3]: HE=0.16 (n=167)  [3-7]: HE=0.27 (n=69)  [7-42]: HE=0.14 (n=64)
  HE by degree bin:       [1-2]: HE=0.10 (n=109)  [2-4]: HE=0.23 (n=65)  [4-9]: HE=0.28 (n=63)  [9-49]: HE=0.16 (n=63)
  corr(rel_cost, ·): degree=+0.06  intra_degree=+0.13  community_len=+0.00  embeddedness=+0.37

## vote-louvain-seed_7_gated | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.750  HE=0.204  mean rel-cost=0.730 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.18 (n=175)  [3-6]: HE=0.35 (n=50)  [6-44]: HE=0.16 (n=75)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.24 (n=65)  [4-9]: HE=0.38 (n=63)  [9-49]: HE=0.16 (n=63)
  corr(rel_cost, ·): degree=-0.47  intra_degree=-0.37  community_len=-0.04  embeddedness=+0.57

## vote-louvain-seed_7_gated | vote/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.747  HE=0.288  mean rel-cost=0.616 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.25 (n=171)  [3-6]: HE=0.44 (n=57)  [6-43]: HE=0.26 (n=72)
  HE by degree bin:       [1-2]: HE=0.14 (n=109)  [2-4]: HE=0.39 (n=65)  [4-9]: HE=0.42 (n=63)  [9-49]: HE=0.29 (n=63)
  corr(rel_cost, ·): degree=-0.56  intra_degree=-0.49  community_len=+0.02  embeddedness=+0.54

## vote-louvain-seed_7_gated | vote/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.650  budget=6
  feasible   (intra≤6): SR=0.779  (n=77)
  infeasible (intra>6): SR=0.217  (n=23)
  SR by intra-degree bin: [1-3]: 0.77 (n=65)  [3-6]: 0.83 (n=12)  [6-41]: 0.22 (n=23)
  corr(goal, ·): degree=-0.34  intra_degree=-0.43  community_len=-0.14  embeddedness=-0.21

## vote-louvain-seed_7_itdual | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.657  budget=6
  feasible   (intra≤6): SR=0.781  (n=219)
  infeasible (intra>6): SR=0.321  (n=81)
  SR by intra-degree bin: [1-3]: 0.81 (n=169)  [3-7]: 0.62 (n=63)  [7-45]: 0.31 (n=68)
  corr(goal, ·): degree=-0.47  intra_degree=-0.47  community_len=+0.10  embeddedness=-0.00

## vote-louvain-seed_7_itdual | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.653  HE=0.197  mean rel-cost=0.880 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.19 (n=162)  [3-7]: HE=0.27 (n=72)  [7-46]: HE=0.14 (n=66)
  HE by degree bin:       [1-2]: HE=0.12 (n=109)  [2-4]: HE=0.27 (n=65)  [4-9]: HE=0.29 (n=63)  [9-49]: HE=0.16 (n=63)
  corr(rel_cost, ·): degree=-0.23  intra_degree=-0.19  community_len=-0.40  embeddedness=+0.28

## vote-louvain-seed_7_itsingle | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.640  budget=6
  feasible   (intra≤6): SR=0.780  (n=223)
  infeasible (intra>6): SR=0.234  (n=77)
  SR by intra-degree bin: [1-2]: 0.90 (n=126)  [2-3]: 0.54 (n=41)  [3-7]: 0.62 (n=69)  [7-44]: 0.20 (n=64)
  corr(goal, ·): degree=-0.43  intra_degree=-0.44  community_len=-0.11  embeddedness=+0.02

## vote-louvain-seed_7_itsingle | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.783  HE=0.250  mean rel-cost=0.683 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.19 (n=167)  [3-6]: HE=0.42 (n=60)  [6-41]: HE=0.25 (n=73)
  HE by degree bin:       [1-2]: HE=0.10 (n=109)  [2-4]: HE=0.32 (n=65)  [4-9]: HE=0.40 (n=63)  [9-49]: HE=0.28 (n=63)
  corr(rel_cost, ·): degree=-0.33  intra_degree=-0.26  community_len=+0.02  embeddedness=+0.40

## vote-louvain-seed_7_remfirst | vote/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.720  HE=0.166  mean rel-cost=0.776 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.16 (n=173)  [3-7]: HE=0.23 (n=59)  [7-44]: HE=0.14 (n=68)
  HE by degree bin:       [1-2]: HE=0.09 (n=109)  [2-4]: HE=0.21 (n=65)  [4-9]: HE=0.28 (n=63)  [9-49]: HE=0.13 (n=63)
  corr(rel_cost, ·): degree=-0.28  intra_degree=-0.21  community_len=-0.00  embeddedness=+0.43

## vote-louvain-seed_7_remfirst | vote/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.667  budget=6
  feasible   (intra≤6): SR=0.815  (n=227)
  infeasible (intra>6): SR=0.205  (n=73)
  SR by intra-degree bin: [1-2]: 0.94 (n=128)  [2-3]: 0.56 (n=39)  [3-6]: 0.72 (n=60)  [6-42]: 0.21 (n=73)
  corr(goal, ·): degree=-0.52  intra_degree=-0.56  community_len=-0.24  embeddedness=-0.03

## vote-louvain-seed_7_remfirst | vote/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.753  HE=0.199  mean rel-cost=0.847 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-3]: HE=0.18 (n=168)  [3-6]: HE=0.35 (n=58)  [6-45]: HE=0.11 (n=74)
  HE by degree bin:       [1-2]: HE=0.11 (n=109)  [2-4]: HE=0.25 (n=65)  [4-9]: HE=0.36 (n=63)  [9-49]: HE=0.15 (n=63)
  corr(rel_cost, ·): degree=-0.02  intra_degree=+0.07  community_len=+0.08  embeddedness=+0.43

## vote-louvain-seed_7_remfirst | vote/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.760  HE=0.190  mean rel-cost=0.753 (over successes)
  HE by intra-degree bin: [1-3]: HE=0.17 (n=167)  [3-6]: HE=0.30 (n=58)  [6-43]: HE=0.14 (n=75)
  HE by degree bin:       [1-2]: HE=0.09 (n=109)  [2-4]: HE=0.26 (n=65)  [4-9]: HE=0.30 (n=63)  [9-49]: HE=0.17 (n=63)
  corr(rel_cost, ·): degree=-0.45  intra_degree=-0.34  community_len=+0.08  embeddedness=+0.66

## vote-louvain-seed_7_remfirst | vote/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.747  HE=0.268  mean rel-cost=0.642 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.08 (n=75)  [2-3]: HE=0.37 (n=97)  [3-7]: HE=0.35 (n=59)  [7-45]: HE=0.25 (n=69)
  HE by degree bin:       [1-2]: HE=0.13 (n=109)  [2-4]: HE=0.34 (n=65)  [4-9]: HE=0.47 (n=63)  [9-49]: HE=0.23 (n=63)
  corr(rel_cost, ·): degree=-0.54  intra_degree=-0.47  community_len=+0.11  embeddedness=+0.47

## vote-louvain-seed_7_remfirst | vote/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.330  budget=6
  feasible   (intra≤6): SR=0.346  (n=78)
  infeasible (intra>6): SR=0.273  (n=22)
  SR by intra-degree bin: [1-2]: 0.33 (n=54)  [2-5]: 0.32 (n=22)  [5-27]: 0.33 (n=24)
  corr(goal, ·): degree=+0.01  intra_degree=-0.02  community_len=-0.44  embeddedness=-0.34

## words-greedy-seed_0 | words/greedy τ=0.3 β=0.5 gc=log [node-hiding]

n=300  SR=0.900  budget=3
  feasible   (intra≤3): SR=0.994  (n=178)
  infeasible (intra>3): SR=0.762  (n=122)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 0.98 (n=65)  [3-5]: 0.85 (n=67)  [5-12]: 0.65 (n=55)
  corr(goal, ·): degree=-0.26  intra_degree=-0.34  community_len=+0.10  embeddedness=+0.09

## words-greedy-seed_0 | words/greedy τ=0.3 β=1.0 gc=log [node-hiding]

n=300  SR=0.953  budget=7
  feasible   (intra≤7): SR=0.971  (n=274)
  infeasible (intra>7): SR=0.769  (n=26)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 0.98 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 0.76 (n=55)
  corr(goal, ·): degree=-0.23  intra_degree=-0.32  community_len=+0.20  embeddedness=+0.06

## words-greedy-seed_0 | words/greedy τ=0.3 β=2.0 gc=log [node-hiding]

n=300  SR=0.997  budget=15
  feasible   (intra≤15): SR=0.997  (n=300)
  infeasible (intra>15): SR=nan  (n=0)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 0.98 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 1.00 (n=55)
  corr(goal, ·): degree=-0.04  intra_degree=+0.01  community_len=+0.12  embeddedness=+0.08

## words-greedy-seed_0 | words/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.602  mean rel-cost=0.398 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.44 (n=113)  [2-3]: HE=0.72 (n=65)  [3-5]: HE=0.68 (n=67)  [5-12]: HE=0.69 (n=55)
  HE by degree bin:       [1-3]: HE=0.30 (n=83)  [3-6]: HE=0.69 (n=82)  [6-10]: HE=0.76 (n=68)  [10-49]: HE=0.71 (n=67)
  corr(rel_cost, ·): degree=-0.46  intra_degree=-0.37  community_len=+0.01  embeddedness=+0.69

## words-greedy-seed_0 | words/greedy τ=0.5 β=0.5 gc=log [node-hiding]

n=300  SR=0.973  budget=3
  feasible   (intra≤3): SR=1.000  (n=178)
  infeasible (intra>3): SR=0.934  (n=122)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 0.97 (n=67)  [5-12]: 0.89 (n=55)
  corr(goal, ·): degree=-0.14  intra_degree=-0.15  community_len=-0.12  embeddedness=+0.02

## words-greedy-seed_0 | words/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=1.000  budget=7
  feasible   (intra≤7): SR=1.000  (n=274)
  infeasible (intra>7): SR=1.000  (n=26)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 1.00 (n=55)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## words-greedy-seed_0 | words/greedy τ=0.5 β=2.0 gc=log [node-hiding]

n=300  SR=1.000  budget=15
  feasible   (intra≤15): SR=1.000  (n=300)
  infeasible (intra>15): SR=nan  (n=0)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 1.00 (n=55)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## words-greedy-seed_0 | words/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.668  mean rel-cost=0.332 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.47 (n=113)  [2-3]: HE=0.75 (n=65)  [3-5]: HE=0.78 (n=67)  [5-12]: HE=0.84 (n=55)
  HE by degree bin:       [1-3]: HE=0.31 (n=83)  [3-6]: HE=0.75 (n=82)  [6-10]: HE=0.84 (n=68)  [10-49]: HE=0.85 (n=67)
  corr(rel_cost, ·): degree=-0.56  intra_degree=-0.51  community_len=+0.12  embeddedness=+0.75

## words-greedy-seed_0 | words/greedy τ=0.8 β=0.5 gc=log [node-hiding]

n=300  SR=1.000  budget=3
  feasible   (intra≤3): SR=1.000  (n=178)
  infeasible (intra>3): SR=1.000  (n=122)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 1.00 (n=55)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## words-greedy-seed_0 | words/greedy τ=0.8 β=1.0 gc=log [node-hiding]

n=300  SR=1.000  budget=7
  feasible   (intra≤7): SR=1.000  (n=274)
  infeasible (intra>7): SR=1.000  (n=26)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 1.00 (n=55)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## words-greedy-seed_0 | words/greedy τ=0.8 β=2.0 gc=log [node-hiding]

n=300  SR=1.000  budget=15
  feasible   (intra≤15): SR=1.000  (n=300)
  infeasible (intra>15): SR=nan  (n=0)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 1.00 (n=55)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## words-greedy-seed_0 | words/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.701  mean rel-cost=0.299 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.49 (n=113)  [2-3]: HE=0.79 (n=65)  [3-5]: HE=0.83 (n=67)  [5-12]: HE=0.88 (n=55)
  HE by degree bin:       [1-3]: HE=0.33 (n=83)  [3-6]: HE=0.80 (n=82)  [6-10]: HE=0.86 (n=68)  [10-49]: HE=0.88 (n=67)
  corr(rel_cost, ·): degree=-0.57  intra_degree=-0.54  community_len=+0.13  embeddedness=+0.72

## words-greedy-seed_1 | words/greedy τ=0.3 β=0.5 gc=log [node-hiding]

n=300  SR=0.877  budget=3
  feasible   (intra≤3): SR=0.966  (n=178)
  infeasible (intra>3): SR=0.746  (n=122)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 0.91 (n=65)  [3-5]: 0.87 (n=67)  [5-12]: 0.60 (n=55)
  corr(goal, ·): degree=-0.49  intra_degree=-0.49  community_len=+0.23  embeddedness=+0.12

## words-greedy-seed_1 | words/greedy τ=0.3 β=1.0 gc=log [node-hiding]

n=300  SR=0.960  budget=7
  feasible   (intra≤7): SR=1.000  (n=274)
  infeasible (intra>7): SR=0.538  (n=26)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 0.78 (n=55)
  corr(goal, ·): degree=-0.60  intra_degree=-0.52  community_len=+0.08  embeddedness=+0.13

## words-greedy-seed_1 | words/greedy τ=0.3 β=2.0 gc=log [node-hiding]

n=300  SR=0.993  budget=15
  feasible   (intra≤15): SR=0.993  (n=300)
  infeasible (intra>15): SR=nan  (n=0)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 0.96 (n=55)
  corr(goal, ·): degree=-0.55  intra_degree=-0.25  community_len=+0.06  embeddedness=+0.12

## words-greedy-seed_1 | words/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.619  mean rel-cost=0.381 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.45 (n=113)  [2-3]: HE=0.74 (n=65)  [3-5]: HE=0.71 (n=67)  [5-12]: HE=0.73 (n=55)
  HE by degree bin:       [1-3]: HE=0.32 (n=83)  [3-6]: HE=0.66 (n=82)  [6-10]: HE=0.80 (n=68)  [10-49]: HE=0.76 (n=67)
  corr(rel_cost, ·): degree=-0.42  intra_degree=-0.35  community_len=-0.06  embeddedness=+0.72

## words-greedy-seed_1 | words/greedy τ=0.5 β=0.5 gc=log [node-hiding]

n=300  SR=0.963  budget=3
  feasible   (intra≤3): SR=1.000  (n=178)
  infeasible (intra>3): SR=0.910  (n=122)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 0.96 (n=67)  [5-12]: 0.85 (n=55)
  corr(goal, ·): degree=-0.23  intra_degree=-0.31  community_len=+0.09  embeddedness=-0.01

## words-greedy-seed_1 | words/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=1.000  budget=7
  feasible   (intra≤7): SR=1.000  (n=274)
  infeasible (intra>7): SR=1.000  (n=26)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 1.00 (n=55)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## words-greedy-seed_1 | words/greedy τ=0.5 β=2.0 gc=log [node-hiding]

n=300  SR=1.000  budget=15
  feasible   (intra≤15): SR=1.000  (n=300)
  infeasible (intra>15): SR=nan  (n=0)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 1.00 (n=55)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## words-greedy-seed_1 | words/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.677  mean rel-cost=0.323 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.48 (n=113)  [2-3]: HE=0.79 (n=65)  [3-5]: HE=0.78 (n=67)  [5-12]: HE=0.83 (n=55)
  HE by degree bin:       [1-3]: HE=0.33 (n=83)  [3-6]: HE=0.75 (n=82)  [6-10]: HE=0.85 (n=68)  [10-49]: HE=0.84 (n=67)
  corr(rel_cost, ·): degree=-0.55  intra_degree=-0.47  community_len=+0.09  embeddedness=+0.76

## words-greedy-seed_1 | words/greedy τ=0.8 β=0.5 gc=log [node-hiding]

n=300  SR=1.000  budget=3
  feasible   (intra≤3): SR=1.000  (n=178)
  infeasible (intra>3): SR=1.000  (n=122)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 1.00 (n=55)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## words-greedy-seed_1 | words/greedy τ=0.8 β=1.0 gc=log [node-hiding]

n=300  SR=1.000  budget=7
  feasible   (intra≤7): SR=1.000  (n=274)
  infeasible (intra>7): SR=1.000  (n=26)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 1.00 (n=55)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## words-greedy-seed_1 | words/greedy τ=0.8 β=2.0 gc=log [node-hiding]

n=300  SR=1.000  budget=15
  feasible   (intra≤15): SR=1.000  (n=300)
  infeasible (intra>15): SR=nan  (n=0)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 1.00 (n=55)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## words-greedy-seed_1 | words/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.689  mean rel-cost=0.311 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.48 (n=113)  [2-3]: HE=0.80 (n=65)  [3-5]: HE=0.79 (n=67)  [5-12]: HE=0.87 (n=55)
  HE by degree bin:       [1-3]: HE=0.33 (n=83)  [3-6]: HE=0.77 (n=82)  [6-10]: HE=0.85 (n=68)  [10-49]: HE=0.87 (n=67)
  corr(rel_cost, ·): degree=-0.57  intra_degree=-0.52  community_len=+0.09  embeddedness=+0.74

## words-greedy-seed_2 | words/greedy τ=0.3 β=0.5 gc=log [node-hiding]

n=300  SR=0.697  budget=3
  feasible   (intra≤3): SR=0.792  (n=178)
  infeasible (intra>3): SR=0.557  (n=122)
  SR by intra-degree bin: [1-2]: 0.79 (n=113)  [2-3]: 0.80 (n=65)  [3-5]: 0.79 (n=67)  [5-12]: 0.27 (n=55)
  corr(goal, ·): degree=-0.28  intra_degree=-0.37  community_len=-0.18  embeddedness=-0.19

## words-greedy-seed_2 | words/greedy τ=0.3 β=1.0 gc=log [node-hiding]

n=300  SR=0.857  budget=7
  feasible   (intra≤7): SR=0.901  (n=274)
  infeasible (intra>7): SR=0.385  (n=26)
  SR by intra-degree bin: [1-2]: 0.86 (n=113)  [2-3]: 0.92 (n=65)  [3-5]: 0.93 (n=67)  [5-12]: 0.69 (n=55)
  corr(goal, ·): degree=-0.05  intra_degree=-0.18  community_len=-0.04  embeddedness=-0.25

## words-greedy-seed_2 | words/greedy τ=0.3 β=2.0 gc=log [node-hiding]

n=300  SR=0.970  budget=15
  feasible   (intra≤15): SR=0.970  (n=300)
  infeasible (intra>15): SR=nan  (n=0)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 0.84 (n=55)
  corr(goal, ·): degree=-0.19  intra_degree=-0.30  community_len=+0.06  embeddedness=+0.02

## words-greedy-seed_2 | words/greedy τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.973  HE=0.537  mean rel-cost=0.698 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.39 (n=113)  [2-3]: HE=0.58 (n=65)  [3-5]: HE=0.71 (n=67)  [5-12]: HE=0.59 (n=55)
  HE by degree bin:       [1-3]: HE=0.22 (n=83)  [3-6]: HE=0.57 (n=82)  [6-10]: HE=0.79 (n=68)  [10-49]: HE=0.63 (n=67)
  corr(rel_cost, ·): degree=-0.32  intra_degree=-0.29  community_len=+0.11  embeddedness=+0.55

## words-greedy-seed_2 | words/greedy τ=0.5 β=0.5 gc=log [node-hiding]

n=300  SR=0.810  budget=3
  feasible   (intra≤3): SR=0.899  (n=178)
  infeasible (intra>3): SR=0.680  (n=122)
  SR by intra-degree bin: [1-2]: 0.89 (n=113)  [2-3]: 0.91 (n=65)  [3-5]: 0.84 (n=67)  [5-12]: 0.49 (n=55)
  corr(goal, ·): degree=-0.21  intra_degree=-0.36  community_len=-0.17  embeddedness=-0.13

## words-greedy-seed_2 | words/greedy τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.957  budget=7
  feasible   (intra≤7): SR=1.000  (n=274)
  infeasible (intra>7): SR=0.500  (n=26)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 0.76 (n=55)
  corr(goal, ·): degree=-0.29  intra_degree=-0.43  community_len=+0.01  embeddedness=+0.01

## words-greedy-seed_2 | words/greedy τ=0.5 β=2.0 gc=log [node-hiding]

n=300  SR=0.990  budget=15
  feasible   (intra≤15): SR=0.990  (n=300)
  infeasible (intra>15): SR=nan  (n=0)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 0.95 (n=55)
  corr(goal, ·): degree=-0.07  intra_degree=-0.14  community_len=-0.09  embeddedness=-0.00

## words-greedy-seed_2 | words/greedy τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.586  mean rel-cost=0.558 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.43 (n=113)  [2-3]: HE=0.65 (n=65)  [3-5]: HE=0.74 (n=67)  [5-12]: HE=0.65 (n=55)
  HE by degree bin:       [1-3]: HE=0.22 (n=83)  [3-6]: HE=0.67 (n=82)  [6-10]: HE=0.83 (n=68)  [10-49]: HE=0.68 (n=67)
  corr(rel_cost, ·): degree=-0.37  intra_degree=-0.32  community_len=+0.14  embeddedness=+0.66

## words-greedy-seed_2 | words/greedy τ=0.8 β=0.5 gc=log [node-hiding]

n=300  SR=0.923  budget=3
  feasible   (intra≤3): SR=1.000  (n=178)
  infeasible (intra>3): SR=0.811  (n=122)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 0.88 (n=67)  [5-12]: 0.73 (n=55)
  corr(goal, ·): degree=-0.36  intra_degree=-0.45  community_len=-0.09  embeddedness=+0.05

## words-greedy-seed_2 | words/greedy τ=0.8 β=1.0 gc=log [node-hiding]

n=300  SR=0.993  budget=7
  feasible   (intra≤7): SR=1.000  (n=274)
  infeasible (intra>7): SR=0.923  (n=26)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 0.96 (n=55)
  corr(goal, ·): degree=-0.27  intra_degree=-0.25  community_len=-0.03  embeddedness=+0.06

## words-greedy-seed_2 | words/greedy τ=0.8 β=2.0 gc=log [node-hiding]

n=300  SR=1.000  budget=15
  feasible   (intra≤15): SR=1.000  (n=300)
  infeasible (intra>15): SR=nan  (n=0)
  SR by intra-degree bin: [1-2]: 1.00 (n=113)  [2-3]: 1.00 (n=65)  [3-5]: 1.00 (n=67)  [5-12]: 1.00 (n=55)
  corr(goal, ·): degree=+nan  intra_degree=+nan  community_len=+nan  embeddedness=+nan

## words-greedy-seed_2 | words/greedy τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=1.000  HE=0.663  mean rel-cost=0.372 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.48 (n=113)  [2-3]: HE=0.74 (n=65)  [3-5]: HE=0.78 (n=67)  [5-12]: HE=0.80 (n=55)
  HE by degree bin:       [1-3]: HE=0.29 (n=83)  [3-6]: HE=0.77 (n=82)  [6-10]: HE=0.86 (n=68)  [10-49]: HE=0.80 (n=67)
  corr(rel_cost, ·): degree=-0.43  intra_degree=-0.37  community_len=+0.13  embeddedness=+0.71

## words-louvain-seed_0 | words/louvain τ=0.3 β=None gc=1 [node-hiding]

n=300  coverage=0.670  HE=0.374  mean rel-cost=0.445 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.32 (n=104)  [2-3]: HE=0.51 (n=64)  [3-4]: HE=0.40 (n=59)  [4-15]: HE=0.31 (n=73)
  HE by degree bin:       [1-3]: HE=0.24 (n=83)  [3-6]: HE=0.40 (n=82)  [6-10]: HE=0.54 (n=68)  [10-49]: HE=0.33 (n=67)
  corr(rel_cost, ·): degree=-0.49  intra_degree=-0.35  community_len=+0.06  embeddedness=+0.73

## words-louvain-seed_0 | words/louvain τ=0.5 β=1.0 gc=log [node-hiding]

n=300  SR=0.843  budget=7
  feasible   (intra≤7): SR=0.854  (n=281)
  infeasible (intra>7): SR=0.684  (n=19)
  SR by intra-degree bin: [1-2]: 0.92 (n=104)  [2-3]: 0.80 (n=61)  [3-5]: 0.82 (n=89)  [5-18]: 0.76 (n=46)
  corr(goal, ·): degree=-0.13  intra_degree=-0.15  community_len=-0.02  embeddedness=+0.02

## words-louvain-seed_0 | words/louvain τ=0.5 β=None gc=log [node-hiding]

n=300  coverage=0.797  HE=0.479  mean rel-cost=0.412 (over successes)
   [!] goal_check=log: a success at step k is only NOTICED at the next scheduled check, so `steps` is an UPPER bound and HE here is DEFLATED. Absolute HE comes from experiments/cost_to_hide.py (per-step).
  HE by intra-degree bin: [1-2]: HE=0.40 (n=108)  [2-3]: HE=0.50 (n=59)  [3-4]: HE=0.46 (n=65)  [4-13]: HE=0.61 (n=68)
  HE by degree bin:       [1-3]: HE=0.27 (n=83)  [3-6]: HE=0.56 (n=82)  [6-10]: HE=0.44 (n=68)  [10-49]: HE=0.68 (n=67)
  corr(rel_cost, ·): degree=-0.39  intra_degree=-0.37  community_len=-0.15  embeddedness=+0.57

## words-louvain-seed_0 | words/louvain τ=0.5 β=None gc=1 [node-hiding]

n=300  coverage=0.783  HE=0.508  mean rel-cost=0.352 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.42 (n=115)  [2-3]: HE=0.54 (n=52)  [3-4]: HE=0.55 (n=70)  [4-18]: HE=0.59 (n=63)
  HE by degree bin:       [1-3]: HE=0.31 (n=83)  [3-6]: HE=0.60 (n=82)  [6-10]: HE=0.55 (n=68)  [10-49]: HE=0.60 (n=67)
  corr(rel_cost, ·): degree=-0.53  intra_degree=-0.47  community_len=-0.09  embeddedness=+0.75

## words-louvain-seed_0 | words/louvain τ=0.8 β=None gc=1 [node-hiding]

n=300  coverage=0.987  HE=0.719  mean rel-cost=0.271 (over successes)
  HE by intra-degree bin: [1-2]: HE=0.50 (n=110)  [2-3]: HE=0.81 (n=69)  [3-4]: HE=0.82 (n=49)  [4-16]: HE=0.90 (n=72)
  HE by degree bin:       [1-3]: HE=0.38 (n=83)  [3-6]: HE=0.79 (n=82)  [6-10]: HE=0.86 (n=68)  [10-49]: HE=0.91 (n=67)
  corr(rel_cost, ·): degree=-0.59  intra_degree=-0.60  community_len=+0.21  embeddedness=+0.68

## words-louvain-seed_0 | words/louvain τ=0.5 β=1.0 gc=final [side-effects]

n=100  SR=0.950  budget=7
  feasible   (intra≤7): SR=0.966  (n=89)
  infeasible (intra>7): SR=0.818  (n=11)
  SR by intra-degree bin: [1-2]: 0.94 (n=33)  [2-3]: 1.00 (n=28)  [3-5]: 1.00 (n=20)  [5-20]: 0.84 (n=19)
  corr(goal, ·): degree=-0.47  intra_degree=-0.43  community_len=+0.02  embeddedness=+0.09

