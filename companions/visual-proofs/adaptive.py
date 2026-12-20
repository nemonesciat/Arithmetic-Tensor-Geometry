"""Paper VI. python adaptive.py [--export] from this directory. Standard library."""
from itertools import product, combinations
from pathlib import Path
import json
import sys
from memory import points, cost, coeff, row

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def card(p):
    x, t = p
    return (x*x-x*t, t*t-x*t, x*t)

def grid(h):
    L = 1 << (h-1)
    lines = [(1,j) for j in range(L)] + [(j,1) for j in range(0,L,2)]
    for x, y in product(lines, repeat=2):
        yield x, y, [a*b for a in card(x) for b in card(y)]

def simulate(h, samples=None):
    # No oracle means choose the smallest possible valuation at each split.
    # The three odd samples are 00,01,12. Indices use (10,01,11) in each slot.
    first = [cost(z,h) for z in samples] if samples is not None else [
        int(i not in (0,1,5)) for i in range(9)]
    steps = [dict(x=x,y=y,answer=v) for (x,y),v in zip(product(points,repeat=2),first)]
    content = min(first)
    if content >= h-1:
        return steps, [1<<v if v<h else 0 for v in first]
    H = h-content
    M = 1<<H
    lower = [v-content for v in first]
    pivot = lower.index(0)
    base = [(1<<v)%M for v in lower]
    gens = [[(2<<v) if i==j else 0 for j in range(9)]
            for i,v in enumerate(lower) if i!=pivot and v+1<H]
    for x,y,r in grid(H):
        a = dot(r,base)
        images = [dot(r,g) for g in gens]
        d = min((cost(z,H) for z in images),default=H)
        if d==H or cost(a,H)<d:
            continue
        v = d if samples is None else cost(dot(r,samples),h)-content
        assert d<=v<=H
        steps.append(dict(x=x,y=y,answer=v+content,minimum=d+content))
        # Solve one linear congruence for a generator with minimal image valuation.
        k = next(i for i,z in enumerate(images) if cost(z,H)==d)
        g = gens[k]
        inverse = pow(images[k]>>d,-1,M)
        def move(vec, delta):
            assert delta%(1<<d)==0
            return [(b+c*inverse*(delta>>d))%M for b,c in zip(vec,g)]
        base = move(base,(1<<v)-a)
        gens = [move(u,-z) for u,z in zip(gens,images) if u is not g]
        period = 1 << (min(H,v+1)-d)
        gens.append([(period*c)%M for c in g])
        gens = [u for u in gens if any(u)]
    return steps,[z<<content for z in base]

def verify(h, samples=None):
    steps,out = simulate(h,samples)
    C = coeff(out)
    original = coeff(samples) if samples is not None else C
    assert len(steps)<=8*h-7
    for s in steps:
        assert cost(dot(row(s['x'],s['y']),original),h)==s['answer']
    for x,y,_ in grid(h):
        assert cost(dot(row(x,y),original),h)==cost(dot(row(x,y),C),h)
    return dict(cap=h,sampleValues=out,coefficients=C,steps=steps)

def shifted_sets(h):
    # Test the fixed lower bound inside one cell before transport.
    L = 1 << (h-1)
    for v in range(2,L,4):
        for u in range(0,L,4):
            hits = 0
            for j in range(L//4):
                t = u+4*j
                q = t*(1+v)+(1+t+t*t)*v*v
                hits += cost(q,h)!=cost(q+(1<<(h-2))*v,h)
            assert hits==1

def patterns():
    masks = set()
    for a,b in combinations(range(9),2):
        for c in range(9):
            if a//3==b//3 and c//3!=a//3 and c%3 not in (a%3,b%3):
                masks.add(frozenset((a,b,c)))
                masks.add(frozenset(i%3*3+i//3 for i in (a,b,c)))
    counts=[sum({a,b}<=m for m in masks) for a,b in combinations(range(9),2)]
    assert len(masks)==36 and min(counts)>=2
    print('Hard masks',len(masks),'completions per pair',sorted(set(counts)))

if __name__=='__main__':
    patterns()
    for h in range(3,10):
        shifted_sets(h)
    print('Shifted separating sets partition the cell at caps 3 through 9')
    for h in range(2,7):
        record=verify(h)
        assert len(record['steps'])==8*h-7
        assert simulate(h,record['sampleValues'])[0]==record['steps']
        for samples in ([0]*9,[1]*9,[i*i*2 for i in range(9)],
                        [2,3,4,5,6,7,8,9,10],[2,0,0,0,0,0,0,0,0]):
            verify(h,samples)
        print('cap',h,'worst transcript',len(record['steps']))
        if h==3 and '--export' in sys.argv:
            Path(__file__).with_name('adaptive-17.json').write_text(
                json.dumps(record,indent=2)+'\n',encoding='utf8')
