# Patched external comparison code

`experiments/external.py` runs DRL-agent, nabla-CMH and its projected variant
against the same processed graph, target nodes and edit budget as our agent.

- `graph_environment/`: upstream environment with canonical GML loading.
- `methods/`: comparison implementations and required DRL checkpoint.
- `baselines/`: upstream heuristic implementations.
- `community_detection/`: supported detector adapters; optional extra algorithms
  needing unvendored dependencies are not included.
- `utils/`: dataset/detector enums and result helpers.

Budget and loading corrections are documented in `experiments/external.py`.
Upstream snapshots and optional model provenance are described in
`external_agents/README.md` (paths relative to the repository root).
