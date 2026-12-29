"""Paired synthetic study. Every seed pays for its own library from empty."""
import csv, random, sys
from pathlib import Path
from statistics import mean
sys.path.insert(0,str(Path(__file__).resolve().parent))
from invent import X,Y,solve

CAP=768
arms=['base','replay','frozen','grow']


def tasks(seed,family):
    rng=random.Random(seed)
    kind=(seed-84000)%6
    def start(x,y):
        return [x*x+y,x*x-y,y-x*x,x*y+x,x*y-y,(x+y)*y][kind]%5
    v=[start(x,y) for x,y in zip(X,Y)]
    seen=set()
    for stage in range(6):
        if stage:
            for attempt in range(100):
                old=v
                if family=='shallow':
                    old=[rng.randrange(5)]*25 if rng.randrange(4)==0 else list(X)
                    j=rng.randrange(7)
                    old=[(x*x,x*y,x+y,x-y,y-x,y*y,x+1)[j]%5 for x,y in zip(old,Y)]
                if family=='shift':
                    old=list(X)
                    for _ in range(3):
                        a,b,c=[rng.randrange(5) for _ in range(3)]
                        old=[(u*u+a*u+b*y+c)%5 for u,y in zip(old,Y)]
                op=rng.randrange(6)
                w=[(u*u,u*x,u*y,u+x,u-y,x-u)[op]%5 for u,x,y in zip(old,X,Y)]
                if tuple(w) not in seen and len(set(w))>=3:
                    v=w
                    break
            else:
                raise ValueError('target generation failed')
        seen.add(tuple(v))
        perm=list(range(25))
        rng.shuffle(perm)
        cols=[list(X),list(Y),[rng.randrange(5) for _ in X]]
        rng.shuffle(cols)
        yield [[c[i] for i in perm] for c in cols],[v[i] for i in perm]


def replay(code,idx,sensors):
    def scalar(row):
        regs=[1,*row]
        for k,i,j in code:
            a,b=regs[i],regs[j]
            regs.append((a+b,a-b,a*b)[k]%5)
        return regs[idx]
    return [scalar(row) for row in zip(*sensors)]


def evaluate():
    rows=[]
    for seed in range(84000,84100):
        for family in ('chain','shift','shallow'):
            libs={a:[] for a in arms}
            for stage,(cols,target) in enumerate(tasks(seed,family)):
                record=dict(seed=seed,family=family,stage=stage)
                for arm in arms:
                    policy='grow' if stage==0 and arm!='base' else arm
                    r=solve(cols,target,CAP,library=libs[arm],policy=policy)
                    libs[arm]=r['library']
                    yes=r['status']=='verified'
                    if yes:
                        assert replay(r['code'],r['register'],cols)==target
                    record[arm]=int(yes)
                    record[arm+'_spent']=r['spent']
                    record[arm+'_charged']=r['spent'] if yes else CAP
                    record[arm+'_reuse']=int(bool(r.get('reused')))
                    record[arm+'_admit']=int(r.get('admitted',False))
                    record[arm+'_size']=len(libs[arm])
                rows.append(record)
    return rows


if __name__=='__main__':
    rows=evaluate()
    with Path(__file__).with_name('paired.csv').open('w',newline='',encoding='utf8') as out:
        w=csv.DictWriter(out,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    for family in ('chain','shift','shallow'):
        group=[r for r in rows if r['family']==family]
        for arm in arms:
            print(family,arm,[sum(x[arm] for x in group if x['stage']==s) for s in range(6)],
                  sum(x[arm] for x in group),sum(x[arm+'_charged'] for x in group),
                  sum(x[arm+'_reuse'] for x in group),sum(x[arm+'_admit'] for x in group))
        for a in arms[:-1]:
            diff=[r['grow']-r[a] for r in group]
            print('vs',a,diff.count(1),diff.count(0),diff.count(-1))
