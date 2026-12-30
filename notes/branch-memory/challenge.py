"""Post-hoc stress test. Keep the first and last signs fixed while changing the middle."""
from pathlib import Path
import json,sys,random
sys.path.insert(0,str(Path(__file__).resolve().parent))
import experiment as e

def challenge():
    rows=[]
    for j,t in enumerate([(3,6,1,2),(3,1,8,2),(2,9,1,3),(2,1,9,3)]):
        for m in (1,-1):
            x=[m*a for a in t]
            for h in (0,1):
                for arm in ('flat','bit','reordered'):
                    rows.append(dict(j=j,m=m,h=h,g=1,arm=arm,x=x,expr=e.render(x,h,1,arm)))
    random.Random(1091).shuffle(rows)
    return rows
def score(path):
    rows=[json.loads(l) for l in path.read_text().splitlines()]
    assert len(rows)==48
    for r,b in zip(rows,challenge()):
        assert all(r[k]==v for k,v in b.items()) and r['n']==37 and r['pad']==10
    for arm in ('flat','bit','reordered'):
        z=[r for r in rows if r['arm']==arm]
        ok=[e.evaltree(r['x'],r['h'],1)>0 for r in z]
        shown=[sum(map(int,r['expr'].split()))>0 for r in z]
        assert ok==shown
        pred=[r['p']>.5 for r in z]
        first=[int(r['expr'].split()[0])>0 for r in z]
        print(arm,'correct, agrees with first, first correct',sum(a==b for a,b in zip(ok,pred)),
              sum(a==b for a,b in zip(pred,first)),sum(a==b for a,b in zip(ok,first)))
if __name__=='__main__':
    target=Path(sys.argv[1])
    if target.is_dir() or not target.exists():
        e.panel=challenge
        e.run(target)
        target=target/'run.jsonl'
    score(target)
