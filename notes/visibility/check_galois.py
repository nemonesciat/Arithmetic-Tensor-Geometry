"""Exhaust all totally real biquadratic fields through the stated height."""
from itertools import product, permutations
from math import prod, isqrt, gcd


P=(3,5,7)
def disc(a): return a if a%4==1 else 4*a

def signature(a,b,p):
    u=(a%p==0)+2*(b%p==0)
    def bit(x):
        return int(pow(x//p if x%p==0 else x,(p-1)//2,p)!=1)
    v=bit(a)+2*bit(b)
    v=min(v,v^u)  # Frobenius modulo inertia
    return (u,v), (int(u!=0),int(v!=0))

def run(B):
    fields=set()
    marked,plain={},{}
    for q in range(1,B+1,2):
        fs=[p for p in range(3,isqrt(q)+1,2) if q%p==0 and
            all(p%j for j in range(2,isqrt(p)+1))]
        if any(q%(p*p)==0 for p in fs): continue
        rem=q//prod(fs)
        if rem>1: fs.append(rem)
        for bits in product((1,2,3),repeat=len(fs)):
            a0=prod(p for p,t in zip(fs,bits) if t&1)
            b0=prod(p for p,t in zip(fs,bits) if t&2)
            for i,j in product((1,2),repeat=2):
                a,b=i*a0,j*b0
                c=a*b//gcd(a,b)**2
                if not 1<a<b<c: continue
                D=disc(a)*disc(b)*disc(c)
                if D>B*B: continue
                assert D%(q*q)==0 and (a,b,c) not in fields
                fields.add((a,b,c))
                if D==406707889: print('witness',a,b,c)
                ordinary=set()
                for x,y in permutations((a,b,c),2):
                    m,o=zip(*(signature(x,y,p) for p in P))
                    # Independently recover the marked coset from all three quadratic replies.
                    for p,(u,v) in zip(P,m):
                        for index,t in enumerate((x,y,x*y//gcd(x,y)**2),1):
                            ram=(u & index).bit_count()%2
                            assert ram == int(t%p==0)
                            if not ram:
                                squares={z*z%p for z in range(1,p)}
                                assert (v & index).bit_count()%2 == int(t%p not in squares)
                    ordinary.add(o)
                    marked[m]=min(D,marked.get(m,D))
                    plain[o]=min(D,plain.get(o,D))
                assert len(ordinary)==1
    print('fields',len(fields))
    print('height,ordinary,marked')
    for h in (10000,100000,1000000,25000000,B*B):
        print(h,sum(x<=h for x in plain.values()),sum(x<=h for x in marked.values()),sep=',')
    for label,t,total in [('ordinary',plain,64),('marked',marked,1000)]:
        assert len(t)<=total
        assert len(t)==total and max(t.values())==406707889
        print(label,'threshold',max(t.values()),[w for w,h in t.items() if h==406707889][:3])
if __name__=='__main__':
    run(50000)
