"""Read only archive bytes. No extraction, elaboration or code execution.
python imports.py archive.tar.gz [--tasks private-output.jsonl]
"""
import sys,tarfile,re,hashlib,json
from collections import Counter,defaultdict
from graphlib import TopologicalSorter
from pathlib import Path
from itertools import islice
sys.stdout.reconfigure(errors='backslashreplace',line_buffering=True)
pin='9924a353b78b2920c20fdf585ae0e302d6206451'
imports={}
lines=0
hashes={}
locations=[]
candidates={}
step=re.compile(rb'(?m)^theorem[ \t]+([A-Za-z_][A-Za-z0-9_.]*)[ \t]+[^\n]*?:=[ \t]*by[ \t]*$')
legal=[]
pattern=re.compile(rb'(?m)^[ \t]*(?:public[ \t]+|private[ \t]+)?import[ \t]+([\w.]+)')
with tarfile.open(sys.argv[1],'r:gz') as tar:
    for item in tar:
        if not item.isfile():continue
        prefix,_,file=item.name.partition('/')
        assert prefix=='gln-'+pin
        if '/' not in file and re.search('license|copying',file,re.I):legal.append(file)
        if not file.endswith('.lean'):continue
        key=file[:-5].replace('/','.')
        raw=tar.extractfile(item).read()
        lines+=raw.count(b'\n')
        if key in ('Challenge','Results.Main','Results.All','comparator'):
            hashes[key]=hashlib.sha256(raw).hexdigest()
        candidates[key]=[m.group(1).decode() for m in step.finditer(raw)]
        imports[key]=set(x.decode('ascii') for x in pattern.findall(raw))
        if b'GeometricRepresentations' in raw and key!='Challenge':
            locations.append(key)
        if key.startswith('Results.') and (b'GeometricRepresentations' in raw or b'modelsAdic' in raw):
            print('bridge',key,[i+1 for i,l in enumerate(raw.splitlines()) if b'GeometricRepresentations' in l or b'modelsAdic' in l][:4])
print('files',len(imports),'newlines',lines,'root license names',legal)
print('sha256',hashes)
print('GeometricRepresentations',len(locations),sorted(locations)[:12])
external=Counter(q for qs in imports.values() for q in qs if q not in imports)
graph={k:qs & imports.keys() for k,qs in imports.items()}
print('external tokens',external.most_common(8))
order=list(TopologicalSorter(graph).static_order())
def closure(k):
    seen=set()
    todo=[k]
    while todo:
        u=todo.pop()
        if u not in seen:
            seen.add(u)
            todo.extend(graph[u])
    return seen
nodes=closure('Results.All')
depth={}
for k in order:
    depth[k]=max((1+depth[u] for u in graph[k]),default=0)
print('reachable',len(nodes),'edges',sum(len(graph[k]) for k in nodes),'depth',depth['Results.All'])
for k in sorted(graph['Results.All']):
    print('root',k,len(graph[k]),len(closure(k)),depth[k])
print('families',Counter(k.split('.')[0] for k in nodes).most_common(12))
# Completion of one hidden import from the remaining import list.
# Group the split by the first two path components to limit sibling leakage.
def digest(s):return int(hashlib.sha256(s.encode()).hexdigest(),16)
def split(k):return digest('.'.join(k.split('.')[:2]))%5
train=sorted(k for k in nodes if split(k)!=0)
test=sorted(k for k in nodes if split(k)==0 and len(graph[k])>=2)
print('candidate headers',sum(len(candidates[k]) for k in nodes),'in',sum(bool(candidates[k]) for k in nodes),'modules')
freq=Counter(q for k in train for q in graph[k])
co=defaultdict(Counter)
for k in train:
    if len(graph[k])<=100:
        for q in graph[k]:co[q].update(graph[k]-{q})
popular=sorted(freq,key=lambda q:(-freq[q],q))
records=[]
hits=Counter()
for k in test:
    hidden=sorted(graph[k])[digest(k)%len(graph[k])]
    known=graph[k]-{hidden}
    scores=Counter()
    for q in sorted(known):scores.update(co[q])
    common=list(islice((q for q in popular if q not in known and q!=k),8))
    ranked=sorted((q for q in scores if q not in known and q!=k),key=lambda q:(-scores[q],-freq[q],q))
    guesses=list(dict.fromkeys(ranked[:8]+common))[:8]
    hits['seen']+=hidden in freq
    hits['popular']+=hidden in common
    hits['coimport']+=hidden in guesses
    records.append(dict(module=k,screened_names=candidates[k],visible=sorted(known),target=hidden,coimport=guesses,popularity=common))
print('train',len(train),'test',len(test),'hits',dict(hits))
if len(sys.argv)==4 and sys.argv[2]=='--tasks':
    with Path(sys.argv[3]).open('x',encoding='utf-8') as out:
        for r in records:print(json.dumps(r),file=out)
