# cribs.scoring

Guide 08, Scoring and hill climbing: how English a text looks, and climbing towards the key.

### Functions

| [`annealing`](#cribs.scoring.annealing)(change, progress[, hot, cold])         | Annealing: sometimes keep a worse key, less often as it cools.   |
|---------------------------------------------------------------------------------------------------|------------------------------------------------------------------|
| [`climb`](#cribs.scoring.climb)(text, decrypt, key[, accept, move, steps]) | Change the key bit by bit, keeping the changes accept allows.    |
| [`fitness`](#cribs.scoring.fitness)(text)                                    | Its quadgram scores added up: the nearer 0, the more English.    |
| [`make_scores`](#cribs.scoring.make_scores)(sample_text[, n])                    | log10 of each n-gram's share, and a floor for unseen n-grams.    |
| [`swapped`](#cribs.scoring.swapped)(key)                                     | key with two of its letters, picked at random, swapped.          |
| [`uphill`](#cribs.scoring.uphill)(change, progress)                         | Hill climbing's rule: keep a new key only if it scores better.   |

### cribs.scoring.annealing(change, progress, hot=30, cold=0.3)

Annealing: sometimes keep a worse key, less often as it cools.

### cribs.scoring.climb(text, decrypt, key, accept=<function uphill>, move=<function swapped>, steps=4000)

Change the key bit by bit, keeping the changes accept allows.

### cribs.scoring.fitness(text)

Its quadgram scores added up: the nearer 0, the more English.

### cribs.scoring.make_scores(sample_text, n=4)

log10 of each n-gram’s share, and a floor for unseen n-grams.

### cribs.scoring.random() → x in the interval [0, 1).

### cribs.scoring.swapped(key)

key with two of its letters, picked at random, swapped.

### cribs.scoring.uphill(change, progress)

Hill climbing’s rule: keep a new key only if it scores better.
