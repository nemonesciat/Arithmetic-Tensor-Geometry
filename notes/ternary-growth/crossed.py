"""Independent integer and residue checks for the crossed contraction. Python 3."""
from itertools import product
from fractions import Fraction
from math import comb
from ports import v

cells = list(product(range(3), repeat=2))
active = [(0,1),(1,0),(0,2),(2,0),(1,2),(2,1)]

def weights(p, seeds, q, aligned=False):
    B,D,C,E = seeds
    left = [(1,3,B),(D,1,3)]
    right = [(1,3,C),(E,1,3)]
    def term(s,t,i,j):
        return p**(s[i]+t[j])
    d = int(not aligned)
    return {(i,j):term(left[0],right[d],i,j)+term(left[1],right[1-d],i,j)
            +q*term(left[0],right[0],i,j) for i,j in cells}

def edges(w,p):
    result = {}
    for i,j in cells:
        row = {}
        for a,b in product(range(2),repeat=2):
            t = ((i-a)%3,(j-b)%3)
            row[t],rem = divmod(w[t],p**(a+b))
            assert not rem
        result[i,j] = row
    return result

def direct(w,p):
    """Actual polynomials on nine independent variables, no tropical assumptions."""
    F = {i:{(i,):1} for i in cells}
    graph = edges(w,p)
    for _ in range(3):
        G = {}
        for i,row in graph.items():
            out = {}
            for j,c in row.items():
                for a,x in F[i].items():
                    for b,y in F[j].items():
                        k = tuple(sorted(a+b))
                        out[k] = out.get(k,0)+c*x*y
            G[i] = out
        F = G
        yield {i:min(v(x,p) for x in f.values()) for i,f in F.items()}

def check(p,seeds,q,expand):
    w = weights(p,seeds,q)
    unit = q%p!=0
    d = dict(zip(active,[1,2,3,3,5,2] if unit else [0,1,2,3,2,0]))
    if unit:
        d[0,0]=3
    moves = edges(w,p)
    shift = {i:v(x,p) for i,x in w.items()}
    assert shift[0,0]+shift[1,1]>shift[1,0]+shift[0,1]==4
    lower = dict.fromkeys(cells,0)
    exact = dict.fromkeys(d,0)
    actual = direct(w,p)
    target = Fraction(7,6) if unit else Fraction(17,12)
    for n in range(1,65):
        lower = {i:lower[i]+min(lower[j]+v(c,p) for j,c in row.items())
                 for i,row in moves.items()}
        ne,nd = {},{}
        for i in d:
            opt = sorted((exact[j]+v(c,p),d[j]) for j,c in moves[i].items() if j in d)
            assert opt[0]!=opt[1],(p,seeds,q,n,i,opt)
            ne[i],nd[i]=exact[i]+opt[0][0],d[i]+opt[0][1]
        exact,d=ne,nd
        if n<=3 and expand:
            pol=next(actual)
            assert all(pol[i]>=lower[i] for i in cells)
            assert all(pol[i]<=exact[i] for i in d)
        M = min(lower[i]+shift[i] for i in cells)
        assert min(exact[i]+shift[i] for i in d)==M
        if n>=2:
            assert M == target*2**n + Fraction(5 if n%2 else 4,3)

if __name__=='__main__':
    for p in (2,3,5):
        for seeds in [(30,31,32,33),(31,)*4]:
            for q in (0,1,-1,p,p**4):
                check(p,seeds,q,True)
    print('30 cases: exact polynomials through depth 3, valuation and degree checks through 64')
    for n in (177,178):
        # The second readout lies in [0,84*n], so the integer key is injective.
        keys={(2*a+b)*(84*n+1)+84*a+47*d for a in range(n+1)
              for b in range(n-a+1) for d in range(n-a-b+1)}
        print(n,comb(n+3,3),'histograms,',len(keys),'distinct dyadic readouts')
        assert comb(n+3,3)-len(keys)==n-177
        del keys
