"""Paper L. Exhaustive binary two-deadline triangle test. Python 3.10+."""
from itertools import product, combinations

edges = [(0,1),(0,2),(1,2)]
worlds = list(product(range(4), repeat=3))

def check(caps, arrivals):
    # Arrival 3 means never available. All pins supply the full value.
    cuts = []
    for j in (1,2):
        groups = [{i} for i in range(3)]
        for (a,b),h in zip(edges,caps):
            if h < j:
                continue
            meet = [C for C in groups if a in C or b in C]
            groups = [C for C in groups if C not in meet] + [set.union(*meet)]
        pins = {i for i,t in enumerate(arrivals) if t <= j}
        pairs = []
        for C in groups:
            root = min(C & pins or C)
            pairs.extend((i,root) for i in sorted(C - pins - {root}))
        cuts.append((j, sorted(pins), pairs))
    def view(x,j):
        return tuple((x[a]-x[b]) % 2**min(h,j) for (a,b),h in zip(edges,caps))
    def color(x):
        return tuple(((x[i]-x[root]) % 2**j) >> (j-1)
                     for j,_,pairs in cuts for i,root in pairs)
    code = {x:color(x) for x in worlds}
    cohort = [x for x in worlds if all(not (x[i] & 2**(j-1))
              for j,_,pairs in cuts for i in set(range(3))-{v for v,_ in pairs})]
    cost = sum(len(pairs) for _,_,pairs in cuts)
    assert len(set(code.values())) == len(cohort) == 2**cost
    for j,pins,_ in cuts:
        seen = {}
        for x in worlds:
            key = tuple(x[i] for i in pins), code[x][:sum(len(P) for k,_,P in cuts if k<=j)]
            assert seen.setdefault(key,view(x,j)) == view(x,j)
    for x,y in combinations(cohort,2):
        assert any(all(x[i]==y[i] for i in pins) and view(x,j)!=view(y,j)
                   for j,pins,_ in cuts)
    return cost

if __name__ == '__main__':
    from collections import Counter
    costs = Counter(check(c,t) for c in product(range(3),repeat=3)
                    for t in product(range(1,4),repeat=3))
    print('729 games, 64 worlds each. Cost histogram', sorted(costs.items()))
    assert sum(costs.values())==729
    for B in (4,8,16,32,64,128):
        print('Peak',B,'deadlines',B,'total',sum(B//j for j in range(1,B+1)))
