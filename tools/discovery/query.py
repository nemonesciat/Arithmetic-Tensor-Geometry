"""Offline JSON queries. Accept only IDs, never execute input."""
from pathlib import Path
import argparse
import json
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('action', choices=['search','show','deps','lean'])
parser.add_argument('key', nargs='+')
parser.add_argument('--file',type=Path,default=Path(__file__).resolve().parents[2]/'docs/data/library.json')
args = parser.parse_args()
db = json.loads(args.file.read_text(encoding='utf-8'))
key = ' '.join(args.key)
decl = db['declarations']
groups = ('papers','results','modules','declarations')
if args.action == 'search':
    words = key.lower().split()
    out = []
    for group in groups:
        for name, item in db[group].items():
            text = ' '.join(str(item.get(k,'')) for k in
                ('title','type','description','overview','question','questions','context','module','declarations'))
            if all(w in (name+' '+text).lower() for w in words):
                out.append(dict(key=name,group=group,url=item['url'],title=item.get('title',name)))
elif args.action == 'show':
    out = next((db[g][key] for g in groups if key in db[g]),None)
    if out is None:
        parser.error('Unknown identifier')
else:
    if key not in decl:
        parser.error('Supply a qualified declaration from the catalogue')
    if args.action == 'lean':
        print(decl[key]['check'])
        sys.exit()
    todo = [key]
    seen = set()
    while todo:
        name = todo.pop()
        if name in seen:
            continue
        seen.add(name)
        todo.extend(decl[name]['type_dependencies'] + decl[name]['term_dependencies'])
    out = sorted(seen - {key})
print(json.dumps(out,ensure_ascii=False,indent=2))
