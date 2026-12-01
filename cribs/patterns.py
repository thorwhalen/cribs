"""Guide 06, Cribs and patterns: word shapes, keyword alphabets and dragging a crib."""

from cribs import ALPHABET, vigenere_decrypt


def pattern(word):
    """The shape of a word: THAT is ABCA, LETTER is ABCCBD."""
    firsts = list(dict.fromkeys(word))
    return "".join(ALPHABET[firsts.index(ch)] for ch in word)


def candidates(cipher_word, words):
    """The words with the same pattern as cipher_word."""
    return [w for w in words if pattern(w) == pattern(cipher_word)]


def keyword_alphabet(keyword):
    """The keyword's letters once, then on from its last letter."""
    rest = ALPHABET.index(keyword[-1]) + 1
    order = keyword + ALPHABET[rest:] + ALPHABET[:rest]
    return "".join(dict.fromkeys(order))


def drag(text, crib):
    """The key fragment the crib gives at each place in the text."""
    n = len(crib)
    return [vigenere_decrypt(text[i:i + n], crib)
            for i in range(len(text) - n + 1)]


def stacked_pairs(crib, width):
    """The pairs that end up side by side in columns of this width."""
    return [a + b for a, b in zip(crib, crib[width:])]
