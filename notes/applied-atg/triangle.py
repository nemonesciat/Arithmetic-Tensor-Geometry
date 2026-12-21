"""Exact integer support checks for the three-site exercise. Python 3."""
from collections import defaultdict
from itertools import product
from math import log2


def survivors(m, steps):
    # Local dictionaries send an allowed basis pair to its proposed label.
    a, b, c = {}, {}, {}
    for i, d in product(range(m), steps):
        j, k = i + d, i + 2*d
        a[i, k] = b[i, j] = c[j, k] = (i, d)
    good, bad = [], []
    for i, j, k in product(range(3*m), repeat=3):
        if (i, k) in a and (i, j) in b and (j, k) in c:
            labels = a[i, k], b[i, j], c[j, k]
            (good if len(set(labels)) == 1 else bad).append(labels)
    assert sorted(x[0] for x in good) == sorted(product(range(m), steps))
    return good, bad


def largest_sphere(h):
    # Count by squared length without enumerating h**h vectors.
    counts = {0: 1}
    for _ in range(h):
        nxt = defaultdict(int)
        for length, count in counts.items():
            for d in range(h):
                nxt[length + d*d] += count
        counts = nxt
    assert sum(counts.values()) == h**h
    return max(counts.values())


if __name__ == "__main__":
    for steps in [(0, 2), (0, 1, 2)]:
        good, bad = survivors(5, steps)
        print(steps, "diagonal", len(good), "unwanted", len(bad), "example", bad[:1])
        assert bool(bad) == (1 in steps)
    for h in (2, 3, 4, 8, 16, 32):
        m = (2*h)**h
        bits = (m * largest_sphere(h)).bit_length() - 1
        print("digits", h, "bits", bits, "cost/bit", round(12*log2(3*m)/bits, 4))
