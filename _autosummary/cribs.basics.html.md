# cribs.basics

The primer, Python for codebreakers: cutting a text up, cleaning it, and letters as numbers.

### Functions

| [`caesar`](#cribs.basics.caesar)(text, k)        | Every letter of text moved k places: k to encrypt, -k to decrypt.   |
|-------------------------------------------------------------------------|---------------------------------------------------------------------|
| [`chunks`](#cribs.basics.chunks)(text, n)        | text cut into pieces of n letters (the last one may be shorter).    |
| [`columns`](#cribs.basics.columns)(text, n)       | The n columns of text written in rows of n: every n-th letter.      |
| [`grouped`](#cribs.basics.grouped)(text[, n])     | text in blocks of n, the way ciphertexts are printed.               |
| [`letters`](#cribs.basics.letters)(text)          | Only the letters of text, in capitals.                              |
| [`ngrams`](#cribs.basics.ngrams)(text, n)        | Every run of n letters in a row: the windows of a sliding window.   |
| [`shift`](#cribs.basics.shift)(letter, k)       | letter moved k places along the alphabet.                           |
| [`show_grid`](#cribs.basics.show_grid)(text, width) | Print text in rows of width letters.                                |
| [`to_letter`](#cribs.basics.to_letter)(number)      | 0=A, 1=B, ..., wrapping round: 26 is A again, -1 is Z.              |
| [`to_number`](#cribs.basics.to_number)(letter)      | A=0, B=1, ..., Z=25.                                                |

### cribs.basics.caesar(text, k)

Every letter of text moved k places: k to encrypt, -k to decrypt.

### cribs.basics.chunks(text, n)

text cut into pieces of n letters (the last one may be shorter).

### cribs.basics.columns(text, n)

The n columns of text written in rows of n: every n-th letter.

### cribs.basics.grouped(text, n=5)

text in blocks of n, the way ciphertexts are printed.

### cribs.basics.letters(text)

Only the letters of text, in capitals.

### cribs.basics.ngrams(text, n)

Every run of n letters in a row: the windows of a sliding window.

### cribs.basics.shift(letter, k)

letter moved k places along the alphabet.

### cribs.basics.show_grid(text, width)

Print text in rows of width letters.

### cribs.basics.to_letter(number)

0=A, 1=B, …, wrapping round: 26 is A again, -1 is Z.

### cribs.basics.to_number(letter)

A=0, B=1, …, Z=25.
