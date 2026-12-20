"""Run with Python 3.10+ next to survey.py. No external packages."""
from collections import Counter
from itertools import product
from survey import permutation, order, theta

def compose(x,y):
    return tuple(x[i] for i in y)

def inv(g):
    return tuple(g.index(i) for i in range(len(g)))

def pairs():
    a=permutation((2,10),(4,11),(5,7),(8,9))
    b=permutation((1,4,3,8),(2,5,6,9))
    todo=[permutation()]
    group=set(todo)
    for g in todo:
        for s in (a,b):
            h=compose(g,s)
            if h not in group:
                group.add(h)
                todo.append(h)
    assert len(group)==7920
    inverse={g:inv(g) for g in group}
    remaining=group.copy()
    counts=Counter()
    classes=0
    orbit_count=0
    while remaining:
        x=min(remaining)
        orbit={compose(compose(g,x),inverse[g]) for g in group}
        remaining-=orbit
        classes+=1
        orbit_count+=len(group)//len(orbit)
        for y in group:
            c=compose(compose(compose(x,y),inverse[x]),inverse[y])
            counts[order(c)]+=len(orbit)
    assert sum(counts.values())==len(group)**2
    assert counts[1]==classes*len(group)
    print('Ordered pair orbits',orbit_count)
    print('M11 classes',classes,'commutator orders',dict(sorted(counts.items())))

def square(v):
    out=Counter()
    for ((i,j),x),((k,l),y) in product(v.items(),repeat=2):
        out[(i+k)%11,(j+l)%3]+=x*y
    return out

def pack(x):
    return Counter({(i,j):a for i,a in zip((1,3,8),x) for j in (0,1)})

def project(v):
    return pack([v[i,0]+sum(v[k,j] for j in range(3))+v[l,0]
                 for i,k,l in [(1,2,9),(3,6,4),(8,5,0)]])

def test():
    for i,j in product(range(11),range(3)):
        t=project(Counter({(i,j):1}))
        assert project(t)==t and set(t.values())<={0,1}
    for x,y,z in product(range(-3,4),repeat=3):
        assert project(square(pack((x,y,z))))==pack((4*x*x+2*x*z,4*y*y+2*x*y,4*z*z+2*z*y))
    print('C33 basis columns and 343 signed triples passed')
    t=0.7
    print('UT3 lower and upper',theta(3)**3,(1+t+t*t)**2*(1+t*t+t**4)*t**(-8/3))

if __name__=='__main__':
    test()
    pairs()
