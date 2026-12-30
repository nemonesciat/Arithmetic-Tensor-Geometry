"""Independent exhaustive check over all covering families on three states."""
from functools import lru_cache, reduce
from itertools import combinations, product
from operator import or_


def check(family):
    @lru_cache(None)
    def pools(b):
        return {reduce(or_, group, 0) for i in range(min(b, len(family)) + 1)
                for group in combinations(family, i)}

    @lru_cache(None)
    def possible(s, m, b, r, q):
        if m > 1:
            return any(possible(s & a, 1, b, r, q) and possible(s & ~a, m-1, b, r, q)
                       for a in range(8))
        if q:
            return any(possible(s & a, 1, b, r, q-1) and possible(s & ~a, 1, b, r, q-1)
                       for a in pools(b))
        return any(s & ~a == 0 for a in pools(r))

    tau = min(i for i in range(1, 4) if 7 in pools(i))
    count = 0
    for m, b, r, q in product((1, 2, 3), range(4), (1, 2), range(4)):
        c = r
        for _ in range(q):
            c += min(b, c)
        if possible(7, m, b, r, q) != (tau <= m*c):
            raise AssertionError((family, m, b, r, q))
        count += 1
    return count


if __name__ == "__main__":
    families = [f for k in range(1, 8) for f in combinations(range(1, 8), k)
                if reduce(or_, f) == 7]
    print(len(families), "families,", sum(map(check, families)), "cases passed")
