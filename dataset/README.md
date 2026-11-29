# Graph inputs

- `data/*.gml`: canonical processed graphs used by training and evaluation.
- `data/external_labels/`: cached graphs in the published methods' node labelling.
- `raw/{kar,words,vote,pow,fb-75}.txt`: original-label edge lists required by
  `experiments/published_replay.py`. Keep these even when a GML graph exists.
- Other `raw/*.gz`: compressed original TXT/MTX inputs retained for provenance;
  decompress to a temporary path before passing them to the graph loader.
- `generated_lfr/`: optional generated benchmark inputs (ignored by Git).

`data/lfr-n500.gml` aliases `lfr-mu0.3.gml`: these were byte-identical inputs
under two experiment names. Both names still work.

`experiments/fetch_datasets.py --list` lists downloadable canonical datasets.
The fetcher removes loops/directions/multiedges, keeps the largest connected
component and writes contiguous IDs. Do not replace original-label replay
inputs with these processed graphs: the same integer can name a different node.

The full pre-cleanup inputs, paths and SHA-256 hashes are preserved in the
external archive `../cleanup-archive-2026-11-17/` relative to the repository root.
