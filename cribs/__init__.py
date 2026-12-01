"""cribs: the companion package of *Cryptanalysis guides for young codebreakers*.

One import line, ``import cribs``, gives every function of the book: ``cribs.caesar(t, 3)``.
Each module is one chapter of the book, imported here in book order (a module may use only
the names of the modules above it), and every public name is re-exported.
"""

from cribs.basics import (
    ALPHABET, caesar, chunks, columns, grouped, letters, ngrams, shift, show_grid, to_letter,
    to_number,
)
from cribs.clues import bars, clues, divisors, doubled_pairs, ioc, symbols
from cribs.frequency import ENGLISH, best_shift, by_frequency, chi_squared, substitute
from cribs.keys import affine, affine_decrypt, affine_keys
from cribs.coincidence import average_ioc, friedman, vigenere, vigenere_decrypt
from cribs.repeats import autokey_decrypt, beaufort, factor_table, find_key, gaps, repeats, where
from cribs.data import FLOOR, QUADGRAMS, WORDS
from cribs.patterns import candidates, drag, keyword_alphabet, pattern, stacked_pairs
from cribs.transposition import (
    CONTACTS, block_order, columnar_order, contacts, key_order, pick, rail_order, unpick,
)
from cribs.scoring import annealing, climb, fitness, make_scores, swapped, uphill
from cribs.pairs import (
    cell, hill, hill_crib, hill_inverse, playfair, playfair_pair, playfair_ready, polybius,
    row_col, square,
)

__all__ = [
    # the primer
    "ALPHABET", "chunks", "grouped", "show_grid", "columns", "ngrams", "letters", "to_number",
    "to_letter", "shift", "caesar",
    # 01
    "symbols", "divisors", "ioc", "doubled_pairs", "bars", "clues",
    # 02
    "ENGLISH", "chi_squared", "best_shift", "substitute", "by_frequency",
    # 03
    "affine", "affine_decrypt", "affine_keys",
    # 04
    "vigenere", "vigenere_decrypt", "average_ioc", "friedman",
    # 05
    "where", "repeats", "gaps", "factor_table", "find_key", "beaufort", "autokey_decrypt",
    # 06
    "pattern", "candidates", "keyword_alphabet", "drag", "stacked_pairs", "WORDS",
    # 07
    "pick", "unpick", "key_order", "rail_order", "columnar_order", "block_order", "CONTACTS",
    "contacts",
    # 08
    "make_scores", "QUADGRAMS", "FLOOR", "fitness", "swapped", "uphill", "annealing", "climb",
    # 09
    "square", "polybius", "row_col", "cell", "playfair_pair", "playfair", "playfair_ready",
    "hill", "hill_inverse", "hill_crib",
]
