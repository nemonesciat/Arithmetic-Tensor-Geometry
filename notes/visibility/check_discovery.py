"""LXV. Exact split tables and product minimization. Python 3.10+."""
from functools import cache
from itertools import combinations
from math import isqrt, prod

def prime(q):
    return q >= 2 and all(q % i for i in range(2, isqrt(q)+1))

P = [p for p in range(2, 31) if prime(p)]

def inert(q,p):
    assert q % p
    return int(q % 8 == 5) if p == 2 else int(pow(q,(p-1)//2,p) != 1)

def construct():
    # columns on 2, 3, 5. Higher columns through 30 are constant.
    rows = ['000','010','110','111','000','010','100','110']
    q = 33
    for row in rows:
        while not (prime(q) and all(inert(q,p)==int(b)
                          for p,b in zip(P,row.ljust(len(P),'0')))):
            q += 4
        yield q
        q += 4

def solve(fields):
    def parts(xs,p):
        return [tuple(q for q in xs if inert(q,p)==b) for b in (0,1)]
    @cache
    def tree(xs):
        if len(xs)<=1:
            return 1
        return min(p*max(tree(a),tree(b)) for p in P
                   for a,b in [parts(xs,p)] if a and b)
    fixed = min((prod(s),s) for r in range(len(P)+1)
                for s in combinations(P,r)
                if len({tuple(inert(q,p) for p in s) for q in fields})==len(fields))
    assert fixed[0]<=30  # larger primes alone exceed this upper bound
    return fixed,tree(fields)

if __name__=='__main__':
    Q = tuple(construct())
    print(Q)
    for fields,expected in [(Q[:4],(30,10)),(Q[4:],(6,6))]:
        (f,s),a=solve(fields)
        print(f,s,a)
        assert (f,a)==expected
