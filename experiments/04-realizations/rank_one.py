"""Exact checks for XXXV draft 3. Python 3.10+. No floating-point decisions."""
from itertools import product
from math import isqrt
import csv

def inner(a,b):
    return sum(x*y for x,y in zip(a,b))

def code(j,p):
    return (1,)*j+(0,)*(p-j)

def recurrent(f):
    states=set(range(len(f)))
    while True:
        out={f[i] for i in states}
        if out==states:return states
        states=out

def fixed(p):
    # All nonconstant maps use u = ones, v = successive differences plus
    # a balancing final entry. Normalization fixes the singular value at 1/(8p).
    # For constant maps only the last (invisible) input is read.
    corners=list(product((0,1),repeat=p))
    labels=[code(i,p) for i in range(p)]
    rank={x:i for i,x in enumerate(labels)}
    total=0
    for f in product(range(p),repeat=p):
        v=[b-a for a,b in zip(f,f[1:])]+[f[0]-f[-1]]
        const=not any(v)
        u=[1]*(p-1)+[int(not const)]
        if const:v[-1]=1
        assert inner(u,v)==0
        den2=(8*p)**2*inner(u,u)*inner(v,v)
        # No square roots needed. Check deviations from each output center
        # at both possible extreme readouts. Half-integer thresholds have
        # odd numerators; the spare output is centered at zero.
        for t in [sum(min(x,0) for x in v),sum(max(x,0) for x in v)]:
            assert 4*(u[-1]*t)**2 < den2
            for i in range(p-1):
                z=2*(t+f[0]-i)-1
                assert 0<z*z<den2
        # All intermediate readouts are integral. This proves that all p
        # outputs below are exactly the nearest-integer decisions.
        def target(x):
            j=f[0]+inner(v,x)
            return max(0,min(j,p-1))
        table=tuple(target(x) for x in labels)
        assert table==f
        # Every cube input maps into the chain, including all non-code inputs.
        # A deliberately independent comparison using each threshold.
        for x in corners:
            t=inner(v,x)+f[0]
            bits=tuple(int(2*t>2*i+1) for i in range(p-1))+(0,)
            assert rank[bits]==max(0,min(t,p-1))
        total+=len(recurrent(table))
    return p,p**p,p**p*len(corners),total

def cycle(p):
    order=list(range(0,p+1,2))+list(range(1,p+1,2))[::-1]
    f=[None]*(p+1)
    for i,j in zip(order,order[1:]+order[:1]):f[i]=j
    v=[b-a for a,b in zip(f,f[1:])]
    P=sum(max(0,vj) for vj in v)
    N=sum(max(0,-vj) for vj in v)
    u=[N if t>0 else P for t in v]
    D=1<<(128*p*p-1).bit_length()
    assert inner(u,v)==0 and max(map(abs,v))<=5 and 3*min(u)>=p
    assert 4*max(u)*sum(map(abs,v))<D
    assert 16*inner(u,u)*inner(v,v)<D*D
    assert 768*p*min(u)>=D
    minimum=D
    e=set()
    partial=0
    for j in range(p+1):
        if j:partial+=v[j-1]
        score=partial+f[0]
        assert score==f[j]
        # Exact signed register computation of each affine output.
        numerator=[a*(2*score-2*i-1) for i,a in enumerate(u)]
        assert max(map(abs,numerator))<D
        minimum=min(minimum,min(map(abs,numerator)))
        out=tuple((2*D+t)//(2*D) for t in numerator)
        assert out==code(f[j],p)
        # v dot error, with denominator 2D.
        e.add(sum(b*(2*D*x-D-t) for b,x,t in zip(v,out,numerator)))
    assert len(e)==p+1 and minimum==min(u)
    return p,p+1,D,minimum,2*D,len(e)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    for name,head,rows in [
        ('fixed_tensor','dimension rules cube_inputs recurrent_total',[fixed(p) for p in range(2,7)]),
        ('sharp_cycle','dimension period D margin_num margin_den error_values',[cycle(p) for p in [*range(2,65),128,256,512]])]:
        with open(name+'.csv','w',newline='') as file:
            w=csv.writer(file,lineterminator='\n')
            w.writerow(head.split())
            w.writerows(rows)
        print(name,rows[-5:])
