"""Paper XVI draft 2. Independent integer orbit and residue checks."""
from itertools import product
from math import gcd
from collections import Counter


def valuation(n, p):
    assert n > 0
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def check_orbit(p, word, steps):
    x, y, z = 1, 1, p
    c, t = 0, 1
    for j in range(steps):
        letter = word[j % len(word)]
        if letter == 'R':
            x, y, z = x*y, y*y, z*z
        elif letter == 'U':
            x, y, z = x*x, x*(x+y), z*z
        else:
            assert letter == 'F'
            x, y, z = x*y, y*(x+y), z*z
        c = 2*c + (valuation(t, p) if letter != 'U' else 0)
        t += int(letter != 'R')
        assert y == x*t and gcd(x, y, z) == p**c
        assert valuation(z, p)-valuation(x, p) >= 1


def slots(p, word):
    b = word.count('U')
    if not b:
        return
    g = p**valuation(b, p)
    for i, a in enumerate(word):
        if a == 'R':
            c = 1+word[:i].count('U')
            for k in range(1, 5):
                m = p**k
                hits = sum((b*j+c) % m == 0 for j in range(m))
                assert hits == (min(g, m) if c % min(g, m) == 0 else 0)


def typical(r):
    # Exact distribution of two independent older runs, modulo translation.
    m = 3**r
    h = m//3
    counts = [1]+[0]*(m-1)
    for j in range(2*h):
        w = pow(4, j, m)
        counts = [a+counts[(i-w) % m] for i, a in enumerate(counts)]
    expected = (4**h-1)//m
    assert Counter(counts) == Counter({expected: m-1, expected+1: 1})


if __name__ == '__main__':
    total = 0
    for p in (2, 3, 5, 7):
        check_orbit(p, 'F', 13)
        for length in range(1, 7):
            for letters in product('RU', repeat=length):
                word = ''.join(letters)
                check_orbit(p, word, 10)
                slots(p, word)
                total += 1
    for r in range(1, 7):
        typical(r)
    print(total, "word/prime checks, 4 autonomous orbits, 6 exact distributions")
