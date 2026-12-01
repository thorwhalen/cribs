"""Guide 03, Keys and brute force: the affine cipher, and trying every key."""

from itertools import product
from math import gcd
from cribs import to_letter, to_number


def affine(text, a, b):
    """The affine cipher: each letter x becomes a*x + b, mod 26."""
    return "".join(to_letter(a * to_number(ch) + b) for ch in text)


def affine_decrypt(text, a, b):
    """Undo affine(text, a, b): an affine cipher with a's inverse."""
    inv = pow(a, -1, 26)
    return affine(text, inv, -inv * b)


def affine_keys():
    """All 312 affine keys (a, b): a must share no factor with 26."""
    pairs = product(range(26), repeat=2)
    return [(a, b) for a, b in pairs if gcd(a, 26) == 1]
