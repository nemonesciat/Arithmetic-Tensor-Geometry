"""Exact finite gap accounting, no model fitting. All reported ratios are rational."""
from fractions import Fraction as F

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def learning_budget(inputs,gaps,query=None,reserve=0):
    """For a contrast between two output coordinates, ||d||^2=2."""
    def row(v):
        if not isinstance(v,list) or not 1<=len(v)<=24 or any(type(x)!=int or abs(x)>1000000 for x in v):
            raise ValueError('Use 1 to 24 bounded integers per row')
        return list(map(F,v))
    g=row(gaps)
    if not isinstance(inputs,list) or len(inputs)!=len(g):raise ValueError('One row per gap')
    x=[row(v) for v in inputs]
    if type(reserve)!=int or not 0<=reserve<=1000000:raise ValueError('Expected a nonnegative integer squared reserve')
    if query is not None:query=row(query)
    if any(len(v)!=len(x[0]) for v in x+([query] if query is not None else [])):raise ValueError('Use equal row lengths')
    basis=[];fees=[]
    def residual(h):
        v=h.copy();pred=F(0)
        for u,n,r in basis:
            f=dot(v,u)/n
            v=[a-f*b for a,b in zip(v,u)]
            pred+=f*r
        return v,dot(v,v),pred
    for i,(h,t) in enumerate(zip(x,g)):
        u,n,pred=residual(h);r=t-pred
        if not n and r:
            return dict(feasible=False,conflict_row=i,forced=str(pred),requested=str(t))
        if n:basis.append((u,n,r))
        fees.append(r*r/(2*n) if n else F(0))
    result=dict(feasible=True,squared_cost=str(sum(fees)),squared_charges=list(map(str,fees)),
                constraint_rank=len(basis),scope='One fixed two-coordinate gap. Exact signed changes. Euclidean input coordinates and squared Frobenius correction cost.')
    if query is not None:
        u,n,pred=residual(query)
        result.update(center_change=str(pred),squared_radius=str(2*n*reserve),
                      note='Attainable gap changes are center plus or minus up to sqrt(squared_radius). Reserve is additional squared cost.')
    return result

def schema(tool):
    v=dict(type='array',items=dict(type='integer'),minItems=1,maxItems=24)
    return tool('atg_learning_budget','Exact squared cost by lesson. Rows are input states. gaps are requested signed changes to one fixed token gap. Optional extra squared reserve and query row.',
        dict(inputs=dict(type='array',items=v,minItems=1,maxItems=24),gaps=v,query=v,reserve=dict(type='integer',minimum=0)),['inputs','gaps'])

if __name__=='__main__':
    print(learning_budget([[1,0],[1,1]],[0,2]))
    print(learning_budget([[1,1],[1,0]],[2,0]))
    print(learning_budget([[1,0]],[0],[1,1],2))
    print(learning_budget([[1,0],[2,0]],[0,1]))
