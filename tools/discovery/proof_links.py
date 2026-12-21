"""Attach manuscript PDFs to declarations without inferring theorem coverage."""
from pathlib import Path
from html import escape
from collections import defaultdict
import json, re, zipfile

site = Path(__file__).resolve().parents[2]/'docs'
def load(key):
    return json.loads((site/'data'/(key+'.json')).read_text('utf8'))

base=load('manifest')['site']
original=load('theorems')
applied=load('applied')
refs={x['id']:x['paper'] for x in original}
papers={x['id']:x for x in load('papers')}
modules=defaultdict(set)
lean=load('lean')
for row in lean:
    modules[row['module']].update(refs[x] for x in row['results'])
for key in papers:
    with zipfile.ZipFile(site/'papers'/key.lower()/'source.zip') as archive:
        text=archive.read('main.tex').decode('utf-8-sig')
    for mod in modules:
        if re.search(r'\b(?:ATG\.'+re.escape(mod)+r'\b|'+re.escape(mod)+r'\.lean\b)',text):
            modules[mod].add(key)

def pdf(key):
    p=papers[key]
    return f'<a href="{p["pdf"]}" title="{escape(p["title"])}">Paper {key} PDF</a>'

def links(keys):
    return ' · '.join(pdf(k) for k in papers if k in keys)

def insert(path,fragment,mark):
    s=path.read_text('utf8')
    s=re.sub('<!--pdf-map-->.*?<!--/pdf-map-->','',s,flags=re.S)
    assert mark in s
    s=s.replace(mark,'<!--pdf-map-->'+fragment+'<!--/pdf-map-->'+mark,1)
    path.write_text(s,'utf8',newline='\n')

for row in applied:
    papers[row['paper']]=row
for row in original+applied:
    p=papers[row['paper']]['pdf']
    assert p.startswith(base) and (site/p[len(base):]).read_bytes().startswith(b'%PDF')
    assert f'href="{p}"' in (site/row['url'][len(base):]/'index.html').read_text('utf8'),row['id']

for mod,keys in modules.items():
    path=site/'lean'/mod/'index.html'
    s=path.read_text('utf8')
    s=re.sub('<!--pdf-map-->.*?<!--/pdf-map-->','',s,flags=re.S)
    def annotate(m):
        section=m[0]
        ids=re.findall(re.escape(base)+r'results/([^/"]+)/',section)
        matches={refs[x] for x in ids}
        if not matches:
            return section
        return section.replace('</section>','<!--pdf-map--><p>Manuscript · '+links(matches)+'</p><!--/pdf-map--></section>')
    s=re.sub(r'<section id="[^"]+">.*?</section>',annotate,s,flags=re.S)
    if keys:
        note='<p>Related manuscripts for this module · '+links(keys)+'</p>'
    else:
        note=f'<p>No paper mapped to this module. <a href="{base}research/">Browse the paper library</a></p>'
    s=s.replace('<section id=', '<!--pdf-map-->'+note+'<!--/pdf-map--><section id=',1)
    path.write_text(s,'utf8',newline='\n')

extra='<h2>Proof modules for Papers XXXIII–XXXIX</h2><p>These papers cite selected steps. A module link does not certify the entire paper.</p><ul>'
for mod in sorted({Path(x['related_lean']).stem for x in applied if x['related_lean']}):
    rows=[x for x in applied if x['related_lean'] and Path(x['related_lean']).stem==mod]
    extra+=f'<li><a href="{rows[0]["related_lean"]}">ATG.{mod}</a> · '+links({r['paper'] for r in rows})+' · '
    extra+=' · '.join(f'<a href="{x["url"]}">{x["id"]}</a>' for x in rows)+'</li>'
insert(site/'lean/index.html',extra+'</ul>','<div class="actions">' if '<div class="actions">' in (site/'lean/index.html').read_text('utf8') else '</main>')
print('Checked direct PDFs on',len(original)+len(applied),'pages. Declaration mappings:',
      sum(bool(x['results']) for x in lean), 'Related modules:',sum(map(bool,modules.values())))
