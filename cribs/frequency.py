"""Guide 02, Frequency analysis: how English a text's letter counts look, and substitution."""

from collections import Counter
from cribs import ALPHABET, caesar

# How often each letter turns up in English, as a share of all letters.
ENGLISH = dict(zip(ALPHABET, [
    0.082, 0.015, 0.028, 0.043, 0.127, 0.022, 0.020,  # A to G
    0.061, 0.070, 0.0015, 0.0077, 0.040, 0.024, 0.067,  # H to N
    0.075, 0.019, 0.00095, 0.060, 0.063, 0.091, 0.028,  # O to U
    0.0098, 0.024, 0.0015, 0.020, 0.00074]))  # V to Z


def chi_squared(text):
    """How unlike English the letter counts are: low means English."""
    n, counts = len(text), Counter(text)
    return sum((counts[ch] - n * p) ** 2 / (n * p)
               for ch, p in ENGLISH.items())


def best_shift(text):
    """The Caesar key whose decryption looks most like English."""
    return min(range(26), key=lambda k: chi_squared(caesar(text, -k)))


def substitute(text, old, new):
    """Each letter of old swapped for the letter of new in its place."""
    return text.translate(str.maketrans(old, new))


def by_frequency(text):
    """The letters of text, commonest first."""
    return "".join(letter for letter, n in Counter(text).most_common())
