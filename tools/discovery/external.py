"""Export blind queries or score recorded, ranked URL lists from an external engine."""
import json, sys
from pathlib import Path
from urllib.parse import urlsplit

base = Path(__file__).resolve().parents[2]/'docs/data'
def read(name):
    return json.loads((base/(name+'.json')).read_text('utf8'))

def key(url):
    u=urlsplit(url)
    return (u.hostname,u.path.rstrip('/'))

probes=read('benchmark')
if len(sys.argv)==1:
    print(json.dumps([r['query'] for r in probes],ensure_ascii=False,indent=2))
    sys.exit()
targets={p['id']:{key(p[k]) for k in ('url','guide','pdf','tex')} for p in read('papers')}
for r in read('theorems')+read('questions'):
    targets[r['paper']].add(key(r['url']))
for p in read('papers'):
    urls=targets[p['id']]
    urls.add(key(p['guide'].replace('https://nemonesciat.github.io/','https://github.com/nemonesciat/')))
    for ext in ['.tex','.pdf']:
        urls.add(key(p['tex'].replace('.tex',ext).replace(p['tex'].split('/blob/')[1].split('/')[0],'main')))
rows=json.loads(Path(sys.argv[1]).read_text('utf8'))
assert isinstance(rows,dict) and set(rows)<={p['query'] for p in probes}
tested=hits=0
for p in probes:
    if p['query'] not in rows:
        continue
    urls=rows[p['query']]
    assert isinstance(urls,list) and all(isinstance(u,str) and urlsplit(u).scheme in ('http','https') for u in urls)
    pos=next((i for i,u in enumerate(urls[:10],1) if key(u) in targets[p['expected']]),None)
    print(p['expected'],pos if pos else 'miss')
    tested+=1
    hits+=int(pos is not None)
print('Top ten hits',hits,'tested',tested,'untested',len(probes)-tested)
