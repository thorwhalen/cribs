# cribs.scoring

Guide 08, Scoring and hill climbing: how English a text looks, and climbing towards the key.

### Functions

| [`annealing`](#cribs.scoring.annealing)(change, progress[, hot, cold])         | Simulated annealing's rule: sometimes keep a worse key, less often as it cools.   |
|---------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------|
| [`climb`](#cribs.scoring.climb)(text, decrypt, key[, accept, move, steps]) | Change the key a little, again and again, keeping the changes accept allows.      |
| [`fitness`](#cribs.scoring.fitness)(text)                                    | How English text looks: the sum of its quadgrams' scores (closer to 0 is better). |
| [`make_scores`](#cribs.scoring.make_scores)(sample_text[, n])                    | log10 of each n-gram's share of sample_text, and the floor for unseen ones.       |
| [`swapped`](#cribs.scoring.swapped)(key)                                     | key with two of its letters, picked at random, swapped.                           |
| [`uphill`](#cribs.scoring.uphill)(change, progress)                         | Hill climbing's rule: keep a new key only if it scores better.                    |

### cribs.scoring.annealing(change, progress, hot=30, cold=0.3)

Simulated annealing’s rule: sometimes keep a worse key, less often as it cools.

### cribs.scoring.climb(text, decrypt, key, accept=<function uphill>, move=<function swapped>, steps=4000)

Change the key a little, again and again, keeping the changes accept allows.

### cribs.scoring.fitness(text)

How English text looks: the sum of its quadgrams’ scores (closer to 0 is better).

### cribs.scoring.make_scores(sample_text, n=4)

log10 of each n-gram’s share of sample_text, and the floor for unseen ones.

### cribs.scoring.random() → x in the interval [0, 1).

### cribs.scoring.swapped(key)

key with two of its letters, picked at random, swapped.

### cribs.scoring.uphill(change, progress)

Hill climbing’s rule: keep a new key only if it scores better.
