"""Fresh paired check after specifying a one-quarter restart rule."""
import sys,csv
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from benchmark import tasks,solve,CAP,replay
arms=['base','grow','fallback']
cases=[]
for seed in range(85000,85100):
    for family in ('chain','shallow'):
        libs={a:[] for a in arms}
        for stage,(cols,target) in enumerate(tasks(seed,family)):
            record=dict(seed=seed,family=family,stage=stage)
            for arm in arms:
                r=solve(cols,target,CAP,library=libs[arm],policy=arm)
                libs[arm]=r['library']
                yes=r['status']=='verified'
                if yes:
                    assert replay(r['code'],r['register'],cols)==target
                assert r['spent']<=CAP
                record[arm]=int(yes)
                record[arm+'_charged']=r['spent'] if yes else CAP
            record['restart']=int(r.get('restarted',False))
            cases.append(record)
with Path(__file__).with_name('holdout.csv').open('w',newline='',encoding='utf8') as out:
    w=csv.DictWriter(out,fieldnames=list(cases[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(cases)
for family in ('chain','shallow'):
    group=[r for r in cases if r['family']==family]
    print(family,'restarts',sum(r['restart'] for r in group))
    for arm in arms:
        print(arm,[sum(x[arm] for x in group if x['stage']==s) for s in range(6)],
              sum(x[arm] for x in group if x['stage']),sum(x[arm+'_charged'] for x in group))
