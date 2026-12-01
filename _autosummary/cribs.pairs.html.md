# cribs.pairs

Guide 09, Two letters at a time: Polybius and Playfair squares, and the Hill cipher.

### Functions

| [`cell`](#cribs.pairs.cell)(row, col, sq)              | The letter at (row, col) of the square, wrapping round at the edges.                |
|----------------------------------------------------------------------------------|-------------------------------------------------------------------------------------|
| [`hill`](#cribs.pairs.hill)(text, key)                 | The 2x2 Hill cipher with key (a, b, c, d), pair by pair.                            |
| [`hill_crib`](#cribs.pairs.hill_crib)(plain, cipher)        | Every Hill key that turns the 4-letter crib plain into cipher.                      |
| [`hill_inverse`](#cribs.pairs.hill_inverse)(key)               | The key that undoes hill(text, key).                                                |
| [`playfair`](#cribs.pairs.playfair)(text, sq[, step])      | Playfair on a whole text, pair by pair: step=-1 decrypts.                           |
| [`playfair_pair`](#cribs.pairs.playfair_pair)(a, b, sq[, step]) | One pair through Playfair's three rules: step 1 encrypts, -1 decrypts.              |
| [`playfair_ready`](#cribs.pairs.playfair_ready)(text)            | Letters only, J as I, an X between doubled letters in a pair, an X to make it even. |
| [`polybius`](#cribs.pairs.polybius)(text[, sq])            | Each letter as its row and column in the square, 1 to 5.                            |
| [`row_col`](#cribs.pairs.row_col)(letter, sq)             | Where letter sits in the square: (row, column), counting from 0.                    |
| [`square`](#cribs.pairs.square)([keyword])               | A 5x5 square as 25 letters: the keyword's letters once, then the rest; no J.        |

### cribs.pairs.cell(row, col, sq)

The letter at (row, col) of the square, wrapping round at the edges.

### cribs.pairs.hill(text, key)

The 2x2 Hill cipher with key (a, b, c, d), pair by pair.

### cribs.pairs.hill_crib(plain, cipher)

Every Hill key that turns the 4-letter crib plain into cipher.

### cribs.pairs.hill_inverse(key)

The key that undoes hill(text, key).

### cribs.pairs.playfair(text, sq, step=1)

Playfair on a whole text, pair by pair: step=-1 decrypts.

### cribs.pairs.playfair_pair(a, b, sq, step=1)

One pair through Playfair’s three rules: step 1 encrypts, -1 decrypts.

### cribs.pairs.playfair_ready(text)

Letters only, J as I, an X between doubled letters in a pair, an X to make it even.

### cribs.pairs.polybius(text, sq='ABCDEFGHIKLMNOPQRSTUVWXYZ')

Each letter as its row and column in the square, 1 to 5.

### cribs.pairs.row_col(letter, sq)

Where letter sits in the square: (row, column), counting from 0.

### cribs.pairs.square(keyword='')

A 5x5 square as 25 letters: the keyword’s letters once, then the rest; no J.
