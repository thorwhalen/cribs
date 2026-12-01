# cribs.frequency

Guide 02, Frequency analysis: how English a text’s letter counts look, and substitution.

### Functions

| [`best_shift`](#cribs.frequency.best_shift)(text)           | The Caesar key whose decryption looks most like English.                      |
|-----------------------------------------------------------------------------|-------------------------------------------------------------------------------|
| [`by_frequency`](#cribs.frequency.by_frequency)(text)         | The letters of text, commonest first.                                         |
| [`chi_squared`](#cribs.frequency.chi_squared)(text)          | How far text's letter counts are from English's: low means English.           |
| [`substitute`](#cribs.frequency.substitute)(text, old, new) | text with each letter of old swapped for the letter of new in the same place. |

### cribs.frequency.best_shift(text)

The Caesar key whose decryption looks most like English.

### cribs.frequency.by_frequency(text)

The letters of text, commonest first.

### cribs.frequency.chi_squared(text)

How far text’s letter counts are from English’s: low means English.

### cribs.frequency.substitute(text, old, new)

text with each letter of old swapped for the letter of new in the same place.
