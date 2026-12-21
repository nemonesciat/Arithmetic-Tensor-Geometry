"""Finite checks for the integer sensor example. Run with Python 3."""
from itertools import combinations, product
from math import gcd

slopes = (0, 2, 5)
for size in (2, 3):
    for ts in combinations(slopes, size):
        d = gcd(*(t - ts[0] for t in ts))
        print("slopes", ts, "scale", d)
        for p in (2, 3, 5):
            modulus = p**2
            # Kernel size is the ambiguity of every nonempty output fibre.
            kernel = [(x, y) for x, y in product(range(modulus), repeat=2)
                      if all((x + t*y) % modulus == 0 for t in ts)]
            assert len(kernel) == gcd(modulus, d)
            assert all(d*x % modulus == d*y % modulus == 0 for x, y in kernel)

# Includes every possible improvement over coefficient cost four.
choices = [(sum(map(abs, a)), a) for a in product(range(-4, 5), repeat=3)
           if sum(a) == 0 and sum(t*c for t, c in zip(slopes, a)) == 1]
assert min(choices) == (4, (1, -2, 1))
print("best integer noise bound and decoder", min(choices))
