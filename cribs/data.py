"""The two tables that come with cribs, read once on import (the book does not spell this out).

Both were counted by ``tools/build_data.py`` from twelve public-domain novels: the quadgram
table is what ``make_scores`` gives on them (each quadgram scored as log10 of its share; those
seen only once are left to the floor), and
``WORDS`` holds the 5,000 commonest words, most frequent first.
"""

import gzip
from importlib.resources import files
from math import log10

_DATA = files("cribs") / "data"
COMMON_WORDS = 5000


def _rows(name):
    with gzip.open(str(_DATA / name), "rt", encoding="utf-8") as f:
        return [line.rstrip("\n").split("\t") for line in f]


def _quadgrams():
    header, *rows = _rows("quadgrams.txt.gz")
    total = int(header[1])
    return {g: log10(int(c) / total) for g, c in rows}, log10(0.1 / total)


# The quadgrams of the novels with their scores, and the floor for one never seen.
QUADGRAMS, FLOOR = _quadgrams()
# The 5,000 commonest words in the novels, commonest first.
WORDS = [w for w, _ in _rows("words.txt.gz")[:COMMON_WORDS]]
