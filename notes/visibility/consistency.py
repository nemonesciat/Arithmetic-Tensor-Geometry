"""Exact finite checks for Paper XXIV draft 2. Python 3.10+."""
from itertools import product, combinations


def triples():
    # Nonzero, equal magnitudes within a group are forbidden.
    def safe(v):
        return {x*x % 5 for x in v} >= {1, 4}
    good = [v for v in product(range(5), repeat=3) if safe(v)]
    assert len(good) == 72
    def pair(a, b):
        return all(safe([(x+s*y) % 5 for x, y in zip(a, b)]) for s in (-1, 1))
    edges = {v: {w for w in good if pair(v, w)} for v in good}
    count = 0
    for a in good:
        for b in edges[a]:
            for c in edges[a] & edges[b]:
                count += 1
                assert any(not safe([(x+s*y+t*z) % 5 for x,y,z in zip(a,b,c)])
                           for s,t in product((-1,1), repeat=2))
    print("Triple-block column candidates after pair tests:", count)


def partitions(n, a=(0,)):
    if len(a) == n:
        yield a
    else:
        for b in range(max(a)+2):
            yield from partitions(n, a+(b,))


def clocks():
    for n in range(3,9):
        def price(actions):
            for m in sorted(partitions(n),key=max):
                z = [(x == 0,m[x]) for x in range(n)]
                if all(len(set(zip(z,(z[f(x) % n] for x in range(n))))) == len(set(z))
                       for f in actions):
                    return 1+max(m)
        a,b = lambda x:-x, lambda x:1-x
        assert [price(fs) for fs in [[a],[b],[a,b],[lambda x:1+x]]] == [1,2,n-1,n-1]
    print("Reflection composition and joint prices passed.")


def linear():
    # All 512 binary 3x3 matrices. Test every candidate memory cell
    # containing zero. Translation of a cell preserves prediction conflicts.
    def dot(a,x):
        return (a & x).bit_count() % 2
    V = range(8)
    for rows in product(V,repeat=3):
        A = [sum(dot(row,x)<<i for i,row in enumerate(rows)) for x in V]
        target = max(A.count(0),sum(A[x]==x for x in V))
        allowed = {x for x in V if all(dot(l,x) or not dot(l,A[x]) for l in V)}
        largest = 0
        for bits in range(1,256,2):
            cell = [i for i in V if bits>>i & 1]
            if all(x^y in allowed for x,y in combinations(cell,2)):
                largest = max(largest,len(cell))
        assert largest == target
        for x in set(V)-allowed:
            assert sum(not dot(l,x) and dot(l,A[x]) for l in V) == 2
    print("All binary 3x3 linear actions and collision probabilities passed.")


if __name__ == "__main__":
    triples()
    clocks()
    linear()
