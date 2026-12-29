"""Exact two-digit linear discovery planner. Standard library only."""
from fractions import Fraction
from functools import lru_cache
from math import comb


def schema(tool):
    def integer(lo, hi):
        return dict(type="integer", minimum=lo, maximum=hi)
    def array(items, hi):
        return dict(type="array", minItems=1, maxItems=hi, items=items)
    return tool("atg_discover",
        "Choose exactly budget rows to expose extra parity directions modulo four. "
        "rows are known offsets. Optional loads are bit masks of shared independent "
        "uniform binary vectors added twice to each row (default zero = exact). "
        "prices per coordinate. Returns zero-based witnesses. Max 4096 subsets.",
        dict(rows=array(array(integer(0,3),16),32), prices=array(integer(1,10000),16),
             loads=array(integer(0,2**32-1),32), budget=integer(1,12),
             objective=dict(type="string",enum=["expected","guaranteed","possible"])),
        ["rows","prices","budget"])


def bits(row):
    return sum((v & 1) << i for i,v in enumerate(row))


def relations(vectors):
    """Eliminate with provenance. Yield independent kernel masks."""
    pivots = {}
    for i,x in enumerate(vectors):
        mask = 1 << i
        while x:
            j = x.bit_length()-1
            if j not in pivots:
                pivots[j] = (x,mask)
                break
            y,b = pivots[j]
            x,mask = x^y,mask^b
        if not x:
            yield mask


def rank(xs):
    return len(xs)-sum(1 for _ in relations(xs))


@lru_cache(maxsize=256)
def mu(m,n):
    """Expected rank of m independent uniform binary n-vectors."""
    if not m or not n:
        return Fraction(0)
    q = Fraction(1,2**n)
    return q*mu(m-1,n)+(1-q)*(1+mu(m-1,n-1))


def intervals(prices):
    prev = 0
    for c in sorted(set(prices)):
        yield c-prev, bits([int(v>=c) for v in prices])
        prev = c


def analyze(rows,prices,loads):
    d = len(prices)
    low = list(map(bits,rows))
    augmented = [x | (z << d) for x,z in zip(low,loads)]
    kernel = list(relations(augmented))
    m = len(low)-rank(low)-len(kernel)
    fixed = []
    certificates = []
    for mask in kernel:
        ids = [i for i in range(len(low)) if mask >> i & 1]
        v = [sum(rows[i][j] for i in ids) % 4 for j in range(d)]
        if any(a % 2 for a in v):
            raise ArithmeticError("non-even sum")
        half = [a//2 for a in v]
        if rank(low+fixed+[bits(half)]) > rank(low+fixed):
            fixed.append(bits(half))
            certificates.append((ids,half))
    lo = hi = 0
    avg = Fraction()
    for w,mask in intervals(prices):
        a = [x & mask for x in low]
        r = rank(a)
        c = rank(a+[x & mask for x in fixed])-r
        g = mask.bit_count()-r
        lo += w*c
        avg += w*(c+mu(m,g-c))
        hi += w*min(g,c+m)
    return (lo,avg,hi), certificates


def verify(rows,loads,ids,parity):
    if not ids or any(type(i) is not int or not 0<=i<len(rows) for i in ids):
        return False
    if len(set(ids)) != len(ids) or len(parity)!=len(rows[0]):
        return False
    shared = 0
    for i in ids:
        shared ^= loads[i]
    return shared == 0 and all(v in (0,1) and sum(rows[i][j] for i in ids)%4 == 2*v
                               for j,v in enumerate(parity))


def solve(rows,prices,budget,loads=None,objective="expected"):
    def valid(xs,lo,hi):
        return isinstance(xs,list) and all(type(x) is int and lo<=x<=hi for x in xs)
    if not valid(prices,1,10000) or not 1<=len(prices)<=16:
        raise ValueError("supply 1..16 integer coordinate prices in 1..10000")
    if not isinstance(rows,list) or not 1<=len(rows)<=32 or not all(
            valid(x,0,3) and len(x)==len(prices) for x in rows):
        raise ValueError("supply 1..32 rows matching prices, entries 0..3")
    n = len(rows)
    if loads is None:
        loads = [0]*n
    if not valid(loads,0,2**32-1) or len(loads)!=n:
        raise ValueError("one unsigned 32-bit mask per row")
    if type(budget) is not int or not 1<=budget<=min(12,n) or comb(n,budget)>4096:
        raise ValueError("budget must select 1..12 available rows with <=4096 subsets")
    pos = ["guaranteed","expected","possible"].index(objective)
    best = None
    evaluated = pruned = 0

    def visit(ids,start):
        nonlocal best,evaluated,pruned
        need = budget-len(ids)
        sub = [rows[i] for i in ids]
        if need:
            if best is not None:
                low = list(map(bits,sub))
                spare = budget-rank(low)
                cap = sum(w*min(spare,mask.bit_count()-rank([x&mask for x in low]))
                          for w,mask in intervals(prices))
                if cap <= best[0][pos]:
                    pruned += comb(n-start,need)
                    return
            for j in range(start,n-need+1):
                visit(ids+[j],j+1)
        else:
            evaluated += 1
            score,certs = analyze(sub,prices,[loads[i] for i in ids])
            if best is None or score[pos] > best[0][pos]:
                best = score,ids,certs
    visit([],0)
    (lo,avg,hi),ids,certs = best
    out = []
    for local,v in certs:
        selected = [ids[i] for i in local]
        if not verify(rows,loads,selected,v):
            raise ArithmeticError("failed witness")
        out.append(dict(sum_rows=selected,parity_direction=v))
    return dict(selected=ids,objective=objective,guaranteed=lo,expected=str(avg),
                possible=hi,evaluated=evaluated,pruned=pruned,certificates=out,
                interpretation="Extra second-layer value only. Sum witness rows modulo 4 "
                "to obtain twice the stated direction. Expected assumes independent "
                "uniform binary vectors per mask bit. Only guaranteed directions certified.")
