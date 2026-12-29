"""Exact ordered interaction tensors. Python >=3.10, SymPy 1.14.0.
Entries are lexicographic with the last direction varying fastest.
No floating point, random training, or external service.
"""
from math import prod
from itertools import product
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_decomp

def words(dims):
    return product(*(range(n) for n in dims))

def train(entries, dims):
    """Return cores G[site][letter] and nonzero Smith entries per internal cut."""
    dims=tuple(dims)
    entries=list(entries)
    if not dims or min(dims)<1 or len(entries)!=prod(dims):
        raise ValueError("inconsistent dimensions")
    M=Matrix(1,len(entries),entries)
    if any(t.is_Integer is not True for t in M):
        raise ValueError("integer coefficients required")
    cores=[]; profiles=[]
    for i,n in enumerate(dims[:-1]):
        a=M.rows
        b=prod(dims[i+1:])
        if a==0:
            cores.append([Matrix.zeros(0,0) for _ in range(n)])
            profiles.append([])
            continue
        M=M.reshape(a*n,b)
        D,U,V=smith_normal_decomp(M,domain=ZZ)
        assert U*M*V==D
        ds=[abs(int(D[j,j])) for j in range(min(D.shape)) if D[j,j]]
        r=len(ds)
        assert all(y%x==0 for x,y in zip(ds,ds[1:]))
        L=U.inv()[:,:r]
        M=(U*M)[:r,:]
        assert all(x.is_Integer for x in L)
        cores.append([L[h::n,:] for h in range(n)])
        profiles.append(ds)
    cores.append([M[:,h:h+1] for h in range(dims[-1])])
    return cores,profiles

def widths(profiles,modulus=0):
    if modulus<0 or modulus==1:
        raise ValueError("use 0 for integers or modulus >=2")
    return [sum(1 for s in ds if not modulus or s%modulus) for ds in profiles]

def evaluate(model,word,modulus=0):
    cores,ds=model
    if len(word)!=len(cores):
        raise ValueError("wrong number of directions")
    w=[1,*widths(ds,modulus),1]
    a=Matrix([[1]])
    for i,h in enumerate(word):
        a=a*cores[i][h][:w[i],:w[i+1]]
    v=int(a[0,0])
    return v%modulus if modulus else v

def transform(values,inverse=False):
    """On bit masks. False maps corner values to anchored differences."""
    v=list(values)
    if not v or len(v)&(len(v)-1):
        raise ValueError("a complete cube is required")
    b=1
    while b<len(v):
        for i in range(len(v)):
            if i&b:
                v[i]+=v[i^b] if inverse else -v[i^b]
        b*=2
    return v
