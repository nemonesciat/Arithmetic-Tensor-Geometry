"""Exact rationality exception survey and certified finite pulse prefixes, Paper XVII."""
from math import gcd
from fractions import Fraction as Q


def step(x, y):
    return 2*y*(x+2*y), x*(y-x)


def primitive(x, y):
    g = gcd(x, y)
    if x < 0 or (x == 0 and y < 0):
        g = -g
    return (x//g, y//g)


def exceptions():
    # Projective height above 96 escapes, as proved in the paper.
    states = {(x, y) for x in range(1, 97) for y in range(-96, 97)
              if gcd(x, y) == 1} | {(0, 1)}
    print("initial candidates", len(states))
    while True:
        keep = {s for s in states if primitive(*step(*s)) in states}
        print("remaining", len(keep))
        if states == keep:
            break
        states = keep
    assert states == {(0,1),(1,-1),(1,0),(1,1),(2,-1),(4,1)}
    rates = {(0,1): Q(4,3), (1,-1): Q(1), (1,0): Q(2,3),
             (1,1): Q(5,6), (2,-1): Q(7,6), (4,1): Q(3,2)}
    for s in states:
        u = step(*s)
        g = gcd(*u)
        e = (g & -g).bit_length()-1
        assert 2*rates[s] == e+rates[primitive(*u)]
    print("verified rates", rates)


def pulses(n, y=2):
    # Primitive input. Each division loses at most two bits.
    bits = 2*n+3
    x = 1
    out = []
    for _ in range(n):
        x, y = step(x, y)
        e = ((x | y) & -(x | y)).bit_length()-1
        assert 0 <= e <= 2
        out.append(e)
        bits -= e
        mask = (1 << bits)-1
        x, y = (x >> e) & mask, (y >> e) & mask
    return bytes(out)


def first_repeat(w, h):
    seen = set()
    for i in range(len(w)-h+1):
        if w[i:i+h] in seen:
            return i
        seen.add(w[i:i+h])


def tradeoffs():
    fib = [0, 1]
    for _ in range(18):
        fib.append(fib[-1]+fib[-2])
    for m in range(1, 13):
        words = [pulses(m, y) for y in range(1 << m)]
        for k in range(m+1):
            largest = max(len(set(words[r::1 << k])) for r in range(1 << k))
            assert largest == fib[m-k+2]
    print("90 precision/horizon checks passed")
    print("horizon 16 bit costs", [(fib[18-k]-1).bit_length() for k in range(0,17,4)])


if __name__ == '__main__':
    tradeoffs()
    exceptions()
    w = pulses(8192)
    print("initial pulses", list(w[:24]))
    print("horizon and first repeated start", [(h, first_repeat(w, h))
          for h in (4, 8, 12, 16, 20, 24, 32, 64)])
