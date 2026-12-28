"""Build the unified library after lake build ATG and lean Export.lean.
Run at repo root. The older benchmarks and their IDs remain stable."""
from pathlib import Path
from html import escape as esc
from collections import defaultdict
import json, re, hashlib, subprocess, sys, zipfile
T=Path(__file__).resolve().parent
B=T.parents[1]
D=B/'docs'
W=Path(sys.argv[1]).resolve()
def save(path,content):
    path.parent.mkdir(exist_ok=True,parents=True)
    path.write_bytes(content.encode())
def dump(v): return json.dumps(v,ensure_ascii=False,indent=2)+'\n'
def read(p): return p.read_text('utf8')
def load(k): return json.loads(read(D/'data'/f'{k}.json'))
def git(*a):return subprocess.check_output(['git','-C',str(B),*a],text=True).strip()
def rev(path):return git('log','-1','--format=%H','--',path.relative_to(B).as_posix())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
manifest=load('manifest')
base=manifest['site']
gh=manifest['repository'].rstrip('/')
root=base+'library/'
lean=B/'lean'
pin=rev(lean)
prefix=gh+'/blob/'+pin+'/lean/'
toolchain=read(lean/'lean-toolchain').strip()
assert not git('status','--porcelain','--','lean/ATG','lean/ATG.lean','lean/lean-toolchain')
def roman(i):
    s=''
    for n,c in [(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')]:
        s+=c*(i//n)
        i%=n
    return s
keys=[roman(i) for i in range(1,53)]
wiki={}
for k in keys:
    p,=W.glob('Paper-'+k+'-*.md')
    wiki[k]=gh+'/wiki/'+p.stem
new=json.loads(read(T/'guides.json'))
modules={}
decl={}
alias=defaultdict(list)
raw=json.loads(read(lean/'.lake/atg-catalogue.json'))
for file in sorted((lean/'ATG').glob('*.lean')):
    module='ATG.'+file.stem
    modules[module]=dict(module=module,source=prefix+'ATG/'+file.name,
        url=root+'lean/'+file.stem+'/',imports=re.findall(r'^import\s+(ATG\.\w+)',read(file),re.M),
        declarations=[],papers=[],related_results=[])
for x in sorted(raw,key=lambda x:(x['module'],x['line'],x['name'])):
    name=x['name']
    mod=x['module']
    if mod not in modules:continue
    info=modules[mod]
    url=info['url']+'#'+name
    src=info['source']+'#L'+str(x['line'])+'-L'+str(x['end'])
    decl[name]=dict(id=name,module=mod,kind=x['kind'],type=x['type'],url=url,source=src,
        check=f'import {mod}\n#check {name}\n#print axioms {name}',axioms=sorted(x['axioms']),
        type_dependencies=[],term_dependencies=[],used_by=[],results=[])
    info['declarations'].append(name)
    alias[mod[4:]+':'+name.split('.')[-1]].append(name)
assert all(m['declarations'] for m in modules.values()), [m for m,x in modules.items() if not x['declarations']]
for x in raw:
    n=x['name']
    if n not in decl:continue
    for k,y in [('type_refs','type_dependencies'),('body_refs','term_dependencies')]:
        decl[n][y]=sorted(set(x[k]).intersection(decl)-{n})
        for dep in decl[n][y]:
            if n not in decl[dep]['used_by']:decl[dep]['used_by'].append(n)
def resolve(mod,s):
    hits=[n for n in modules['ATG.'+mod]['declarations'] if n==s or n.endswith('.'+s)]
    assert len(hits)==1,(mod,s,hits)
    return hits[0]
papers={}
results={}
def paper(k,title,question,summary,pdf,tex,credit):
    papers[k]=dict(id=k,title=title,question=question,overview=summary,results=[],modules=[],
        url=root+k.lower()+'/',pdf=pdf,source=tex,wiki=wiki[k],contributions=credit,status='Research draft for review')
def add(k,id,title,statement,description,context,source,detail,names,mods,note):
    p=papers[k]
    assert id not in results and statement.strip() and description
    p['results'].append(id)
    mods=sorted(set(mods+[decl[n]['module'] for n in names]))
    for mod in mods:
        if mod not in p['modules']:p['modules'].append(mod)
        if k not in modules[mod]['papers']:modules[mod]['papers'].append(k)
        modules[mod]['related_results'].append(id)
    for n in names:decl[n]['results'].append(id)
    results[id]=dict(id=id,paper=k,title=title,description=description,context=context,
        statement_tex=statement,source=source,url=p['url']+'#'+id,detail=detail or p['url']+'#'+id,
        declarations=names,modules=mods,scope=note,
        evidence='named steps' if names else 'related module' if mods else 'manuscript only')
for p in load('papers'):
    paper(p['id'],p['title'],p['question'],p['abstract'],p['pdf'],p['tex'],p['contributions'])
questions=defaultdict(list)
for q in load('questions'):questions[q['result']].append(q['question'])
for r in load('theorems'):
    names=[]
    for ref in r['lean']:
        hits=alias[ref['id']]
        if len(hits)==1:names+=hits
        else:print('Check historical link',r['id'],ref['id'],hits)
    if r['id']=='xi-theorem-1':
        names.extend(resolve('Feedback',x) for x in ['undoRotate','undoShear','oddReturn','evenFirst','evenSecond'])
        r['evidence_note']='These steps check the inverse output changes and polynomial returns. The global growth classification remains a manuscript argument.'
    if r['id']=='xxiv-theorem-2':names.append(resolve('Protocols','clock_exact'))
    add(r['paper'],r['id'],r['summary'],r['excerpt_tex'],r['description'],r['context'],
        r['source'],r['url'],list(dict.fromkeys(names)),[],r['evidence_note'])
extras={'XXXVI-5':('Protocols','impossible'),'XXXVII-4':('Protocols','orbit_cost')}
late=load('applied')
for k in keys[32:]:
    file,=(B/'notes/visibility').glob('paper-'+k.lower()+'-*.tex')
    tex=read(file)
    url=gh+'/blob/'+rev(file)+'/'+file.relative_to(B).as_posix()
    pdf=base+'manuscripts/'+k.lower()+'.pdf'
    assert file.with_suffix('.pdf').read_bytes()==(D/'manuscripts'/(k.lower()+'.pdf')).read_bytes()
    credit=load('papers')[0]['contributions'][:2]
    if 'Claude' in tex:credit=credit+[{'name':'Claude','role':'See manuscript acknowledgements for scope.'}]
    if k not in new:
        rr=[r for r in late if r['paper']==k]
        paper(k,rr[0]['title'],rr[0]['heading'],rr[0]['context'][0],pdf,url,credit)
        for r in rr:
            mods=['ATG.'+Path(r['related_lean']).stem] if r['related_lean'] else []
            names=[resolve(*extras[r['id']])] if r['id'] in extras else []
            add(k,r['id'],r['heading'],r['statement_tex'],r['description'],r['context'],url,r['url'],names,mods,r['scope'])
        continue
    title,question,summary,mod,*rows=new[k]
    paper(k,title,question,summary,pdf,url,credit)
    ms=list(re.finditer(r'\\begin\{(theorem|lemma|proposition|corollary)\}.*?\\end\{\1\}',tex,re.S))
    assert len(ms)==len(rows),(k,len(ms),len(rows))
    for i,(m,(heading,desc,refs)) in enumerate(zip(ms,rows),1):
        a=tex.count('\n',0,m.start())+1
        z=tex.count('\n',0,m.end())+1
        names=[resolve(mod,x) for x in refs.split()]
        add(k,k+'-'+str(i),heading,m[0],desc,[summary],url+f'#L{a}-L{z}',None,names,
            ['ATG.'+mod] if names else [],'See the linked manuscript for assumptions and the boundary of the formalization.')
for k,p in papers.items():
    if k in keys[:32]:
        with zipfile.ZipFile(D/'papers'/k.lower()/'source.zip') as z:
            manuscript=z.read('main.tex').decode('utf-8-sig')
    else:
        manuscript=read(next((B/'notes/visibility').glob('paper-'+k.lower()+'-*.tex')))
    for mod in sorted(set(re.findall(r'ATG[./](\w+)',manuscript))):
        name='ATG.'+mod
        if name in modules and name not in p['modules']:
            p['modules'].append(name)
            modules[name]['papers'].append(k)
    p['pdf_sha256']=sha(D/p['pdf'][len(base):])
for r in results.values():
    if r['scope']=='—':r['scope']=''
    r['questions']=questions[r['id']]
print('Coverage',len(papers),len(results),len(modules),len(decl))
assert len(papers)==52 and len(results)==344
def a(url,label):return f'<a href="{esc(url)}">{esc(label)}</a>'
def links(pairs):return ' · '.join(a(*item) for item in pairs)
def row(target,key,title,description):
    return f'<a class="row" href="{esc(target)}"><span class="tag">{esc(key)}</span><strong>{esc(title)}<small>{esc(description)}</small></strong><span aria-hidden="true">↗</span></a>'
def code(s):return '<pre><code>'+esc(s)+'</code></pre>'
def page(path,title,desc,body):
    canonical=root+path
    ld=json.dumps({'@context':'https://schema.org','@type':'WebPage','name':title,'description':desc,'url':canonical})
    header=read(D/'index.html').split('<header>',1)[1].split('</header>',1)[0]
    save(D/'library'/path/'index.html',f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} · Arithmetic Tensor Geometry</title><link rel="canonical" href="{canonical}">
<meta name="description" content="{esc(desc)}"><link rel="stylesheet" href="{base}style.css">
<link rel="alternate" type="application/json" href="{base}data/library.json">
<script type="application/ld+json">{ld}</script>
<style>pre{{white-space:pre-wrap;overflow-wrap:anywhere;padding:1rem;background:#edf3ed;border-left:3px solid var(--green);font-size: .95rem}}section.entry{{border-top:1px solid var(--rule);padding-top:1.45rem}}.entry h2{{margin-top:.45em;font-size:1.8rem;overflow-wrap:anywhere}}.entry details{{margin:1rem 0}}summary{{color:var(--green);cursor:pointer}}.entry:target{{border-color:var(--rust)}}.row strong,.row .tag{{overflow-wrap:anywhere}}.row strong small{{font-family:system-ui;line-height:1.5}}.entry{{overflow-wrap:anywhere}}.tools input,.tools select{{max-width:100%}}.tools label{{font-size:.9rem}}.row .tag{{text-transform:none}}.rail{{margin-bottom:2.3rem}}</style></head>
<body><a class="skip" href="#main">Skip to results</a><header>{header}</header><main id="main">
<p class="rail">{links([(root,'All 52 papers'),(root+'lean/','Lean modules'),(root+'reuse/','Reuse guide'),(base+'data/library.json','JSON catalogue')])}</p>
{body}</main><footer>Research drafts · Verify assumptions and coverage. {a(gh,'Source repository')}</footer></body></html>
''')
def named(ns):
    return links([(decl[n]['url'],n) for n in ns])
def related(ids):
    return links([(results[i]['url'],i+' · '+results[i]['title']) for i in ids])
def modlinks(ns):return links([(modules[n]['url'],n) for n in ns])
def plinks(ids):return links([(papers[k]['url'],'Paper '+k) for k in ids])
def jump(target,label):return f'<p>{a(target,label)}</p>'
status='Named steps can prove part of a result. Related modules provide context only. Check the hypotheses in the Lean type before reuse.'
index=[]
for k,p in papers.items():
    index.append([p['url'],'Paper '+k,p['title'],p['overview'],'Paper',k,p['question']])
    body=f'<div class="kicker">Paper {k} · Review draft</div><h1>{esc(p["title"])}</h1><p class="lead">{esc(p["overview"])}</p>'
    body+='<p>'+links([(p['pdf'],'Read PDF'),(p['source'],'Manuscript source'),(p['wiki'],'Wiki notes')])+'</p>'
    if p['modules']:body+='<p>Modules associated with this paper · '+modlinks(p['modules'])+'</p>'
    body+=f'<p>{status}</p><p class="meta">'+esc(' · '.join(c['name']+' — '+c['role'] for c in p['contributions']))+'</p>'
    body+='<section><h2>Results in this paper</h2>'+''.join(row(results[i]['url'],i,results[i]['title'],results[i]['evidence']) for i in p['results'])+'</section>'
    for i in p['results']:
        r=results[i]
        text=r['description']
        index.append([r['url'],i,r['title'],text,'Result',k,' '.join(r['questions']+r['context']+r['declarations']+[p['title']])])
        body+=f'<section class="entry" id="{i}"><div class="kicker">{a(r["url"],i)} · {r["evidence"]}</div><h2>{esc(r["title"])}</h2>'
        body+='<p class="lead">'+esc(text)+'</p>'
        body+=''.join('<p>'+esc(x)+'</p>' for x in r['context'] if x!=p['overview'])
        body+='<p>'+links([(r['source'],'Source'),(p['pdf'],'Paper PDF')]+([(r['detail'],'Original result page')] if r['detail']!=r['url'] else []))+'</p>'
        body+='<details><summary>Manuscript excerpt · TeX</summary>'+code(r['statement_tex'])+'</details>'
        if r['declarations']:body+='<p><b>Named Lean steps</b> · '+named(r['declarations'])+'</p>'
        if r['modules']:body+='<p>Related modules · '+modlinks(r['modules'])+'</p>'
        else:body+='<p>No Lean step mapped to this entry.</p>'
        if r['scope']:body+='<p class="meta">'+esc(r['scope'])+'</p>'
        body+='</section>'
    page(k.lower()+'/',p['title'],p['overview'],body)
for mod,m in modules.items():
    body=f'<div class="kicker">Lean · {len(m["declarations"])} public declarations</div><h1>{esc(mod)}</h1>'
    body+=f'<p>{a(m["source"],"Pinned module source")} · {a(root+"reuse/","Build instructions")}</p>'
    if m['papers']:body+='<p>Related reading · '+plinks(m['papers'])+' · '+links([(papers[k]['pdf'],k+' PDF') for k in m['papers']])+'</p>'
    if m['imports']:body+='<p>Local imports · '+modlinks(m['imports'])+'</p>'
    body+='<p class="meta">References below come from elaborated types and terms. Only public names in this index are shown. An empty list does not imply a self-contained proof.</p>'
    for n in m['declarations']:
        x=decl[n]
        index.append([x['url'],mod,n,x['type'][:210],'Lean',' '.join(m['papers']),x['type']+' '+' '.join(x['results'])])
        body+=f'<section class="entry" id="{esc(n)}"><span class="tag">{esc(x["kind"])} · {a(x["source"],"Source lines")}</span><h2>{a(x["url"],n)}</h2>'
        body+=code(x['type'])+'<details><summary>Import and check</summary>'+code(x['check'])+'</details>'
        body+='<p class="meta">Axioms · '+esc(', '.join(x['axioms']) or 'none')+'</p>'
        for label,key in [('Type uses','type_dependencies'),('Term uses','term_dependencies'),('Used by','used_by')]:
            if x[key]:body+=f'<p>{label} · '+named(x[key])+'</p>'
        if x['results']:
            body+='<p>Mapped results · '+related(x['results'])+'</p>'
            body+='<p>'+links([(papers[k]['pdf'],'Paper '+k+' PDF') for k in dict.fromkeys(results[i]['paper'] for i in x['results'])])+'</p>'
        body+='</section>'
    page('lean/'+mod[4:]+'/',mod,'Public Lean types, references, import examples and proof scope in '+mod,body)
page('lean/','Lean module directory','Browse the checked modules and their public declarations.',
     '<div class="kicker">Reusable mathematics</div><h1>Lean modules</h1><p class="lead">'+str(len(decl))+' public declarations from '+str(len(modules))+' modules.</p>'+jump(root+'?kind=Lean','Search declarations by name or type')+''.join(row(m['url'],str(len(m['declarations']))+' entries',mod,', '.join(m['papers']) or 'Supporting module') for mod,m in modules.items()))
counts=dict(papers=len(papers),results=len(results),modules=len(modules),declarations=len(decl))
assert all(p['results'] and p['modules'] for p in papers.values())
assert all('sorryAx' not in x['axioms'] for x in decl.values())
assert len(decl)==len(raw)
assert all(x['type'] and x['source'] for x in decl.values())
for x in decl.values():
    for dep in x['type_dependencies']+x['term_dependencies']:
        assert x['id'] in decl[dep]['used_by']
lib=dict(schema='atg.library.v1',site=root,repository=gh,lean_revision=pin,toolchain=toolchain,
         counts=counts,scope=status+' Dependencies cover direct references between indexed declarations only.',
         papers=papers,results=results,modules=modules,declarations=decl)
save(D/'data/library.json',dump(lib))
manifest['library']=dict(url=base+'data/library.json',schema=lib['schema'],counts=counts,
    sha256=sha(D/'data/library.json'),guide=root+'reuse/',lean_revision=pin)
save(D/'data/manifest.json',dump(manifest))
save(D/'library/search.js',read(T/'library.js'))
summary=f"52 papers · {len(results)} results · {len(decl):,} Lean declarations"
opts=''.join(f'<option value="{k}">Paper {k}</option>' for k in keys)
rows=''.join(row(p['url'],'Paper '+k,p['title'],p['overview']) for k,p in papers.items())
payload=json.dumps(index,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
page('','Theorem and proof library',summary,f'''<div class="kicker">{summary}</div>
<h1>Find a result to build on</h1>
<p class="lead">Search for a mathematical idea, a result ID or a Lean type. Follow a proof to its assumptions and the declarations that use it.</p>
<div id="filters" hidden><div class="tools">
<label>Search <input type="search" id="q" placeholder="e.g. adaptive divisibility"></label>
<label>Show <select id="kind"><option value="">All entries</option><option>Paper</option><option>Result</option><option>Lean</option></select></label>
<label>Within <select id="paper"><option value="">All papers</option>{opts}</select></label>
<button type="button" id="clear">Reset</button></div></div>
<p class="meta">{status} The paper filter includes declarations in associated modules.</p>
<div id="matches" hidden><p id="count" aria-live="polite"></p><div id="list"></div><button id="more">Show more</button></div>
<div id="papers"><h2>Browse all papers</h2>{rows}</div>
<script type="application/json" id="entries">{payload}</script><script defer src="{root}search.js"></script>''')
cmds="""python tools/discovery/query.py search adaptive divisibility
python tools/discovery/query.py show vi-theorem-4
python tools/discovery/query.py show ATG.Response.modal_sum
python tools/discovery/query.py deps ATG.Response.modal_sum
python tools/discovery/query.py lean ATG.Response.modal_sum"""
build=f"""git clone {gh}.git atg
cd atg
git checkout --detach {pin}
cd lean
lake exe cache get
lake build ATG.Response
lake env lean Example.lean"""
example=read(T/'Reuse.lean').strip()
page('reuse/','Reuse a Lean result','Check assumptions and combine two lemmas in a new proof.',
     f'''<div class="kicker">Reproducibility · {esc(toolchain)}</div><h1>Reuse a Lean result</h1>
<p class="lead">Can each mode have a different choice of origin without changing the total response?</p>
<p>Start with {plinks(['XLIX'])}. Use {named(['ATG.Response.frame'])} to remove each constant shift, then apply {named(['ATG.Response.modal_sum'])}. The second step requires the squared differences across each edge to sum to two. The proof keeps this hypothesis explicit.</p>
{code(example)}<h2>Check it independently</h2>
<p>With Git and Lean’s elan installed, save the example above as Example.lean inside the checkout’s lean directory before running the final line. This revision pins the Lean sources. The discovery tools live on main.</p>{code(build)}
<h2>Find the next lemma</h2>
<p>Use the {a(base+'data/library.json','unified JSON')} or run these Python 3 commands from a current checkout of main. {a(gh+'/blob/main/tools/discovery/query.py','Download query.py')} and use --file library.json to work offline.</p>{code(cmds)}
<p>Look up a paper by Roman numeral, a result by ID, a module by its import name and a declaration by its fully qualified name. Join results.declarations to declarations, then inspect type, check, axioms and used_by. The deps command follows type_dependencies and term_dependencies transitively within the indexed set. Generated helpers, private names and external libraries can hide further dependencies. Import the module to get them. Types are printed for reading and may abbreviate generated expressions. Use #check in Lean for the authoritative type.</p>
<p>{status} Manuscript only means there is no indexed link. A Lean check establishes the stated formal type under the reported axioms. The match with the mathematical claim still needs review.</p>''')
print('Evidence counts', {s:sum(r['evidence']==s for r in results.values()) for s in ['named steps','related module','manuscript only']})
def banner(path,url,label):
    if not path.exists():return
    s=read(path)
    s=re.sub('<!-- reuse -->.*?<!-- /reuse -->','',s,flags=re.S)
    bar='<!-- reuse --><p class="meta">'+links([(url,label),(root+'reuse/','Reuse a proof'),(base+'data/library.json','Unified JSON')])+'</p><!-- /reuse -->'
    s,n=re.subn(r'<main\b[^>]*>',lambda m:m[0]+bar,s,count=1)
    assert n,path
    if path==D/'index.html':
        s=s.replace('All 43 drafts','Papers I–XLIII').replace(base+'results/">Browse results',root+'?kind=Result">Browse results').replace(base+'papers/">Read the papers',root+'">Read the papers')
        stats=[(root,52,'Papers'),(root+'?kind=Result',len(results),'Result entries'),(root+'?kind=Lean',len(decl),'Lean declarations'),(root+'lean/',len(modules),'Lean modules')]
        s=re.sub('<div class="totals">.*?</div>','<div class="totals">'+''.join(f'<a href="{url}"><b>{n}</b>{label}</a>' for url,n,label in stats)+'</div>',s,flags=re.S)
    save(path,s)
for folder in ('','papers','results','data','lean','research','applied','questions','wiki','benchmark','explore'):
    banner(D/folder/'index.html',root,'Search the complete library · '+summary)
for k,p in papers.items():
    banner(D/'papers'/k.lower()/'index.html',p['url'],'Paper '+k+' · Results and Lean dependencies')
for x in results.values():
    if x['detail']!=x['url']:
        banner(D/x['detail'][len(base):]/'index.html',x['url'],'View in the complete theorem and proof library')
for mod,m in modules.items():
    banner(D/'lean'/mod[4:] /'index.html',m['url'],'Browse types, imports and references in '+mod)
save(D/'sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('  <url><loc>'+base+p.relative_to(D).as_posix()[:-10]+'</loc></url>\n' for p in sorted(D.rglob('index.html')) )+'</urlset>\n')
def intro(path,text):
    s=read(path)
    s=re.sub(r'<!-- library -->.*?<!-- /library -->\n\n','',s,flags=re.S)
    head,tail=s.split('\n',1)
    save(path,head+'\n\n<!-- library -->\n'+text+'\n<!-- /library -->\n\n'+tail.lstrip('\n'))
guide=gh+'/wiki/Reusing-the-library'
notice=f'**[Search the complete library]({root})** · {summary}\n\n[How to reuse a proof]({guide}) · [Lean modules]({root}lean/) · [Machine-readable catalogue]({base}data/library.json)'
def update_book_notice(path, text):
    # Keep the catalogue at its editorial position below the course editions.
    original = read(path)
    revised, count = re.subn(r'<!-- library -->.*?<!-- /library -->',
        lambda _: '<!-- library -->\n' + text + '\n<!-- /library -->', original, flags=re.S)
    if count != 1:
        raise ValueError('Expected one library block in the book README')
    save(path, revised)
update_book_notice(B/'README.md',notice.replace('Search the complete library','Search the indexed collection'))
intro(D/'llms.txt',notice+f'\n\nUse library.json for all 52 papers. Older datasets below cover separate snapshots. Join results by ID to qualified Lean names through declarations. Read the formal type and evidence scope before applying any result. [Offline query tool]({gh}/blob/main/tools/discovery/query.py)')
for file in ('Home','Paper-library','Theorem-catalogue','Lean-proof-index','Lean-modules-and-what-they-check','Volume-III-research-programme','From-independent-copies-to-observable-histories'):
    if (W/(file+'.md')).exists():intro(W/(file+'.md'),notice)
side=W/'_Sidebar.md'
if '[[Reusing the library]]' not in read(side):
    save(side,read(side).replace('**Library**','**Library**\n- [[Reusing the library]]'))
for k,p in papers.items():
    intro(next(W.glob('Paper-'+k+'-*.md')),f'[{len(p["results"])} results and formalization scope]({p["url"]}) · [Search this paper]({root}?paper={k}) · [[Reusing the library]]')
wiki_body=f"""# Reusing the library

[Search by question, result or Lean name]({root}) · [Unified JSON]({base}data/library.json) · [Manifest and checksum]({base}data/manifest.json)

{summary}. The original question benchmark and the applied supplement remain available as separate snapshots.

## Start with a question

For adaptive divisibility tests, follow [Paper VI, Theorem 4]({results['vi-theorem-4']['url']}) to [the integer theorem]({decl['ATG.ProbeGame.integer_adaptive']['url']}). Read the hypotheses before applying it. A module name identifies related work. A named step can be a partial proof. An unmapped entry is a manuscript claim with no indexed formal link.

## Combine two proofs

How does the total response change if each mode has its own origin? In [Paper XLIX]({papers['XLIX']['url']}), frame removes a constant shift from each response. Then modal_sum evaluates the sum under an edge normalization. [Build and check the example]({root}reuse/).

~~~lean
{example}
~~~

## For agents

Use [query.py]({gh}/blob/main/tools/discovery/query.py) in a checkout of main or pass --file library.json after downloading the catalogue.

~~~text
{cmds}
~~~

The JSON maps papers to results and results to declarations. Each declaration gives a pinned source, readable type, axiom list, import and check commands, direct references in its type and term, and reverse links in used_by. The graph covers indexed names only. Use Lean to verify an application. The paper links describe the intended mathematics and are curated separately from this graph.

## All 52 papers

| Paper and results | Entries | Related Lean modules |
| --- | ---: | --- |
"""
for k,p in papers.items():
    mods=', '.join('['+mod[4:]+']('+modules[mod]['url']+')' for mod in p['modules'])
    wiki_body+=f'| [{k} · {p["title"].replace("|","&#124;")}]({p["url"]}) | {len(p["results"])} | {mods or "No module mapped"} |\n'
save(W/'Reusing-the-library.md',wiki_body)

# Render the current book order after refreshing library records.
subprocess.run([sys.executable, str(T/'volume.py'), str(W)], check=True)
