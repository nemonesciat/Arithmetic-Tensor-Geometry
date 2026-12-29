"""Independent pattern-specific unit-drop certificate on tiny products."""
from itertools import product
from functools import lru_cache


def audit(sizes):
    rows = list(product(*(range(q) for q in sizes)))
    patterns = list(product(*(range(-1,q) for q in sizes)))
    patterns.remove((-1,)*len(sizes))
    def matches(a,z):
        return all(x == -1 or x == y for x,y in zip(a,z))
    cover = {a:sum(1 << j for j,z in enumerate(rows) if matches(a,z)) for a in patterns}
    full = (1 << len(rows))-1

    @lru_cache(None)
    def minimal(mask):
        absent = {a for a in patterns if not cover[a] & mask}
        return {a for a in absent if all(a[:i]+(-1,)+a[i+1:] not in absent
                                        for i,x in enumerate(a) if x != -1)}

    def children(a,z):
        return {a[:i]+(v,)+a[i+1:] for i,x in enumerate(a) if x == -1
                for v in range(sizes[i]) if v != z[i]}

    @lru_cache(None)
    def weight(a):
        return 1+max(sum(map(weight,children(a,z))) for z in rows if matches(a,z))

    for a in patterns:
        r = full ^ cover[a]
        assert minimal(r) == {a}
        drops = []
        for j,z in enumerate(rows):
            if matches(a,z):
                assert minimal(r | (1 << j)) == children(a,z)
                drops.append(weight(a)-sum(map(weight,children(a,z))))
        assert min(drops) == 1
    count = 0
    for r in range(1,full):
        old = minimal(r)
        for j,z in enumerate(rows):
            if r & (1 << j):
                continue
            new = minimal(r | (1 << j))
            assert sum(map(weight,new)) < sum(map(weight,old))
            assert new-old <= set().union(*(children(a,z) for a in old-new))
            count += 1
    print(sizes, len(patterns), count, sorted(set(map(weight,patterns))))


if __name__ == '__main__':
    for sizes in [(2,2,2),(2,3),(2,2,3)]:
        audit(sizes)
