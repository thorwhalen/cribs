"""Guide 04, Index of coincidence: the Vigenère cipher and how to measure its key length."""

from itertools import cycle
from statistics import mean
from cribs import columns, ioc, shift, to_number


def vigenere(text, key):
    """Shift each letter by the key letter under it; the key repeats."""
    pairs = zip(text, cycle(key))
    return "".join(shift(ch, to_number(k)) for ch, k in pairs)


def vigenere_decrypt(text, key):
    """Undo vigenere(text, key): shift back by each key letter."""
    pairs = zip(text, cycle(key))
    return "".join(shift(ch, -to_number(k)) for ch, k in pairs)


def average_ioc(text, n):
    """The columns' average IoC: near 0.066 when n is the key length."""
    return mean(ioc(col) for col in columns(text, n))


def friedman(text, english=0.066, flat=1 / 26):
    """Friedman's rough estimate of a Vigenère key's length."""
    return (english - flat) / (ioc(text) - flat)
