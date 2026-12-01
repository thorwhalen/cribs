"""Guide 01, Reading the clues: the measurements that say what kind of cipher a text is."""

from collections import Counter
from cribs import letters


def symbols(text):
    """Every different symbol in text, in order, spaces left out."""
    return "".join(sorted(set("".join(text.split()))))


def divisors(n):
    """The whole numbers from 2 to n that divide n exactly."""
    return [d for d in range(2, n + 1) if n % d == 0]


def ioc(text):
    """Index of coincidence: the chance two random letters match."""
    n = len(text)
    matches = sum(f * (f - 1) for f in Counter(text).values())
    return matches / (n * (n - 1))


def doubled_pairs(text):
    """How many of the pairs AB CD EF ... are one letter twice."""
    return sum(a == b for a, b in zip(text[::2], text[1::2]))


def bars(text):
    """A bar chart of the letter counts, one row per letter."""
    for letter, n in sorted(Counter(text).items()):
        print(letter, "#" * n)


def clues(text):
    """The clues of Guide 01, measured."""
    t = letters(text)
    return {"symbols": symbols(text),
            "length": len(t),
            "divisors": divisors(len(t)),
            "commonest": Counter(t).most_common(4),
            "ioc": round(ioc(t), 3),
            "doubled pairs": doubled_pairs(t)}
