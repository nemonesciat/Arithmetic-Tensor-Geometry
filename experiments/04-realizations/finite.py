"""Exact finite experiments for Paper XXXV. Run without -O, Python 3.10+."""
from itertools import product
from math import isqrt
import csv

def mat(B,x):
    return [sum(b*t for b,t in zip(row,x)) for row in B]
def word(i,n):
    return [1 if j==i else -1 for j in range(n)]+[1]
def trans(f):
    return [[int(t==j) for t in f]+[f.count(j)-1] for j in range(len(f))]+[[0]*len(f)+[1]]
def quant(v,D):
    assert all(t%(2*D) for t in v) # exclude rounding ties
    return [2*((2*D+t)//(2*D))-1 for t in v]
def raw(B,x,y,quadratic=False):
    r=[4*a-3*b for a,b in zip(x,y)]
    v=mat(B,r)
    if quadratic:
        v=[t*r[-1] for t in v]
    return [3*t for t in v],[4*t for t in v]
def paired(B,w):
    # first symmetric step writes the successor to the first bank
    K=1+4*sum(t*t for row in B for t in row)
    Bt=list(zip(*B))
    x=[a+2*b for a,b in zip(w,mat(B,w))]
    y=[K*a+2*b for a,b in zip(w,mat(Bt,w))]
    L=10*K
    x,y=quant(x,L),quant(y,L)
    return quant([5*a+2*b for a,b in zip(x,y)],10),quant([2*a+b for a,b in zip(x,y)],10)
def check(n):
    D=2048*(n+1)**2
    count=0
    for f in product(range(n),repeat=n):
        B=trans(f)
        for i,j in enumerate(f):
            w=word(i,n)
            v=word(j,n)
            for quadratic in (False,True):
                x,y=raw(B,w,w,quadratic)
                assert quant(x,D)==quant(y,D)==v
                assert raw(B,x,y,quadratic)==([0]*(n+1),[0]*(n+1))
            assert paired(B,w)==(v,v)
            count+=1
    return [n,n**n,count]
def precision():
    # alpha = sqrt(2)-1. Compute floor(2^k alpha) and both rounded candidates exactly.
    for k in range(2048):
        N=2**k
        a=isqrt(2*N*N)-N
        fixed=[]
        for z in range(a-1,a+3):
            # floor((z + 2*N*alpha)/3 + 1/2)
            q=(2*z+isqrt(32*N*N)-4*N+3)//6
            if q==z: fixed.append(z)
        pair=(isqrt(32*N*N)-4*N)%4
        assert len(fixed)==1+int(pair in (1,2))
        yield [k,pair,len(fixed)]
if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    rows=[check(n) for n in range(1,6)]
    for file,head,values in [('finite','size maps transitions',rows),('surd','bits next_two_bits_as_integer fixed_points',precision())]:
        with open(file+'.csv','w',newline='') as stream:
            w=csv.writer(stream,lineterminator='\n')
            w.writerow(head.split());w.writerows(values)
    print(rows, sum(t[1] for t in rows),sum(t[2] for t in rows))
