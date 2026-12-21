"""Paper XXXVII. Python 3.11+, standard library. Run without -O."""
from collections import Counter
from itertools import combinations
from math import sqrt, sin, cos, radians
from random import Random
from statistics import mean
import json

X = range(8)
signs = [tuple(2*((x >> i) & 1)-1 for i in range(3)) for x in X]
def rot(x, j):
    return ((x << j) | (x >> (3-j))) & 7

def partitions(p=(0,)):
    if len(p)==8:
        yield p
    else:
        for v in range(max(p)+2):
            yield from partitions(p+(v,))

def audit(code):
    cells = [[x for x in X if code[x]==label] for label in dict.fromkeys(code)]
    # Best bit decoders and best separate update table for every action.
    miss = [sum(min(k, len(c)-k) for c in cells
                for k in [sum((x>>i)&1 for x in c)]) for i in range(3)]
    err = [8-sum(max(Counter(code[rot(x,j)^a] for x in c).values())
                 for c in cells) for j in range(3) for a in X]
    # epsilon >= beta * D, in units 1/192.
    assert sum(err) >= (8-2*min(miss))*sum(miss)
    return sum(miss),sum(err),sum(err[:8])

def exhaustive():
    best = {k:[24]*3 for k in (1,2,4,8)}
    exact=[0,0]
    for count,p in enumerate(partitions(),1):
        loss,e,t=audit(p)
        exact[0]+=t==0
        exact[1]+=e==0
        for k,row in best.items():
            if max(p)<k:
                for i,allowed in enumerate([True,t==0,e==0]):
                    if allowed:
                        row[i]=min(row[i],loss)
    assert (count,exact)==(4140,[16,4])
    assert best=={1:[12,12,12],2:[6,8,12],4:[4,4,12],8:[0,0,0]}
    return dict(partitions=count,stable=exact,min_errors_of_24=best)

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def apply(W,x):
    return [dot(w,x) for w in W]

def train(w,seed):
    # Three future cyclic reads are the three input signs in sequence.
    # Even parity rows have covariance I. Odd rows are their antipodes.
    rng=Random(seed)
    def mat(n,m):
        return [[rng.uniform(-.5,.5) for _ in range(m)] for _ in range(n)]
    A,B=mat(w,3),mat(3,w)
    data=[signs[x] for x in X if x.bit_count()%2==0]
    for epoch in range(350):
        rng.shuffle(data)
        for x in data:
            h=apply(A,x)
            e=[v-t for v,t in zip(apply(B,h),x)]
            dh=apply(zip(*B),e)
            for W,delta,inp in [(A,dh,x),(B,e,h)]:
                for row,d in zip(W,delta):
                    for i,v in enumerate(inp):
                        row[i]-=.04*d*v
    scale=sqrt(w/sum(dot(r,r) for r in A))
    return [[scale*y for y in apply(A,x)] for x in signs], [[v/scale for v in r] for r in B]

def turn(x,degrees):
    a=radians(degrees)
    return [cos(a)*x[0]-sin(a)*x[1],sin(a)*x[0]+cos(a)*x[1],*x[2:]]

def gram(z):
    v=[dot(a,b) for a in z for b in z]
    return [x/sqrt(dot(v,v)) for x in v]

def trial(w):
    rows=[]
    grams=[]
    worst=0
    for seed in range(20):
        z,B=train(w,seed)
        g=gram(z)
        grams.append(g)
        scores=[]
        for angle in range(0,90,5):
            h=[turn(v,angle) for v in z]
            b=[turn(v,angle) for v in B]
            assert max(abs(x-y) for x,y in zip(g,gram(h)))<1e-12
            worst=max(worst,max(abs(v-t) for row,x in zip(h,signs)
                                for v,t in zip(apply(b,row),x)))
            assert min(abs(v) for row in h for v in row)>1e-10
            code=[tuple(1 if v>0 else -1 for v in row) for row in h]
            loss,defect,_=audit(code)
            fixed=sum((v>=0)!=(t>0) for row,x in zip(code,signs)
                      for v,t in zip(apply(b,row),x))
            assert loss<=fixed
            scores.append([angle,len(set(code)),24-loss,24-fixed,defect])
        rows.append(scores)
    assert worst<1e-8
    sims=[dot(a,b) for a,b in combinations(grams,2)]
    def spread(i):
        return [max(r[i] for r in s)-min(r[i] for r in s) for s in rows]
    def summary(i):
        vals=[r[i] for s in rows for r in s]
        return [min(vals),round(mean(vals),5),max(vals)]
    return dict(max_error=worst,cka=[min(sims),mean(sims),max(sims)],
                labels=summary(1),best_correct=summary(2),fixed_correct=summary(3),
                changed_best=sum(d>0 for d in spread(2)),max_swing=max(spread(2)),
                changed_fixed=sum(d>0 for d in spread(3)),by_seed=rows)

if __name__=='__main__':
    assert __debug__
    print(json.dumps(dict(exact=exhaustive(),trials={w:trial(w) for w in (3,6)})))
