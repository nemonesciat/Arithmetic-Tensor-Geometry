"""XLVII: direct evolution and independent exact integer coefficient checks."""
from itertools import product
from math import gcd, comb


def catalans(n):
    c = 1
    for j in range(n):
        yield c
        c = c * (4*j+2) // (j+2)


def scan(x, m):
    y, z = [], []
    for t in range(2*len(x)):
        (z if t%2 else y).append(x[t//2])
        x = [(v + (x[i-1] if i else 0)) % m for i,v in enumerate(x)]
    return y, z


def direct():
    count = 0
    for m, n in [(2,12),(3,8),(4,6),(6,5),(8,4),(9,4),(12,4)]:
        c = list(catalans(n))
        for seed in product(range(m),repeat=n):
            y,z = scan(seed,m)
            assert all(z[j] == sum(c[j-i]*y[i] for i in range(j+1)) % m
                       for j in range(n))
            count += 1
    print("seeds", count)


def check_rows():
    rows = 0
    limit = 26000
    for p,a in [(2,1),(2,2),(2,3),(3,1),(3,2),(5,1),(7,1)]:
        q = p**a
        c = [v%q for v in catalans(limit)]
        for k in range(2*a, 20, 2*a):
            if p**k >= limit:
                break
            data = [p**b for b in range(a,k,a*2)]
            for d in data:
                j = p**k - 1 + d
                if j >= limit:
                    break
                assert gcd(c[j-d],q) == 1
                assert all(c[j-e] == 0 for e in data if e != d)
                rows += 1
        for power in range(1, 19):
            n = p**power
            if n > limit:
                break
            pos = [p**b for b in range(a,power,2*a)]
            hidden = {i+j for i in pos for j in range(n-i) if c[j]}
            if power >= 6:
                print("modulus, sites, erased even, potentially erased odd",
                      q, n, len(pos), len(hidden))
    print("isolating rows", rows)


def hankel():
    # Split Dyck paths after an odd number of steps.
    c = list(catalans(128))
    L = [[comb(2*i+1,i-k) - (comb(2*i+1,i-k-1) if i>k else 0)
          for k in range(i+1)] for i in range(64)]
    for i in range(64):
        assert L[i][-1] == 1
        for j in range(64):
            assert sum(a*b for a,b in zip(L[i],L[j])) == c[i+j+1]
    print("Hankel factor entries", 64**2)


def feedback():
    # Two stored readings determine the next four sites' retention decisions.
    n = 580
    data = [4,16,64,256]
    targets = {11:4,47:16,131:4,575:64}
    base = [0]*n
    for j in range(4,n,4):
        base[j-3] = int(j in data)
        base[j-2] = int(j+3 not in targets and any(
            d <= j+3 and (j+4-d).bit_count() == 1 for d in data))

    def observe(y):
        # Invert the even trace, then run the local automaton forward.
        seed = 0
        for i, value in enumerate(y):
            t = 2*i
            state = seed
            while t:
                state ^= state << (t & -t)
                t &= t-1
            seed |= (value ^ ((state >> i) & 1)) << i
        u,v = scan([(seed >> i) & 1 for i in range(n)],2)
        assert u == y
        a = b = 0
        kept = {}
        for j in range(0,n,4):
            for r in range(4):
                if not (a and r==0):
                    kept[2*(j+r)] = u[j+r]
                if not ((a and r in (0,1)) or (b and r==3)):
                    kept[2*(j+r)+1] = v[j+r]
            a,b = kept[2*(j+1)],kept[2*(j+2)]
        return kept

    ref = observe(base)
    for bits in product(range(2),repeat=len(data)):
        y = base.copy()
        for d, bit in zip(data,bits):
            y[d] = bit
        out = observe(y)
        assert out.keys() == ref.keys()
        assert {t for t in ref if out[t] != ref[t]} == {
            2*j+1 for j,d in targets.items() if y[d]}
    print("feedback assignments", 2**len(data))


if __name__ == "__main__":
    direct()
    check_rows()
    hankel()
    feedback()
