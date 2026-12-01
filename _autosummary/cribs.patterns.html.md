# cribs.patterns

Guide 06, Cribs and patterns: word shapes, keyword alphabets and dragging a crib.

### Functions

| [`candidates`](#cribs.patterns.candidates)(cipher_word, words)   | The words with the same pattern as cipher_word.                                   |
|-----------------------------------------------------------------------------------|-----------------------------------------------------------------------------------|
| [`drag`](#cribs.patterns.drag)(text, crib)                 | The key fragment the crib gives at every position of a Vigenère text.             |
| [`keyword_alphabet`](#cribs.patterns.keyword_alphabet)(keyword)        | A cipher alphabet from a keyword: its letters once, then on from its last letter. |
| [`pattern`](#cribs.patterns.pattern)(word)                    | The shape of a word: THAT is ABCA, LETTER is ABCCBD.                              |
| [`stacked_pairs`](#cribs.patterns.stacked_pairs)(crib, width)       | The pairs a columnar transposition of this width puts side by side.               |

### cribs.patterns.candidates(cipher_word, words)

The words with the same pattern as cipher_word.

### cribs.patterns.drag(text, crib)

The key fragment the crib gives at every position of a Vigenère text.

### cribs.patterns.keyword_alphabet(keyword)

A cipher alphabet from a keyword: its letters once, then on from its last letter.

### cribs.patterns.pattern(word)

The shape of a word: THAT is ABCA, LETTER is ABCCBD.

### cribs.patterns.stacked_pairs(crib, width)

The pairs a columnar transposition of this width puts side by side.
