"""Guide 07, Transposition detective work: every transposition is a list of positions."""

from cribs import ngrams


def pick(text, order):
    """text's letters, taken at the positions listed in order."""
    return "".join(text[i] for i in order)


def unpick(text, order):
    """Undo pick: put each letter back where it was taken from."""
    return "".join(ch for i, ch in sorted(zip(order, text)))


def key_order(keyword):
    """The order of a keyword's columns: TIGER gives [3, 2, 1, 4, 0]."""
    return sorted(range(len(keyword)), key=lambda i: keyword[i])


def rail_order(n, rails):
    """The n positions, read rail by rail along a zigzag."""
    lap = 2 * rails - 2
    return sorted(range(n), key=lambda i: min(i % lap, lap - i % lap))


def columnar_order(n, keyword):
    """The n positions, read down the columns in the keyword's order."""
    w = len(keyword)
    return [i for c in key_order(keyword) for i in range(c, n, w)]


def block_order(n, order):
    """The n positions, each block of them reordered the same way."""
    starts = range(0, n, len(order))
    return [s + i for s in starts for i in order]


# The commonest pairs of letters in English.
CONTACTS = {"TH", "HE", "IN", "ER", "AN", "RE",
            "ON", "AT", "EN", "ND", "ST", "ES"}


def contacts(text):
    """How many of the commonest English pairs text contains."""
    return sum(pair in CONTACTS for pair in ngrams(text, 2))
