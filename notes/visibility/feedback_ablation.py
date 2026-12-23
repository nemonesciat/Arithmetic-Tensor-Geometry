"""Exploratory test of functional reliance. Retrain and match the routing file."""
import csv, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import feedback_routing as router
from feedback_price import ROOT, evaluate, write
import numpy as np

def measure(w,test):
    result=evaluate(w,test)
    for bank in ('left','right'):
        v=w.copy()
        sl=slice(0,16) if bank=='left' else slice(16,32)
        v[:2048].reshape(64,32)[:,sl]=0
        result['without_'+bank]=evaluate(v,test)['accuracy']
    return result

if __name__=='__main__':
    router.evaluate=measure
    rows=[]
    with (ROOT/'feedback_routing.csv').open(encoding='utf8') as f:
        for r in csv.DictReader(f):
            y=router.run(int(r['seed']),r['side'],int(r['feedback']))
            for k in ['accuracy','live_share','mass_share','update_share']:
                assert abs(float(r[k])-y[k])<1e-10
            rows.append(y)
    write('feedback_ablation.csv',rows)
    for f in [0,1]:
        contrast=[]
        for side in 'LR':
            both=np.array([[r['without_left'],r['without_right']] for r in rows
                           if r['feedback']==f and r['side']==side])
            print(f,side,both.mean(0))
            contrast.append(both[:,1]-both[:,0])
        effect=contrast[0]-contrast[1]
        print('swing',effect.mean(),effect.std(ddof=1),sum(effect>0))
