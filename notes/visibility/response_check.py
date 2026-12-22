"""Paper XLIX. Exact integer experiment, Python 3 standard library only."""
from itertools import combinations, combinations_with_replacement, permutations, product
from math import lcm

def tags(m):
    a = []
    x = 0
    while len(a) < m:
        sums = [sum(t) for t in combinations_with_replacement(a+[x], 3)]
        if len(sums) == len(set(sums)):
            a.append(x)
        x += 1
    D = 3*a[-1] + 1
    return [D+t for t in a]

def trace_data(edges, weights):
    n = 1+max(max(e) for e in edges)
    M = [[0]*n for _ in range(n)]
    for (i,j),w in zip(edges,weights):
        M[i][i] += w
        M[j][j] += w
        M[i][j] -= w
        M[j][i] -= w
    t1 = sum(M[i][i] for i in range(n))
    t2 = sum(x*x for row in M for x in row)
    t3 = sum(M[i][j]*M[j][k]*M[k][i] for i,j,k in product(range(n),repeat=3))
    return t1,t2,t3

def prepare(m):
    a = tags(m)
    L = lcm(*a)
    B = 2*((2*m*L)**3 * 2**(3*m)) + 1
    Q = 1
    for t in a:
        Q *= B**t+1
    weights = [(L//t)*(B**t-1)*(Q//(B**t+1)) for t in a]
    return a,L,B,Q,weights

def decode(data,params):
    # Use the cleared numerator digits, then divide out Q(q)^j.
    a,L,B,Q,_ = params
    S = sum(a)
    def coeffs(j,num):
        P = {}
        for k in range(j*S,-1,-1):
            num,r = divmod(num,B)
            if r > B//2:
                r -= B
                num += 1
            if r and k <= j*max(a):
                P[k] = r
        assert num == 0
        for t in a*j:
            for k in range(t,j*max(a)+1):
                P[k] = P.get(k,0)-P.get(k-t,0)
        return P
    u,v,w = [coeffs(j,z) for j,z in enumerate(data,1)]
    assert all(u[t] == -4*(L//t) for t in a)
    def read(poly,indices,scale):
        c = scale
        for i in indices:
            c *= L//a[i]
        value,rem = divmod(poly.get(sum(a[i] for i in indices),0),c)
        assert not rem
        return value
    pairs = {ij for ij in combinations(range(len(a)),2) if read(v,ij,8)}
    triples = {ijk:read(w,ijk,-48) for ijk in combinations(range(len(a)),3)}
    return pairs,triples

def verify(edges,params):
    data = trace_data(edges,params[-1])
    pairs,triples = decode(data,params)
    sets = list(map(set,edges))
    assert pairs == {ij for ij in combinations(range(len(edges)),2)
                     if sets[ij[0]] & sets[ij[1]]}
    for ijk,x in triples.items():
        i,j,k = (sets[z] for z in ijk)
        assert x == (1 if i&j&k else -1 if i&j and j&k and k&i else 0)
    return data

if __name__ == "__main__":
    # All assignments of the first m tags to the six pairs on four vertices,
    # using the first m tags for a graph of size m.
    for m in range(1,5):
        params = prepare(m)
        answers = {verify(edges,params) for edges in permutations(combinations(range(4),2),m)}
        print(m,params[0],len(answers),"distinct triples")
    params = prepare(6)
    edges = list(combinations(range(4),2))
    x,y = (verify(e,params) for e in [edges,edges[::-1]])
    assert x[:2]==y[:2] and x[2]!=y[2]
    print("K4 opposite-edge swap: first two equal, third distinct")
    print("tags, base bits, guaranteed fractional bits for scaled traces",
          params[0],params[2].bit_length(),(2*params[3]**3).bit_length())
    # Exact finite alternative, restricted to a known K4 and tags 1..6.
    from fractions import Fraction
    weights = [Fraction(2**a-1, a*(2**a+1)) for a in range(1,7)]
    pts = set()
    for order in permutations(edges):
        h,j,k = trace_data(order,weights)
        pts.add((j/h**2,k/h**3))
    delta = min(max(abs(x-u),abs(y-v)) for (x,y),(u,v) in combinations(pts,2))
    print("Normalized K4",len(pts),len({x for x,y in pts}),len({y for x,y in pts}),delta,float(delta))
    print("minimum fractional bits for separation",next(i for i in range(100) if Fraction(1,2**i)<delta))
    assert len(pts)==30
    dy = min(abs(y-v) for (x,y),(u,v) in combinations(pts,2))
    assert dy == Fraction(222583831705521,14156019303793922662) > Fraction(1,65536)
    print("Third alone",dy)
