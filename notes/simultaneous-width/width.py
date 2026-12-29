"""Exact fixed-marginal width for positive integral directed distances.
Run python -I width.py for the census, or pass a JSON matrix file for a witness.
Factorial enumeration is intended only for small inputs.
"""
from itertools import accumulate, permutations, product
from collections import Counter
import sys
import json


def dist(x, y):
    return max(a-b for a,b in zip(x,y))


def valid(d):
    n = len(d)
    return (n >= 2 and all(len(row) == n for row in d)
            and all(type(d[i][j]) is int and
                    (d[i][j] == 0 if i == j else d[i][j] > 0)
                    for i,j in product(range(n), repeat=2))
            and all(d[i][j] <= d[i][k]+d[k][j]
                    for i,j,k in permutations(range(n),3)))


def candidates(r, D):
    for gaps in product(range(D+1),repeat=r-1):
        b = tuple(accumulate(gaps, initial=0))
        words = sorted(set(permutations(b)) - {b})
        yield b, [x for x in words if max(dist(b,x),dist(x,b)) <= D]


def minimum(d):
    if not valid(d):
        raise ValueError("Need a finite directed integer metric on at least two points")
    n = len(d)
    D = max(map(max,d))
    low = max(3,1+max((d[i][j]-1)//d[j][i]+1 for i,j in permutations(range(n),2)))

    def extend(xs, words):
        k = len(xs)
        if k == n:
            return xs
        for x in words:
            if all(dist(x,y)==d[k][i] and dist(y,x)==d[i][k] for i,y in enumerate(xs)):
                w = extend(xs+[x],words)
                if w:
                    return w
        return None

    for r in range(low,n*(D+1)+1):
        for b,words in candidates(r,D):
            w = extend([b],words)
            if w:
                return dict(width=r,words=w,guard=[i*D for i in range(r)])
    raise ArithmeticError("XCVII upper bound failed")


def complete(d):
    """Universal (n-1)D+1 upper bound with constant histograms."""
    if not valid(d):
        raise ValueError("Invalid distance table")
    n = len(d)
    D = max(map(max,d))
    words = []
    for row in d:
        c = Counter(row)
        words.append(list(row)+[v for v in range(1,D+1) for _ in range(n-1-c[v])])
    return words


def census():
    D,cap = 3,7
    def matrix(vals):
        a,b,c,d,e,f = vals
        return [[0,a,b],[c,0,d],[e,f,0]]
    targets = {v for v in product(range(1,D+1),repeat=6) if valid(matrix(v))}
    for v in targets:
        d = matrix(v)
        w = complete(d)
        assert all(sorted(x)==sorted(w[0]) for x in w)
        assert [[dist(x,y) for y in w] for x in w]==d
    found = {}
    for r in range(3,cap+1):
        for x,words in candidates(r,D):
            if len(found)==len(targets):
                break
            if r <= 5:
                for y,z in permutations(words,2):
                    key = (dist(x,y),dist(x,z),dist(y,x),dist(y,z),dist(z,x),dist(z,y))
                    if key in targets:
                        found.setdefault(key,r)
                continue
            groups = {}
            for word in words:
                groups.setdefault((dist(x,word),dist(word,x)),[]).append(word)
            for key in targets-found.keys():
                a,b,c,d,e,f = key
                if (a,c) not in groups or (b,e) not in groups:
                    continue
                if any(dist(y,z)==d and dist(z,y)==f
                       for y in groups[a,c]
                       if all(x[i]!=x[i+1] or y[i]<=y[i+1] for i in range(r-1))
                       for z in groups[b,e]):
                    found[key]=r
    hist = {}
    for m in range(1,D+1):
        hist[m] = dict(sorted(Counter(str(found.get(v,'>'+str(cap))) for v in targets
                                     if max(v)==m).items()))
    assert targets==set(found)
    for D0 in range(2,D+1):
        hard = {v for v in targets if max(v)==D0 and found[v]==2*D0+1}
        assert hard == {tuple(1 if i<j else D0 for i,j in permutations(order,2))
                        for order in permutations(range(3))}
    return hist


def check():
    stars = 0
    for a in range(2,33):
        for m in range(1,a+2):
            hub = [0]*m + list(range(1,a+1))
            leaves = [[a*int(i==j) for i in range(m)]+list(range(a)) for j in range(m)]
            assert all(sorted(x)==hub and dist(x,hub)==a and dist(hub,x)==1 for x in leaves)
            assert all(dist(x,y)==a for x,y in permutations(leaves,2))
            stars += 1
    assert minimum([[0,1,1],[2,0,2],[2,2,0]])['width']==4
    assert minimum([[0,1,1],[1,0,1],[1,1,0]])['width']==3
    assert minimum([[int(i!=j) for i in range(6)] for j in range(6)])['width']==4
    return dict(star_witnesses=stars, triples_by_diameter_then_width=census())


if __name__ == '__main__':
    if len(sys.argv)==1:
        answer=check()
    else:
        with open(sys.argv[1],encoding="utf-8") as src:
            answer=minimum(json.load(src))
    print(json.dumps(answer,indent=2))
