from pathlib import Path
import csv
root=Path(__file__).parent
rows=list(csv.DictReader((root/'paired.csv').open(encoding='utf-8-sig')))
assert len(rows)==720
for key in 'shared shift uniform'.split():
 for a in 'forward both frequency savings select similarity transition subgoal shuffle joint'.split():
    samples=[r for r in rows if r['stream']==key and r['arm']==a]
    assert sorted(int(r['seed']) for r in samples)==list(range(1,25))
    for r in samples:
        assert all(0<=int(r[k])<=cap for k,cap in dict(fit=3840,selection=576,cells=992,setup=10,anchors=96,edges=1536,hits=64,checks=38400).items())
    def total(k):return sum(int(r[k]) for r in samples)
    n=total('hits')
    cost=sum(total(k) for k in ['fit','selection','anchors','edges'])
    ref=total('reference')
    net=ref-total('packed')-total('setup')
    print(key,a,n,round(n/15.36,2),round(total('edges')/1536,2),round(cost/1536,2),round(total('steps')/n,2),total('queries'),ref,net,round(100*net/ref,2))

def read(name):
    with (root/name).open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

def group(data,**tags):
    rr=[r for r in data if all(r[k]==str(v) for k,v in tags.items())]
    assert [int(r['seed']) for r in rr]==list(range(101,125))
    return rr

online=read('online.csv')
assert len(online)==288
for stream in ['shared','shift','uniform']:
    baseline=group(online,stream=stream,arm='plain')
    for arm in ['plain','fixed','online','gate']:
        rr=group(online,stream=stream,arm=arm)
        delta=[int(r['hits'])-int(b['hits']) for r,b in zip(rr,baseline)]
        spent=[sum(int(r[k]) for k in ['edges','cells','setup']) for r in rr]
        assert max(spent)<=1536
        print(stream,arm,sum(int(r['hits']) for r in rr),sum(d>0 for d in delta),sum(d<0 for d in delta),round(sum(spent)/1536,2))
dyn=read('dynamics.csv')
assert len(dyn)==432
for arm in ['copy','latent','shuffle']:
    for depth in [1,2,3]:
        rr=sum([group(dyn,arm=arm,depth=depth,back=i) for i in [0,1]],[])
        print(arm,depth,sum(int(r['hits']) for r in rr),round(sum(int(r['rankSum']) for r in rr)/4608,2))
