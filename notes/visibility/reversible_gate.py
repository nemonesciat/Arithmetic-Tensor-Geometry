"""Exact certificates for the symmetric Fredkin construction, Python 3.10+."""
from itertools import combinations_with_replacement as multisets, product

# Variables c,a,b,u,v,w. Each term gives coefficient and two indices.
def equations(lam=-2):
    return [
        [(1,0,0),(lam,3,3)],
        [(1,1,1),(1,0,2),(-1,0,1),(1,4,4)],
        [(1,2,2),(1,0,1),(-1,0,2),(1,5,5)],
        [(2,0,3),(1,2,4),(-1,1,4),(1,1,5),(-1,2,5)],
        [(2,1,4),(-1,0,4),(1,0,5)],
        [(2,2,5),(-1,0,5),(1,0,4)]]

def rank(lam=-2, p=5):
    piv = {}
    idx = {m:i for i,m in enumerate(multisets(range(6),7))}
    for m in multisets(range(6),5):
        for q in equations(lam):
            row = {idx[tuple(sorted(m+(i,j)))]: c%p for c,i,j in q}
            while row:
                t = min(row)
                c = row[t]
                if t not in piv:
                    inv = pow(c,-1,p)
                    piv[t] = {i:v*inv%p for i,v in row.items()}
                    break
                for i,v in piv[t].items():
                    a = (row.get(i,0)-c*v)%p
                    if a:
                        row[i] = a
                    else:
                        row.pop(i,None)
    return len(piv)

def parts(t):
    return [sum(c*t[i]*t[j] for c,i,j in q) for q in equations()]


def check(p):
    M = p*p
    # Two three-wire blocks, a permutation of their outputs, and a mixed readout.
    a,b = next((a,b) for a,b in product(range(M),repeat=2) if (a*a+b*b+1)%M == 0)
    def mul(v, inverse=False):
        r,s = (-a,b) if inverse else (a,b)
        return [z % M for i,j in zip(v[::2],v[1::2]) for z in (r*i-s*j,s*i+r*j)]
    def mix(v, sign):
        i,j = v[0],v[4]
        v[0],v[4] = (i+sign*p*j)%M,(j-sign*p*i)%M
        return v
    def encode(x,y):
        return mix([(i+j)%M for i,j in zip(x,y)] +
                   mul([i-j for i,j in zip(x,y)]),1)
    def decode(v):
        v = mix(list(v),-1)
        z = mul(v[6:],True)
        return [[(i+sign*j)*pow(2,-1,M)%M for i,j in zip(v[:6],z)] for sign in (1,-1)]
    order = [1,2,3,4,5,0]
    def physical(v):
        x,y = decode(v)
        X,Y = [0]*6,[0]*6
        for i in (0,3):
            J = order[i:i+3]
            z = parts(x[i:i+3]+[y[j] for j in J])
            for j,w in zip(J,z[:3]):
                X[j] = w
            Y[i:i+3] = z[3:]
        return encode(X,Y)
    # Polarize the entire physical map, checking all permutations of all triples.
    basis = [[int(i==j) for j in range(12)] for i in range(12)]
    diag = [physical(e) for e in basis]
    tensor = {}
    for j,k in product(range(12),repeat=2):
        row = physical([a+b for a,b in zip(basis[j],basis[k])])
        for i in range(12):
            tensor[i,j,k] = (row[i]-diag[j][i]-diag[k][i])*pow(2,-1,M)%M
    assert all(tensor[i,j,k] == tensor[j,i,k] == tensor[i,k,j]
               for i,j,k in tensor)
    seen = set()
    for x in product((0,1),repeat=6):
        w = encode(x,[0]*6)
        assert w[0] == x[0]+p*x[4]
        assert (w[0]%p == 0) == (x[0] == 0)
        assert (w[0] == 0) == (x[0] == x[4] == 0)
        y = [0]*6
        for i in (0,3):
            c,l,r = x[i:i+3]
            for j,z in zip(order[i:i+3],(c,r,l) if c else (c,l,r)):
                y[j] = z
        assert physical(w) == encode(y,[0]*6)
        assert sum(y)==sum(x)
        seen.add(tuple(y))
    assert len(seen)==64
    print("mod",M,": complete symmetry, 64 codewords, weight and precision passed")


if __name__ == "__main__":
    for prime in (3,5,7,11):
        assert rank(p=prime)==792
        check(prime)
    # Bad coefficient: the same rank test must detect the degeneration.
    assert rank(lam=1,p=5)==784
    print("Degree-seven certificates and negative control passed")
