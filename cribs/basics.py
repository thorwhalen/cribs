"""The primer, Python for codebreakers: cutting a text up, cleaning it, and letters as numbers."""

# The 26 capital letters, in order.
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def chunks(text, n):
    """text cut into pieces of n letters (the last one may be shorter)."""
    return [text[i:i + n] for i in range(0, len(text), n)]


def grouped(text, n=5):
    """text in blocks of n, the way ciphertexts are printed."""
    return " ".join(chunks(text, n))


def show_grid(text, width):
    """Print text in rows of width letters."""
    for row in chunks(text, width):
        print(" ".join(row))


def columns(text, n):
    """The n columns of text written in rows of n: every n-th letter."""
    return [text[i::n] for i in range(n)]


def ngrams(text, n):
    """Every run of n letters in a row: the windows of a sliding window."""
    return [text[i:i + n] for i in range(len(text) - n + 1)]


def letters(text):
    """Only the letters of text, in capitals."""
    return "".join(filter(str.isalpha, text.upper()))


def to_number(letter):
    """A=0, B=1, ..., Z=25."""
    return ALPHABET.index(letter)


def to_letter(number):
    """0=A, 1=B, ..., wrapping round: 26 is A again, -1 is Z."""
    return ALPHABET[number % 26]


def shift(letter, k):
    """letter moved k places along the alphabet."""
    return to_letter(to_number(letter) + k)


def caesar(text, k):
    """Every letter of text moved k places: k to encrypt, -k to decrypt."""
    return "".join(shift(ch, k) for ch in text)
