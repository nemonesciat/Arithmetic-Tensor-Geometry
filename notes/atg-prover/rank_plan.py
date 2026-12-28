"""Exact finite adapter ranks. Rows are examples. Python standard library."""
from fractions import Fraction

def matrix(rows,name,n=None,width=None):
    if not isinstance(rows,list) or not 1<=len(rows)<=24 or (n and len(rows)!=n):
        raise ValueError(name+' requires 1..24 rows, aligned by example')
    for row in rows:
        if not isinstance(row,list) or not 1<=len(row)<=24 or (width and len(row)!=width):
            raise ValueError(name+' requires rectangular rows of width 1..24')
        width=len(row)
        if any(type(x)!=int or abs(x)>10**6 for x in row):raise ValueError('Bounded integers only')
    return rows

def reduce_rows(rows):
    # Emit dependencies on original examples as well as a rank.
    pivots={};dependencies=[]
    for i,row in enumerate(rows):
        v=list(map(Fraction,row));w=[Fraction(i==k) for k in range(len(rows))]
        for j,(u,z) in pivots.items():
            c=v[j]
            if c:
                v=[a-c*b for a,b in zip(v,u)]
                w=[a-c*b for a,b in zip(w,z)]
        j=next((k for k,a in enumerate(v) if a),None)
        if j is None:dependencies.append(w)
        else:pivots[j]=([a/v[j] for a in v],[a/v[j] for a in w])
    return len(pivots),dependencies

def rank_plan(inputs,current,changes,cap):
    """Rows are examples, current contains adapter contributions only."""
    if type(cap)!=int or cap<0:raise ValueError('Nonnegative integer rank cap required')
    matrix(inputs,'inputs')
    matrix(current,'current',len(inputs))
    matrix(changes,'changes',len(inputs),len(current[0]))
    target=[[a+b for a,b in zip(x,y)] for x,y in zip(current,changes)]
    n,deps=reduce_rows(inputs)
    for name,ys in [('current',current),('target',target)]:
        for w in deps:
            for j,col in enumerate(zip(*ys)):
                mismatch=sum(x*y for x,y in zip(w,col))
                if mismatch:
                    return dict(status='inconsistent current data' if name=='current' else 'impossible at every linear rank',
                        relation=[str(x) for x in w],violated_output_index=j,nonzero_sum=str(mismatch))
    rank=lambda ys:reduce_rows(ys)[0]
    old=rank(current)
    if old>cap:raise ValueError('Reported current outputs already exceed this cap')
    k=rank(target)
    return dict(status='expand' if k>cap else 'fits',input_rank=n,protected_rank=rank([x for x,y in zip(current,changes) if not any(y)]),
        minimum_replacement_rank=k,minimum_additive_rank=rank(changes),additional_slots=max(0,k-cap),
        scope='Exact outputs on supplied rows only. Unlisted behavior is unconstrained. No weights changed.')

if __name__=='__main__':
    inputs=[[1,0],[0,1]]
    current=[[1,0],[0,0]]
    for y in [[2,0],[0,1]]:
        print(rank_plan(inputs,current,[[0,0],y],1))
    print(rank_plan(inputs+[[1,1]],current+[[1,0]],[[0,0],[0,1],[0,0]],1))
