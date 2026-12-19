"""Checks for Paper IV. No external dependencies."""
from collections import Counter
from itertools import product
from positive import tensor, R


def parity():
    # Boolean quadratic coefficients in the order x,y,z,xy,xz,yz.
    masks = [s | ((s & 1)*(s & 2) << 2) | ((s & 1)*(s & 4) << 2)
             | ((s & 2)*(s & 4) << 2) for s in range(8)]
    rows = [[(x & a).bit_count() % 2 for x in masks] for a in range(64)]
    counts = Counter()
    for a, b, c in product(rows, repeat=3):
        def f(y):
            return a[y]+2*b[y]+4*c[y]

        def invertible(y):
            # The polar form gives the differential in characteristic two.
            image = {f(y ^ z) ^ f(y) ^ f(z) for z in range(8)}
            return len(image) == 4 and f(y) not in image

        def nilpotent_return():
            # Two turns test nilpotence on the two-dimensional tangent
            # quotient. Polarization kills the radial vector.
            for z in (1, 2, 4):
                for y in cycle*2:
                    z = f(y ^ z) ^ f(y) ^ f(z)
                if z not in (0, x):
                    return False
            return True

        path = []
        x = 7
        while x not in path:
            path.append(x)
            x = f(x)
        cycle = path[path.index(x):]
        if not x:
            counts['zero'] += 1
        elif any(y.bit_count() % 2 for y in cycle):
            counts['odd return'] += 1
        elif len(cycle) == 3:
            counts['three-cycle'] += 1
        elif all(invertible(y) for y in cycle):
            counts['invertible return', len(cycle)] += 1
        elif not nilpotent_return():
            counts['rank one nonnilpotent', len(cycle)] += 1
        else:
            counts['unresolved primitive', len(cycle)] += 1
    assert sum(counts.values()) == 2**18
    print(counts, flush=True)


def compare(p):
    w, _, _ = tensor(p)
    v, _, _ = tensor(p, alternating=True)
    diff = {(i,j,k): z-y for (i,j,k,z), (_,_,_,y) in zip(w,v)}
    assert any(diff.values())
    assert all(d == -diff[i,k,j] for (i,j,k),d in diff.items())
    print(p, 'positive units and skew difference checked', flush=True)
    return w, v


def layered(weights, low):
    # Values below 256 are certified exactly. A residue zero would
    # need greater precision and is rejected here.
    mod = 2**256
    def valuation(x):
        x %= mod
        assert x
        return (x & -x).bit_length()-1
    W = [[[0]*16 for _ in R] for _ in R]
    for i,j,k,c in weights:
        W[i][j][k] = c % mod
    cols = [[W[a][j][k] for a in R] for j,k in product(R,repeat=2)]
    sums = [sum(map(sum, layer)) % mod for layer in W]
    initial = [valuation(t) for t in sums]
    # For visible layers separated by two edges, calculate all 16^5
    # valuations by precontracting one side. Test a uniform minimum.
    ranges = []
    for layer in W:
        costs = []
        for x in cols:
            tmp = [sum(row[j]*x[j] for j in R) % mod for row in zip(*layer)]
            costs.extend(valuation(sum(a*b for a,b in zip(tmp,y))) for y in cols)
        ranges.append((min(costs),max(costs)))
    print('bottom', initial, 'two-level ranges', ranges, flush=True)
    assert initial == [44]*16 and ranges == [(low,93)]*16


if __name__ == '__main__':
    parity()
    base, variant = compare(2)
    layered(base, 93)
    layered(variant, 15)
    for p in (3,5):
        compare(p)
