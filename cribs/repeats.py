"""Guide 05, Repeats and key length: Kasiski's repeats, the key itself, Beaufort and autokey."""

from collections import Counter
from itertools import cycle
from cribs import best_shift, columns, ngrams, shift, to_letter, to_number


def where(text, piece):
    """Every position where piece starts in text (counting from 0)."""
    return [i for i in range(len(text)) if text[i:i + len(piece)] == piece]


def repeats(text, n=3):
    """Each run of n letters seen more than once, with where it starts."""
    return {g: where(text, g) for g, c in Counter(ngrams(text, n)).items() if c > 1}


def gaps(text, n=3):
    """The distances between neighbouring copies of each repeat."""
    found = []
    for places in repeats(text, n).values():
        found += [b - a for a, b in zip(places, places[1:])]
    return found


def factor_table(gaps, largest=12):
    """For each d from 2 to largest, how many of the gaps d divides."""
    return {d: sum(g % d == 0 for g in gaps) for d in range(2, largest + 1)}


def find_key(text, n):
    """A Vigenère key of length n: each column solved as a Caesar cipher."""
    return "".join(to_letter(best_shift(col)) for col in columns(text, n))


def beaufort(text, key):
    """Beaufort: key minus letter. The same function encrypts and decrypts."""
    return "".join(to_letter(to_number(k) - to_number(ch)) for ch, k in zip(text, cycle(key)))


def autokey_decrypt(text, primer):
    """Undo vigenere(plain, primer + plain): the key grows from the message itself."""
    plain = ""
    for ch in text:
        plain += shift(ch, -to_number((primer + plain)[len(plain)]))
    return plain
