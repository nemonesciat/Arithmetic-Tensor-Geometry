import csv, collections, statistics as st
def read(file):
    with open(file+'.csv') as f:
        return [{k:v if k in ('model','mode','win','') or v=='' else float(v) for k,v in r.items()} for r in csv.DictReader(f)]
rows=read('sweep')
assert len(rows)==6240
def group(rows,keys):
    a=collections.defaultdict(list)
    for r in rows:a[tuple(r[k] for k in keys.split())].append(r)
    return a
def summary(block):
    a=group(block,'model eta seed mode bits')
    assert all(len(b)==3 for b in a.values())
    result={k:st.mean(r[k] for r in block) for k in 'unique agree distinct drift erased scalarHit twoHit fullHit'.split()}
    result.update(n=len(block),changes=sum(len(set(r['win'] for r in b))>1 for b in a.values()),
        flips=sum(len(set(r['win'] for r in b if r['unique']))>1 for b in a.values()),
        all_unique=sum(all(r['unique'] for r in b) for b in a.values()),
        strict=sum(all(r['unique'] for r in b) and len(set(r['win'] for r in b))>1 for b in a.values()),
        cert=sum(r['cert'] or 0 for r in block),
        beats=sum(r['twoLoss']<r['rr']-1e-12 for r in block),
        excess=st.mean(r['twoLoss']-r['best'] for r in block))
    return result
for keys in ['model eta mode bits','seed model mode bits','mode bits','model mode bits']:
    out=[]
    for key,block in group(rows,keys).items():
        r=dict(zip(keys.split(),key),**summary(block))
        out.append(r)
        if keys=='mode bits':
            print(*key,*[round(r[k],4) for k in 'agree erased unique changes flips all_unique strict cert'.split()])
        if keys=='model mode bits' and key[2] in (0,8):
            print(*key,*[round(r[k],5) for k in 'scalarHit twoHit fullHit beats excess agree drift'.split()])
    with open(keys.replace(' ','-')+'.csv','w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=out[0],lineterminator='\n')
        writer.writeheader();writer.writerows(out)
times=read('timing')
print('ms',*[st.median(r[k] for r in times) for k in ['direct','fft','train']])
for k,b in group(rows,'seed model eta mode bits').items():
    if k[-1]==8 and k[-2]=='nearest' and all(r['unique'] for r in b) and len(set(r['win'] for r in b))>1:
        print(k,[(r['angle'],r['win'].index('1')-1,r['agree']) for r in b]);break
memory=read('memory')
assert len(memory)==2400
for key,b in group(memory,'mode').items():
    v=summary(b)
    print(key, v['agree'],v['unique'],v['cert'],v['drift'])
    if key[0] in ('feedback','float'):
        for x,y in zip(b,[r for r in rows if r['mode']==key[0]],strict=True):
            assert all(x[k]==y[k] for k in x if k not in ('cert','radius'))
