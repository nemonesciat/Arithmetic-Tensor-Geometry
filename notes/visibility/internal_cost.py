"""Independent finite checks for Paper XXVI. Python 3.9+, standard library."""
from itertools import product


def cost2(n, actions):
    # A simultaneous eigenvector over F2 is sent to zero or to itself.
    groups = {}
    for v in range(1, 1 << n):
        images = tuple(apply(A,v) for A in actions)
        if all(x in (0,v) for x in images):
            c = tuple(x != 0 for x in images)
            groups[c] = groups.get(c,0)+1
    size = max(groups.values(),default=0)+1
    assert size & (size-1) == 0
    return n - (size.bit_length()-1)


def apply(A,v):
    out = 0
    for i,x in enumerate(A):
        if v >> i & 1:
            out ^= x
    return out


def silent(A):
    n = len(A)
    off = tuple((x >> i)&1 for j,x in enumerate(A) for i in range(n) if j != i)
    diag = tuple(((A[0]^A[i])&1) ^ (((A[0]^A[i])>>i)&1) for i in range(1,n))
    return off+diag


def probes():
    groups = {}
    for A in product(range(8),repeat=3):
        groups.setdefault(silent(A),set()).add(cost2(3,[A]))
    assert len(groups)==256 and all(len(v)==1 for v in groups.values())
    seen = set()
    for table in product(range(4),repeat=4):
        left = [table[:2],table[2:]]
        right = [table[::2],table[1::2]]
        # Two right off-diagonal probes supply the missing two symbols.
        extra = tuple((right[j][1-j] >> j)&1 for j in range(2))
        seen.add(tuple(map(silent,left))+extra)
    assert len(seen)==256
    print("512 binary operators and 256 binary products passed.")


def tree(n):
    # Pairs of actual outputs. -1 denotes the zero vector.
    def combine(i,j,wrap):
        if i != j or i < 0:
            return -1
        if i+1 < n:
            return i+1
        return 0 if wrap else -1
    levels = {(0,0):1}
    for height in range(2*n):
        diff = [s for (i,j),s in levels.items() if (i==n-1)!=(j==n-1)]
        if diff:
            assert height==2*n-1 and min(diff)==3*2**(n-1)-1
            break
        old = levels.copy()
        for (i,j),a in old.items():
            for (u,v),b in old.items():
                z = (combine(i,u,False),combine(j,v,True))
                levels[z] = min(levels.get(z,a+b),a+b)
    else:
        raise AssertionError("missing witness")
    for wrap in (False,True):
        actions = [tuple((1<<z) if z>=0 else 0 for z in
                         (combine(i,j,wrap) for j in range(n))) for i in range(n)]
        assert cost2(n,actions)==n-1+int(wrap)


def hidden(n,c):
    # e_0=1, e_i=x^i up to c. The other radical elements annihilate the radical.
    def mul(i,j):
        if min(i,j)==0:
            return 1<<max(i,j)
        return 1<<(i+j) if i+j<=c else 0
    A = [tuple(mul(i,j) for j in range(n)) for i in range(n)]
    assert cost2(n,A)==c
    assert all((mul(i,j)&1) == int(i==j==0) for i,j in product(range(n),repeat=2))


if __name__ == "__main__":
    probes()
    for n in range(2,11):
        tree(n)
        for c in range(1,n):
            hidden(n,c)
    print("Sharp heights, leaf counts and all 45 hidden costs through dimension 10 passed.")
