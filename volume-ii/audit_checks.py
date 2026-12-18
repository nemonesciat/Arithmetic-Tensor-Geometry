"""Exact finite certificates for selected arguments in AUDIT-SOLUTIONS.md."""
from math import comb, prod
from itertools import product

from recipe import terms, labels, coords, growth27

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

weights=((1,-1,1,-1),(1,1,-1,-1),(-1,1,-1,1))
readings=[[dot(v,w) for v,w in zip(z,weights)] for z in terms]
assert readings==[[0,0,0],[0,1,0],[1,0,0],[-1,0,0],[0,-1,0],[0,0,1],[0,0,-1]]
columns=[]
for term,axis,pos in product(terms,range(3),range(4)):
    a,b,c=[v if j!=axis else [int(i==pos) for i in range(4)] for j,v in enumerate(term)]
    columns.append([a[i]*b[j]*c[k] for i,j,k in coords])
W=[weights[0][i]*weights[1][j]*weights[2][k] for i,j,k in coords]
assert all(dot(v,W)==0 for v in columns)
seen={'aeR'}
for level in growth27():
    for j,address in level:
        col=columns[j-1]
        assert {u for u,y in zip(labels,col) if y}-seen=={address}
        assert abs(col[labels.index(address)])==1
        seen.add(address)
assert set(labels)-seen=={'bfR','cgQ'}
assert all(c[labels.index(u)]==0 for c in columns for u in ('bfR','cgQ'))
assert len(seen)-1==61 and W[labels.index('aeR')]==1
print('Signed Jacobian verified by a 61-row unit triangular minor and three independent integral tests.')

for u,v in product(range(-5,6),repeat=2):
    for s in (-1,1):
        assert (u-s*v)*(s*u+v)==s*(u*u-v*v)
for n in range(1,16):
    for p in ((1,1,4),(1,1,1,1),(1,1,9),(0,1,2)):
        def visit(left,j):
            if j==1:
                yield (left,)
                return
            for k in range(left+1):
                for tail in visit(left-k,j-1):
                    yield (k,)+tail
        values={}
        for h in visit(n,len(p)):
            values[h]=prod(comb(n-sum(h[:i]),k)*p[i]**k for i,k in enumerate(h))
        for h,bill in values.items():
            if not bill:continue
            best=all(h[i]*p[j]<=(h[j]+1)*p[i] for i,j in product(range(len(p)),repeat=2) if h[i])
            assert best==(bill==max(values.values()))
print('Checked both turns and the type-mode criterion through fifteen visits.')

for a,b,c,d in product(range(-4,5),repeat=4):
    graph=(1+a*a+c*c)*(1+b*b+d*d)-(a*b+c*d)**2
    assert graph==1+a*a+b*b+c*c+d*d+(a*d-b*c)**2
assert 1+3**2+4**2+12**2==170
assert 25+2*144==313
print("Graph volume verified on 6561 integer boards.")
