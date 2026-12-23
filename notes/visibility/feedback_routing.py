"""Exploratory follow-up, designed after the fixed-mask trials. See Paper LI."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from feedback_price import split, stats, evaluate, quant, write, pack, unpack, unit, steps, np

def run(seed,side,feedback,stream=None):
    w,batches,test=split(seed)
    w[:2048]=0
    left=np.arange(2048)%32<16
    tariff=1+(left if side=='R' else ~left).astype(int)
    cheap=np.flatnonzero(tariff==1)
    dear=np.flatnonzero(tariff==2)
    memory=np.zeros(2048)
    total=0
    counts=np.zeros(2048,dtype=int)
    for t,batch in enumerate(batches):
        g=stream[t] if stream is not None else stats(w,batch,False)[0]
        target=g[:2048]+memory
        q,_=quant(target)
        score=np.abs(target)
        a=cheap[np.argsort(-score[cheap],kind='stable')]
        z=dear[np.argsort(-score[dear],kind='stable')]
        j=np.arange(129)
        val=np.r_[0.,score[a].cumsum()][256-2*j]+np.r_[0.,score[z].cumsum()][j]
        i=val.argmax()
        ids=np.r_[a[:256-2*i],z[:i]]
        payload=((ids<<4)+(q[ids]+8)).astype('>u2').tobytes()
        code=np.frombuffer(payload,dtype='>u2').astype(int)
        assert np.array_equal(code>>4,ids)
        u=np.zeros(2048)
        u[code>>4]=((code&15)-8)*unit
        counts+=(u!=0)
        w[:2048]-=u
        if feedback:
            memory=target-u/.2
        head=pack(quant(g[2048:])[0],4)
        w[2048:]-=unit*unpack(head,4)
        total+=8*(len(payload)+len(head))+16*i
    assert total==steps*(4096+1280)
    live=w[:2048]!=0
    if stream is not None and feedback:
        np.testing.assert_allclose(-w[:2048]+.2*memory, .2*stream[:,:2048].sum(axis=0),atol=1e-10)
    metrics=evaluate(w,test) if stream is None else dict(relative_error=np.abs(-w[:2048]-.2*stream[:,:2048].sum(axis=0)).sum()/np.abs(.2*stream[:,:2048].sum(axis=0)).sum())
    return dict(seed=seed,side=side,feedback=int(feedback),bit_hops=total,
                update_share=counts[left].sum()/counts.sum(),live=live.sum(),
                live_share=live[left].sum()/live.sum(),
                mass_share=np.abs(w[:2048][left]).sum()/np.abs(w[:2048]).sum(),
                **metrics)

if __name__=='__main__':
    rows=[run(s,d,f) for s in range(12) for d in 'LR' for f in [False,True]]
    write('feedback_routing.csv',rows)
    for f in [False,True]:
        for k in ['update_share','live','live_share','mass_share','accuracy']:
            a,b=[np.array([r[k] for r in rows if r['feedback']==f and r['side']==d]) for d in 'LR']
            print(f,k,*[round(float(t),5) for t in (a.mean(),b.mean(),(a-b).mean(),(a-b).std(ddof=1))],sum(a>b))

    replay=[]
    for seed in range(12):
        ref,batches,_=split(seed)
        ref[:2048]=0
        stream=[]
        for batch in batches:
            g,_=stats(ref,batch,False)
            stream.append(g)
            ref-=.2*g
        for d in 'LR':
            for f in [False,True]:
                replay.append(run(seed,d,f,np.array(stream)))
    write('feedback_replay.csv',replay)
    for f in [False,True]:
        for k in ['mass_share','update_share','relative_error']:
            a,b=[np.array([r[k] for r in replay if r['feedback']==f and r['side']==d]) for d in 'LR']
            print('replay', f,k,*[round(float(t),6) for t in (a.mean(),b.mean(),(a-b).mean())])
