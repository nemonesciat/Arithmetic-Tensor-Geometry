"""Exact checks for Paper XXV. Python 3.9+, no dependencies."""
from itertools import product
from functools import lru_cache


def rank(rows, p):
    pivots = {}
    for row in rows:
        row = list(row)
        for j in range(len(row)):
            if not row[j] % p:
                continue
            if j not in pivots:
                pivots[j] = [v * pow(row[j], -1, p) % p for v in row]
                break
            row = [(a-row[j]*b) % p for a,b in zip(row,pivots[j])]
    return len(pivots)


def trial(p,n,mul,full):
    V = list(product(range(p),repeat=n))
    E = [tuple(int(i==j) for j in range(n)) for i in range(n)]
    def add(a,b,t=1):
        return tuple((x+t*y)%p for x,y in zip(a,b))
    @lru_cache(None)
    def L(a):
        return tuple(tuple(row) for row in zip(*(mul(a,e) for e in E)))
    def cost(rows):
        return min(rank([[v-t*(i==j) for j,v in enumerate(row)]
                         for i,row in enumerate(rows)],p) for t in range(p))
    def matrix(a,b,c,t):
        return [x+y for x,y in zip(L(a),L(add(c,a,t)))] + [
            x+y for x,y in zip(E,L(add(b,E[0],t)))]
    if n == 4:
        price = 2*cost(matrix(E[2],E[2],E[3],0))
        assert price == (8 if mul(E[2],E[2])==E[3] else 10)
        print("Calibrated witness:",price)
        for a,b in product(V,repeat=2):
            # In the local examples each L has only its scalar-part eigenvalue.
            stack = [add(row,E[i],-v[0]) for v in (a,b)
                     for i,row in enumerate(L(v))]
            r = rank([a[1:3],b[1:3]],p)
            assert rank(stack,p) == r + int(any(a[1:]) or any(b[1:]))
    labels = V if full else E
    tries = 0
    for a,b in product(labels,repeat=2):
        for c in V:
            ok = all(cost(matrix(a,b,c,t)) == n for t in range(p))
            assert ok == (mul(a,b)==c)
            tries += 1
    print(p,n,tries,"candidate products checked by shifted ranks")


for d in (1,2):
    def local(a,b):
        x,u,v,z = a
        y,r,s,w = b
        return (x*y%3,(x*r+u*y)%3,(x*s+v*y)%3,(x*w+z*y+u*r+d*v*s)%3)
    trial(3,4,local,False)


# Upper triangular two-by-two matrices, basis I, E11, E12.
def triangular(a,b):
    x,y,z = a
    u,v,w = b
    return (x*u%2,(x*v+y*u+y*v)%2,((x+y)*w+z*u)%2)


trial(2,3,triangular,True)
for d in (2,3):
    def quadratic(a,b):
        x,y = a
        u,v = b
        return ((x*u+d*y*v)%5,(x*v+u*y)%5)
    trial(5,2,quadratic,True)
