# cribs.data

The two tables that come with cribs, read once on import (the book does not spell this out).

Both were counted by `tools/build_data.py` from twelve public-domain novels: the quadgram
table is what `make_scores` gives on them (each quadgram scored as log10 of its share; those
seen only once are left to the floor), and
`WORDS` holds the 5,000 commonest words, most frequent first.
