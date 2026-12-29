from pathlib import Path
import csv
root=Path(__file__).parent
def data(name):
    with (root/(name+'.csv')).open(encoding='utf-8-sig') as f:
        return [{k:int(v) if v.lstrip('-').isdigit() else v for k,v in row.items()} for row in csv.DictReader(f)]
rows=data('streams')
assert len(rows)==504
for r in rows:
    assert 0<=r['hits']<=256-r['unasked']
    assert r['total']==r['read']+r['edges']+r['cells']+r['setup']<=6144
    assert r['geo']<=min(r['firstGeo'],r['secondGeo'])<=84060
    assert r['packed']<=min(r['firstOnly'],r['secondOnly'])<=r['raw']
for stream in ['shared','shift','uniform']:
    def group(p):
        a=[r for r in rows if r['stream']==stream and r['policy']==p]
        assert [r['seed'] for r in a]==list(range(301,325))
        return a
    for policy in ['plain','single','flat','recursive','wide','joint','retire']:
        a=group(policy)
        def t(k):return sum(r[k] for r in a)
        assert all(r['raw']==s['raw'] for r,s in zip(a,group('plain')))
        print(stream,policy,t('hits'),round(t('total')/6144,2),round(t('geo')/24/14280,3),round(t('near')/24),t('recursive'),t('retired'),t('unasked'),t('uses'),t('cells'),t('packed')+t('setup'),t('raw'))
    print('identical dictionaries',sum((a['first'],a['second'])==(b['first'],b['second']) for a,b in zip(group('recursive'),group('wide'))))
    print('joint vs recursive changes',sum((a['first'],a['second'])!=(b['first'],b['second']) for a,b in zip(group('recursive'),group('joint'))))
pairs=data('pairs')
assert len(pairs)==66 and all(r['synergy']==r['first']+r['second']-r['joint']-r['base'] for r in pairs)
print('range',min(r['synergy'] for r in pairs),max(r['synergy'] for r in pairs))
for key in ['positive','strict']:
    counts=[r[key] for r in pairs]
    print(key,min(counts),max(counts),sum(counts))
assert all(0<r['strict']<=r['positive']<=14280 and r['synergy']<0 for r in pairs)
reverse=data('reverse')
assert len(reverse)==288
for arm in ['copy','transfer','shuffle','inverse']:
    for cap in [1,4,16]:
        a=[r for r in reverse if r['policy']==arm and r['cap']==cap]
        assert len(a)==24 and all(r['hits']<=192<=r['checks']<=192*cap for r in a)
        print(arm,cap,sum(r['hits'] for r in a),sum(r['checks'] for r in a))

transfer=data('transfer')
assert len(transfer)==768
for s in ['related','independent']:
    for p in ['recursive','short','random','frequent']:
        a=[r for r in transfer if r['stream']==s and r['policy']==p]
        assert [r['seed'] for r in a]==list(range(501,597))
        assert all(r['spent']<=600 and r['scored']<=r['slots'] and r['raw']==576 for r in a)
        print(s,p,*(sum(r[k] for r in a) for k in ['hit','packed','spent','scored']))
