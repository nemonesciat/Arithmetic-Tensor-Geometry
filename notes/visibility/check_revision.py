"""Paper LVIII, exact binary cellular check. Run with Python 3.10+ and assertions on.
Build C^1 -> C^2 -> C^3 on the tetrahedron boundary times a graph.
Bitsets index cells. No neural models or external packages.
"""
from itertools import combinations


def basis(vectors):
    pivots = {}
    for v in vectors:
        while v:
            i = v.bit_length() - 1
            if i not in pivots:
                pivots[i] = v
                break
            v ^= pivots[i]
    return pivots


def apply(cols, x):
    out = 0
    while x:
        i = x & -x
        out ^= cols[i.bit_length()-1]
        x ^= i
    return out


def geometry(n, cyclic):
    sphere = [s for k in (1, 2, 3) for s in combinations(range(4), k)]
    graph = [(i,) for i in range(n)] + [(i, (i+1) % n) for i in range(n if cyclic else n-1)]
    cells = {k: [(a,b) for b in graph for a in sphere if len(a)+len(b)==k+2]
             for k in (1, 2, 3)}

    def coboundary(k):
        idx = {cell:i for i,cell in enumerate(cells[k])}
        cols = [0]*len(idx)
        for j,(a,b) in enumerate(cells[k+1]):
            for i in range(len(a)) if len(a)>1 else ():
                cols[idx[a[:i]+a[i+1:],b]] ^= 1 << j
            for i in range(len(b)) if len(b)>1 else ():
                cols[idx[a,b[:i]+b[i+1:]]] ^= 1 << j
        return cols

    B, D = coboundary(1), coboundary(2)
    assert all(apply(D,v)==0 for v in B)
    assert len(cells[2]) - len(basis(B)) - len(basis(D)) == 1
    slices = [sum(1 << j for j,(_,b) in enumerate(cells[2]) if b==(i,)) for i in range(n)]
    # Each slice functional kills boundaries. Differences of slice functionals
    # are rows of D up to linear combination, hence vanish on cocycles.
    rows = [sum(1 << j for j,v in enumerate(D) if v >> k & 1) for k in range(len(cells[3]))]
    assert all((v & s).bit_count()%2==0 for v in B for s in slices)
    assert all(len(basis(rows+[s^slices[0]]))==len(basis(rows)) for s in slices)
    assert sum(s.bit_count() for s in slices)==sum(slices).bit_count()==4*n
    rep = sum(s & -s for s in slices)
    assert apply(D, rep)==0 and rep.bit_count()==n
    assert all((rep & s).bit_count()==1 for s in slices)
    # Thus a closed word of odd evaluation has minimum class weight n.
    return cells, B, D, slices


def check(n):
    X, B, D, s = geometry(2, False)
    Y, C, E, t = geometry(n, True)
    first = s[0] & -s[0]
    signal = apply(D,first)
    assert signal
    lifts = [x for x in range(1<<len(D)) if apply(D,x)==signal]
    assert len(lifts)==2**(len(basis(B))+1)
    bills = [[] for x in lifts]
    for i in (0,1):
        pull = [sum(1<<k for k,(f,g) in enumerate(Y[2]) if f==a and len(g)==1 and b==(i,))
                for a,b in X[2]]
        assert max(v.bit_count() for v in pull)==n
        assert all(apply(E,v)==0 for v in pull)
        assert len(basis(C+[apply(pull,v) for v in B]))==len(basis(C))
        for j,x in enumerate(lifts):
            image = apply(pull,x)
            odd = (image & t[0]).bit_count()%2
            assert odd == ((x & s[i]).bit_count()%2)
            bills[j].append(x.bit_count()+n*odd)
    assert all(abs(a-b)==n for a,b in bills)
    assert max(map(min,zip(*bills)))==1
    assert min(map(max,bills))==1+n
    print(f"N={n}, {len(lifts)} lifts, advance=1, late={1+n}")


if __name__=="__main__":
    for n in (3,4,6,10,20):
        check(n)
