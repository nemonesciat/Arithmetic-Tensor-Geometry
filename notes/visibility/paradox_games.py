"""Paper L, Theorem 2. Check every two-round nested partition game on four worlds."""
from itertools import combinations, product
from functools import cache

W = tuple(range(4))
pairs = list(combinations(W,2))

def partitions(w=()):
    if len(w)==4:
        yield w
    else:
        for i in range(max(w,default=-1)+2):
            yield from partitions(w+(i,))

def split(cell, values):
    return [tuple(i for i in cell if values[i]==a) for a in {values[i] for i in cell}]

def play(side, answer, cell=W, j=0):
    if j==2:
        return 1
    return max(sum(play(side,answer,c,j+1) for c in split(b,answer[j]))
               for b in split(cell,side[j]))

@cache
def brute(edges):
    clique = max(n for n in range(1,5) if any(all(e in edges for e in combinations(u,2))
                 for u in combinations(W,n)))
    colors = min(len(set(p)) for p in partitions() if all(p[i]!=p[j] for i,j in edges))
    return clique, colors

chains = [(a,b) for a,b in product(partitions(),repeat=2)
          if all(a[i]==a[j] or b[i]!=b[j] for i,j in pairs)]
witness = {}
for side,answer in product(chains,repeat=2):
    graph = tuple((i,j) for i,j in pairs if any(s[i]==s[j] and a[i]!=a[j]
                                               for s,a in zip(side,answer)))
    r = play(side,answer)
    assert brute(graph)==(r,r)
    witness.setdefault(graph,(side,answer))
print(len(chains)**2,'games,',len(witness),'labeled conflict graphs')
assert len(witness)==52  # 64 graphs except the 12 labeled four-vertex paths
