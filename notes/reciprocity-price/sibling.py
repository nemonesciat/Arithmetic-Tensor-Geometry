"""Metadata-only control for the private JSONL from imports.py."""
import json,sys,tarfile
from collections import defaultdict,Counter
from pathlib import Path
names=defaultdict(list)
with tarfile.open(sys.argv[1],'r:gz') as tar:
    for entry in tar:
        name=entry.name.partition('/')[2]
        if entry.isfile() and name.endswith('.lean') and name!='Challenge.lean':
            k=name[:-5].replace('/','.')
            names[k.rpartition('.')[0]].append(k)
for group in names.values():group.sort()
hits=Counter()
with Path(sys.argv[2]).open(encoding='utf8') as f:
    for line in f:
        r=json.loads(line)
        q=r['module']
        y=r['target']
        known=set(r['visible'])
        siblings=[s for s in names[q.rpartition('.')[0]] if s!=q and s not in known]
        near=siblings[:8]
        mix=list(dict.fromkeys(near[:4]+r['coimport']+near))[:8]
        hits['cases']+=1
        hits['same_folder']+=y in siblings
        for arm,ranking in [('sibling',near),('mixed',mix),('coimport',r['coimport']),('popular',r['popularity'])]:
            hits[arm]+=y in ranking
print(dict(hits))
