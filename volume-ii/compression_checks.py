"""Exact shelf counts and independent finite tests for Part IX."""
from math import comb, sqrt
from random import Random

def shelf(n,heavy,lights,percent):
    debt=percent*(heavy+lights)**n
    before=0
    for h in range(n+1):
        width=comb(n,h)*lights**h
        price=100*heavy**(n-h)
        if debt<=width*price:
            return h,before+(debt+price-1)//price
        debt-=width*price
        before+=width
    raise AssertionError

assert [shelf(n,4,2,75)[1] for n in (1,2,4,6)]==[2,4,22,124]
assert [shelf(n,1,3,75)[1] for n in (1,2)]==[3,12]
rows=[shelf(n,3,1,99) for n in (4,8,16,32,64,100,128,256,512)]
assert [h for h,k in rows]==[3,5,8,14,24,35,44,80,151]
assert [(k-1).bit_length() for h,k in rows]==[4,8,16,31,59,91,116,226,444]
assert [k for h,k in rows[:6]]==[15,205,37547,1089021565,527815044188681648,2137058501717232257786901703]
assert (sqrt(3)/2)**28<.02<(sqrt(3)/2)**27
assert shelf(2,9,1,90)==(1,2)
assert comb(6,2)*comb(4,2)==90 and comb(20,10)==184756

def energy(x):
    return sum(t*t for t in x)

def check_tree(x):
    m=len(x)
    y=x.copy()
    for j in range(m,1,-1):
        y[j-1]-=y[j//2-1]
    z=y.copy()
    for j in range(2,m+1):
        z[j-1]+=z[j//2-1]
    assert z==x
    assert energy(y)<=6*energy(x)<=6*m*m.bit_length()*energy(y)
    return y

assert check_tree([4,7,2,8,6,3,1])==[4,3,-2,1,-1,1,-1]
rng=Random(85)
for m in range(1,514):
    assert check_tree([-7]*m)==[-7]+[0]*(m-1)
    check_tree([rng.randrange(-30,31) for _ in range(m)])
for n in range(1,9):
    scores=[1]
    for _ in range(n):
        scores=[a*b for a in scores for b in (1,1,-2)]
    scores.sort(key=abs,reverse=True)
    k=shelf(n,4,2,75)[1]
    assert 4*energy(scores[:k-1])<3*6**n<=4*energy(scores[:k])
    for limit in (1,3,16,256):
        roots=0
        for t in set(scores[:k]):
            count=scores[:k].count(t)
            for i in range(0,count,limit):
                roots+=sum(v!=0 for v in check_tree([t]*min(limit,count-i)))
        assert roots*limit<=k+(n+1)*limit
print("Part IX shelf, angle, cut and integer tree checks passed.")
