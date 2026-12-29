"""Check preservation and ranking from outcome codes. Python 3.10+, standard library."""
from pathlib import Path
from itertools import combinations
from collections import Counter
import csv
keys=['back','native','half','unit','q5','q6','q7','double']
def compare(rows,score,target):
    pairs=[(a,b) if target(a)>target(b) else (b,a)
           for a,b in combinations(rows,2) if target(a)!=target(b)]
    good=sum(float(a[score])>float(b[score]) for a,b in pairs)
    ties=sum(float(a[score])==float(b[score]) for a,b in pairs)
    return good,ties,len(pairs),(good+ties/2)/len(pairs) if pairs else None
def run():
    with Path(__file__).with_name('results.csv').open(encoding='utf8') as f:
        rows=list(csv.DictReader(f))
    if rows[0].get('synthetic'):print('SYNTHETIC EXAMPLE')
    assert len(rows)==60
    for i,r in enumerate(rows):
        assert int(r['id'])==i and r['split']==('fit' if i<30 else 'test')
        assert r['native'] in ('C','E') and all(r[k] in 'CED' for k in keys)
        if r['native']=='C':assert all(r[k]!='E' for k in keys)
        if i>=30:
            assert r['choice'] in ('half','unit','native')
            r['policy']=r[r['choice']]
    for name,block in [('fit',rows[:30]),('test',rows[30:])]:
        print(name,'correct, repaired, spoiled, same trace')
        for k in keys+(['policy'] if name=='test' else []):
            print(k,sum(r[k]=='C' for r in block),sum(r[k]=='C' and r['native']=='E' for r in block),
                  sum(r[k]!='C' and r['native']=='C' for r in block),sum(r[k]==r['native'] for r in block))
        ok=[r for r in block if r['native']=='C']
        print('patterns among successes',Counter(''.join(r[k] for k in keys) for r in ok))
        print('positive-scale returns', [r['id'] for r in block if any(r[k]!=r['native']==r[l] for k,l in zip(keys[2:],keys[3:]))])
    print('policy',Counter(r['choice'] for r in block))
    print('held-out concordance: ordered, tied predictions, comparable, fraction')
    for s in ('risk_grid','risk_weights','risk_angles','carry','operand'):
        print(s,compare(ok,s,lambda r:sum(r[k]!='C' for k in keys[4:7])))
    for k in keys[4:7]:
        for field in ('_grid','_weights'):
            print(k+field,'AUC',compare(ok,k+field,lambda r:r[k]!='C'))
if __name__=='__main__':run()

