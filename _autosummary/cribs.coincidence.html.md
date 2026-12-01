# cribs.coincidence

Guide 04, Index of coincidence: the Vigenère cipher and how to measure its key length.

### Functions

| [`average_ioc`](#cribs.coincidence.average_ioc)(text, n)            | The average IoC of the n columns: near 0.066 when n is the key length.   |
|----------------------------------------------------------------------------------|--------------------------------------------------------------------------|
| [`friedman`](#cribs.coincidence.friedman)(text[, english, flat]) | Friedman's rough estimate of a Vigenère key's length.                    |
| [`vigenere`](#cribs.coincidence.vigenere)(text, key)             | Shift each letter by the key letter under it; the key repeats.           |
| [`vigenere_decrypt`](#cribs.coincidence.vigenere_decrypt)(text, key)     | Undo vigenere(text, key): shift back by each key letter.                 |

### cribs.coincidence.average_ioc(text, n)

The average IoC of the n columns: near 0.066 when n is the key length.

### cribs.coincidence.friedman(text, english=0.066, flat=0.038461538461538464)

Friedman’s rough estimate of a Vigenère key’s length.

### cribs.coincidence.vigenere(text, key)

Shift each letter by the key letter under it; the key repeats.

### cribs.coincidence.vigenere_decrypt(text, key)

Undo vigenere(text, key): shift back by each key letter.
