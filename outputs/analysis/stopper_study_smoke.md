# Stopper study

## base|known
| split | oracle_first | hindsight | degcap_0.5 | degcap_tuned | thr_logreg | thr_hgb | lsm_hgb | hazard |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| cell:polb/greedy | 0.529* | 0.529* | 0.321 | 0.350* | 0.373* | 0.350 | 0.367* | 0.390* |
| cell:polb/label_propagation | 0.092* | 0.116* | 0.060 | 0.060 | 0.047 | 0.053 | 0.070* | 0.060 |
| cell:polb/louvain | 0.341* | 0.420* | 0.288 | 0.301 | 0.318* | 0.284 | 0.291 | 0.285 |
| cell:polb/walktrap | 0.349* | 0.349* | 0.210 | 0.213 | 0.218 | 0.210 | 0.208 | 0.203 |
| pooled | 0.328* | 0.353* | 0.220 | 0.221 | 0.218 | 0.203* | 0.220 | 0.215 |

## base|proxy
| split | oracle_first | hindsight | degcap_0.5 | degcap_tuned | thr_logreg | thr_hgb | lsm_hgb | hazard |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| cell:polb/greedy | 0.510* | 0.510* | 0.311 | 0.333* | 0.348 | 0.294 | 0.326 | 0.356* |
| cell:polb/label_propagation | 0.070* | 0.100* | 0.046 | 0.049 | 0.043 | 0.048 | 0.057 | 0.045 |
| cell:polb/louvain | 0.224* | 0.275* | 0.188 | 0.197 | 0.162* | 0.143* | 0.161* | 0.180 |
| cell:polb/walktrap | 0.326* | 0.326* | 0.204 | 0.236* | 0.211 | 0.190 | 0.190 | 0.172 |
| pooled | 0.283* | 0.303* | 0.187 | 0.187 | 0.181 | 0.174 | 0.173 | 0.178 |

## all|known
| split | oracle_first | hindsight | degcap_0.5 | degcap_tuned | thr_logreg | thr_hgb | lsm_hgb | hazard |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| cell:polb/greedy | 0.529* | 0.529* | 0.321 | 0.350* | 0.366* | 0.381* | 0.391* | 0.383* |
| cell:polb/label_propagation | 0.092* | 0.116* | 0.060 | 0.060 | 0.042 | 0.054 | 0.064 | 0.065 |
| cell:polb/louvain | 0.341* | 0.420* | 0.288 | 0.301 | 0.321* | 0.310 | 0.307 | 0.305 |
| cell:polb/walktrap | 0.349* | 0.349* | 0.210 | 0.213 | 0.220 | 0.223 | 0.231 | 0.208 |
| pooled | 0.328* | 0.353* | 0.220 | 0.221 | 0.209 | 0.213 | 0.223 | 0.219 |

## all|proxy
| split | oracle_first | hindsight | degcap_0.5 | degcap_tuned | thr_logreg | thr_hgb | lsm_hgb | hazard |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| cell:polb/greedy | 0.510* | 0.510* | 0.311 | 0.333* | 0.346 | 0.373* | 0.355* | 0.363* |
| cell:polb/label_propagation | 0.070* | 0.100* | 0.046 | 0.049 | 0.036 | 0.043 | 0.050 | 0.046 |
| cell:polb/louvain | 0.224* | 0.275* | 0.188 | 0.197 | 0.180 | 0.169 | 0.164* | 0.186 |
| cell:polb/walktrap | 0.326* | 0.326* | 0.204 | 0.236* | 0.215 | 0.190 | 0.200 | 0.198 |
| pooled | 0.283* | 0.303* | 0.187 | 0.187 | 0.170* | 0.183 | 0.178 | 0.188 |
