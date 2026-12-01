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
    """A cipher alphabet from a keyword: its letters once, then on from its last letter."""
    rest = ALPHABET.index(keyword[-1]) + 1
    return "".join(dict.fromkeys(keyword + ALPHABET[rest:] + ALPHABET[:rest]))


def drag(text, crib):
    """The key fragment the crib gives at every position of a Vigenère text."""
    return [vigenere_decrypt(text[i:i + len(crib)], crib) for i in range(len(text) - len(crib) + 1)]


def stacked_pairs(crib, width):
    """The pairs a columnar transposition of this width puts side by side."""
    return [a + b for a, b in zip(crib, crib[width:])]
