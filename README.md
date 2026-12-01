# cribs

The companion package of the book *Cryptanalysis guides for young codebreakers*: short functions that break classical ciphers, standard library only.

```
pip install cribs
```

(In a Colab or Jupyter notebook: `%pip install cribs`. Note the **s**: `crib` on PyPI is an unrelated package.)

```python
import cribs

t = cribs.caesar("MEETMEATTHEOLDMILL", 3)    # 'PHHWPHDWWKHROGPLOO'
cribs.best_shift(t)                           # 3: the key whose decryption looks most like English
cribs.caesar(t, -3)                           # 'MEETMEATTHEOLDMILL'
```

## What is in it

Every function is spelled out, and explained, in the book: the book prints the package's own source, so what you read is what you run. Each module is one chapter, but `import cribs` gives you everything, so you never need more than `cribs.<name>`.

| Module | Chapter | Functions |
|---|---|---|
| `basics` | Python for codebreakers | `chunks`, `grouped`, `show_grid`, `columns`, `ngrams`, `letters`, `ALPHABET`, `to_number`, `to_letter`, `shift`, `caesar` |
| `clues` | 01 Reading the clues | `symbols`, `divisors`, `ioc`, `doubled_pairs`, `bars`, `clues` |
| `frequency` | 02 Frequency analysis | `ENGLISH`, `chi_squared`, `best_shift`, `substitute`, `by_frequency` |
| `keys` | 03 Keys and brute force | `affine`, `affine_decrypt`, `affine_keys` |
| `coincidence` | 04 Index of coincidence | `vigenere`, `vigenere_decrypt`, `average_ioc`, `friedman` |
| `repeats` | 05 Repeats and key length | `where`, `repeats`, `gaps`, `factor_table`, `find_key`, `beaufort`, `autokey_decrypt` |
| `patterns` | 06 Cribs and patterns | `pattern`, `candidates`, `keyword_alphabet`, `drag`, `stacked_pairs`, `WORDS` |
| `transposition` | 07 Transposition detective work | `pick`, `unpick`, `key_order`, `rail_order`, `columnar_order`, `block_order`, `CONTACTS`, `contacts` |
| `scoring` | 08 Scoring and hill climbing | `make_scores`, `QUADGRAMS`, `FLOOR`, `fitness`, `swapped`, `uphill`, `annealing`, `climb` |
| `pairs` | 09 Two letters at a time | `square`, `polybius`, `row_col`, `cell`, `playfair_pair`, `playfair`, `playfair_ready`, `hill`, `hill_inverse`, `hill_crib` |

The rules the code keeps, because its readers are 11 to 13: no classes, no dependencies, every function at most 7 lines (a test checks it), and each function built from earlier ones. Texts are cleaned once with `letters` (capitals A to Z only), and every other function expects that.

## A bigger example: a substitution cracked by simulated annealing

```python
import random
import cribs

plain = cribs.letters("The old lighthouse keeper had kept a diary for forty years ...")  # a few hundred letters
secret = "".join(random.sample(cribs.ALPHABET, 26))
cipher = cribs.substitute(plain, cribs.ALPHABET, secret)

decrypt = lambda text, key: cribs.substitute(text, key, cribs.ALPHABET)
start = "".join(random.sample(cribs.ALPHABET, 26))
key, score = cribs.climb(cipher, decrypt, start, accept=cribs.annealing, steps=8000)
print(decrypt(cipher, key))
```

`climb` takes the decryption, the move and the acceptance rule as arguments, so hill climbing (`accept=cribs.uphill`, the default) and simulated annealing are one function with two rules. Run it a few times: a single climb does not always reach the top.

## Where the tables come from

`QUADGRAMS`, `FLOOR` and `WORDS` are counted from twelve public-domain novels from Project Gutenberg (Wells, Stevenson, Collins, Grahame, Stoker, Buchan, Austen, Dickens, Doyle and Nesbit; every author died before 1956). Only counts are kept: no book text is in the package. `tools/build_data.py` downloads the novels and rebuilds `cribs/data/quadgrams.txt.gz` and `cribs/data/words.txt.gz` byte for byte:

```
python tools/build_data.py /some/scratch/folder
```

The quadgram table is what `cribs.make_scores` gives on the novels: about 4.8 million quadgrams counted, the 56,451 different ones seen at least twice kept, and a floor of -7.68 for a quadgram never seen. `WORDS` is the 5,000 commonest words, commonest first.

## Tests

```
pytest                  # every worked example of the book's nine guides, and the short-function rule
pytest -m "not slow"    # the same without hill_crib's 456,976 tries (a few seconds)
```

## Licence

MIT.

## For AI agents

[`skills/codebreaker/SKILL.md`](skills/codebreaker/SKILL.md) is an agent skill: it tells an AI agent with Python how to break a classical cipher with `cribs`, as the book does it (measure, name the family, attack, check the reading). Copy the folder into an agent's skills directory (for Claude Code, `.claude/skills/`).
