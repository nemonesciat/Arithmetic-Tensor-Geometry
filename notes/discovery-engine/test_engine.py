"""Independent finite checks, including masks and line experiments."""
from pathlib import Path
import sys,random
from fractions import Fraction
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parent))
from discovery import solve, verify
from benchmark import actual, prices

rng = random.Random(823000)
for trial in range(64):
    rows = [[rng.randrange(4) for _ in prices] for _ in range(3)]
    loads = [rng.randrange(4) for _ in rows]
    result = solve(rows,prices,3,loads)
    scores = []
    for a,b in product(range(16),repeat=2):
        lifted = [[(x+2*((load & 1)*(a>>j&1)+(load>>1)*(b>>j&1)))%4
                   for j,x in enumerate(row)] for row,load in zip(rows,loads)]
        for cert in result['certificates']:
            ids, v = cert['sum_rows'],cert['parity_direction']
            assert verify(lifted,[0]*3,ids,v)
        scores.append(actual(lifted))
    assert [min(scores),Fraction(sum(scores),256),max(scores)] == [
        result['guaranteed'],Fraction(result['expected']),result['possible']]
assert not verify([[2,0]],[1],[0],[1,0])
assert not verify([[2,0]],[0],[0],[0,1])
for bad in [dict(budget=2,rows=[[1]],prices=[1]),dict(rows=[[True]],prices=[1],budget=1),
            dict(rows=[[0]]*32,budget=6,prices=[1]),dict(rows=[[0]],budget=1,prices=[1],loads=[-1])]:
    try:
        solve(**bad)
    except ValueError:
        continue
    raise AssertionError(bad)
spaces = [set(x for x in range(8) if mask>>x&1) for mask in range(1,256,2)]
spaces = [s for s in spaces if all(x^y in s for x in s for y in s)]
flags = [(a,b) for a in spaces for b in spaces if a<=b]
for skip in range(1,8):
    def signature(flag):
        return (sum(len(s).bit_length()-1 for s in flag),
                tuple(sum(x in s for s in flag) for x in range(1,8) if x!=skip))
    assert len(set(map(signature,flags)))==len(flags)
print('64 x 256 lifts, malformed inputs, corrupted witnesses and',len(flags),'flags x 7 omissions passed')
