# cribs.patterns

Guide 06, Cribs and patterns: word shapes, keyword alphabets and dragging a crib.

### Functions

| [`candidates`](#cribs.patterns.candidates)(cipher_word, words)   | The words with the same pattern as cipher_word.              |
|-----------------------------------------------------------------------------------|--------------------------------------------------------------|
| [`drag`](#cribs.patterns.drag)(text, crib)                 | The key fragment the crib gives at each place in the text.   |
| [`keyword_alphabet`](#cribs.patterns.keyword_alphabet)(keyword)        | The keyword's letters once, then on from its last letter.    |
| [`pattern`](#cribs.patterns.pattern)(word)                    | The shape of a word: THAT is ABCA, LETTER is ABCCBD.         |
| [`stacked_pairs`](#cribs.patterns.stacked_pairs)(crib, width)       | The pairs that end up side by side in columns of this width. |

### cribs.patterns.candidates(cipher_word, words)

The words with the same pattern as cipher_word.

### cribs.patterns.drag(text, crib)

The key fragment the crib gives at each place in the text.

### cribs.patterns.keyword_alphabet(keyword)

The keyword’s letters once, then on from its last letter.

### cribs.patterns.pattern(word)

The shape of a word: THAT is ABCA, LETTER is ABCCBD.

### cribs.patterns.stacked_pairs(crib, width)

The pairs that end up side by side in columns of this width.
