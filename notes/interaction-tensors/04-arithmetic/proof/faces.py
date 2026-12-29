from math import gcd,lcm
from fractions import Fraction as F
from itertools import permutations
from collections import Counter
import json,sys
def sign(i):return (-1)**i.bit_count()
def q(x):return (-1)**(x.bit_count()//2)
R=range(16);W=[sum(q(x)*sign(s&x) for x in R) for s in R]
P=[(s,b) for s in R for b in R if W[s]==4*sign(b)]
L=[[i for i,(s,b) in enumerate(P) if a==b^(s&x)] for x in R for a in R if q(x)*sign(a)==-1]
def primitive(a):
 g=gcd(*a) or 1
 return tuple(x//g for x in a)
def init(Z,j):
 # solve Lw =3t and w0=wj=3t; keep free coords among atom variables
 rows=[[int(i in l) for i in range(128)]+[-3] for l in L+[[0],[j]]]
 rows+=[[int(i==z) for i in range(129)] for z in Z]
 pivot=[];free=[]
 fav=[7, 9, 36, 37, 54, 63, 64, 78, 97, 101, 110, 117, 119, 121, 125] if j==26 else []
 for col in [128]+[i for i in range(128) if i not in fav]+fav:
    k=len(pivot)
    pick=next((i for i in range(k,len(rows)) if rows[i][col]),None)
    if pick is None:free.append(col);continue
    rows[k],rows[pick]=rows[pick],rows[k]
    a=rows[k];pivot.append(col)
    for i,b in enumerate(rows):
        if i!=k and b[col]:
            rows[i]=primitive([a[col]*y-b[col]*x for x,y in zip(a,b)])
 rays=[]
 for i in free:
    r=[F(0)]*129;r[i]=F(1)
    for j,b in zip(pivot,rows):r[j]=F(-b[i],b[j])
    d=lcm(*(x.denominator for x in r))
    rays.append(tuple(int(d*x) for x in r))
 return rays,free
def vertices(Z,j,verbose=False):
 rays,free=init(Z,j);k=len(free);rest=set(range(128))-set(free)
 active=[sum(1<<i for i in free if not r[i]) for r in rays]
 while rest:
    def score(i):
        a=sum(r[i]<0 for r in rays)
        return (a*(len(rays)-a),i)
    def order(i):
        p=sum(r[i]>0 for r in rays);n=sum(r[i]<0 for r in rays)
        return ((0,0) if n==0 else (1,p*n),i)
    i=min(rest,key=order);rest.remove(i)
    if not any(r[i]<0 for r in rays):continue
    pos=[h for h,r in enumerate(rays) if r[i]>0]
    neg=[h for h,r in enumerate(rays) if r[i]<0]
    stay=[h for h,r in enumerate(rays) if not r[i]]
    new=[rays[h] for h in pos+stay]
    marks=[active[h] for h in pos]+[active[h]|(1<<i) for h in stay]
    if neg:
        hit={}
        for a,F0 in enumerate(active):
            for z in range(128):
                if F0>>z&1:hit[z]=hit.get(z,0)|(1<<a)
        for h in pos:
            for l in neg:
                joint=active[h]&active[l]
                if joint.bit_count()<k-2:continue
                test=(1<<len(rays))-1
                t=joint
                while t and test.bit_count()>2:
                    b=t&-t;test&=hit[b.bit_length()-1];t-=b
                if test.bit_count()!=2:continue
                a,b=rays[h],rays[l]
                new.append(primitive([a[i]*y-b[i]*x for x,y in zip(a,b)]));marks.append(joint|(1<<i))
    rays,active=new,marks
    if verbose and neg:
        with open("fast.log","a") as f:print(i,len(rays),file=f)
 return rays
def cost(r):
 A={P[i] for i in range(128) if r[i]}
 mates={}
 def add(s,b,seen):
    for h in (1,2,4,8):
        for c in (b,b^h):
            y=(s^h,c)
            if y in A and y not in seen:
                seen.add(y)
                if y not in mates or add(*mates[y],seen):
                    mates[y]=(s,b);return True
    return False
 for s,b in A:
    if sign(s)>0:add(s,b,set())
 return len(A),len(A)-len(mates)
