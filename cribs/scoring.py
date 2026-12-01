"""Guide 08, Scoring and hill climbing: how English a text looks, and climbing towards the key."""

from collections import Counter
from math import log10
from random import random, sample
from cribs import FLOOR, QUADGRAMS, ngrams


def make_scores(sample_text, n=4):
    """log10 of each n-gram's share, and a floor for unseen n-grams."""
    counts = Counter(ngrams(sample_text, n))
    total = sum(counts.values())
    scores = {g: log10(c / total) for g, c in counts.items()}
    return scores, log10(0.1 / total)


def fitness(text):
    """Its quadgram scores added up: the nearer 0, the more English."""
    return sum(QUADGRAMS.get(q, FLOOR) for q in ngrams(text, 4))


def swapped(key):
    """key with two of its letters, picked at random, swapped."""
    a, b = sample(key, 2)
    return key.translate(str.maketrans(a + b, b + a))


def uphill(change, progress):
    """Hill climbing's rule: keep a new key only if it scores better."""
    return change > 0


def annealing(change, progress, hot=30, cold=0.3):
    """Annealing: sometimes keep a worse key, less often as it cools."""
    temperature = hot * (cold / hot) ** progress
    return change > 0 or random() < 10 ** (change / temperature)


def climb(text, decrypt, key, accept=uphill, move=swapped, steps=4000):
    """Change the key bit by bit, keeping the changes accept allows."""
    best = fitness(decrypt(text, key))
    for step in range(steps):
        new = move(key)
        change = fitness(decrypt(text, new)) - best
        if accept(change, step / steps):
            key, best = new, best + change
    return key, best
