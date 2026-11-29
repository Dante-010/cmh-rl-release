"""∇-CMH on amz/Louvain (plan X8). ∇-CMH ships no hyperparameters for amz or for Louvain,
so this borrows the closest published cell: cond-mat (largest graph they tuned), FastGreedy, same tau and beta.
Same protocol and target stream as experiments/external.py."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "experiments"))
import external as X
from extsrc.methods.nabla_cmh import config as C
X.DATASET_TO_EXT["amz"] = "COND_MAT"   # enum only used for names; graph comes from graph_path
for ds in ("cond-mat",):
    C.HYPERPARAMETERS[ds]["training_louvain"] = C.HYPERPARAMETERS[ds]["training_greedy"]
X._nabla_has_hyperparams = lambda d, t, b: True

# The vendored env computes exact betweenness on the full graph at construction (used by nabla-CMH's
# centrality score). On amz this takes hours, so compute it once and cache it; values are unchanged.
import igraph as _ig, numpy as _np
_orig_btw = _ig.Graph.betweenness
_CACHE = ROOT / "logs" / "q1118" / "amz_betweenness.npy"
def _cached_btw(self, *a, **k):
    if a or k or self.vcount() < 300000:
        return _orig_btw(self, *a, **k)
    if _CACHE.exists():
        return _np.load(_CACHE).tolist()
    b = _orig_btw(self); _np.save(_CACHE, _np.array(b)); return b
_ig.Graph.betweenness = _cached_btw
if __name__ == "__main__":
    sys.argv = [sys.argv[0], "--methods", "nabla-cmh", "--datasets", "amz", "--algs", "louvain", "--betas", "1.0"] + sys.argv[1:]
    X.main()
