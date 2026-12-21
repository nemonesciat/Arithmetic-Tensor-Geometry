"""Exact integer check. Python 3.10+, no external dependencies."""
from itertools import product
from collections import Counter
import csv

def rotate(x,y,sign):
    # Numerator of rotation or inverse. Each entry has denominator 17.
    return ([15*a+sign*8*b for a,b in zip(x,y)],
            [15*b-sign*8*a for a,b in zip(x,y)])

def phase(z, second, rotated, r):
    m=len(z)//2
    center=r[:1]*m+r[1:]*m
    v=[511*a-b for a,b in zip(z,center)]
    x,y=v[:m],v[m:]
    scale=200
    if rotated:
        x,y=rotate(x,y,-1)
        scale*=17**2
    if not second:
        X=[5*a+2*b for a,b in zip(x,y)]
        Y=[2*a+b for a,b in zip(x,y)]
    else:
        X=[a+2*y[i-1] for i,a in enumerate(x)]
        Y=[5*b+2*x[(i+1)%m] for i,b in enumerate(y)]
    if rotated:
        X,Y=rotate(X,Y,1)
    den=511*scale
    out=[]
    for t,c in zip(X+Y,center):
        num=t+c*scale
        assert (2*num)% (2*den)!=den
        out.append((2*num+den)//(2*den))
    return tuple(out)

def cycles(graph):
    seen=set()
    counts=Counter()
    for x in graph:
        path={}
        while x not in seen and x not in path:
            path[x]=len(path)
            x=graph[x]
        if x in path:
            counts[len(path)-path[x]]+=1
        seen.update(path)
    return counts

def check(m,k,rot):
    r=tuple(a*2**k%511 for a in ((345,105) if rot else (255,255)))
    active=not rot and k%9==0
    nearest=tuple(int(c>255) for c in r[:1]*m+r[1:]*m)
    graph={}
    for z in product((0,1),repeat=2*m):
        first=phase(z,False,rot,r)
        last=phase(first,True,rot,r)
        if active:
            x=z[:m]
            assert first==x+x and last==x[-1:]+x[:-1]+x
        else:
            assert first==last==nearest
        graph[z]=last
    counts=cycles(graph)
    total=sum(p*num for p,num in counts.items())
    assert total==(2**m if active else 1)
    assert max(counts)==(m if active else 1)
    return [m,k,'rotated' if rot else 'original',*r,len(graph),total,max(counts),
            ' '.join(f'{p}:{counts[p]}' for p in sorted(counts))]

if __name__=='__main__':
    assert pow(2,9,511)==1
    rows=[check(m,k,r) for m in range(1,7) for k in range(9) for r in (False,True)]
    with open('graphs.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('m k_mod_9 frame rx ry starts recurrent max_period period_counts'.split())
        w.writerows(rows)
    print(len(rows),'graphs,',sum(row[5] for row in rows),'initial states')
    for row in rows[-18:-15]: print(row)
