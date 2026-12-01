"""Guide 07, Transposition detective work: every transposition is a list of positions."""

from cribs import ngrams


def pick(text, order):
    """The letters of text, taken in the order of the positions in order."""
    return "".join(text[i] for i in order)


def unpick(text, order):
    """Undo pick: put each letter back at the position it was taken from."""
    return "".join(ch for i, ch in sorted(zip(order, text)))


def key_order(keyword):
    """The order a keyword numbers its columns: TIGER gives [3, 2, 1, 4, 0]."""
    return sorted(range(len(keyword)), key=lambda i: keyword[i])


def rail_order(n, rails):
    """The positions of an n-letter text, read rail by rail along a zigzag."""
    lap = 2 * rails - 2
    return sorted(range(n), key=lambda i: min(i % lap, lap - i % lap))


def columnar_order(n, keyword):
    """The positions of an n-letter text, read down the columns in the keyword's order."""
    w = len(keyword)
    return [i for c in key_order(keyword) for i in range(c, n, w)]


def block_order(n, order):
    """The positions of an n-letter text, each block reordered the same way."""
    return [start + i for start in range(0, n, len(order)) for i in order]


# The commonest pairs of letters in English.
CONTACTS = {"TH", "HE", "IN", "ER", "AN", "RE", "ON", "AT", "EN", "ND", "ST", "ES"}


def contacts(text):
    """How many of the commonest English pairs text contains."""
    return sum(pair in CONTACTS for pair in ngrams(text, 2))
