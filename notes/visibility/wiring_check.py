"""Paper XLVIII. Python 3, no third-party packages. 1 denotes a cherry."""
from itertools import product
def rank(rows):
    pivots = {}
    for r in rows:
        while r and r.bit_length() in pivots:
            r ^= pivots[r.bit_length()]
        if r:
            pivots[r.bit_length()] = r
    return len(pivots)

def evaluate(t, shape):
    def mul(x, y):
        return sum((sum((x>>a&1)*(y>>b&1)*t[4*a+2*b+i]
                        for a,b in product(range(2),repeat=2))%2)<<i for i in range(2))
    table = [[mul(x,y) for y in range(4)] for x in range(4)]
    def rec(s):
        if s == 1:
            return [[table[x][y] for y in (1,2)] for x in (1,2)]
        left, right = map(rec, s)
        return [[table[x][y] for x in X for y in Y] for X in left for Y in right]
    return rank(sum(z << (2*i) for i,z in enumerate(row)) for row in rec(shape))

A = (1,1)
B = (1,A)
G = (A,(B,B))
def symmetric(s):
    return tuple(s[a+b+c] for a,b,c in product(range(2),repeat=3))
if __name__ == "__main__":
    ranks = [evaluate(symmetric(s),G) for s in product(range(2),repeat=4)]
    print(ranks)
    assert ranks == [0,1,128,128,128,2,2,145,1,2,2,2,128,2,145,0]
    count = sum(evaluate(t,G) == 256 for t in product(range(2),repeat=8))
    print("Full rank among unrestricted gates:", count)
    assert count == 48
    shapes = {1:[1]}
    for k in range(2,9):
        shapes[k] = [(l,r) for i in range(1,k//2+1)
                     for l in shapes[i] for r in shapes[k-i]
                     if 2*i != k or str(l) <= str(r)]
        bad = [s for s in shapes[k] if all(evaluate(symmetric(t),s)<2**k
               for t in product(range(2),repeat=4))]
        print(k,len(shapes[k]),len(bad),bad[:2])
        assert len(bad)==(2 if k==8 else 0)
        assert len(shapes[k])==[0,1,1,1,2,3,6,11,23][k]
