"""Checks for Paper XXI, Theorem 8. Python 3.10+, standard library."""
from itertools import product
from reversible_gate import parts


def rank(rows, p):
    a = [list(row) for row in rows]
    n = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(n,len(a)) if a[i][col] % p), None)
        if pivot is None:
            continue
        a[pivot],a[n] = a[n],a[pivot]
        for i in range(n+1,len(a)):
            c = a[i][col]*pow(a[n][col],-1,p)
            a[i] = [(x-c*y)%p for x,y in zip(a[i],a[n])]
        n += 1
    return n


def differential_rank(f, x, p):
    # For a homogeneous quadratic, F(x+e)-F(x)-F(e)=DF_x(e).
    rows = []
    for j in range(len(x)):
        e = tuple(int(i == j) for i in range(len(x)))
        plus = tuple(a+b for a,b in zip(x,e))
        rows.append([a-b-c for a,b,c in zip(f(plus),f(x),f(e))])
    return rank(rows,p)


def pair(d):
    def f(t):
        x,z,u,v = t
        return (x*x+u*u,z*z+v*v+2*d*x*v,2*x*u+d*v*v,2*z*v)
    return f


def check_restriction(p):
    # Exhaust all two-dimensional M and symmetric R over the smallest odd field.
    for a,b,c,d in product(range(p),repeat=4):
        m = ((a,b),(c,d))
        kernel = [(x,y) for x,y in product(range(p), repeat=2)
                  if not (a*x+c*y)%p and not (b*x+d*y)%p]
        for e,f,g in product(range(p),repeat=3):
            block = ((a,b,e,f),(c,d,f,g),(0,0,a,c),(0,0,b,d))
            rest = [[(x*(e*u+f*v)+y*(f*u+g*v))%p for u,v in kernel]
                    for x,y in kernel]
            assert rank(block,p)==2*rank(m,p)+rank(rest,p)


def test(p):
    d = 2 if p==5 else 1
    assert (1+4*d**6)%p
    for a in range(p):
        f = pair(a)
        zeros = [t for t in product(range(p),repeat=4) if any(t)
                 and not any(c%p for c in f(t))]
        assert bool(zeros) == ((1+4*a**6)%p == 0)
        for x,z in product(range(p),repeat=2):
            assert f((x,z,0,0)) == (x*x,z*z,0,0)
    excess = {w:differential_rank(parts,w+(0,0,0),p)-2*sum(w)
              for w in product((0,1),repeat=3)}
    print(p, list(excess.values()))
    assert list(excess.values()) == [0,2,2,0,2,2,2,-2]
    for param in (0,d):
        pair_excess = [differential_rank(pair(param),(x,0,0,0),p)-2*x
                       for x in (0,1)]
        assert pair_excess == [0,int(param!=0)]
        for sat,truth in product((0,1),repeat=2):
            # Small clock model, with supplied Boolean answers, not a QBF compiler.
            s,L = 2,7
            C = 2*3**s+1
            clock = toggle = phase = 0
            seen = set()
            ranks = set()
            while (clock,toggle,phase) not in seen:
                seen.add((clock,toggle,phase))
                pulse = truth and clock==3**s
                hit = sat and clock%4==3
                ranks.add([0,excess[(1,1,1)],excess[(1,0,0)],
                           2*pair_excess[1]+pair_excess[hit],
                           2*pair_excess[1]+2*pair_excess[pulse],0,0][phase])
                phase = (phase+1)%L
                if phase==0:
                    toggle ^= pulse
                    clock = (clock+1)%C
            assert (clock,toggle,phase)==(0,0,0)
            assert len(seen)==L*C*(1+truth)
            delta = {r-min(ranks) for r in ranks}
            expected = {0,2,4}
            if param and sat:
                expected.add(5)
            if param and truth:
                expected.add(6)
            assert delta==expected


if __name__=="__main__":
    check_restriction(3)
    for p in (3,5,7,11,13):
        test(p)
    print("Local rank tables, pair tests and small clock models passed.")
