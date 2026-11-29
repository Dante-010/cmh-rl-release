# Minimal-Feature, Community-Free & Feature-Less Agent Study

Evaluating how few node features are needed, whether removing community-derived features (`drop58`)
or reducing to 1–2 purely topological features (`[deg, is_target]` or `[deg]` alone) improves
**zero-shot transfer across non-modularity detectors** (`walktrap`, `infomap`, `label_propagation`).

## Dataset: `polb` (trained on `greedy`, evaluated zero-shot across 5 detectors)

| Feature Set | `greedy` HE (HE_k) | `louvain` HE (HE_k) | `walktrap` HE (HE_k) | `infomap` HE (HE_k) | `label_prop` HE (HE_k) | **5-Alg Mean HE** ↑ | **5-Alg Mean HE_k** ↑ | ADD % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 8-feat (Full) | 0.584 (0.523) | 0.470 (0.391) | 0.409 (0.334) | 0.410 (0.326) | 0.183 (0.148) | **0.411** | **0.345** | 32% |
| 6-feat (No-Comm `drop58`) | 0.522 (0.443) | 0.434 (0.345) | 0.381 (0.286) | 0.386 (0.282) | 0.187 (0.126) | **0.382** | **0.296** | 51% |
| 2-feat (`[deg, is_target]`) | 0.303 (0.207) | 0.361 (0.240) | 0.267 (0.173) | 0.330 (0.223) | 0.148 (0.093) | **0.282** | **0.187** | 54% |
| 1-feat (`[deg]` only) | 0.476 (0.463) | 0.323 (0.316) | 0.173 (0.170) | 0.235 (0.227) | 0.130 (0.119) | **0.267** | **0.259** | 7% |
| 1-feat (`[is_target]` only) | 0.168 (0.068) | 0.206 (0.083) | 0.155 (0.055) | 0.187 (0.069) | 0.162 (0.080) | **0.176** | **0.071** | 99% |
| 0-feat (Feature-less) | 0.334 (0.301) | 0.401 (0.378) | 0.282 (0.264) | 0.315 (0.290) | 0.165 (0.145) | **0.300** | **0.275** | 16% |

## Dataset: `football` (trained on `greedy`, evaluated zero-shot across 5 detectors)

| Feature Set | `greedy` HE (HE_k) | `louvain` HE (HE_k) | `walktrap` HE (HE_k) | `infomap` HE (HE_k) | `label_prop` HE (HE_k) | **5-Alg Mean HE** ↑ | **5-Alg Mean HE_k** ↑ | ADD % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 8-feat (Full) | 0.682 (0.577) | 0.187 (0.084) | 0.270 (0.156) | 0.172 (0.062) | 0.307 (0.211) | **0.324** | **0.218** | 39% |
| 6-feat (No-Comm `drop58`) | 0.651 (0.546) | 0.244 (0.103) | 0.276 (0.124) | 0.223 (0.071) | 0.328 (0.192) | **0.344** | **0.207** | 51% |
| 2-feat (`[deg, is_target]`) | 0.669 (0.568) | 0.214 (0.112) | 0.232 (0.131) | 0.155 (0.061) | 0.272 (0.181) | **0.308** | **0.211** | 39% |
| 1-feat (`[deg]` only) | 0.591 (0.571) | 0.094 (0.065) | 0.127 (0.105) | 0.085 (0.054) | 0.269 (0.239) | **0.233** | **0.207** | 15% |
| 1-feat (`[is_target]` only) | 0.506 (0.279) | 0.403 (0.095) | 0.387 (0.073) | 0.411 (0.090) | 0.467 (0.166) | **0.435** | **0.140** | 99% |
| 0-feat (Feature-less) | 0.331 (0.321) | 0.072 (0.067) | 0.040 (0.035) | 0.038 (0.037) | 0.176 (0.169) | **0.131** | **0.126** | 9% |

