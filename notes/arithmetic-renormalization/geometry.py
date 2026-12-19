"""Exact finite cut hull and corner decoding, Paper IV. No dependencies."""
from fractions import Fraction as Q
import json
from partition import step

def samples(last):
    w=[1,3,30]
    h=0
    for n in range(last+1):
        a=[h+6*x for x in w]
        l=min(a)
        m=0 if not n else 53*8**n-41+min(a[0]+4,a[1]-13,a[2]-14)
        yield n,m,l,w
        nxt=step(w)
        h=8*h+6*(7+2*(sum(nxt)-sum(w)))
        w=nxt

def cross(p,q):
    n,m=p[:2]
    k,v=q[:2]
    return Q(v-8**(k-n)*m,8**(k-n)-1)

def envelope(data):
    hull=[]
    for q in data:
        while len(hull)>1 and cross(hull[-2],hull[-1])>=cross(hull[-1],q):
            hull.pop()
        hull.append(q)
    return hull

def decode(n,m,r):
    return (m+Q(round(392*r),392))/8**n

def fixture():
    data=list(samples(480))
    assert [data[i][1] for i in range(3)]==[0,466,4088]
    for i in range(3,len(data)-1):
        n,m,l,w=data[i]
        j=next(j for j in range(3) if w[j]==min(w) and w[j-1]>min(w))
        d=w[(j+1)%3]-min(w)
        c=w[j-1]-min(w)
        assert data[i+1][2]-8*l==(18+12*min(c+1,d) if d else 12)
    hull=envelope(data)
    assert [p[0] for p in hull]==[0,5,6,7,8,39,40,41,42,43,376,377,378,379,380,381,382,383,480]
    corners=[]
    for p,q in zip(hull,hull[1:]):
        n,m=p[:2]
        r=cross(p,q)
        assert all((m+r)*8**k<=(v+r)*8**n for k,v,_,_ in data)
        item=dict(left=n,right=q[0],price=str(r))
        if n in (8,43):
            y=decode(n,m,r)
            err=y-Q(data[-1][1],8**480)
            assert 0<err<Q(1,2**({8:100,43:1100}[n]))
            if n==8:
                assert y==53+Q(2415787749,205520896)
            item.update(grid=str(round(392*r)),candidate=str(y))
        corners.append(item)
    return dict(schema="atg-cut-1",limit=480,priceUnit="per block",base=8,
                costs=[str(m) for _,m,_,_ in data],corners=corners)

if __name__=='__main__':
    from pathlib import Path
    import sys
    result=fixture()
    output=json.dumps(result,indent=2)+"\n"
    path=Path(__file__).resolve().parents[2]/"companions"/"price-geometry"/"cuts.json"
    if "--write" in sys.argv:
        path.write_text(output,encoding="utf8")
    assert path.read_text(encoding="utf8")==output
    print("481 exact costs and 18 finite corners verified")
    for c in result["corners"]:
        if "grid" in c:
            print(c["left"],c["right"],c["grid"],c["candidate"])
