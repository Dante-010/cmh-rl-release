# External baselines

`extsrc/` is the patched runtime used by `experiments/external.py`.
Upstream source snapshots and training logs are archived outside the checkout;
they are not runtime dependencies. The required DRL checkpoint remains in
`extsrc/methods/drl_agent/models/` and is included in releases.

The pre-cleanup source and optional DGCluster checkpoints are in
`../cleanup-archive-2026-11-17/before-cleanup.tar.gz` (relative to the repository
root), with original paths and SHA-256 hashes in its adjacent `manifest.json`.
Source revision before cleanup: `64e6c22` in this repository. This archive also
preserves the upstream snapshots verbatim; do not substitute fresh upstream
HEADs for reproducibility. The vendored package documents loading/budget fixes
in `experiments/external.py`; optional detectors requiring unvendored dependencies
remain unsupported by that runner.

Required checkpoint SHA-256: `a3c32d009aeafff94c414defd7f3a3dfee6b968a742eceef268cf95fb5168e6c`.
