"""Independent tests for semantic coverage, transfer and limits."""
from itertools import product,combinations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from invent import X,Y,solve,sequence,acquire,conflict
from benchmark import replay

# Finite state space with two candidate coordinates. Enumerate the entire
# algebra of obtainable outputs independently of the collision criterion.
u=[0,0,1,1]
v=[0,1,0,1]
def closure(inputs):
    pool={tuple(a) for a in inputs}|{(1,)*4}
    while True:
        new=set()
        for a,b in product(pool,repeat=2):
            new.add(tuple((x+y)%5 for x,y in zip(a,b)))
            new.add(tuple((x*y)%5 for x,y in zip(a,b)))
        if new<=pool:
            return pool
        pool |= new

sizes={}
for k in range(3):
    for ids in combinations(range(2),k):
        inputs=[[u,v][i] for i in ids]
        outcomes=closure(inputs)
        sizes[ids]=outcomes
        for t in product(range(5),repeat=4):
            assert (conflict(inputs,t) is None)==(t in outcomes)
hist=[0,0,0]
for t in product(range(5),repeat=4):
    ids=tuple(acquire([],[u,v],t))
    assert t in sizes[ids]
    assert len(ids)==min(len(s) for s,vals in sizes.items() if t in vals)
    hist[len(ids)]+=1
print('2500 comparisons; minimum sensor counts',hist)

f=[(x*x+y)%5 for x,y in zip(X,Y)]
g=[x*x%5 for x in f]
cols=[list(X),list(Y)]
tasks=[dict(sensors=cols,target=goal) for goal in (f,g)]
for policy in ['grow','base','fallback']:
    batch=sequence(tasks,10000,policy=policy)
    for r,t in zip(batch['results'],tasks):
        assert replay(r['code'],r['register'],cols)==t['target']
    print(policy,batch['total_spent'])
assert solve([u],[1,2,3,4])['status']=='impossible'
assert solve(cols,g,budget=1)['status']=='budget'
assert solve([], [1])['register']==0
for bad in ([[[1,0,3]]], [[[3,0,0]]], [[[1,True,1]]]):
    try:
        solve(cols,g,library=bad)
    except ValueError:
        continue
    raise AssertionError(bad)
print('all checks passed')
