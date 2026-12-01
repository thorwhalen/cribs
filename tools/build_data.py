"""Rebuild cribs' two tables (quadgrams and common words) from public-domain novels.

    python tools/build_data.py SCRATCH_DIR [--mirror URL]

Downloads twelve Project Gutenberg plain-text novels into SCRATCH_DIR (skipping any already
there), strips Gutenberg's header and footer, and writes ``cribs/data/quadgrams.txt.gz`` and
``cribs/data/words.txt.gz``. Only counts are kept: no book text enters the package. The
archives are written with ``mtime=0``, so the same novels always give the same bytes.

The quadgram table holds what ``cribs.make_scores`` counts, stored as counts with their total
(``cribs/data.py`` turns them into log10 scores on import), keeping the quadgrams seen at least
twice: a quadgram seen once in 4.8 million is noise, and the floor scores it almost the same.
The word table holds the commonest words, most frequent first.
"""

from __future__ import annotations

import argparse
import gzip
import re
import urllib.request
from collections import Counter
from pathlib import Path

# British-leaning fiction. Every author died before 1956, so these are public domain in the
# UK as well as the US.
BOOKS = {
    35: "The Time Machine (Wells)",
    36: "The War of the Worlds (Wells)",
    120: "Treasure Island (Stevenson)",
    155: "The Moonstone (Collins)",
    289: "The Wind in the Willows (Grahame)",
    345: "Dracula (Stoker)",
    558: "The Thirty-Nine Steps (Buchan)",
    1342: "Pride and Prejudice (Austen)",
    1400: "Great Expectations (Dickens)",
    1661: "The Adventures of Sherlock Holmes (Doyle)",
    1874: "The Railway Children (Nesbit)",
    2852: "The Hound of the Baskervilles (Doyle)",
}
MIRROR = (
    "https://gutenberg.pglaf.org"  # www.gutenberg.org often refuses scripted downloads
)
PATH = "/cache/epub/{id}/pg{id}.txt"
OUT = Path(__file__).resolve().parent.parent / "cribs" / "data"
MIN_QUADGRAM_COUNT = 2
TOP_WORDS = 30_000
MIN_WORD_COUNT = 2


def fetch(book_id: int, folder: Path, *, mirror: str = MIRROR) -> str:
    """The book's text without Gutenberg's boilerplate, downloading it if needed."""
    path = folder / f"pg{book_id}.txt"
    if not path.exists():
        url = mirror + PATH.format(id=book_id)
        request = urllib.request.Request(
            url, headers={"User-Agent": "cribs data build"}
        )
        with urllib.request.urlopen(request, timeout=60) as response:
            path.write_bytes(response.read())
    raw = path.read_text(encoding="utf-8", errors="ignore")
    start = re.search(r"\*\*\* ?START OF.*?\*\*\*", raw)
    end = re.search(r"\*\*\* ?END OF", raw)
    return raw[start.end() if start else 0 : end.start() if end else len(raw)]


def count(folder: Path, *, mirror: str = MIRROR) -> tuple[Counter, Counter]:
    """Quadgram and word counts over every book."""
    quadgrams: Counter = Counter()
    words: Counter = Counter()
    for book_id in BOOKS:
        text = fetch(book_id, folder, mirror=mirror).upper()
        words.update(re.findall(r"[A-Z]+", text.replace("'", "")))
        letters = re.sub(r"[^A-Z]", "", text)
        quadgrams.update(letters[i : i + 4] for i in range(len(letters) - 3))
    return quadgrams, words


def write_tables(quadgrams: Counter, words: Counter, *, out: Path = OUT) -> str:
    """Write the two gzipped tables and say what was written."""
    out.mkdir(parents=True, exist_ok=True)
    total = sum(quadgrams.values())
    kept = {g: c for g, c in quadgrams.items() if c >= MIN_QUADGRAM_COUNT}
    with gzip.GzipFile(out / "quadgrams.txt.gz", "wb", mtime=0) as f:
        f.write(f"#total\t{total}\n".encode())
        for gram in sorted(kept):
            f.write(f"{gram}\t{kept[gram]}\n".encode())
    top = [(w, c) for w, c in words.most_common(TOP_WORDS) if c >= MIN_WORD_COUNT]
    with gzip.GzipFile(out / "words.txt.gz", "wb", mtime=0) as f:
        for w, c in top:
            f.write(f"{w}\t{c}\n".encode())
    return f"{total} quadgrams, {len(kept)} kept (seen at least {MIN_QUADGRAM_COUNT} times); {len(top)} words"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "folder", type=Path, help="where the novels are downloaded and kept"
    )
    parser.add_argument("--mirror", default=MIRROR)
    args = parser.parse_args()
    args.folder.mkdir(parents=True, exist_ok=True)
    print(write_tables(*count(args.folder, mirror=args.mirror)))


if __name__ == "__main__":
    main()
