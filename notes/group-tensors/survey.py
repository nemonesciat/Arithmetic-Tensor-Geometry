"""Run with Python 3.10+ and the standard library. No dense multiplication table."""
from collections import Counter
from itertools import combinations, product
from math import comb, lcm
from fractions import Fraction


def content(m, p, n):
    # (1-g)^n, collected on the basis of C_m.
    c = [0]*m
    for i in range(n+1):
        c[i % m] += (-1)**i*comb(n,i)
    k = 0
    while all(x % p == 0 for x in c):
        k += 1
        c = [x//p for x in c]
    return k


def rate(m,p):
    if m == 1:
        return 'infinity'
    q = m
    while q % p == 0:
        q //= p
    return str(Fraction(1,m-m//p)) if q == 1 else '0'


def check_contents():
    count = 0
    for m,p,n in product(range(2,33),(2,3,5,7,11),range(1,81)):
        wanted = max(0,(n-m//p)//(m-m//p)) if rate(m,p)!='0' else 0
        assert content(m,p,n)==wanted,(m,p,n)
        count += 1
    print('Exact coefficient checks',count)


def small_groups():
    for p in (2,3,5):
        # p=2 gives a dihedral group of order 8, not exponent two.
        el = list(product(range(p),repeat=3))
        def mul(x,y):
            a,b,c=x
            d,e,f=y
            return ((a+d)%p,(b+e)%p,(c+f+a*e)%p)
        def order(x):
            z=(0,0,0)
            for k in range(1,len(el)+1):
                z=mul(z,x)
                if z==(0,0,0):
                    return k
        hist=Counter(map(order,el))
        commute=sum(mul(x,y)==mul(y,x) for x,y in product(el,repeat=2))
        assert commute==p**3*(p**2+p-1)
        if p>2:
            assert hist=={1:1,p:p**3-1}
        print('Heisenberg',p,dict(hist),'commuting',commute,'of',p**6)


def permutation(*cycles):
    t=list(range(11))
    for cyc in cycles:
        for a,b in zip(cyc,cyc[1:]+cyc[:1]):
            t[a-1]=b-1
    return tuple(t)


def order(g):
    seen=set()
    m=1
    for i in range(len(g)):
        j=i
        n=0
        while j not in seen:
            seen.add(j)
            n+=1
            j=g[j]
        if n:
            m=lcm(m,n)
    return m


def mathieu():
    # Natural action, https://brauer.maths.qmul.ac.uk/Atlas/spor/M11/
    a=permutation((2,10),(4,11),(5,7),(8,9))
    b=permutation((1,4,3,8),(2,5,6,9))
    todo=[permutation()]
    seen=set(todo)
    for g in todo:
        for s in (a,b):
            h=tuple(g[i] for i in s)
            if h not in seen:
                seen.add(h)
                todo.append(h)
    assert len(seen)==7920
    hist=Counter(map(order,seen))
    print('M11 element orders',dict(sorted(hist.items())))
    for p in (2,3,5,11):
        counts=Counter()
        for m,n in hist.items():
            if m>1:
                counts[rate(m,p)]+=n
        print('p',p,'rates',dict(sorted(counts.items())))


def nine_labels():
    edges = [(i, i ^ bit) for i in range(8) for bit in (1, 2, 4)
             if i < (i ^ bit) and (i, i ^ bit) != (0, 1)]
    edges += [(0, 8), (1, 8), (7, 8)]
    assert len(edges) == 14
    for pair in combinations(range(9), 2):
        remaining = set(range(9)) - set(pair)
        reached = {min(remaining)}
        for _ in remaining:
            reached |= {v for x, y in edges for u, v in ((x, y), (y, x))
                        if u in reached and v in remaining}
        assert reached == remaining, pair
    print('Nine labels, 14 questions, all 36 double deletions connected')


def theta(q):
    # The mean of the tilted digit law increases with t.
    lo,hi=0.,1.
    for _ in range(70):
        t=(lo+hi)/2
        if sum((3*i-q+1)*t**i for i in range(q))<0:
            lo=t
        else:
            hi=t
    return sum(t**i for i in range(q))*t**(-(q-1)/3)


if __name__=='__main__':
    check_contents()
    small_groups()
    nine_labels()
    mathieu()
    print('Characteristic two asymptotic subranks: C4, C2 x C2')
    print(theta(4),theta(2)**2)
    # Use the rational tangent to 1/t at 2/3 for every positive t.
    # The quadratic lower bound 4 - 5t/4 + t^2 has minimum 231/64.
    assert Fraction(231,64)**3 > Fraction(9,4)**3*4
