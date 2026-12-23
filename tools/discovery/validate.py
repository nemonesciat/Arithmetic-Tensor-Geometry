"""Check the built Pages site without starting a server or browser."""
from pathlib import Path
from urllib.parse import urlsplit, unquote
from html import unescape
from collections import defaultdict
import xml.etree.ElementTree as ET
import hashlib, json, re, zipfile

root=Path(__file__).resolve().parents[2]/'docs'
def data(name):
    return json.loads((root/'data'/(name+'.json')).read_text(encoding='utf8'))
manifest=data('manifest')
site=manifest['site']
files={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
pages={p for p in files if p.endswith('index.html')}
assert len(pages)==len(ET.parse(root/'sitemap.xml').getroot())
anchors=defaultdict(set)
links=[]
for filename in sorted(pages):
    s=(root/filename).read_text(encoding='utf8')
    assert 'ATGFORMULA' not in s and 'file:///' not in s,filename
    assert 'class="katex-error"' not in s
    assert f'rel="canonical" href="{site}{filename[:-10]}"' in s
    json.loads(re.search('<script type="application/ld\\+json">(.*?)</script>',s)[1])
    anchors[filename]=set(map(unescape,re.findall(r' id="([^"]+)"',s)))
    for target in re.findall(r' (?:href|src)="([^"]+)"',s):
        target=unescape(target)
        assert not re.match(r'(?i)(javascript|file|data):',target)
        if target.startswith(site):
            u=urlsplit(target[len(site):])
            f=unquote(u.path)
            if not f or f.endswith('/'): f+='index.html'
            links.append((filename,f,unquote(u.fragment)))
        elif target.startswith('#'):
            links.append((filename,filename,target[1:]))
        else:
            assert target.startswith(('https://','http://','mailto:')), (filename,target)
missing=[(f,t) for f,t,_ in links if t not in files]
assert not missing,missing[:8]
bad=[(f,t,h) for f,t,h in links if h and t in pages and h not in anchors[t]]
if bad:
    raise ValueError(('Unmatched fragments',len(bad),bad[:6]))
for k,v in manifest['datasets'].items():
    assert v['count']==len(data(k))
    assert v['sha256']==hashlib.sha256((root/'data'/(k+'.json')).read_bytes()).hexdigest()
results={r['id']:r for r in data('theorems')}
decls={d['id']:d for d in data('lean')}
assert len(results)==219 and len(decls)==730 and 'ProbeInteger:integer_adaptive' in decls
papers=data('papers')
credits={c['id']:c for c in data('credits')}
assert len(credits)==len(papers)==32
assert manifest['mission'] in (root/'index.html').read_text('utf8')
for p in papers:
    c=credits[p['id']]
    assert c['contributions']==p['contributions'] and c['source']==p['tex']
    assert [r['id'] for r in c['results']]==p['results']
    for r in c['results']:
        assert all(results[r['id']][k]==v for k,v in r.items())
        assert results[r['id']]['contributions']==p['contributions']
    folder=root/'papers'/p['id'].lower()
    assert hashlib.sha256((folder/'paper.pdf').read_bytes()).hexdigest()==p['pdf_sha256']
    with zipfile.ZipFile(folder/'source.zip') as z:
        assert not z.testzip()
        tex=z.read('main.tex').decode('utf-8-sig')
        for role in p['contributions']:
            assert role['name'] in tex
            for name in ['index.html','citation.bib']:
                assert role['name'] in (folder/name).read_text('utf8')
        for img in re.findall(r'\\includegraphics(?:\[[^]]*\])?\{([^}]+)\}',tex):
            assert img in z.namelist()
        for rid in p['results']:
            r=results[rid]
            assert r==data('results/'+rid) and r['paper']==p['id']
            assert r['excerpt_tex'] in tex.replace('\r\n','\n')
            for d in r['lean']:
                assert rid in decls[d['id']]['results']
questions=data('questions')
vectors=data('embeddings')
assert len(questions)==len(vectors)==len({q['url'] for q in questions})==96
assert {q['paper'] for q in questions}==set(credits)
for q,v in zip(questions,vectors):
    r=results[q['result']]
    assert q['paper']==r['paper'] and q['statement']==r['url'] and q['lean']==r['lean']
    assert q['id']==v['id'] and len(v['vector'])==384
    assert abs(sum(x*x for x in v['vector'])-1)<.0001
    assert any(t['url']==q['related'] and t['paper']!=q['paper'] for t in questions)
assert len(data('benchmark'))==32
assert {t['expected'] for t in data('benchmark')}==set(credits)
print('Validated', len(pages),'pages,',len(links),'internal links,',len(data('papers')),'PDF and source pairs,',len(results),'results and',len(decls),'Lean declarations.')

# Both catalogues must expose the guide without changing the statement.
standalone=set()
for name,folder in [('theorems','results'),('applied','applied')]:
    index=(root/folder/'index.html').read_text('utf8')
    records=data(name)
    assert index.count('class="reading-note"')==len(records)
    for item in records:
        slug=item['id']
        assert slug not in standalone and item['context'] and item['description']
        standalone.add(slug)
        page=(root/item['url'][len(site):]/'index.html').read_text('utf8')
        assert page.count('<!-- guide -->')==1 and item['description'] in unescape(page)
        assert item['description'] in unescape(index)
        assert all(t in unescape(page) for t in item['context'])
        if folder=='results':
            assert data('results/'+slug)==item
assert standalone==set(json.loads(Path(__file__).with_name('context.json').read_text('utf8'))['description'])
print('Reading guides verified on both indexes and all',len(standalone),'pages.')

guide=data('research')
rows=[p for section in guide['sections'] for p in section['papers']]
all_entries=list(results.values())+data('applied')
expected={(r['paper'],r['id'],r['url']) for r in all_entries}
actual=[(p['id'],r['id'],r['url']) for p in rows for r in p['results']]
assert sorted(actual)==sorted(expected) and len(actual)==len(all_entries)
assert len(rows)==len({p['id'] for p in rows})
print(f"Research guide covers {len(rows)} papers and {len(actual)} entries exactly once.")

# A valid raw source link does not substitute for a readable paper.
direct={p['id']:p['pdf'] for p in papers}
for r in data('applied'):
    direct[r['paper']]=r['pdf']
    assert r['pdf'].startswith(site)
    pdf=root/r['pdf'][len(site):]
    source=root.parent/r['source'].split('/blob/main/')[1]
    assert pdf.read_bytes()==source.with_suffix('.pdf').read_bytes()
for r in list(results.values())+data('applied'):
    proof=(root/r['url'][len(site):]/'index.html').read_text('utf8')
    assert f'href="{direct[r["paper"]]}"' in proof,r['id']
for d in decls.values():
    if not d['results']:
        continue
    text=(root/'lean'/d['module']/'index.html').read_text('utf8')
    section=next(s for s in re.findall(r'<section id="[^"]+">.*?</section>',text,re.S)
                 if 'href="'+d['source']+'"' in s)
    for key in d['results']:
        assert 'href="'+direct[results[key]['paper']]+'"' in section
print('Direct paper links verified for result pages and mapped declarations.')

# The unified catalogue supplements the versioned benchmark snapshots.
lib=data('library')
assert manifest['library']['sha256']==hashlib.sha256((root/'data/library.json').read_bytes()).hexdigest()
assert lib['counts']=={k:len(lib[k]) for k in ['papers','results','modules','declarations']}
assert len(lib['papers'])==51 and len(lib['results'])==339
assert sorted(i for p in lib['papers'].values() for i in p['results'])==sorted(lib['results'])
assert sorted(n for m in lib['modules'].values() for n in m['declarations'])==sorted(lib['declarations'])
for group in ('papers','results','modules','declarations'):
    for key,x in lib[group].items():
        page,_,fragment=x['url'].removeprefix(site).partition('#')
        assert page+'index.html' in pages and (not fragment or fragment in anchors[page+'index.html']),key
for key,r in lib['results'].items():
    assert r['description'] and r['statement_tex'] and r['source']
    assert key in lib['papers'][r['paper']]['results']
    for n in r['declarations']:
        assert key in lib['declarations'][n]['results']
for n,x in lib['declarations'].items():
    assert 'sorryAx' not in x['axioms'] and x['type'] and lib['lean_revision'] in x['source']
    assert x['check'].startswith('import '+x['module']+'\n#check '+n+'\n')
    for dep in x['term_dependencies']+x['type_dependencies']:
        assert n in lib['declarations'][dep]['used_by']
assert 'ATG.ProbeGame.integer_adaptive' in lib['results']['vi-theorem-4']['declarations']
assert 'ATG.Response.modal_sum' in lib['declarations']['ATG.Response.response']['used_by']
print('Unified library verified',lib['counts'])

guide=data('volume-iii')
parts=guide['parts']
assert [x['part'] for x in parts]==list(range(1,13))
ids=[i for x in parts for i in x['core']+x['extensions']]
assert sorted(ids)==sorted(lib['papers'])
assert all(i in lib['results'] for i in guide['workshop'])
assert data('manifest')['volume_iii']['sha256']==hashlib.sha256((root/'data/volume-iii.json').read_bytes()).hexdigest()
page=(root/'research/volume-iii/index.html').read_text('utf8')
book=(root.parent/'volume-iii/Research-map.md').read_text('utf8')
assert all(lib['papers'][i]['url'] in page and lib['papers'][i]['url'] in book for i in ids)
print('Volume III checked', len(parts), 'parts and',len(ids),'papers')
