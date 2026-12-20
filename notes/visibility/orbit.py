"""Paper XI draft 2. Finite checks, Python 3.10+, standard library."""
from itertools import product
from collections import Counter
from math import gcd


def tag(x,y):
    if y%2==0:
        return "I"
    return ("E","O","J","O")[x*pow(y,-1,4)%4]


def classify(g):
    a,b,c,d=g
    if not c%2:
        return "full"
    z=a*c%4
    if z==0:
        return "fib"
    if z==2:
        return "linear-even"
    return "linear-odd" if ((z-1)//2+d)%2==0 else "tri"


def step(g,x,y):
    a,b,c,d=g
    u,v=x*(x-y),2*y*(x+2*y)
    e=((u|v)&-(u|v)).bit_length()-1
    return (a*u+b*v)>>e,(c*u+d*v)>>e,e


def test(g,n):
    k=classify(g)
    m=2**n
    for x,y in [(1,2*t) for t in range(32)]+[(2+4*t,1) for t in range(32)]:
        u,v,_=step(g,x,y)
        if k.startswith('linear'):
            if k=='linear-even':
                assert tag(u,v)=='J'
            else:
                assert tag(u,v)=='O' and tag(*step(g,u,v)[:2])=='I'
        if k=='full':
            assert tag(u,v)=='I'
    if k not in ('fib','tri'):
        return
    # Ratios r=Y/X on the Fibonacci section, z/2 on the Tribonacci section.
    hits=Counter()
    for i in range(m*4):
        x,y=(1,i) if k=='fib' else (2*i,1)
        word=''
        for _ in range(3):
            x,y,e=step(g,x,y)
            word+=str(e)
            if k=='fib' and x%2:
                out=y*pow(x,-1,m)%m
                break
            if k=='tri' and not x%2:
                out=(x//2)*pow(y,-1,m)%m
                break
        else:
            raise AssertionError(g)
        hits[word,out]+=1
    expected={'1':2,'02':2} if k=='fib' else {'2':1,'201':1,'11':2}
    assert hits==Counter({(w,t):j for w,j in expected.items() for t in range(m)})


def cycles():
    # Each cycle length m on the model supplies a divisor on the simulated side.
    for a,b in product(range(1,21),repeat=2):
        seen=set()
        count=0
        for x in product(range(a),range(b)):
            if x in seen:
                continue
            count+=1
            z=x
            length=0
            while z not in seen:
                seen.add(z)
                z=((z[0]+1)%a,(z[1]+1)%b)
                length+=1
            assert length*gcd(a,b)==a*b
        assert count==gcd(a,b)
    print("400 cycle products checked")


if __name__=="__main__":
    cycles()
    # Any integral representative with determinant 1 mod 4 acts isometrically.
    matrices=[g for g in product(range(4),repeat=4) if (g[0]*g[3]-g[1]*g[2])%4==1]
    print(Counter(map(classify,matrices)))
    for g in matrices:
        test(g,9)
    assert all((a*a+b*b-6*c*c-6*d*d)%16
               for a,b,c,d in product(range(8),repeat=4) if (a|b|c|d)%2)
    print("All representatives passed. Norm obstruction checked modulo 16.")
