"""Construct a purely synthetic scorecard to exercise audit.py and plot.py.
Run beside the two scripts. Does not overwrite an existing results.csv.
"""
import csv,random
from pathlib import Path
rng=random.Random(781)
rows=[]
for i in range(60):
    original=i%3!=0
    def outcome():
        return rng.choice('CCCD' if original else 'EEDC')
    d=dict(id=i,split='fit' if i<30 else 'test',back=outcome(),native='C' if original else 'E',
           half=outcome(),unit=outcome(),q5=outcome(),q6=outcome(),q7=outcome(),double=outcome(),
           choice=rng.choice(['half','unit','native']) if i>=30 else '',
           carry=rng.randrange(2),operand=rng.randrange(3,9))
    for k in ('risk_grid','risk_weights','risk_angles','q5_grid','q6_grid','q7_grid','q5_weights','q6_weights','q7_weights'):
        d[k]=rng.random()
    d['synthetic']='yes'
    rows.append(d)
with Path(__file__).with_name('results.csv').open('x',encoding='utf8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
print('Synthetic illustration only. This is not the experimental panel.')
