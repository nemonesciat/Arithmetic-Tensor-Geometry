"""Small binary audits. Python 3.10+, standard library only."""
from functools import lru_cache
from itertools import combinations, permutations, product
from collections import Counter


@lru_cache(None)
def span(rows):
    out = {0}
    for v in rows:
        out |= {x ^ v for x in out}
    return frozenset(out)


def masks(rows):
    for n in range(len(rows) + 1):
        yield from combinations(rows, n)


def dim(U):
    return len(U).bit_length() - 1


def hit(rows, x):
    return tuple((v & x).bit_count() % 2 for v in rows)


def audit():
    spaces = {span(rows) for rows in masks(tuple(range(1, 8)))}
    ordered = {U: [v for v in permutations(sorted(U - {0}), dim(U)) if span(v) == U]
               for U in spaces}
    cases = 0
    for prices in product(range(3), repeat=7):
        rows = tuple(i+1 for i, c in enumerate(prices) if c)
        if len(span(rows)) != 8:
            continue
        plans = sorted((sum(prices[i-1] for i in s), span(s)) for s in masks(rows))
        for U in spaces:
            r = dim(U)
            # Test every distinct attainable rank against one common prefix order.
            best = {}
            for cost, S in plans:
                best.setdefault(dim(S & U), (cost, S & U))
            assert len(best) == r+1
            def passes(v):
                for d, (_, H) in best.items():
                    for k in range(r+1):
                        if dim(H & span(v[:k])) != max(0, d+k-r):
                            return False
                return True
            assert any(passes(v) for v in ordered[U])
            cases += 1
    print(cases, "weighted menu/record pairs, all prefixes")


def game():
    cases = 0
    for U in {span(rows) for rows in masks(tuple(range(1, 8)))}:
        labels = [hit(sorted(U), x) for x in range(8)]
        for prices in product((1, 2), repeat=3):
            @lru_cache(None)
            def opt(X, b):
                # Best number correct in a cell with b remaining price.
                ans = max(Counter(labels[x] for x in X).values(), default=0)
                for i, p in enumerate(prices):
                    if p <= b:
                        ans = max(ans, sum(opt(tuple(x for x in X if (x >> i) & 1 == v),
                                               b-p) for v in (0, 1)))
                return ans
            for b in range(sum(prices)+1):
                # Every one-bit function of the entire 3-bit input.
                score = max(sum(opt(tuple(x for x in range(8) if (m >> x) & 1 == v), b)
                                for v in (0, 1)) for m in range(256))
                d = max(dim(span(s) & U) for s in masks((1, 2, 4))
                        if sum(prices[i.bit_length()-1] for i in s) <= b)
                assert score == 8 // (2 ** max(0, dim(U)-1-d))
                cases += 1
    print(cases, "one-bit games, 256 arbitrary encoders per game")


def crossing():
    a, b, c = 7, 0b011011000, 0b111100000
    U = span((a, b, c))
    assert [[i+1 for i in range(9) if x >> i & 1] for x in (a,b,c)] == [[1,2,3],[4,5,7,8],[6,7,8,9]]
    assert min(v.bit_count() for v in U if v) == 3
    assert min((x | y).bit_count() for x,y in combinations(U - {0}, 2)) == 6
    costs = [min(len(s) for s in masks(tuple(1 << i for i in range(9)))
                 if U <= span(s + (a ^ b, c, a)[:k])) for k in range(4)]
    assert costs == [9, 6, 3, 0]
    print("crossing supports", costs)


if __name__ == "__main__":
    audit()
    game()
    crossing()
