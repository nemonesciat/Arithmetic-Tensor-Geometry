"""Reproducible finite tests for the three Volume III investigations. Python 3.10+."""
from itertools import product

def generation():
    # Graded nonassociative example: ab=-2c, ba=c, ca=d. Other products vanish.
    rules = [[], [], [(0,1,-2),(1,0,1)], [(2,0,1)]]
    edges = {}
    vertices = []
    def expand(i,j,k,w):
        edges[i,j] = (k,w)
        for a,b,c in rules[k]:
            mid = len(vertices)+1
            vertices.insert(vertices.index(j),mid)
            expand(i,mid,a,w*c)
            expand(mid,j,b,1)
    for k in range(4):
        i,j = len(vertices)+1,len(vertices)+2
        vertices.extend([i,j])
        expand(i,j,k,1)
    def perm(i,j):
        return tuple({0:j,j:i,i:0}.get(t,t) for t in range(len(vertices)+1))
    keep = {perm(i,j):ij for ij in edges for i,j in [ij]}
    assert len(keep)==len(edges)
    for (i,j),(k,l) in product(edges,repeat=2):
        u,v = perm(i,j),perm(k,l)
        assert keep.get(tuple(u[t] for t in v)) == ((i,l) if j==k and (i,l) in edges else None)
    for a,b in product(range(4),repeat=2):
        for (i,j),(k,w) in edges.items():
            got=sum(edges[i,m][1]*edges[m,j][1] for m in vertices
                    if (i,m) in edges and (m,j) in edges and
                    edges[i,m][0]==a and edges[m,j][0]==b)
            assert got==w*sum(c for x,y,c in rules[k] if (x,y)==(a,b))
    print('Signed example:',len(vertices),'vertices,',len(edges),'edges, all ordered products passed')

def evolution():
    q=4447
    S=[[pow(3634,3*j+i,q) for j in range(57)] for i in range(3)]
    pos={z:(i,j) for i,row in enumerate(S) for j,z in enumerate(row)}
    assert len(pos)==171
    pairs={}
    for z,(i,j) in pos.items():
        assert 2*z%q not in pos
        hits=[(pos[x],pos[y]) for x in pos if x<(y:=(z-x)%q) and y in pos]
        same={tuple(sorted(((u-j)%57,(v-j)%57))) for (a,u),(b,v) in hits if a==b==i}
        assert len(hits)==3 and same=={(28,52),(34,43)}
        assert all({a,b}=={i,(i-1)%3} for (a,_),(b,_) in hits if a!=b)
        pairs[i,j]=hits
    # GF(2)[t]/Phi_19. Check the nonzero character coefficients at every frequency.
    assert len({pow(2,i,19) for i in range(18)})==18
    for r in range(1,19):
        for exps in [(80,77),(28,52,34,43)]:
            mask=0
            for e in exps:
                mask ^= 1 << ((e*r)%19)
            assert mask not in (0,(1<<19)-1)
    print('171 outputs and both Fourier multipliers at 18 frequencies passed')
    return pairs

def observation(pairs):
    # Exact integer specializations for witnesses. Polynomials are treated in the proof.
    def readings(b,m):
        data={(i,j):[1,2**b,0][i]+((1<<m) if m is not None and i==0 and j%19==0 else 0)
              for i,j in pairs}
        out=[]
        for _ in range(b+1):
            out.append(min((x & -x).bit_length()-1 for x in data.values() if x))
            data={z:2*sum(data[x]*data[y] for x,y in terms) for z,terms in pairs.items()}
        return out
    for b in range(4,10):
        plain=readings(b,None)
        for m in range(b):
            pert=readings(b,m)
            assert pert[:m+1]==plain[:m+1]
            assert plain[m+1]==2**(m+2)-2
            assert pert[m+1]==plain[m+1]-1
    print('39 initial-lattice comparisons passed (integer specializations only)')

if __name__=='__main__':
    generation()
    observation(evolution())
