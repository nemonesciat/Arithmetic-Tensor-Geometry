"""Exact path multiplicities for the third-cumulant comparison."""
from fractions import Fraction
from math import exp, pi, sqrt


def extend(a, law):
    b = [0]*(len(a)+3)
    for i, c in enumerate(a):
        for j in law:
            b[i+j] += c
    return b


def truncated(a, k):
    return sum(min(i, k)*c for i, c in enumerate(a))


x, y = [1], [1]
for n in range(1, 401):
    x = extend(x, (0, 0, 2, 2, 2, 3))
    y = extend(y, (0, 1, 1, 1, 3, 3))
    if n in (4, 16, 64, 144, 256, 400):
        k = 3*n//2 + int(sqrt(n))
        gap = Fraction(truncated(x, k)-truncated(y, k), 6**n)
        assert gap > 0
        assert truncated(x, 3*n//2) == truncated(y, 3*n//2)
        print(n, k, float(gap))
v = 5/4
print('predicted limit', exp(-1/(2*v))/(6*v*sqrt(2*pi*v)))
