"""
Numbers a table generator just wrote, saved for the figure that shows them.

A figure must not disagree with its table (cap6_figures.py states the same rule),
so the generators dump what they computed here and `cap5_plots.py` reads it back
instead of recomputing anything.

    outputs/analysis/plotdata/{name}.json
"""

import json
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent / "outputs" / "analysis" / "plotdata"


def dump(name, obj):
    DIR.mkdir(parents=True, exist_ok=True)
    (DIR / f"{name}.json").write_text(json.dumps(obj, indent=1, default=float))


def load(name):
    f = DIR / f"{name}.json"
    return json.loads(f.read_text()) if f.exists() else None
