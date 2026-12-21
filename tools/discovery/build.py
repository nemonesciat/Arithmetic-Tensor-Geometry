"""Build docs/ from the book and a sibling checkout of its public wiki."""
from pathlib import Path
from html import escape as esc
from urllib.parse import unquote, urlsplit
from collections import Counter
import hashlib, json, re, shutil, subprocess, sys, zipfile
import mistune
from bs4 import BeautifulSoup

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
WIKI = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else ROOT.parent/'wiki-ix'
OUT = ROOT/'docs'
BASE = 'https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/'
GH = 'https://github.com/nemonesciat/Arithmetic-Tensor-Geometry'
AUTHOR = 'What Survives Transformation?'
LICENSE = 'https://creativecommons.org/licenses/by/4.0/'
def git(path,*args):
    return subprocess.check_output(['git','-C',str(path),*args],encoding='utf8').strip()
def read(p):
    return p.read_text(encoding='utf-8-sig')
def write(name,s):
    p=OUT/name
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(s,encoding='utf8',newline='\n')
def data(name,x):
    write('data/'+name+'.json',json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def slug(s):
    return re.sub('[^a-z0-9]+','-',s.lower()).strip('-')
def link(url,s,cls=''):
    return f'<a class="{cls}" href="{esc(url,quote=True)}">{esc(s)}</a>'
def url(path):
    return BASE+path
def filelink(file,line=0):
    return GH+'/blob/'+rev+'/'+file+(f'#L{line}' if line else '')
def stamp(file):
    return git(ROOT,'log','-1','--format=%cs','--',str(file))
rev=git(ROOT,'log','-1','--format=%H','--','notes','lean/ATG')
wrev=git(WIKI,'rev-parse','HEAD')
for folder,sub in [(ROOT,['notes','lean/ATG']),(WIKI,['.'])]:
    if git(folder,'status','--porcelain','--',*sub):
        raise ValueError('Commit source changes before indexing '+str(folder))
(OUT/'data').mkdir(parents=True,exist_ok=True)
write('.nojekyll','')
for asset in ['style.css','search.js','rank.js','mark.svg']:
    shutil.copyfile(HERE/asset,OUT/asset)
wiki={p.stem:read(p) for p in sorted(WIKI.glob('*.md')) if not p.stem.startswith('_')}
wikiurls={s.casefold():url('wiki/'+s+'/') for s in wiki}
def wikiurl(s):
    return wikiurls.get(s.casefold(),GH+'/wiki/'+s)
def archive(files,target):
    (OUT/target).parent.mkdir(exist_ok=True,parents=True)
    with zipfile.ZipFile(OUT/target,'w') as z:
        for name,p in files:
            info=zipfile.ZipInfo(name)
            info.compress_type=zipfile.ZIP_DEFLATED
            z.writestr(info,p.read_bytes())
def plain(s):
    return re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',s).replace('**','').replace(chr(96),'').strip()

lean=[]
leanlines={}
for f in sorted((ROOT/'lean/ATG').glob('*.lean')):
    path=f.relative_to(ROOT).as_posix()
    lines=read(f).splitlines()
    for i,l in enumerate(lines,1):
        m=re.match(r'^(private )?(theorem|lemma) ([^ :({\[]+)',l)
        if m:
            sig='\n'.join(lines[i-1:i+24]).split(':=')[0].strip()
            entry=dict(id=f'{f.stem}:{m[3]}',module=f.stem,name=m[3],kind=m[2],private=bool(m[1]),line=i,
                       source=filelink(path,i),signature_excerpt=sig,results=[])
            lean.append(entry)
            leanlines[path,i]=entry
topics={}
for key,body in wiki.items():
    if key.startswith('Results-in-'):
        for title,section in re.findall(r'^## Paper ([IVX]+)\s*\n(.*?)(?=^## Paper |\Z)',body,re.M|re.S):
            topics[title]=(key,section)
papers=[]
results=[]
bib=[]
credits=json.loads(read(HERE/'credits.json'))
mission=credits['mission']
curator=dict(name='Ben Krueger',orcid=credits['orcid'],role='Research direction, conceptual connections and curation')
codex=dict(name='OpenAI Codex',role='Mathematical discovery, proof development, writing and selected Lean formalizations')
scope='Credits describe the research process. Check each linked Lean declaration against the manuscript. A link can cover a single step. An empty list means no step was catalogued.'
def contributions(roman):
    roles=[codex,curator]
    if roman in credits['extra']:
        roles.append(dict(name='Claude',role=credits['extra'][roman].removeprefix('Claude ').rstrip('.')))
    return roles
def credit_text(p):
    return ' '.join(role['name']+' — '+role['role']+'.' for role in p['contributions'])

meta=read(HERE/'metadata.txt').splitlines()
rows=[x for x in read(ROOT/'notes/ternary-growth/README.md').splitlines() if re.match(r'^\| [IVX]+ ·',x)]
assert len(rows)==len(meta)==len(topics)==32
for row,extra in zip(rows,meta):
    _,heading,question,refs,_=row.split('|')
    roman,title=heading.strip().split(' · ',1)
    keywords,abstract=extra.split('|')
    f=(ROOT/'notes/ternary-growth'/re.search(r'\[Source\]\(([^)]+)',refs)[1]).resolve()
    path=f.relative_to(ROOT).as_posix()
    tex=read(f)
    lines=tex.splitlines()
    guide,=WIKI.glob('Paper-'+roman+'-*.md')
    key,section=topics[roman]
    topic=key[11:].replace('-',' ').capitalize()
    pid=roman.lower()
    folder='papers/'+pid+'/'
    date=stamp(path)
    pdf=f.with_suffix('.pdf')
    (OUT/folder).mkdir(exist_ok=True,parents=True)
    shutil.copyfile(pdf,OUT/folder/'paper.pdf')
    inputs=[('main.tex',f)]
    for img in sorted(set(re.findall(r'\\includegraphics(?:\[[^]]*\])?\{([^}]+)\}',tex))):
        assert '..' not in img and (f.parent/img).is_file(), img
        inputs.append((img,f.parent/img))
    archive(inputs,folder+'source.zip')
    paper=dict(id=roman,title=title,question=question.strip(),abstract=abstract,keywords=keywords.split(', '),topic=topic,
               credit=AUTHOR,contributions=contributions(roman),source_revision_date=date,status='Research draft for review',license=LICENSE,
               url=url(folder),pdf=url(folder+'paper.pdf'),tex=filelink(path),source_zip=url(folder+'source.zip'),
               pdf_sha256=sha(pdf),guide=wikiurl(guide.stem),catalogue=wikiurl(key)+'#paper-'+pid,
               checks=[filelink((ROOT/'notes/ternary-growth'/a).resolve().relative_to(ROOT).as_posix()) for a in re.findall(r'\[Checks\]\(([^)]+)',refs)],
               results=[])
    assert all(role['name'] in tex for role in paper['contributions']), roman
    papers.append(paper)
    citation=('@misc{ATG'+roman+',\n  author = {{'+AUTHOR+'}},\n  title = {{'+title+'}},\n  year = {'+date[:4]+'},\n  note = {Arithmetic Tensor Geometry, Paper '+roman+', review draft. '+credit_text(paper)+'},\n  url = {'+paper['url']+'}\n}\n')
    write(folder+'citation.bib',citation)
    bib.append(citation)
    for l in section.splitlines():
        if not l.startswith('| ['): continue
        _,ln,summary,evidence,_=l.split('|')
        m=re.search(r'\[([^]]+)\]\(([^)]+/blob/[^/]+/([^#]+)#L(\d+)(?:-L\d+)?)\)',ln)
        label,original,originalpath,num=m.groups()
        assert originalpath==path
        i=int(num)-1
        env=re.match(r'\\begin\{(\w+)\}',lines[i].strip())
        if env:
            end=next(j for j in range(i,len(lines)) if '\\end{'+env[1]+'}' in lines[j])
        else:
            assert lines[i].startswith('\\textbf'),(path,i)
            end=i
            while end+1<len(lines) and lines[end+1].strip() and not re.match(r'\\(begin\{proof|text(it|bf)\{Proof|section|subsection|paragraph|newpage)',lines[end+1]):
                end+=1
            if (roman,label)==('II','Theorem 1'):end=53
        rid=pid+'-'+slug(label)
        paper['results'].append(rid)
        supports=[]
        for dest,src,number in re.findall(r'\]\(([^)]+/blob/[^/]+/(lean/[^#]+)#L(\d+)(?:-L\d+)?)\)',evidence):
            decl=leanlines.get((src,int(number)))
            if decl:
                decl['results'].append(rid)
                supports.append(dict(id=decl['id'],source=dest))
            else:
                print('Review Lean link',rid,src,number)
                supports.append(dict(id=None,source=dest))
        results.append(dict(id=rid,paper=roman,label=label,kind=label.split()[0],topic=topic,summary=plain(summary),
                    excerpt_tex='\n'.join(lines[i:end+1]),excerpt_type='statement environment' if env else 'opening passage',
                    source=filelink(path,i)+(f'-L{end+1}' if end>i else ''),catalogue_source=original,
                    url=url('results/'+rid+'/'),paper_url=paper['url'],lean=supports,evidence_note=plain(evidence),
                    contributions=paper['contributions'],status='Proposal' if label.startswith('Proposed') else 'Manuscript statement',keywords=paper['keywords']))
assert len(results)==len({r['id'] for r in results})==219
assert len(lean)==729
for p in papers: assert p['results']
for f,v in [('papers',papers),('theorems',results),('lean',lean)]:
    data(f,v)
data('credits',[
    dict(id=p['id'],title=p['title'],url=p['url'],source=p['tex'],revision=rev,
         contributions=p['contributions'],status=p['status'],scope=scope,
         results=[{k:r[k] for k in ('id','label','summary','url','source','lean','evidence_note')}
                  for r in results if r['paper']==p['id']])
    for p in papers])
data('proof-dependencies',[dict(result=r['id'],support=x['id'],source=x['source'],relation='catalogued supporting step') for r in results for x in r['lean']])
write('data/references.bib','\n'.join(bib))

# Static navigation, human-readable pages and a small client-side search.
def wikiitem(key):
    return key.replace('-',' ').lstrip('_')
def nav(path):
    items=[('Questions','questions/'),('Papers','papers/'),('Results','results/'),('Lean','lean/'),('Wiki','wiki/'),('Data','data/'),('Review','review/')]
    return ''.join(link(url(p),label,'active' if path.startswith(p) else '') for label,p in items)
def para(s): return '<p>'+esc(s)+'</p>'
def eyebrow(s): return '<div class="kicker">'+esc(s)+'</div>'
def heading(tag,title,subtitle=''):
    return eyebrow(tag)+'<h1>'+esc(title)+'</h1>'+('<p class="lead">'+esc(subtitle)+'</p>' if subtitle else '')
def actions(*args):
    return '<div class="actions">'+''.join(link(u,t,'button' if i==0 else 'alternative') for i,(t,u) in enumerate(args))+'</div>'
def section(title,content):
    return '<section><h2>'+esc(title)+'</h2>'+content+'</section>'
def fields(q,options=()):
    dropdown=''
    for field,caption,values in options:
        dropdown+=f'<select aria-label="{esc(caption)}" data-field="{field}"><option value="">{esc(caption)}</option>'+''.join(f'<option>{esc(v)}</option>' for v in sorted(set(values)))+'</select>'
    return f'<form class="tools" hidden><input type="search" name="q" aria-label="Search" placeholder="{esc(q)}">{dropdown}<button type="reset">Clear</button></form><p class="count" role="status"></p>'
def row(name,title,dest,detail='',search='',facets=None):
    attrs=' '.join(f'data-{k}="{esc(v)}"' for k,v in (facets or {}).items())
    return f'<a class="row" href="{esc(dest)}" data-search="{esc(search)}" {attrs}><span class="tag">{esc(name)}</span><span><strong>{esc(title)}</strong><small>{esc(detail)}</small></span><span class="out" aria-hidden="true">↗</span></a>'
def prows(ps):
    return ''.join(row('Paper '+p['id'],p['title'],p['url'],p['question'],' '.join(p['keywords'])+' '+p['abstract']+' '+credit_text(p),dict(topic=p['topic'])) for p in ps)
def rrows(rs):
    return ''.join(row(r['paper']+' · '+r['label'],r['summary'],r['url'],r['topic']+('  /  Lean steps' if r['lean'] else '  /  '+r['status']),
                       ' '.join(r['keywords'])+' '+r['excerpt_tex']+' '+byid[r['paper']]['title']+' '+' '.join(a['id'] or '' for a in r['lean']),
                       dict(topic=r['topic'],kind=r['kind'],evidence='Lean steps linked' if r['lean'] else 'No linked step')) for r in rs)
def heading_id(s):
    return re.sub(r'[^\w -]','',s.lower()).replace(' ','-')
def get_entries(key):
    entries=[]
    for m in re.finditer(r'^\*\*(.+?)\.\*\* (.+)',wiki[key],re.M):
        entries.append(dict(heading=m[1],text_markdown=m[2],source=wikiurl(key)))
    return entries
defs=get_entries('Glossary-for-the-Volume-III-research')
problems=[q for q in get_entries('Open-problems-in-the-Volume-III-research') if re.match(r'^[A-Z]\d+\.',q['heading'])]
data('definitions',defs)
data('open-problems',problems)
byid={p['id']:p for p in papers}
files={}
formula={}
def math(value,block=False):
    marker=(value.strip(),block)
    return 'ATGFORMULA'+str(formula.setdefault(marker,len(formula)))+'END'
def page(path,title,body,desc='',extra='',graph=None):
    desc=desc or title+' · Arithmetic Tensor Geometry, an independent mathematical research library.'
    graph=graph or dict(type='WebPage',name=title,url=url(path),description=desc)
    graph['@context']='https://schema.org'
    graph['@type']=graph.pop('type')
    schema=json.dumps(graph,ensure_ascii=False).replace('<',r'\u003c')
    if path in ('questions/','explore/'):
        extra+=f'<script defer src="{BASE}rank.js"></script>'
    if path=='':
        for name,token in json.loads(read(HERE/'verification.json')).items():
            assert name in ('google-site-verification','msvalidate.01') and re.fullmatch(r'[a-zA-Z0-9_-]+',token)
            extra+=f'<meta name="{name}" content="{token}">'
    files[path]=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} · Arithmetic Tensor Geometry</title><link rel="canonical" href="{url(path)}">
<meta name="description" content="{esc(desc[:300])}"><meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc[:300])}"><meta property="og:url" content="{url(path)}">
<link rel="icon" href="{BASE}mark.svg"><link rel="stylesheet" href="{BASE}style.css">
{extra}<script defer src="{BASE}search.js"></script><script type="application/ld+json">{schema}</script></head>
<body><a href="#main" class="skip">Skip navigation</a>
<header><a href="{BASE}" class="brand"><img width="34" height="34" alt="" src="{BASE}mark.svg">Arithmetic Tensor Geometry</a><nav>{nav(path)}</nav></header>
<main id="main">{body}</main>
<footer><div>What Survives Transformation? · Independent research drafts<br>Text and figures under {link(LICENSE,'CC BY 4.0')} · {link(url("review/"),"Credits and corrections")}</div>
<div>{link(GH,"Repository")} · {link(url("data/"),"Machine-readable library")}</div></footer></body></html>'''
def tex_body(r):
    s=r['excerpt_tex']
    s=re.sub(r'^\\begin\{(theorem|prop|lemma|corollary)\}(\[([^\]]*)\])?',lambda m:(m[3]+' · ') if m[3] else '',s)
    s=re.sub(r'\\end\{(theorem|prop|lemma|corollary)\}|\\label\{[^}]*\}|\\(?:begin|end)\{(?:enumerate|itemize)\}', '',s)
    s=re.sub(r'\\(?:par|item)\b','\n• ',s)
    s=re.sub(r'\\\[(.*?)\\\]',lambda m:math(m[1],True),s,flags=re.S)
    s=re.sub(r'\$([^$]+?)\$',lambda m:math(m[1]),s)
    s=re.sub(r'\\(?:textbf|textit|emph|texttt)\{([^{}]+)\}',r'\1',s)
    s=re.sub(r'\\(?:eqref|ref|cite)\{([^{}]+)\}',r'[\1]',s)
    def render(t):
        return esc(t.strip().replace('~',' ')).replace('\n•','<br>•')
    table=re.search(r'\\begin\{center\}\s*\\begin\{tabular\}\{\w+\}(.*?)\\end\{tabular\}\s*\\end\{center\}',s,re.S)
    if table:
        trs=[]
        for line in table[1].replace(r'\hline','').split('\\\\'):
            if line.strip():
                tag='td' if trs else 'th'
                trs.append('<tr>'+''.join(f'<{tag}>'+render(cell)+f'</{tag}>' for cell in line.split('&'))+'</tr>')
        return '<div class="statement">'+render(s[:table.start()])+'<div class="table"><table>'+''.join(trs)+'</table></div>'+render(s[table.end():])+'</div>'
    return '<div class="statement">'+render(s)+'</div>'
def cite(p):
    return ''.join(f'<meta name="citation_{k}" content="{esc(v)}">' for k,v in [('title',p['title']),('author',AUTHOR),('publication_date',p['source_revision_date'].replace('-','/')),('pdf_url',p['pdf']),('abstract_html_url',p['url']),('keywords','; '.join(p['keywords']))])
def facet(name,items):
    return (name,'All '+name+'s',items)
def wikirow(key):
    tag='Paper guide' if key.startswith('Paper-') else 'Research wiki'
    return row(tag,wikiitem(key),wikiurl(key))
topicslist=set(p['topic'] for p in papers)
resources=[
    dict(name='Search across projects',url=url('explore/'),detail='Find research questions, wiki articles, Tensor Space experiments and TensorScript examples in one search.'),
    dict(name='Tensor Space experiments',url='https://nemonesciat.github.io/Tensor-Space/explore/',detail='Search the guided lessons, compare predictions and open an experiment at its starting state.'),
    dict(name='TensorScript reference',url='https://nemonesciat.github.io/TensorScript/',detail='Search operators, examples, proof commands and mathematical guides.'),
    dict(name='TensorScript data',url='https://nemonesciat.github.io/TensorScript/data/manifest.json',detail='Download source and command records for AI agents.'),
    dict(name='Tensor Space data',url='https://nemonesciat.github.io/Tensor-Space/data/manifest.json',detail='Download lesson questions, explanations and experiment links.'),
    dict(name='Research wiki',url=GH+'/wiki',detail='Follow definitions, working examples, open questions and the review history.'),
    dict(name='Tensor Space',url='https://nemonesciat.github.io/Tensor-Space/studio-094.html#studio',detail='Explore one map on a sphere, a longitude chart and a component grid. Move a probe and compare the views.'),
    dict(name='Tensor Space source and workshops',url='https://github.com/nemonesciat/Tensor-Space',detail='Study tensor gluing, shared disk geometry and interactive derivations.'),
    dict(name='TensorScript',url='https://github.com/nemonesciat/TensorScript',detail='Describe tensor operations, inspect symbolic calculations and explore conditional Lean export.'),
    dict(name='TensorScript wiki',url='https://github.com/nemonesciat/TensorScript/wiki',detail='Find language notes, proof canvas examples and studio view types.')]
data('resources',resources)
def resource_rows():
    return ''.join(row('Resource',r['name'],r['url'],r['detail']) for r in resources)
page('resources/','Tensor Space, TensorScript and the research wiki',
     heading('Research resources','From a picture to a proof','Use the tools alongside the manuscripts. Check every mathematical claim against its hypotheses.')+
     resource_rows()+section('Try a question',actions(('Projection geometry',url('questions/xx/')),('Consistent diagrams',url('questions/xxiv/')),('Feedback',url('questions/xii/')))))
questions=json.loads(read(HERE/'questions.json'))
vectors=json.loads(read(HERE/'vectors.json'))
tests=json.loads(read(HERE/'benchmark.json'))
ranks=json.loads(read(HERE/'semantic-ranks.json'))
assert len(questions)==len(vectors)==96 and len(tests)==len(ranks)==32
assert [v['question'] for v in vectors]==[q['question'] for q in questions]
assert {t['expected'] for t in tests}==set(byid)
assert not {q['question'] for q in questions} & {t['query'] for t in tests}
statements={r['id']:r for r in results}
docs=[]
for i,q in enumerate(questions):
    p=byid[q['paper']]
    r=statements[q['result']]
    assert r['paper']==p['id']
    q.update(id=p['id'].lower()+'-q'+str(i%3+1),url=url('questions/'+p['id'].lower()+'/#q'+str(i%3+1)),
             topic=p['topic'],statement=r['url'],source=r['source'],lean=r['lean'],summary=r['summary'],paper_url=p['url'])
    docs.append(dict(paper=p['id'],text=' '.join([q['question'],p['title'],r['summary'],*p['keywords'],p['abstract']])))
def similarity(i,j):
    return sum(x*y for x,y in zip(vectors[i]['vector'],vectors[j]['vector']))
for i,q in enumerate(questions):
    neighbors=sorted((j for j,x in enumerate(questions) if x['paper']!=q['paper']),key=lambda j:-similarity(i,j))
    q['related']=questions[neighbors[0]]['url']
data('questions',questions)
data('embeddings',[dict(id=q['id'],model='sentence-transformers/all-MiniLM-L6-v2',revision='1110a243fdf4706b3f48f1d95db1a4f5529b4d41',vector=v['vector']) for q,v in zip(questions,vectors)])
lex=json.loads(subprocess.check_output(['node',str(HERE/'benchmark.cjs')],input=json.dumps(dict(docs=docs,tests=tests)).encode()))
for test,sem,order in zip(tests,ranks,lex):
    assert all(sem[k]==v for k,v in test.items()) and set(sem['semantic'])==set(byid)
    for method,ranking in [('keyword',order),('semantic',sem['semantic'])]:
        test[method]=dict(top3=ranking[:3],rank=ranking.index(test['expected'])+1 if test['expected'] in ranking else None)
data('benchmark',tests)
report=heading('Discovery benchmark','Can a new question find the paper?',
    'One separately written query per paper. Each has a single editorial target. Related papers can also be relevant.')+para(
    'The test queries are excluded from the search documents. This is a small internal test written alongside the index. It measures retrieval in this collection only. It cannot establish visibility on Google, Bing or in an AI system.')
for key,label in [('keyword','Keyword search'),('semantic','Semantic search')]:
    positions=[x[key]['rank'] or 99 for x in tests]
    print(label,positions.count(1),sum(i<=3 for i in positions))
    report+=section(label,para(f'{positions.count(1)} of 32 first · {sum(i<=3 for i in positions)} of 32 in the first three.'))
report+=para('The website uses BM25 on questions and paper metadata. The offline MiniLM comparison uses cosine similarity on the question text alone. Each paper keeps its best match. These methods see different amounts of text.')+actions(('Download results',url('data/benchmark.json')),('Reproduce',GH+'/tree/main/tools/discovery'),('Question vectors',url('data/embeddings.json')))
report+=section('Rank of the target paper',''.join(row('Paper '+t['expected'],t['query'],byid[t['expected']]['url'],
    'Keyword rank '+str(t['keyword']['rank'] or 'unranked')+' · Semantic rank '+str(t['semantic']['rank'])) for t in tests))
report+=section('Repeat the search',para('Use fresh paraphrases for external testing. These published probes may themselves appear in search results.')+actions(('Search protocol',GH+'/tree/main/tools/discovery#discovery-tests'),('MiniLM model card','https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2')))
page('benchmark/','Question retrieval benchmark',report)
byurl={q['url']:q for q in questions}
for p in papers:
    group=[q for q in questions if q['paper']==p['id']]
    assert len(group)==3
    body=heading('Questions / Paper '+p['id'],group[0]['question'],p['abstract'])+actions(('Paper '+p['id'],p['url']),('Read PDF',p['pdf']),('Wiki guide',p['guide']),('All questions',url('questions/')))
    for n,q in enumerate(group,1):
        r=statements[q['result']]
        related=byurl[q['related']]
        body+=f'<section id="q{n}"><h2>'+esc(q['question'] if n>1 else 'Where to start')+'</h2>'
        body+=row(r['label'],r['summary'],r['url'],r['status']+' · '+str(len(r['lean']))+' linked Lean steps')
        body+=link(r['source'],'Read the manuscript lines')+' · '+link(related['url'],'Related question · '+related['question'])+'</section>'
    body+=section('Check the scope',para(scope)+actions(('Evidence map',p['catalogue']),('Explore tools',url('resources/'))))
    page('questions/'+p['id'].lower()+'/',group[0]['question'],body,p['abstract'])
questionrows=''.join(row('Paper '+q['paper'],q['question'],q['url'],q['summary'],d['text'],dict(topic=q['topic'])) for q,d in zip(questions,docs))
page('questions/','Mathematical question index',heading('Questions / 01','Ask a mathematical question','96 ways into 32 research drafts. Search by topic or phrase, then follow the statement to its source and any linked Lean steps.')+
     actions(('How search performs',url('benchmark/')),('Questions · JSON',url('data/questions.json')),('Research tools',url('resources/')))+
     fields('Try transcendental growth in quadratic tensors',[facet('topic',topicslist)])+'<div id="question-list">'+questionrows+'</div>')

page('papers/','Papers',heading('Library / 01','Research papers','32 drafts with individual abstracts, source archives and statement indexes.')+
     fields('Search titles, abstracts or keywords',[facet('topic',topicslist)])+prows(papers))
page('results/','Results',heading('Library / 02','Theorem catalogue','219 entries, including 173 labelled theorems. Browse the statements, proposals and supporting Lean steps.')+
     fields('Try Liouville, rank or a Lean name',[facet('topic',topicslist),('kind','All types',{r['kind'] for r in results}),('evidence','All evidence',['Lean steps linked','No linked step'])])+rrows(results))
for p in papers:
    pid=p['id'].lower()
    body=heading('Paper '+p['id']+'   /   '+p['topic'],p['title'],p['question'])
    body+=actions(('Read PDF',p['pdf']),('Source ZIP',p['source_zip']),('TeX',p['tex']),('Cite · BibTeX',p['url']+'citation.bib'),('Reading guide',p['guide']))
    body+='<p class="meta">Research draft · '+AUTHOR+' · Source revision '+p['source_revision_date']+' · '+link(url('review/'),'Credits & review status')+'</p>'
    body+=section('Contributions', ''.join('<p><strong>'+
        (link(role['orcid'],role['name']) if 'orcid' in role else esc(role['name']))+
        '</strong> · '+esc(role['role'])+'.</p>' for role in p['contributions']))
    body+=section('Abstract',para(p['abstract'])+'<p class="keywords">'+esc('  ·  '.join(p['keywords']))+'</p>')
    body+=section('Questions about this paper',''.join(row('Question',q['question'],q['url']) for q in questions if q['paper']==p['id']))
    body+=section('Statements',rrows([r for r in results if r['paper']==p['id']]))
    body+=section('Evidence and source notes',para('Linked Lean declarations can prove individual steps. Read the hypotheses in the manuscript and check the scope of the formal evidence.')+actions(('Evidence map',p['catalogue']),('Reading guide',p['guide']),*[('Checks',s) for s in p['checks']]))
    page('papers/'+pid+'/',p['title'],body,p['abstract'],cite(p),dict(type='ScholarlyArticle',name=p['title'],headline=p['title'],url=p['url'],abstract=p['abstract'],keywords=p['keywords'],creditText=credit_text(p),isPartOf={'@type':'CreativeWorkSeries','name':AUTHOR},editor={'@type':'Person','name':curator['name'],'url':curator['orcid']},dateModified=p['source_revision_date'],creativeWorkStatus='Draft',license=LICENSE,encoding={'@type':'MediaObject','contentUrl':p['pdf'],'encodingFormat':'application/pdf'}))
for r in results:
    p=byid[r['paper']]
    body=eyebrow('Paper '+p['id']+'   /   '+r['label'])+'<h1>'+esc(r['summary'])+'</h1>'+link(p['url'],p['title'],'parent')
    body+=actions(('Source lines',r['source']),('Paper PDF',p['pdf']),('Evidence map',p['catalogue']))
    body+=section('Statement' if r['excerpt_type']=='statement environment' else 'Opening passage',tex_body(r)+
                  '<p class="meta">Review draft · Local notation and referenced assumptions follow the paper. Check the source for full context.</p><details><summary>Original TeX</summary><pre>'+esc(r['excerpt_tex'])+'</pre></details>')
    proof=para(r['evidence_note'] if r['evidence_note']!='—' else 'No supporting Lean declaration is mapped to this entry.')
    if r['lean']:
        proof+=para('These links identify supporting steps. They do not certify every claim above.')
        proof+='<ul>'+''.join('<li>'+link(x['source'],x['id'] or 'Lean source')+'</li>' for x in r['lean'])+'</ul>'
    body+=section('Evidence',proof)+link(url('data/results/'+r['id']+'.json'),'Machine-readable record · JSON')+actions(('Paper '+p['id'],p['url']),('All results',url('results/')),('Report a correction',url('review/')))
    data('results/'+r['id'],r)
    page('results/'+r['id']+'/',p['id']+' · '+r['label']+' · '+r['summary'],body,p['title']+'. '+r['summary'],f'<link rel="alternate" type="application/json" href="{BASE}data/results/{r["id"]}.json">')

modules=sorted(set(e['module'] for e in lean))
leanrows=''
for mod in modules:
    ds=[x for x in lean if x['module']==mod]
    body=heading('Lean / ATG.'+mod,mod,'Source declarations and links to the manuscript entries that cite them.')
    for x in ds:
        dest='lean/'+mod+'/#'+slug(x['name'])
        leanrows+=row(mod,x['name'],url(dest),x['kind']+(' · private' if x['private'] else '')+' · '+str(len(x['results']))+' catalogue links',x['signature_excerpt'][:480],dict(module=mod))
        body+='<section id="'+slug(x['name'])+'"><h2>'+link(x['source'],x['name'])+'</h2><pre>'+esc(x['signature_excerpt'])+'</pre>'
        body+=' · '.join(link(url('results/'+v+'/'),v) for v in x['results'])+'</section>'
    page('lean/'+mod+'/',mod+' · Lean',body)
page('lean/','Lean declaration index',heading('Library / 03','Lean proofs','729 theorem and lemma declarations in 76 modules. Select a declaration to read the source and find mapped results.')+actions(('Build instructions',GH+'/tree/main/lean'),('Evidence guide',wikiurl('Lean-proof-index')))+fields('Search declarations, modules or types',[facet('module',modules)])+leanrows)
md=mistune.create_markdown(escape=True,plugins=['table','strikethrough'])
def fixwiki(m):
    pair=m[1].split('|')
    key,_,fragment=pair[-1].partition('#')
    href=wikiurl(key.strip().replace(' ','-')) if key else ''
    return '['+pair[0].strip()+']('+href+('#'+fragment if fragment else '')+')'
def wikiform(m):
    if m[1]: return m[1]
    return ' '+math(m[2],True)+' ' if m[2] is not None else math(m[3])
def mirror(key,src):
    src=re.sub(r'(\x60{3}.*?\x60{3}|\x60[^\x60\n]+\x60)|\$\$(.*?)\$\$|(?<!\\)\$([^\n$]+?)(?<!\\)\$',wikiform,src,flags=re.S)
    src=re.sub(r'\[\[([^\]\n]+?)\]\]',fixwiki,src)
    html=md(src)
    html=re.sub(r'&lt;(/?(?:sub|sup|br|kbd|em|strong|details|summary))&gt;',r'<\1>',html)
    doc=BeautifulSoup(html,'html.parser')
    for a in doc.find_all(['a','img']):
        attr='href' if a.name=='a' else 'src'
        target=a.get(attr,'')
        if not target or target.startswith('#'):continue
        if target.startswith(GH+'/wiki/'):
            target=target[len(GH+'/wiki/'):]
        if not urlsplit(target).scheme:
            k,sep,anc=unquote(target).partition('#')
            k=k.removeprefix('./').lstrip('/')
            if k.startswith('images/'):
                a[attr]=url('wiki/'+k)
            else:
                a[attr]=wikiurl(k.removesuffix('.md').replace(' ','-'))+(sep+anc if sep else '')
    ids=Counter()
    for h in doc.find_all(re.compile('^h[1-6]$')):
        anchor=heading_id(h.get_text())
        h['id']=anchor+('-'+str(ids[anchor]) if ids[anchor] else '')
        ids[anchor]+=1
    if doc.h1 and doc.h1==doc.find():doc.h1.decompose()
    for h in doc.find_all('h1'):h.name='h2'
    for t in doc.find_all('table'):t.wrap(doc.new_tag('div',attrs={'class':'table'}))
    return '<article class="wiki">'+str(doc)+'</article>'
shutil.copytree(WIKI/'images',OUT/'wiki/images',dirs_exist_ok=True)
wikilist=[]
for key,src in wiki.items():
    title=wikiitem(key)
    body=eyebrow('Wiki   /   Reading copy')+'<h1>'+esc(title)+'</h1>'+link(GH+'/wiki/'+key,'Open current GitHub wiki page ↗','parent')
    body+=mirror(key,src)
    desc=next((plain(l) for l in src.splitlines() if len(l)>60 and l[0].isalpha() and 'http' not in l),'Research notes in the Arithmetic Tensor Geometry wiki.')
    page('wiki/'+key+'/',title,body,desc)
    wikilist.append(dict(title=title,url=wikiurl(key),original=GH+'/wiki/'+key,description=desc[:350]))
data('wiki',wikilist)
page('wiki/','Wiki',heading('Library / 04','Research wiki',f'{len(wiki)} public reading copies. Older articles reflect the stage of the work when they were written.')+
     actions(('Research by topic',wikiurl('Research-by-topic')),('Open problems',wikiurl('Open-problems-in-the-Volume-III-research')),('Volume III',wikiurl('Volume-III-research')))+
     fields('Filter wiki titles')+''.join(wikirow(k) for k in wiki))
tools=json.loads(read(HERE/'tool-index.json'))
assert len({t['url'] for t in tools})==len(tools) and all(len(t['vector'])==384 for t in tools)
data('tool-embeddings',tools)
directory=[{k:v for k,v in t.items() if k not in ('vector','model','revision')} for t in tools]
directory.extend(dict(title=q['question'],summary=q['summary'],collection='ATG questions',group=q['topic'],url=q['url'],source=q['source']) for q in questions)
directory.extend(dict(title=a['title'],summary=a['description'],collection='Research wiki',group='Wiki',url=a['url'],source=a['original']) for a in wikilist)
data('directory',directory)
rows=''.join(row(t['collection'],t['title'],t['url'],t['summary'],' '.join(t[k] for k in ('title','summary','group','collection')),dict(collection=t['collection'])) for t in directory)
page('explore/','Search across projects',heading('Library / Explore','Search across projects',f'{len(directory)} entries across research questions, the ATG wiki, Tensor Space experiments and TensorScript documentation. Search by keyword or choose a collection.')+
     actions(('Try Ricci curvature',url('explore/?q=ricci')),('Browse resources',url('resources/')),('Directory · JSON',url('data/directory.json')))+
     fields('Try curvature, tensor gluing or memory',[facet('collection',{t['collection'] for t in directory})])+'<div id="question-list">'+rows+'</div>')
datasets={'directory':'Research wiki, mathematical questions, TensorScript and Tensor Space in one index',
          'tool-embeddings':'MiniLM vectors of TensorScript and Tensor Space entry titles and summaries',
          'questions':'96 questions with statement sources, Lean links and semantic neighbours',
          'benchmark':'32 separate retrieval probes with keyword and semantic ranks',
          'embeddings':'384-dimensional MiniLM question vectors keyed by question ID',
          'resources':'Tensor Space, TensorScript and wiki resources','credits':'Contributions by paper, with statement sources and linked Lean steps','papers':'Paper metadata, abstracts, keywords, checksums and result IDs','theorems':'All statement records with TeX excerpts, scope notes and stable URLs','lean':'Lean declaration locations, signature excerpts and reverse links','proof-dependencies':'Manually mapped supporting steps, not a complete proof graph','definitions':'Entries extracted from the Volume III glossary','open-problems':'Historical Volume III problem list, with status as recorded at the time','wiki':'Public wiki page titles, URLs and descriptions','reviews':'Sources for corrections, review requests and verification scope'}
reviews=[dict(name=wikiitem(k),url=wikiurl(k),original=GH+'/wiki/'+k) for k in ['Review-queue','Evidence-and-review','Editions-and-corrections','Verification-register','Verification-status-and-outside-reading']]
data('reviews',reviews)
data('manifest',dict(version=1,mission=mission,project=AUTHOR,site=BASE,repository=GH,content_commit=rev,wiki_commit=wrev,license=LICENSE,
    datasets={k:dict(description=v,url=url('data/'+k+'.json'),count=len(json.loads(read(OUT/'data'/(k+'.json')))),sha256=sha(OUT/'data'/(k+'.json'))) for k,v in datasets.items()}))
page('data/','Open research data',heading('Library / 05','Open data','Download the research catalogue as UTF-8 JSON or cite the papers in BibTeX.')+actions(('JSON manifest',url('data/manifest.json')),('BibTeX',url('data/references.bib')),('Citation file',GH+'/blob/main/CITATION.cff'))+
     ''.join(row('JSON',k+'.json',url('data/'+k+'.json'),v) for k,v in datasets.items())+
     section('How to follow a result',para('Join theorems.paper to papers.id. Read the TeX excerpt with its manuscript context. The field lean contains mapped steps whose IDs match lean.id. An empty list means no link was catalogued. Multiple statements may share a helper. The links cannot establish full formalization or peer review.')+
     para('A result ID combines the paper number and the catalogue label. Source URLs pin the indexed revision. Some historical catalogue labels use a line number. Retain the ID and the revision when citing a result.')+
     link(url('data/results/i-theorem-1.json'),'Example record · Paper I, Theorem 1')))
issue=GH+'/issues/new?template=reader-report.md'
page('review/','Review and corrections',heading('Library / 06','Review and corrections','The 32 papers are research drafts for independent review. Evidence varies by result.')+actions(('Report a correction',issue),('Public issues',GH+'/issues'),('Revision history',GH+'/commits/main/'))+
     section('How to submit a check',para('Include a paper number, result URL, revision, the exact disputed step and a calculation or reference. Distinguish a counterexample from a missing assumption. Use the public issue tracker for reports and the revision history for subsequent fixes.'))+
     ''.join(row('Record',v['name'],v['url']) for v in reviews)+
     section('Credits and reuse',para('What Survives Transformation? is an independent project directed by nemonesciat. Ben Krueger directed and curated the research. OpenAI Codex developed mathematical arguments, drafted the papers and wrote selected Lean formalizations. Claude contributed constructions and reviews on specific drafts. The course volumes carry separate credits. The project title is used for catalogue attribution. No institutional endorsement is implied.')+
             actions(('Credits by paper',wikiurl('Research-credits')),('Credits · JSON',url('data/credits.json')))+
             link(GH+'#research-and-review','Project credits and licenses')+
             para('Catalogue summaries are editorial descriptions. A finite check covers the stated instances. A Lean proof establishes its formal statement under the recorded hypotheses. Neither alone establishes the rest of a paper.')))
def diagram():

    def point(i,j,k):
        return 210+37*(i-j),48+18*(i+j)+36*k
    elements=[]
    for k in range(4,-1,-1):
        for i in range(5):
            for j in range(5):
                x,y=point(i,j,k)
                for dx,dy,ok in [(37,18,i<4),(-37,18,j<4),(0,36,k<4)]:
                    if ok:elements.append(f'<path d="M{x} {y}l{dx} {dy}" stroke="#95ada6" stroke-width=".8"/>')
    for i in range(5):
        for j in range(5):
            k=6-i-j
            if 0<=k<=4:
                x,y=point(i,j,k)
                elements.append(f'<circle cx="{x}" cy="{y}" r="5.4" fill="#c64c2a" stroke="#faf8f1" stroke-width="1.4"/>')
    return '<svg viewBox="0 0 420 370" aria-label="Integer lattice slice where the three coordinates sum to six" role="img">'+''.join(elements)+'</svg>'
home='<div class="hero"><div>'+eyebrow('An independent mathematics library')+'<h1>What survives<br>transformation?</h1><p class="lead">Explore the cost of transforming tensors, the arithmetic of iteration and the limits of observation.</p>'+actions(('Browse results',url('results/')),('Read the papers',url('papers/')))+'</div><figure>'+diagram()+'<figcaption>01 &nbsp; / &nbsp; Lattice section &nbsp; i + j + k = 6</figcaption></figure></div>'
home+=actions(('Search 96 questions',url('questions/')),('Search across projects',url('explore/')),('Tensor Space, TensorScript and wiki',url('resources/')),('Discovery benchmark',url('benchmark/')))
home+=section('Our mission',para(mission)+actions(('Research credits',wikiurl('Research-credits')),('Credits · JSON',url('data/credits.json'))))
home+='<div class="totals">'+''.join(f'<a href="{url(k+"/")}"><b>{n}</b>{s}</a>' for n,s,k in [(32,'Papers','papers'),(219,'Result entries','results'),(729,'Lean declarations','lean'),(len(wiki),'Wiki articles','wiki')])+'</div>'
home+='<form class="quick" action="'+BASE+'questions/"><input type="search" name="q" aria-label="Search questions" placeholder="Can quadratic tensors exhibit transcendental growth?"><button>Search questions</button></form>'
home+=section('Start with a question',''.join(row('Paper '+q['paper'],q['question'],q['url'],q['summary']) for q in (questions[0],questions[57],questions[-3])))
home+=section('Courses and workshops',row('Volume I','A First Course in Arithmetic Tensor Geometry',GH+'/blob/main/review/ATG-Volume-I-Math.pdf','44 chapters · PDF')+row('Volume II','The Arithmetic of Tensors',GH+'/blob/main/review/ATG-Volume-II-Math.pdf','97 chapters · PDF')+row('Volume III','The Geometry of Mathematical Information',wikiurl('Volume-III-research'),'Working outline and research map')+row('Workshop','Applied arithmetic tensor geometry',wikiurl('Applied-arithmetic-tensor-geometry'),'Number theory and finite experiments'))
page('','What Survives Transformation?',home,'A searchable mathematical library of papers, individual results, formal proofs and examples in arithmetic tensor geometry.')
print('Rendering',len(files),'pages and',len(formula),'distinct formulas',flush=True)
rendered=json.loads(subprocess.check_output(['node',str(HERE/'math.cjs')],input=json.dumps(list(formula)),encoding='utf8'))
fallback=[]
for i,(value,display) in enumerate(formula):
    if not rendered[i]:
        fallback.append(value)
        rendered[i]='<code>'+esc(value)+'</code>'
def inject(m):
    return rendered[int(m[1])]
for path,s in files.items():
    write(path+'index.html',re.sub(r'[ \t]+(?=\n)', '', re.sub(r'ATGFORMULA(\d+)END',inject,s)))
print('Formulas retained as TeX:',len(fallback),fallback[:2])
write('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/1.0">\n'+''.join('<url><loc>'+esc(url(k))+'</loc></url>\n' for k in sorted(files))+'</urlset>\n')
write('robots.txt','User-agent: *\nAllow: /\nSitemap: '+BASE+'sitemap.xml\n')
write('llms.txt','# Arithmetic Tensor Geometry\n\n> '+mission+'\n\n'+scope+'\n\n> Independent research drafts. Verify statements against the pinned source. Lean links can cover only part of an argument.\n\n## Explore\n\n- [Questions]('+url('questions/')+')\n- [Retrieval benchmark]('+url('benchmark/')+')\n'+''.join('- ['+r['name']+']('+r['url']+')\n' for r in resources)+'\n## Research data\n\n'+''.join(f'- [{k}]({BASE}data/{k}.json) — {v}\n' for k,v in datasets.items())+'\n## Papers\n\n'+''.join('- ['+p['title']+']('+p['url']+')\n' for p in papers))

# Keep the later manuscripts separate from the fixed benchmark corpus.
subprocess.run([sys.executable,str(HERE/"applied.py")],check=True)
