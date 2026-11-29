# Budget report

Every number derives from per-node c(u) measured ONCE per node under an unbounded budget: the SR at any β is a property of that distribution, not a separate experiment.

## vote / greedy  (8 seeds)

| method | HE | coverage | mean c(u) | SR(β=0.5) | SR(β=1) | SR(β=2) |
|---|---|---|---|---|---|---|
| Agent | 0.372 | 0.966 | 2.97 | 0.773 *(0.523)* | 0.885 *(0.773)* | 0.965 *(0.885)* |
| Random | 0.238 | 0.880 | 4.40 | 0.613 *(0.303)* | 0.743 *(0.613)* | 0.838 *(0.743)* |
| Trivial | 0.296 | 0.990 | 3.60 | 0.725 *(0.503)* | 0.845 *(0.725)* | 0.940 *(0.845)* |

*Italic* = the original halved `E/N` budget convention.

