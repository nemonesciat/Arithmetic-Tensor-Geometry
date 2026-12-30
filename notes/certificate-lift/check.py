"""Exhaustive, direct enumeration of binary linear readings. Python 3.10+."""
from itertools import product
from functools import lru_cache


@lru_cache(None)
def span(cols):
    sub = {0}
    for c in cols:
        sub |= {x ^ c for x in sub}
    return frozenset(sub)


def inspect(n, menu, B):
    states = range(1 << n)
    rows, prices = zip(*menu)
    masks = [sum(1 << i for i, v in enumerate(rows) if (v & x).bit_count() % 2)
             for x in states]
    top = (1 << len(menu)) - 1
    K = [frozenset(x for x in states if not masks[x] & s) for s in range(top+1)]
    assert K[top] == {0}
    price = [sum(c for i, c in enumerate(prices) if s >> i & 1) for s in range(top+1)]
    cert = [s for s, k in enumerate(K) if k <= B]
    bases = [s for s, k in enumerate(K) if k == {0}]
    C = min(price[s] for s in cert)
    P = min(price[s] for s, k in enumerate(K) if k & B == {0})
    J = min(price[s] for s in bases)
    cheap = [sum(1 << i for i, c in enumerate(prices) if c <= t)
             for t in range(max(prices))]
    def area(s, space):
        return sum(len(K[s | t] & space).bit_length()-1 for t in cheap)
    full = frozenset(states)
    D = sum(len({min(x ^ y for y in B) for x in K[t]}).bit_length()-1 for t in cheap)
    assert J == area(0, full) == P+D and P == area(0, B)
    staged = []
    for s in cert:
        R = min(price[s | a] for a in bases) - price[s]
        assert R == area(s, full)
        assert price[s]-D == (price[s]+R-J) + (P-R)
        assert D <= J-R <= price[s] and R <= P
        if price[s] == C:
            staged.append(C+R)
    return C, P, J, D, min(staged)


def main():
    spaces = {span(tuple(i+1 for i in range(7) if mask >> i & 1)) for mask in range(128)}
    cases = 0
    for prices in product(range(3), repeat=7):
        menu = [(i+1, c) for i, c in enumerate(prices) if c]
        if len(span(tuple(v for v, _ in menu))) != 8:
            continue
        for B in spaces:
            inspect(3, menu, B)
            cases += 1
    print(cases, "spanning menu and subspace pairs in dimension three")
    for n in range(3, 11):
        h = (1 << n)-1
        B = {x for x in range(1 << n) if x.bit_count() % 2 == 0}
        rows = [(1 << i, 1) for i in range(n)] + [(h, n-1)]
        a = inspect(n, rows, B)
        rows[-3] = (3 << (n-2), 1)
        b = inspect(n, rows, B)
        assert a == (n-1, n-1, n, 1, 2*n-2) and b == (*a[:4], n)
        print(n, a, b)


if __name__ == "__main__":
    main()
