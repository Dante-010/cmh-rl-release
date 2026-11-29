"""Compatibility name for the production horizon-normalized reward.

The sensitivity experiment introduced this class before the normalized reward
became the production V3 reward. Keep the import path so existing experiment
commands and result metadata remain reproducible.

This variant keeps the same goal and termination semantics, but spreads a total
failure penalty of -1 uniformly over the current node's finite horizon H(u):

    unsuccessful step: -1 / H(u)
    successful step:   +1

A full-horizon failure therefore returns exactly -1.  A success in k edits
returns 1 - (k - 1) / H(u), which is always positive.  Consequently every
success ranks above every failure, and shorter successes still rank above
longer ones.  Because H(u) is normally 2*deg(u), the edit penalty is also
approximately degree-normalized, making it closer to Hiding Efficiency than a
fixed raw-edit cost.

``CrispHidingProblemV3`` now implements this reward directly.
"""

from src.problems.crisp_hiding_v3 import CrispHidingProblemV3


class HorizonNormalizedHidingProblem(CrispHidingProblemV3):
    """Backward-compatible alias subclass; behavior is inherited unchanged."""
