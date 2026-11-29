"""
English versions of the thesis figures, for the paper (paper task X2).

The thesis figures are Spanish by rule, with their labels written inline in each generator.
Rather than thread a language flag through every string, this module translates a finished
matplotlib figure at save time:

    CMH_LANG=en python analysis/figures/cap67_plots.py --only garantia
        → latex/figures/en/garantia.pdf      (latex/figures/garantia.pdf is not touched)

`maybe_english(fig, name)` is called by the generators' save functions. With CMH_LANG unset
it does nothing, so the Spanish output is unchanged. With CMH_LANG=en it draws the figure,
freezes every tick label as text (otherwise the next draw would re-run the Spanish
FuncFormatter), translates every text artist through `ES_EN` (exact strings first, then
substrings, longest first), replaces the decimal comma between digits with a point, and returns
the English output path. Strings with Spanish left in them are printed, so the dictionary can
be completed; add entries here, never in the generators.
"""

import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EN_DIR = ROOT / "latex" / "figures" / "en"

ES_EN = {
    # policies and methods
    "agente": "agent", "Agente": "Agent", "trivial": "trivial", "Trivial": "Trivial",
    "aleatoria": "random", "Aleatoria": "Random", "aleatoria restringida": "restricted random",
    "DRL original": "original DRL", r"$\nabla$-proy.": r"$\nabla$-proj.",
    "política general": "generalist", "especialista": "specialist",
    "especialista entrenado en el grafo": "specialist trained on the graph",
    # garantia
    "% de nodos sin garantía": "% of nodes without guarantee",
    "(a) Cuántos": "(a) How many", "(b) Quiénes": "(b) Which ones",
    "(c) ¿Se ocultan igual?": "(c) Hidden anyway?",
    "Grado medio ($\\beta = 1$)": "Mean degree ($\\beta = 1$)",
    "con garantía": "with guarantee", "sin garantía": "without guarantee",
    "SR sobre los nodos sin garantía": "SR on nodes without guarantee",
    # cotas
    "HE (presupuesto no acotado, nodos de validación)": "HE (unbounded budget, validation nodes)",
    "Dónde queda el agente entre las baselines y las cotas del óptimo":
        "Where the agent sits between the baselines and the bounds on the optimum",
    "óptimo: entre el nivel alcanzable y la cota estructural":
        "optimum: between the achievable level and the structural bound",
    '(a) SR con presupuesto, $\\beta = 1$': '(a) SR with budget, $\\beta = 1$',
    '(b) HE con presupuesto no acotado': '(b) HE, unbounded budget',
    '(c) NMI con presupuesto, $\\beta = 1$': '(c) NMI with budget, $\\beta = 1$',
    'Correlación con el costo relativo $\\hat c(u)$, una por celda (409 celdas)': 'Correlation with the relative cost $\\hat c(u)$, one per cell (409 cells)',
    'Diferencia de HE con la configuración final\n(negativa: la variante rinde peor)': 'HE difference to the final configuration\n(negative: the variant is worse)',
    'dos cabezas con selector': 'two heads with a selector',
    'eficiencia de ocultamiento (HE)': 'hiding efficiency (HE)',
    'entrenadas en el grafo': 'trained on the graph',
    'Fracción de sus vínculos con la propia comunidad que conserva el usuario': "Fraction of the user's ties to their own community that remain",
    'GAT en lugar de GATv2': 'GAT instead of GATv2',
    'GCN en lugar de GATv2': 'GCN instead of GATv2',
    'La baseline más exigente es la trivial, en 20 de 21 celdas': 'The trivial is the strongest baseline in 20 of 21 cells',
    'Modificaciones medias hasta ocultar (escala logarítmica)': 'Mean edits to hide (log scale)',
    'presupuesto por nodo, $b$ (fracción de $\\deg(u)$)': 'per-node budget, $b$ (fraction of $\\deg(u)$)',
    'sin la 1: es el objetivo': 'without 1: is the target',
    'sin la 2: vecino inicial': 'without 2: original neighbour',
    'sin la 3: en la comunidad objetivo': 'without 3: in the target community',
    'sin la 4: percentil de grado': 'without 4: degree percentile',
    'sin la 5: vecino actual': 'without 5: current neighbour',
    'sin la 6: vecinos comunes': 'without 6: common neighbours',
    'sin la 7: Jaccard': 'without 7: Jaccard',
    'sin la 8: densidad externa': 'without 8: external density',
    'sin las 2 y 5 juntas': 'without 2 and 5 together',
    'sin las 6 y 7 juntas': 'without 6 and 7 together',
    'Sin una característica': 'Without one feature',
    'tamaño de comunidad': 'community size',
    'Tasa de éxito (SR), FastGreedy, $\\tau = 0{,}5$': 'Success rate (SR), FastGreedy, $\\tau = 0.5$',
    'una semilla': 'one seed',
    'única excepción': 'only exception',
    'Arquitectura y orden': 'Architecture and action order',
    'Codificador, polblogs (2048 ep.)': 'Encoder, polblogs (2048 ep.)',
    'Codificador, vote (8000 ep.)': 'Encoder, vote (8000 ep.)',
    'diferencia significativa': 'significant difference',
    'eliminar primero': 'remove first',
    'grado': 'degree',
    'grado intra-comunitario': 'intra-community degree',
    'media, no significativa': 'mean, not significant',
    'media, peor (significativa)': 'mean, worse (significant)',
    'nodos ocultos, $H(b)$': 'nodes hidden, $H(b)$',
    'no significativa': 'not significant',
    'signo\nconsistente': 'consistent\nsign',
    'transferidas': 'transferred',
    'trivial (cortar intra)': 'trivial (cut intra)',
}

# Spanish-looking leftovers worth reporting (accents, ñ, frequent function words).
_SPANISH = re.compile(r"[áéíóúñ¿¡]|\b(de|del|la|las|los|el|que|sin|con|por|para|una|un)\b")
_DEC_COMMA = re.compile(r"(?<=\d),(?=\d)")


def _translate(s: str) -> str:
    """Exact strings only: word-by-word substitution produced Spanglish."""
    if not s:
        return s
    out = ES_EN.get(s, s)
    out = re.sub(r"(\d+) modif\.$", r"\1 edits", out)          # "kar, 2 modif."
    return _DEC_COMMA.sub(".", out).replace("{,}", ".")


def maybe_english(fig, name: str):
    """None when CMH_LANG is not 'en'; otherwise translate `fig` and return the output path."""
    if os.environ.get("CMH_LANG", "").lower() != "en":
        return None
    fig.canvas.draw()
    for ax in fig.get_axes():
        xlim, ylim = ax.get_xlim(), ax.get_ylim()   # set_ticks would widen them otherwise
        for axis, setter in ((ax.xaxis, ax.set_xticklabels), (ax.yaxis, ax.set_yticklabels)):
            ticks = axis.get_majorticklocs()
            labels = [t.get_text() for t in axis.get_majorticklabels()]
            if len(ticks) == len(labels) and any(labels):
                axis.set_ticks(ticks)
                setter([_translate(l) for l in labels])
        ax.set_xlim(xlim); ax.set_ylim(ylim)
    left = set()
    for t in fig.findobj(match=lambda a: hasattr(a, "get_text") and hasattr(a, "set_text")):
        s = t.get_text()
        if s:
            new = _translate(s)
            t.set_text(new)
            if _SPANISH.search(new):
                left.add(s)
            if os.environ.get("CMH_LANG_DUMP") and s not in ES_EN:
                with open(os.environ["CMH_LANG_DUMP"], "a") as fh:
                    fh.write(repr(s) + "\n")
    for s in sorted(left):
        print(f"  [figlang] {name}: untranslated: {s!r}")
    EN_DIR.mkdir(parents=True, exist_ok=True)
    return EN_DIR / f"{name}.pdf"
