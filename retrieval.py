"""Measure source overlap in a small nearest-neighbor retrieval experiment."""
from collections import Counter
from math import hypot
from statistics import mean

# Each incident produces two reports. The incident ID carries no class meaning.
CASES = [
    ("a", "session", "expired", "timeout"),
    ("b", "session", "expired", "timeout"),
    ("c", "session", "revoked", "denied"),
    ("d", "ledger", "orphan", "rollback"),
    ("e", "ledger", "orphan", "rollback"),
    ("f", "ledger", "replaced", "missing"),
]


def encode(key, symptom, include_id):
    tokens = Counter([symptom])
    if include_id:
        tokens[key] = 2
    return tokens


def cosine(a, b):
    return sum(a[t] * b[t] for t in a) / (hypot(*a.values()) * hypot(*b.values()))


def evaluate(grouped, include_id):
    scores = []
    for key, label, _, query in CASES:
        q = encode(key, query, include_id)
        candidates = [(cosine(q, encode(k, word, include_id)), target)
                      for k, target, first, second in CASES
                      if not grouped or k != key
                      for word in (first, second) if k != key or word == first]
        best = max(score for score, _ in candidates)
        # Expected accuracy under uniform tie-breaking, independent of row order.
        scores.append(mean(target == label for score, target in candidates if score == best))
    return mean(scores)


if __name__ == "__main__":
    for grouped in (False, True):
        for ids in (True, False):
            print("grouped", grouped, "IDs", ids, f"{evaluate(grouped, ids):.1%}")
