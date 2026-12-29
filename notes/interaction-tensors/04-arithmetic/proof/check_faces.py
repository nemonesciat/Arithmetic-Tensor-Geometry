from faces import *
from pathlib import Path
def maps():
 for p in permutations(range(4)):
    f=[sum(((i>>j)&1)<<p[j] for j in range(4)) for i in R]
    for u,v in P:
        A=u^(15 if sign(u)<0 else 0)
        yield [(f[s]^u)*8+((f[b]^(f[s]&A)^v^1)>>1) for s,b in P]
def verify():
 J=json.loads(Path('certs.json').read_text())
 G=list(maps())
 assert len({t[0] for t in G})==128
 family={tuple(r) for r in L}
 for t in G:
    assert len(set(t))==128
    assert all(tuple(sorted(t[i] for i in r)) in family for r in L)
 def bound(I,cert,allowed=()):
    d,v=cert
    assert d>0 and len(v)==128 and all(type(x)==int for x in [d]+v)
    gap=[-d*int(i in I) for i in range(128)]
    for a,row in zip(v,L):
        for i in row:gap[i]+=a
    assert all(g>=0 for i,g in enumerate(gap) if i not in allowed)
    return 3*(sum(v)-sum(gap[i]for i in allowed)),d
 prev=[(0,)]
 for n in (2,3):
    cand={tuple(sorted(A+(j,))) for A in prev for j in range(128) if j not in A}
    reps={min(tuple(sorted(t[i] for i in A)) for t in G) for A in cand}
    prev=[]
    for A in sorted(reps):
        if str(A) not in J:prev.append(A);continue
        u,d=bound(A,J[str(A)])
        assert u<3*n*d
    print(n,'saturated atoms:',len(reps),'orbits, survivors',prev,flush=True)
    if n==2:assert prev==[(0,9),(0,26),(0,30)]
 assert not prev
 assert set(J['faces'])=={'9','26','30'}
 for j in [9,30,26]:
    Z,C=J['faces'][str(j)]
    assert bound(Z,C,(0,j))[0]==0
    rays=vertices(Z,j)
    assert rays and all(min(r)>=0 and r[-1]>0 and r[0]==r[j]==3*r[-1] and
      all(sum(r[k] for k in row)==3*r[-1] for row in L) for r in rays)
    m=min(sum(x>0 for x in r[:128])for r in rays)
    assert m>=47
    print('face',j,'rays',len(rays),'least support',m,flush=True)
def witness():
 for name in ['det','shared']:
    a=[int(x) for x in Path(name+'.txt').read_text().strip()]
    assert len(a)==128 and sum(a)==64
    for x in R:
        for b in R:
            assert sum(t for t,(s,c) in zip(a,P) if c^(x&s)==b)==4+q(x)*sign(b)
    d,k=cost(a)
    assert (d,k)==((47,30) if name=='det' else (48,24))
    print(name,d,k,flush=True)
if __name__=='__main__':
 witness();verify()
