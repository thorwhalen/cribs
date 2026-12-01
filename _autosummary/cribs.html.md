# cribs

cribs: the companion package of *Cryptanalysis guides for young codebreakers*.

One import line, `import cribs`, gives every function of the book: `cribs.caesar(t, 3)`.
Each module is one chapter of the book, imported here in book order (a module may use only
the names of the modules above it), and every public name is re-exported.

### Functions

| [`chunks`](#cribs.chunks)(text, n)                                  | text cut into pieces of n letters (the last one may be shorter).                    |
|---------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------|
| [`grouped`](#cribs.grouped)(text[, n])                               | text in blocks of n, the way ciphertexts are printed.                               |
| [`show_grid`](#cribs.show_grid)(text, width)                           | Print text in rows of width letters.                                                |
| [`columns`](#cribs.columns)(text, n)                                 | The n columns of text written in rows of n: every n-th letter.                      |
| [`ngrams`](#cribs.ngrams)(text, n)                                  | Every run of n letters in a row: the windows of a sliding window.                   |
| [`letters`](#cribs.letters)(text)                                    | Only the letters of text, in capitals.                                              |
| [`to_number`](#cribs.to_number)(letter)                                | A=0, B=1, ..., Z=25.                                                                |
| [`to_letter`](#cribs.to_letter)(number)                                | 0=A, 1=B, ..., wrapping round: 26 is A again, -1 is Z.                              |
| [`shift`](#cribs.shift)(letter, k)                                 | letter moved k places along the alphabet.                                           |
| [`caesar`](#cribs.caesar)(text, k)                                  | Every letter of text moved k places: k to encrypt, -k to decrypt.                   |
| [`symbols`](#cribs.symbols)(text)                                    | Every different symbol in text, in order, spaces and line breaks left out.          |
| [`divisors`](#cribs.divisors)(n)                                      | The whole numbers from 2 to n that divide n exactly.                                |
| [`ioc`](#cribs.ioc)(text)                                        | The index of coincidence: the chance two letters picked at random match.            |
| [`doubled_pairs`](#cribs.doubled_pairs)(text)                              | How many of the pairs AB CD EF .                                                    |
| [`bars`](#cribs.bars)(text)                                       | A bar chart of the letter counts, one row per letter.                               |
| [`clues`](#cribs.clues)(text)                                      | The clues of Guide 01, measured.                                                    |
| [`chi_squared`](#cribs.chi_squared)(text)                                | How far text's letter counts are from English's: low means English.                 |
| [`best_shift`](#cribs.best_shift)(text)                                 | The Caesar key whose decryption looks most like English.                            |
| [`substitute`](#cribs.substitute)(text, old, new)                       | text with each letter of old swapped for the letter of new in the same place.       |
| [`by_frequency`](#cribs.by_frequency)(text)                               | The letters of text, commonest first.                                               |
| [`affine`](#cribs.affine)(text, a, b)                               | The affine cipher: each letter x becomes a\*x + b, mod 26.                          |
| [`affine_decrypt`](#cribs.affine_decrypt)(text, a, b)                       | Undo affine(text, a, b): itself an affine cipher, with a's inverse.                 |
| [`affine_keys`](#cribs.affine_keys)()                                    | All 312 affine keys (a, b): a must share no factor with 26.                         |
| [`vigenere`](#cribs.vigenere)(text, key)                              | Shift each letter by the key letter under it; the key repeats.                      |
| [`vigenere_decrypt`](#cribs.vigenere_decrypt)(text, key)                      | Undo vigenere(text, key): shift back by each key letter.                            |
| [`average_ioc`](#cribs.average_ioc)(text, n)                             | The average IoC of the n columns: near 0.066 when n is the key length.              |
| [`friedman`](#cribs.friedman)(text[, english, flat])                  | Friedman's rough estimate of a Vigenère key's length.                               |
| [`where`](#cribs.where)(text, piece)                               | Every position where piece starts in text (counting from 0).                        |
| [`repeats`](#cribs.repeats)(text[, n])                               | Each run of n letters seen more than once, with where it starts.                    |
| [`gaps`](#cribs.gaps)(text[, n])                                  | The distances between neighbouring copies of each repeat.                           |
| [`factor_table`](#cribs.factor_table)(gaps[, largest])                    | For each d from 2 to largest, how many of the gaps d divides.                       |
| [`find_key`](#cribs.find_key)(text, n)                                | A Vigenère key of length n: each column solved as a Caesar cipher.                  |
| [`beaufort`](#cribs.beaufort)(text, key)                              | Beaufort: key minus letter.                                                         |
| [`autokey_decrypt`](#cribs.autokey_decrypt)(text, primer)                    | Undo vigenere(plain, primer + plain): the key grows from the message itself.        |
| [`pattern`](#cribs.pattern)(word)                                    | The shape of a word: THAT is ABCA, LETTER is ABCCBD.                                |
| [`candidates`](#cribs.candidates)(cipher_word, words)                   | The words with the same pattern as cipher_word.                                     |
| [`keyword_alphabet`](#cribs.keyword_alphabet)(keyword)                        | A cipher alphabet from a keyword: its letters once, then on from its last letter.   |
| [`drag`](#cribs.drag)(text, crib)                                 | The key fragment the crib gives at every position of a Vigenère text.               |
| [`stacked_pairs`](#cribs.stacked_pairs)(crib, width)                       | The pairs a columnar transposition of this width puts side by side.                 |
| [`pick`](#cribs.pick)(text, order)                                | The letters of text, taken in the order of the positions in order.                  |
| [`unpick`](#cribs.unpick)(text, order)                              | Undo pick: put each letter back at the position it was taken from.                  |
| [`key_order`](#cribs.key_order)(keyword)                               | The order a keyword numbers its columns: TIGER gives [3, 2, 1, 4, 0].               |
| [`rail_order`](#cribs.rail_order)(n, rails)                             | The positions of an n-letter text, read rail by rail along a zigzag.                |
| [`columnar_order`](#cribs.columnar_order)(n, keyword)                       | The positions of an n-letter text, read down the columns in the keyword's order.    |
| [`block_order`](#cribs.block_order)(n, order)                            | The positions of an n-letter text, each block reordered the same way.               |
| [`contacts`](#cribs.contacts)(text)                                   | How many of the commonest English pairs text contains.                              |
| [`make_scores`](#cribs.make_scores)(sample_text[, n])                    | log10 of each n-gram's share of sample_text, and the floor for unseen ones.         |
| [`fitness`](#cribs.fitness)(text)                                    | How English text looks: the sum of its quadgrams' scores (closer to 0 is better).   |
| [`swapped`](#cribs.swapped)(key)                                     | key with two of its letters, picked at random, swapped.                             |
| [`uphill`](#cribs.uphill)(change, progress)                         | Hill climbing's rule: keep a new key only if it scores better.                      |
| [`annealing`](#cribs.annealing)(change, progress[, hot, cold])         | Simulated annealing's rule: sometimes keep a worse key, less often as it cools.     |
| [`climb`](#cribs.climb)(text, decrypt, key[, accept, move, steps]) | Change the key a little, again and again, keeping the changes accept allows.        |
| [`square`](#cribs.square)([keyword])                                | A 5x5 square as 25 letters: the keyword's letters once, then the rest; no J.        |
| [`polybius`](#cribs.polybius)(text[, sq])                             | Each letter as its row and column in the square, 1 to 5.                            |
| [`row_col`](#cribs.row_col)(letter, sq)                              | Where letter sits in the square: (row, column), counting from 0.                    |
| [`cell`](#cribs.cell)(row, col, sq)                               | The letter at (row, col) of the square, wrapping round at the edges.                |
| [`playfair_pair`](#cribs.playfair_pair)(a, b, sq[, step])                  | One pair through Playfair's three rules: step 1 encrypts, -1 decrypts.              |
| [`playfair`](#cribs.playfair)(text, sq[, step])                       | Playfair on a whole text, pair by pair: step=-1 decrypts.                           |
| [`playfair_ready`](#cribs.playfair_ready)(text)                             | Letters only, J as I, an X between doubled letters in a pair, an X to make it even. |
| [`hill`](#cribs.hill)(text, key)                                  | The 2x2 Hill cipher with key (a, b, c, d), pair by pair.                            |
| [`hill_inverse`](#cribs.hill_inverse)(key)                                | The key that undoes hill(text, key).                                                |
| [`hill_crib`](#cribs.hill_crib)(plain, cipher)                         | Every Hill key that turns the 4-letter crib plain into cipher.                      |

### cribs.affine(text, a, b)

The affine cipher: each letter x becomes a\*x + b, mod 26.

### cribs.affine_decrypt(text, a, b)

Undo affine(text, a, b): itself an affine cipher, with a’s inverse.

### cribs.affine_keys()

All 312 affine keys (a, b): a must share no factor with 26.

### cribs.annealing(change, progress, hot=30, cold=0.3)

Simulated annealing’s rule: sometimes keep a worse key, less often as it cools.

### cribs.autokey_decrypt(text, primer)

Undo vigenere(plain, primer + plain): the key grows from the message itself.

### cribs.average_ioc(text, n)

The average IoC of the n columns: near 0.066 when n is the key length.

### cribs.bars(text)

A bar chart of the letter counts, one row per letter.

### cribs.beaufort(text, key)

Beaufort: key minus letter. The same function encrypts and decrypts.

### cribs.best_shift(text)

The Caesar key whose decryption looks most like English.

### cribs.block_order(n, order)

The positions of an n-letter text, each block reordered the same way.

### cribs.by_frequency(text)

The letters of text, commonest first.

### cribs.caesar(text, k)

Every letter of text moved k places: k to encrypt, -k to decrypt.

### cribs.candidates(cipher_word, words)

The words with the same pattern as cipher_word.

### cribs.cell(row, col, sq)

The letter at (row, col) of the square, wrapping round at the edges.

### cribs.chi_squared(text)

How far text’s letter counts are from English’s: low means English.

### cribs.chunks(text, n)

text cut into pieces of n letters (the last one may be shorter).

### cribs.climb(text, decrypt, key, accept=<function uphill>, move=<function swapped>, steps=4000)

Change the key a little, again and again, keeping the changes accept allows.

### cribs.clues(text)

The clues of Guide 01, measured.

### cribs.columnar_order(n, keyword)

The positions of an n-letter text, read down the columns in the keyword’s order.

### cribs.columns(text, n)

The n columns of text written in rows of n: every n-th letter.

### cribs.contacts(text)

How many of the commonest English pairs text contains.

### cribs.divisors(n)

The whole numbers from 2 to n that divide n exactly.

### cribs.doubled_pairs(text)

How many of the pairs AB CD EF … are one letter twice.

### cribs.drag(text, crib)

The key fragment the crib gives at every position of a Vigenère text.

### cribs.factor_table(gaps, largest=12)

For each d from 2 to largest, how many of the gaps d divides.

### cribs.find_key(text, n)

A Vigenère key of length n: each column solved as a Caesar cipher.

### cribs.fitness(text)

How English text looks: the sum of its quadgrams’ scores (closer to 0 is better).

### cribs.friedman(text, english=0.066, flat=0.038461538461538464)

Friedman’s rough estimate of a Vigenère key’s length.

### cribs.gaps(text, n=3)

The distances between neighbouring copies of each repeat.

### cribs.grouped(text, n=5)

text in blocks of n, the way ciphertexts are printed.

### cribs.hill(text, key)

The 2x2 Hill cipher with key (a, b, c, d), pair by pair.

### cribs.hill_crib(plain, cipher)

Every Hill key that turns the 4-letter crib plain into cipher.

### cribs.hill_inverse(key)

The key that undoes hill(text, key).

### cribs.ioc(text)

The index of coincidence: the chance two letters picked at random match.

### cribs.key_order(keyword)

The order a keyword numbers its columns: TIGER gives [3, 2, 1, 4, 0].

### cribs.keyword_alphabet(keyword)

A cipher alphabet from a keyword: its letters once, then on from its last letter.

### cribs.letters(text)

Only the letters of text, in capitals.

### cribs.make_scores(sample_text, n=4)

log10 of each n-gram’s share of sample_text, and the floor for unseen ones.

### cribs.ngrams(text, n)

Every run of n letters in a row: the windows of a sliding window.

### cribs.pattern(word)

The shape of a word: THAT is ABCA, LETTER is ABCCBD.

### cribs.pick(text, order)

The letters of text, taken in the order of the positions in order.

### cribs.playfair(text, sq, step=1)

Playfair on a whole text, pair by pair: step=-1 decrypts.

### cribs.playfair_pair(a, b, sq, step=1)

One pair through Playfair’s three rules: step 1 encrypts, -1 decrypts.

### cribs.playfair_ready(text)

Letters only, J as I, an X between doubled letters in a pair, an X to make it even.

### cribs.polybius(text, sq='ABCDEFGHIKLMNOPQRSTUVWXYZ')

Each letter as its row and column in the square, 1 to 5.

### cribs.rail_order(n, rails)

The positions of an n-letter text, read rail by rail along a zigzag.

### cribs.repeats(text, n=3)

Each run of n letters seen more than once, with where it starts.

### cribs.row_col(letter, sq)

Where letter sits in the square: (row, column), counting from 0.

### cribs.shift(letter, k)

letter moved k places along the alphabet.

### cribs.show_grid(text, width)

Print text in rows of width letters.

### cribs.square(keyword='')

A 5x5 square as 25 letters: the keyword’s letters once, then the rest; no J.

### cribs.stacked_pairs(crib, width)

The pairs a columnar transposition of this width puts side by side.

### cribs.substitute(text, old, new)

text with each letter of old swapped for the letter of new in the same place.

### cribs.swapped(key)

key with two of its letters, picked at random, swapped.

### cribs.symbols(text)

Every different symbol in text, in order, spaces and line breaks left out.

### cribs.to_letter(number)

0=A, 1=B, …, wrapping round: 26 is A again, -1 is Z.

### cribs.to_number(letter)

A=0, B=1, …, Z=25.

### cribs.unpick(text, order)

Undo pick: put each letter back at the position it was taken from.

### cribs.uphill(change, progress)

Hill climbing’s rule: keep a new key only if it scores better.

### cribs.vigenere(text, key)

Shift each letter by the key letter under it; the key repeats.

### cribs.vigenere_decrypt(text, key)

Undo vigenere(text, key): shift back by each key letter.

### cribs.where(text, piece)

Every position where piece starts in text (counting from 0).

### Modules

| [`basics`](cribs.basics.html.md#module-cribs.basics)               | The primer, Python for codebreakers: cutting a text up, cleaning it, and letters as numbers.   |
|-------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------|
| [`coincidence`](cribs.coincidence.html.md#module-cribs.coincidence)     | Guide 04, Index of coincidence: the Vigenère cipher and how to measure its key length.         |
| [`data`](cribs.data.html.md#module-cribs.data)                   | The two tables that come with cribs, read once on import (the book does not spell this out).   |
| [`frequency`](cribs.frequency.html.md#module-cribs.frequency)         | Guide 02, Frequency analysis: how English a text's letter counts look, and substitution.       |
| [`keys`](cribs.keys.html.md#module-cribs.keys)                   | Guide 03, Keys and brute force: the affine cipher, and trying every key.                       |
| [`pairs`](cribs.pairs.html.md#module-cribs.pairs)                 | Guide 09, Two letters at a time: Polybius and Playfair squares, and the Hill cipher.           |
| [`patterns`](cribs.patterns.html.md#module-cribs.patterns)           | Guide 06, Cribs and patterns: word shapes, keyword alphabets and dragging a crib.              |
| [`scoring`](cribs.scoring.html.md#module-cribs.scoring)             | Guide 08, Scoring and hill climbing: how English a text looks, and climbing towards the key.   |
| [`transposition`](cribs.transposition.html.md#module-cribs.transposition) | Guide 07, Transposition detective work: every transposition is a list of positions.            |
