"""Proof-carrying recursive observation planner over Z/2^h. Python 3.10+."""
from itertools import combinations
from math import comb
from discovery import bits, rank, intervals


def schema(tool):
    def num(a,b):
        return dict(type="integer",minimum=a,maximum=b)
    def vec(items,n,lo=1):
        return dict(type="array",items=items,minItems=lo,maxItems=n)
    return tool("atg_recursive_discover",
        "Select rows modulo 2^h to recover priced parities. Unknown additive high-bit "
        "errors lie in a fixed binary subspace of dimension at most error_bound. "
        "Each calibration is a sampled error vector across all rows. Supply [] if "
        "none. Never infer an upper bound from samples. Set error_bound=0 only "
        "for exact rows. held lists previously acquired row indices. budget counts "
        "new purchases only. Returns a reusable proof trace and direct certificates.",
        dict(rows=vec(vec(num(0,255),16),24),prices=vec(num(1,10000),16),
             h=num(1,8),budget=num(1,10),error_bound=num(0,24),
             calibrations=vec(vec(num(0,1),24),32,0),
             held=vec(num(0,23),10,0),features=vec(vec(num(0,16),8),16)),
        ["rows","prices","h","budget","error_bound","calibrations"])


def combine(x,y):
    return tuple(a-b for a,b in zip(x,y))


def closure(rows,h,loads,depth=None,trace=False):
    """Each stage preserves a generating list for the next divided module."""
    d,k = len(rows[0]),len(rows)
    depth = h-1 if depth is None else depth
    if not 0<=depth<h:
        raise ValueError("bad depth")
    width = max(loads).bit_length()
    scale = 1 << (h-1-depth)
    mod = 1 << h
    nodes = []
    state = []
    for i,row in enumerate(rows):
        v = tuple((2**(h-1)*(loads[i]>>j&1)) for j in range(width))+tuple(row)
        u = tuple(x%(1<<(depth+1)) for x in v)
        c = tuple(scale*int(i==j) for j in range(k))
        state.append((u,c,i))
        if trace:
            nodes.append(dict(row=i,multiplier=scale))
    for level in range(depth+1):
        pivots = {}
        following = []
        for u,c,parent in state:
            used = []
            while True:
                x = bits(u)
                if not x:
                    break
                j = (x & -x).bit_length()-1
                if j not in pivots:
                    break
                v,b,ref = pivots[j]
                u,c = combine(u,v),combine(c,b)
                used.append(ref)
            ref = len(nodes)
            u = tuple(x % (1<<(depth+1-level)) for x in u)
            c = tuple(x % mod for x in c)
            if trace:
                nodes.append(dict(level=level,parent=parent,subtract=used,
                                  action=("retain" if x else "halve") if level<depth else "read",
                                  digits=list(u),coefficients=list(c)))
            if x:
                pivots[j] = u,c,ref
                following.append((u,tuple(2*a%mod for a in c),ref))
            else:
                following.append((tuple(a//2 for a in u),c,ref))
        state = following
    # Latent columns come first. Pivots in the coordinate block annihilate all loads.
    certs = [(tuple(x%2 for x in u[width:]),c,ref)
             for j,(u,c,ref) in pivots.items() if j>=width]
    return certs,nodes


def score(certs,prices):
    items = [bits(v) for v,_,_ in certs]
    return sum(w*rank([x & mask for x in items]) for w,mask in intervals(prices))


def verify(rows,h,loads,v,c):
    if len(c)!=len(rows) or len(v)!=len(rows[0]) or len(loads)!=len(rows):
        return False
    residual = 0
    for a,z in zip(c,loads):
        if a%2:
            residual ^= z
    return not residual and all(x in (0,1) and
        sum(a*y for a,y in zip(c,col))%(1<<h)==x*(1<<(h-1))
        for x,col in zip(v,zip(*rows)))


def infer(n,bound,samples):
    masks = []
    for s in samples:
        x = bits(s)
        if rank(masks+[x])>len(masks):
            masks.append(x)
    if len(masks)>bound:
        raise ValueError("calibration contradicts error_bound")
    if len(masks)<bound:
        return [1<<i for i in range(n)],len(masks),False
    return [sum((x>>i&1)<<j for j,x in enumerate(masks)) for i in range(n)],len(masks),True


def choose(rows,h,loads,prices,budget,depth=None,held=()):
    best = -1
    for extra in combinations([i for i in range(len(rows)) if i not in held],budget):
        ids = tuple(held)+extra
        certs,_ = closure([rows[i] for i in ids],h,[loads[i] for i in ids],depth)
        value = score(certs,prices)
        if value>best:
            best,chosen = value,ids
    return best,chosen


def solve(rows,prices,h,budget,error_bound,calibrations,features=None,held=None):
    def ok(x,a,b):
        return type(x) is int and a<=x<=b
    def valid(x,n,maxval):
        return isinstance(x,list) and len(x)==n and all(ok(a,0,maxval) for a in x)
    if not ok(h,1,8) or not isinstance(prices,list) or not 1<=len(prices)<=16 or not all(
            ok(x,1,10000) for x in prices):
        raise ValueError("require h=1..8 and 1..16 positive integral prices <=10000")
    d = len(prices)
    if not isinstance(rows,list) or not 1<=len(rows)<=24 or not all(
            valid(x,d,(1<<h)-1) for x in rows):
        raise ValueError("require 1..24 canonical rows matching the prices")
    n = len(rows)
    if held is None:
        held = []
    if not isinstance(held,list) or not all(ok(x,0,n-1) for x in held) or len(set(held))!=len(held):
        raise ValueError("held must be distinct zero-based row indices")
    if not ok(budget,1,min(n,10)-len(held)) or comb(n-len(held),budget)>1024:
        raise ValueError("choose new rows with at most 10 total and 1024 candidate subsets")
    if not ok(error_bound,0,n) or not isinstance(calibrations,list) or len(calibrations)>32 or not all(
            valid(x,n,1) for x in calibrations):
        raise ValueError("invalid error_bound or binary calibration vectors")
    if features is not None:
        if not isinstance(features,list) or len(features)!=d or not isinstance(features[0],list) or not (
                1<=len(features[0])<=8) or not all(valid(x,len(features[0]),16) for x in features):
            raise ValueError("supply one common-width monomial exponent vector per column")
    loads,r,saturated = infer(n,error_bound,calibrations)
    best,ids = choose(rows,h,loads,prices,budget,held=held)
    prior = score(closure([rows[i] for i in held],h,[loads[i] for i in held])[0],prices) if held else 0
    sub = [rows[i] for i in ids]
    model = [loads[i] for i in ids]
    certs,trace = closure(sub,h,model,trace=True)
    out = []
    for v,c,j in certs:
        if not verify(sub,h,model,v,c):
            raise ArithmeticError("certificate rejected")
        result = dict(parity=list(v),coefficients=list(c),node=j)
        if features is not None:
            # Canonical parity of polynomial functions on integer inputs.
            terms = set()
            for bit,exps in zip(v,features):
                if bit:
                    terms.symmetric_difference_update([tuple(int(e>0) for e in exps)])
            result["boolean_monomials"] = [list(t) for t in sorted(terms)]
        out.append(result)
    return dict(selected=list(ids),purchased=list(ids[len(held):]),prior_value=prior,
                value=best,gain=best-prior,calibration_rank=r,saturated=saturated,
                calibration_bits=n*len(calibrations),reading_bits=h*budget,
                selected_loads=model,certificates=out,trace=trace,
                scope="Highest-bit additive error. All indices zero-based. Coefficients and "
                "trace row indices follow selected order. Combine readings modulo 2^h and "
                "divide the even multiple by 2^(h-1) for the parity. Value prices formal "
                "coordinates only. Uncertified error directions treated as unrestricted.")
