"""Guide 09, Two letters at a time: Polybius and Playfair squares, and the Hill cipher."""

from itertools import product
from cribs import ALPHABET, letters, to_letter, to_number


def square(keyword=""):
    """A 5x5 square as 25 letters: the keyword, then the rest; no J."""
    text = (keyword + ALPHABET).replace("J", "I")
    return "".join(dict.fromkeys(text))


def polybius(text, sq=square()):
    """Each letter as its row and column in the square, 1 to 5."""
    rows = [sq.index(ch) // 5 + 1 for ch in text]
    cols = [sq.index(ch) % 5 + 1 for ch in text]
    return " ".join(str(r) + str(c) for r, c in zip(rows, cols))


def row_col(letter, sq):
    """Where letter is in the square: (row, column), counting from 0."""
    i = sq.index(letter)
    return i // 5, i % 5


def cell(row, col, sq):
    """The letter at (row, col) of the square, wrapping at the edges."""
    return sq[row % 5 * 5 + col % 5]


def playfair_pair(a, b, sq, step=1):
    """A pair through Playfair's rules: step 1 encrypts, -1 decrypts."""
    (ra, ca), (rb, cb) = row_col(a, sq), row_col(b, sq)
    if ra == rb:
        return cell(ra, ca + step, sq) + cell(rb, cb + step, sq)
    if ca == cb:
        return cell(ra + step, ca, sq) + cell(rb + step, cb, sq)
    return cell(ra, cb, sq) + cell(rb, ca, sq)


def playfair(text, sq, step=1):
    """Playfair on a whole text, pair by pair: step=-1 decrypts."""
    pairs = zip(text[::2], text[1::2])
    return "".join(playfair_pair(a, b, sq, step) for a, b in pairs)


def playfair_ready(text):
    """Letters only, J as I, X splitting doubles, X to make it even."""
    out = ""
    for ch in letters(text).replace("J", "I"):
        if len(out) % 2 == 1 and out[-1] == ch:
            out += "X"
        out += ch
    return out + "X" * (len(out) % 2)


def hill(text, key):
    """The 2x2 Hill cipher with key (a, b, c, d), pair by pair."""
    a, b, c, d = key
    xs = list(map(to_number, text))
    pairs = zip(xs[::2], xs[1::2])
    return "".join(to_letter(a * x + b * y) + to_letter(c * x + d * y)
                   for x, y in pairs)


def hill_inverse(key):
    """The key that undoes hill(text, key)."""
    a, b, c, d = key
    r = pow(a * d - b * c, -1, 26)
    return (r * d % 26, -r * b % 26, -r * c % 26, r * a % 26)


def hill_crib(plain, cipher):
    """Every Hill key that turns the 4-letter crib plain into cipher."""
    keys = product(range(26), repeat=4)
    return [k for k in keys if hill(plain, k) == cipher]
