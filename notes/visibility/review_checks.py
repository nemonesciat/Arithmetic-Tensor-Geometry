"""Independent finite checks for four review targets. Python 3, no packages."""
from itertools import combinations, product
from collections import Counter
from math import ceil


def cardinal(i, a):
    x,t = [(1,2*a),(2*a,1),(1,1+2*a)][i]
    return (x*x-x*t,t*t-x*t,x*t)


def rank(rows):
    basis = {}
    for row in rows:
        x = sum((z%2)<<j for j,z in enumerate(row))
        while x and x.bit_length() in basis:
            x ^= basis[x.bit_length()]
        if x:
            basis[x.bit_length()] = x
    return len(basis)


def dyadic():
    # Every possible pair of roots in a given cell is tested. The value
    # of its even sample mod 4 selects one of two parallel branches.
    pts = set(range(9))
    count = 0
    for marked in combinations(range(9),3):
        if sorted([len({i//3 for i in marked}),len({i%3 for i in marked})]) != [2,3]:
            continue
        differences = []
        for e in sorted(pts-set(marked)):
            rows = []
            for a,b in product(range(2),repeat=2):
                row = [x*y for x in cardinal(e//3,a) for y in cardinal(e%3,b)]
                assert [z%2 for z in row] == [int(i==e) for i in range(9)]
                rows.append([row[j]//2 for j in marked])
            pairs = [[r for r in rows if sum(r)%2==k] for k in range(2)]
            assert all(len(pair)==2 for pair in pairs)
            differences.append([[x-y for x,y in zip(*pair)] for pair in pairs])
        for pivot in range(3):
            for branch in product(*differences):
                assert rank([r[:pivot]+r[pivot+1:] for r in branch])==2
                count += 1
    assert count==36*3*64
    return count


def clocks():
    # Exhaustive label partitions constrained by compatibility on coarse
    # records. Equal coarse histories within phase zero determine a cyclic
    # partition. Enumerate partitions without presuming they are subgroups.
    def words(n,p=(0,)):
        if len(p)==n:
            yield p
        else:
            for x in range(max(p)+2):
                yield from words(n,p+(x,))
    for n in range(2,10):
        d=min(i for i in range(2,n+1) if not n%i)
        good=[p for p in words(n) if p[0]!=p[1] and
              len(set(zip(p,p[1:]+p[:1])))==len(set(p))]
        assert min(len(set(p)) for p in good)==d
        labels=[(x%3==1,x//3%d) for x in range(3*n)]
        for camera in ([x%3==2 for x in range(3*n)],
                       [2 if x==5 else x for x in range(3*n)]):
            view=list(zip(camera,labels))
            assert len(set(zip(view,view[1:]+view[:1])))==len(set(view))
    return 8


def path():
    # Complete search over positive digit alphabet sizes, without the
    # greedy recurrence. Does not enumerate arbitrary network codes.
    checks=0
    for m,q in product(range(2,17),repeat=2):
        r=1
        states={1}
        for length in range(1,9):
            states={ceil(m/a) for t in states for a in range(1,q+1) if t*a<=q}
            r=ceil(m/(q//r)) if r<=q else q+1
            assert (r<=q)==any(t<=q for t in states)
            checks+=1
    return checks


def predictor():
    # Exhaust all labelled one-bit encoders. Count errors before division.
    counts=Counter()
    for E in product(range(2),repeat=8):
        cells=[[i for i in range(8) if E[i]==k] for k in range(2)]
        def loss(bits):
            return min(sum(bits),len(bits)-sum(bits))
        D=[sum(loss([(x>>i)&1 for x in c]) for c in cells) for i in range(3)]
        err=0
        for g,a in product(range(3),range(8)):
            for c in cells:
                err+=loss([E[(((x<<g)|(x>>(3-g)))&7)^a] for x in c])
        assert err >= (8-2*min(D))*sum(D)
        counts[err==0,sum(D)]+=1
    assert min(d for ok,d in counts if ok)==12
    assert min(d for ok,d in counts)==6
    return sum(counts.values())


if __name__=='__main__':
    assert __debug__
    for test in (dyadic,clocks,path,predictor):
        print(test.__name__,test())
