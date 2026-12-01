"""Every worked example of the book's guides, as asserts: the package must give the book's numbers.

The texts are the guides' own worked examples (from the book's figure programs), so a change
that moves a number the book prints fails here first.
"""

import ast
import inspect
import random
from itertools import permutations
from pathlib import Path

import pytest

import cribs

# --- the texts of the worked examples --------------------------------------------------------

CAESAR_02 = (
    "PGPCJXZCYTYRESPMLVPCZYZFCDECPPEDPWWDESPQTCDEWZLQZQESPOLJEZLWLCRPMWLNVNCZHESPNCZHHLTEDZYESP"
    "HTYOZHDTWWLYOALJDHTESLDSTYJMFEEZYESLETEQZFYODZXPHSPCPTYESPEZHY"
)
AFFINE_PLAIN_03 = (
    "THESECRETMEETINGISSETFORTENTONIGHTATTHEEASTGATEBRINGTHELETTERTHETORCHANDTHESTREETMAPANDTELLNOBODYWHEREWEAREGOING"
)
LIGHTHOUSE_04 = cribs.letters(
    "the lighthouse keeper had not spoken to anyone for three weeks when the boat finally "
    "came. it brought flour, oil, a stack of letters and a small wooden box with no name on "
    "it. inside the box was a brass key and a note that said only this: the light is not "
    "what it seems. look under the seventh step at midnight and tell no one what you find there."
)
MILL_05 = cribs.letters(
    "meet me at the old mill at nine. bring the map and the lamp. the map shows the path "
    "from the old mill to the river, and the river leads to the cave. if the path is flooded, "
    "wait at the old mill until dawn and then follow the river north. do not light the lamp "
    "until you reach the cave."
)
PROFESSOR_06 = cribs.letters(
    "at nine the professor left the museum by the east door. the map is hidden inside the "
    "clock in his study. find it before the guards return at dawn"
)
SUBMARINE_06 = cribs.letters(
    "the submarine will surface near the north pier soon after dark. bring the signal lamp "
    "and wait by the old crane"
)
DIARY_08 = cribs.letters(
    "The old lighthouse keeper had kept a diary for forty years. Every night he wrote down "
    "the weather, the ships that passed and the strange lights he sometimes saw far out at "
    "sea. When he died, his granddaughter found the diary in a locked chest. Most of it was "
    "ordinary, but the last ten pages were written in a code she had never seen before, and "
    "she was sure they hid a secret."
)


def by_substitution(text, key):
    """Decrypt a substitution whose cipher alphabet is key."""
    return cribs.substitute(text, key, cribs.ALPHABET)


# --- the primer -----------------------------------------------------------------------------


def test_primer():
    assert cribs.chunks("ABCDEFG", 3) == ["ABC", "DEF", "G"]
    assert cribs.grouped("ABCDEFGHIJKL") == "ABCDE FGHIJ KL"
    assert cribs.columns("ABCDEFG", 3) == ["ADG", "BE", "CF"]
    assert cribs.ngrams("ABCD", 2) == ["AB", "BC", "CD"]
    assert cribs.letters("Meet me, at 9!") == "MEETMEAT"
    assert (cribs.to_number("C"), cribs.to_letter(26), cribs.to_letter(-1)) == (2, "A", "Z")
    assert cribs.caesar("HELLO", 3) == "KHOOR"
    assert cribs.caesar(cribs.caesar("HELLO", 3), -3) == "HELLO"
    t = cribs.caesar("THEREISNOTHINGTHEREEXCEPTTHESEA", 5)
    assert max(range(26), key=lambda k: cribs.caesar(t, -k).count("E")) == 5


def test_show_grid_and_bars(capsys):
    cribs.show_grid("ABCDEFG", 3)
    cribs.bars("ABA")
    assert capsys.readouterr().out == "A B C\nD E F\nG\nA ##\nB #\n"


# --- 01 -------------------------------------------------------------------------------------


def test_01_clues():
    assert cribs.symbols("BA A\nC") == "ABC"
    assert cribs.divisors(12) == [2, 3, 4, 6, 12]
    assert cribs.doubled_pairs("AABCDD") == 2
    found = cribs.clues(LIGHTHOUSE_04)
    assert found["length"] == 271 and found["divisors"] == [271]
    assert set(found) == {"symbols", "length", "divisors", "commonest", "ioc", "doubled pairs"}


# --- 02 -------------------------------------------------------------------------------------


def test_02_best_shift_and_chi_squared():
    k = cribs.best_shift(CAESAR_02)
    assert k == 11
    assert round(cribs.chi_squared(cribs.caesar(CAESAR_02, -k)), 1) == 14.6


def test_02_substitution():
    assert cribs.substitute("HELLO", "HL", "jm") == "jEmmO"
    assert cribs.by_frequency("ABBCCC") == "CBA"


# --- 03 -------------------------------------------------------------------------------------


def test_03_affine():
    assert cribs.affine("THE", 11, 6) == "HFY"
    assert len(cribs.affine_keys()) == 312
    c = cribs.affine(AFFINE_PLAIN_03, 11, 6)
    assert cribs.affine_decrypt(c, 11, 6) == AFFINE_PLAIN_03
    assert [k for k in cribs.affine_keys() if cribs.affine("ET", *k) == "YH"] == [(11, 6)]
    best = min(cribs.affine_keys(), key=lambda k: cribs.chi_squared(cribs.affine_decrypt(c, *k)))
    assert best == (11, 6)


# --- 04 -------------------------------------------------------------------------------------


def test_04_index_of_coincidence():
    c = cribs.vigenere(LIGHTHOUSE_04, "STORM")
    assert len(c) == 271
    assert cribs.vigenere_decrypt(c, "STORM") == LIGHTHOUSE_04
    assert round(cribs.ioc(c), 3) == 0.042
    averages = {n: cribs.average_ioc(c, n) for n in range(1, 11)}
    assert sorted(averages, key=averages.get)[-2:] in ([5, 10], [10, 5])
    assert round(cribs.friedman(c), 1) == 8.1


# --- 05 -------------------------------------------------------------------------------------


def test_05_repeats_and_key():
    c = cribs.vigenere(MILL_05, "BRIDGE")
    assert cribs.where("ABCABC", "BC") == [1, 4]
    assert cribs.repeats("ABCXABC") == {"ABC": [0, 4]}
    table = cribs.factor_table(cribs.gaps(c))
    assert max(table, key=table.get) in (2, 3, 6)
    assert table[6] == table[3] or table[6] > 0
    assert cribs.find_key(c, 6) == "BRIDGE"


def test_05_beaufort_and_autokey():
    b = cribs.beaufort(MILL_05, "BRIDGE")
    assert cribs.beaufort(b, "BRIDGE") == MILL_05
    gaps = cribs.gaps(b)
    assert len(gaps) == 21 and sum(g % 6 == 0 for g in gaps) == 17
    a = cribs.vigenere(MILL_05, "BRIDGE" + MILL_05)
    assert cribs.autokey_decrypt(a, "BRIDGE") == MILL_05


# --- 06 -------------------------------------------------------------------------------------


def test_06_patterns():
    assert cribs.pattern("THAT") == "ABCA"
    assert cribs.pattern("LETTER") == "ABCCBD"
    assert cribs.keyword_alphabet("GUARDIAN") == "GUARDINOPQSTVWXYZBCEFHJKLM"
    assert cribs.candidates("SDDYDB", cribs.WORDS) == ["SEEMED", "ASSIST", "DEEPER", "KEEPER", "PEERED"]
    assert len(cribs.WORDS) == 5000


def test_06_drag_and_stacked_pairs():
    c = cribs.vigenere(PROFESSOR_06, "FALCON")
    assert cribs.drag(c, "PROFESSOR").index("CONFALCON") == 9  # the guide's position 10, counting from 1
    trans = cribs.pick(SUBMARINE_06, cribs.columnar_order(len(SUBMARINE_06), "CORAL"))
    assert len(trans) == 90 and trans.startswith("SR")
    assert cribs.stacked_pairs("SUBMARINE", 5) == ["SR", "UI", "BN", "ME"]
    found = {w: sum(p in trans for p in cribs.stacked_pairs("SUBMARINE", w)) for w in range(2, 8)}
    assert found == {2: 3, 3: 2, 4: 0, 5: 4, 6: 0, 7: 1}


# --- 07 -------------------------------------------------------------------------------------


def test_07_transposition():
    rail = cribs.pick("THEOWLFLIESATMIDNIGHT", cribs.rail_order(21, 3))
    assert rail == "TWITNT" + "HOLLEAMDIH" + "EFSIG"
    assert cribs.unpick(rail, cribs.rail_order(21, 3)) == "THEOWLFLIESATMIDNIGHT"
    assert cribs.key_order("TIGER") == [3, 2, 1, 4, 0]
    assert cribs.pick("LOOKUNDERTHEBIGSTONE", cribs.block_order(20, [1, 3, 0, 2])) == "OKLONEUDTERHISBGOETN"


def test_07_strips():
    plain = "MEETTHEQUEENATTHEBRIDGEATNOONBRINGTHEMAP"
    c = cribs.pick(plain, cribs.columnar_order(40, "TIGER"))
    assert cribs.unpick(c, cribs.columnar_order(40, "TIGER")) == plain
    best = max(permutations(range(5)), key=lambda o: cribs.contacts(cribs.unpick(c, cribs.columnar_order(40, o))))
    strips = cribs.chunks(c, 8)  # the strips A to E, in the order of the ciphertext
    order = [cribs.columnar_order(40, best)[i * 8] % 5 for i in range(5)]
    assert "".join("ABCDE"[order.index(col)] for col in range(5)) == "ECBAD"
    assert len(strips) == 5


# --- 08 -------------------------------------------------------------------------------------


def test_08_scores():
    assert round(cribs.FLOOR, 2) == -7.68
    assert round(cribs.fitness("THEWINDBLEW"), 2) == -32.46
    assert round(cribs.fitness("WTNHBIEDLWE"), 2) == -56.39
    key = "QWERTYUIOPASDFGHJKLZXCVBNM"
    per_quadgram = lambda t: round(cribs.fitness(t) / (len(t) - 3), 2)  # noqa: E731
    assert per_quadgram(DIARY_08) == -4.04
    assert per_quadgram(cribs.substitute(DIARY_08, cribs.ALPHABET, key)) == -7.35
    scores, floor = cribs.make_scores("ABCDABCD")
    assert set(scores) == {"ABCD", "BCDA", "CDAB", "DABC"} and floor < min(scores.values())


def test_08_climbs():
    assert len(DIARY_08) == 297
    key = "QWERTYUIOPASDFGHJKLZXCVBNM"
    c = cribs.substitute(DIARY_08, cribs.ALPHABET, key)
    random.seed(1)
    swapped = cribs.swapped(cribs.ALPHABET)
    assert sorted(swapped) == list(cribs.ALPHABET) and sum(a != b for a, b in zip(swapped, cribs.ALPHABET)) == 2
    assert cribs.uphill(1, 0.5) and not cribs.uphill(-1, 0.5)
    solved = 0
    for seed in range(6):
        random.seed(seed)
        start = "".join(random.sample(cribs.ALPHABET, 26))
        found, score = cribs.climb(c, by_substitution, start, accept=cribs.annealing, steps=8000)
        solved += by_substitution(c, found) == DIARY_08
    assert solved >= 1


# --- 09 -------------------------------------------------------------------------------------


def test_09_squares():
    assert cribs.square() == "ABCDEFGHIKLMNOPQRSTUVWXYZ"
    assert cribs.polybius("HELLO") == "23 15 31 31 34"
    sq = cribs.square("LANTERN")
    assert sq == "LANTERBCDFGHIKMOPQSUVWXYZ"
    ready = cribs.playfair_ready("the balloon will rise at noon")
    assert cribs.playfair(cribs.playfair(ready, sq), sq, -1) == ready
    assert cribs.row_col("B", sq) == (1, 1) and cribs.cell(5, 6, sq) == "A"


def test_09_hill():
    plain = cribs.letters("dear agent the papers are hidden inside the clock tower")
    key = (5, 8, 17, 3)
    c = cribs.hill(plain, key)
    assert c[:4] == "VLGZ"
    assert cribs.hill_inverse(key) == (9, 2, 1, 15)
    assert cribs.hill(c, cribs.hill_inverse(key)) == plain


@pytest.mark.slow
def test_09_hill_crib():
    assert cribs.hill_crib("DEAR", "VLGZ") == [(5, 8, 17, 3)]


# --- the house rule: short functions --------------------------------------------------------

MAX_BODY_LINES = 7


def _body_lines(fn):
    """Lines of fn's body, its docstring left out (read from its module's syntax tree)."""
    module = ast.parse(inspect.getsource(inspect.getmodule(fn)))
    tree = next(n for n in module.body if isinstance(n, ast.FunctionDef) and n.name == fn.__name__)
    body = tree.body[1:] if ast.get_docstring(tree) else tree.body
    return body[-1].end_lineno - body[0].lineno + 1


def test_every_function_is_short():
    long = {name: _body_lines(fn) for name in cribs.__all__ if inspect.isfunction(fn := getattr(cribs, name))}
    assert {n: k for n, k in long.items() if k > MAX_BODY_LINES} == {}


def test_every_name_is_exported_once():
    assert len(cribs.__all__) == len(set(cribs.__all__)) == 68
    assert all(hasattr(cribs, n) for n in cribs.__all__)


# --- the house rule: lines a reader can copy -------------------------------------------------

MAX_LINE = 72  # the book prints each function's source; longer lines wrap in its PDF and break a paste


def test_every_printed_line_is_short():
    """Every line of a function or a table the book spells out is at most MAX_LINE characters."""
    long = []
    for path in sorted(Path(cribs.__file__).parent.glob("*.py")):
        if path.name in ("__init__.py", "data.py"):  # never printed: the book imports these
            continue
        lines = path.read_text(encoding="utf-8").splitlines()
        for node in ast.parse("\n".join(lines)).body:
            if isinstance(node, (ast.FunctionDef, ast.Assign)):
                long += [f"{path.name}:{i + 1}" for i in range(node.lineno - 1, node.end_lineno) if len(lines[i]) > MAX_LINE]
    assert long == []
