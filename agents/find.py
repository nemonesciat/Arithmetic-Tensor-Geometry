"""Local, bounded-output research retrieval. Requires only Python 3.10+."""
import argparse, json, math, re, subprocess, sys
from pathlib import Path

BASE=Path(__file__).resolve().parent
ROOT=BASE.parent
INDEX=BASE/'papers.jsonl'
LIB=ROOT/'docs/data/library.json'
WORDS=re.compile(r'[^\W_]+',re.U)
STOP=set('a an are as can do does for from how in is it of on or the to what which with and we'.split())

def terms(text):
    return set(WORDS.findall(text.casefold()))-STOP

def roman(i):
    s=''
    for v,c in [(100,'C'),(90,'XC'),(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')]:
        q,i=divmod(i,v)
        s+=c*q
    return s

def clean(x):
    x=re.sub(r'\\(?:color|textcolor)\{[^}]+\}','',x)
    return ' '.join(re.sub(r'\\(?:LARGE|bfseries|par|section\*|textbf)|[{}]','',x.replace('\\\\',' ')).strip('#= ').split())

def library():
    return json.loads(LIB.read_text(encoding='utf8'))

TOPICS={
    'CXII':'concealment parity degree mass adaptive prefix recovery',
    'CXI':'minimum differential order reconstruction sparse deletion collision hidden relationships Hessian amazedsaint partitions',
    'CX':'Fourier Walsh spectral price curve differential geometry',
    'LXXI':'prime local global determinant restriction index Hall obstruction',
}

def build():
    files=set(subprocess.check_output(['git','ls-files'],cwd=ROOT,text=True,encoding='utf8').splitlines())
    (BASE/'lean.txt').write_bytes(''.join(f+'\n' for f in sorted(files) if f.startswith('lean/ATG/') and f.endswith('.lean')).encode())
    old=library()['papers']
    cards=[]
    for f in sorted(files):
        m=re.fullmatch(r'notes/[^/]+/paper-([ivxlcdm]+)(-b)?(?:-[\w-]+)?\.(tex|typ|md)',f)
        if not m:continue
        key=(m[1]+(m[2] or '')).upper()
        lines=(ROOT/f).read_text(encoding='utf8').splitlines()
        title=old.get(key,{}).get('title')
        if not title:
            title=clean(next(l for l in lines if re.match(r'^(= |# |\\section\*|\{\\LARGE)',l)))
        num=next((j+1 for j,l in enumerate(lines) if j<55 and ('Abstract' in l or 'begin{abstract}' in l)),None)
        if not num:
            num=next((j+1 for j,l in enumerate(lines) if re.match('[A-Z][a-z]',l) and len(l)>65),1)
        c=dict(id=key,title=title,source=f,start=num)
        if key in TOPICS:c['topics']=TOPICS[key]
        if key in old:c['snapshot_results']=old[key]['results']
        for name,rel in [('pdf',str(Path(f).with_suffix('.pdf').as_posix())),('guide',str(Path(f).with_name('README.md').as_posix()))]:
            if rel in files:c[name]=rel
        cards.append(c)
    def order(c):
        a=c['id'].split('-')[0]
        return (next(i for i in range(1,500) if roman(i)==a),c['id'])
    cards.sort(key=order)
    assert len({c['id'] for c in cards})==len(cards)
    INDEX.write_bytes(''.join(json.dumps(c,ensure_ascii=False)+'\n' for c in cards).encode())
    print('Indexed',len(cards),'manuscripts')

def get_cards():
    return [json.loads(l) for l in INDEX.read_text(encoding='utf8').splitlines()]

def snippet(c):
    a=(ROOT/c['source']).read_text(encoding='utf8').splitlines()
    return '\n'.join(a[c['start']-1:c['start']+8])[:1050]

def search(query,cards):
    q=terms(query)
    docs=[]
    for c in cards:
        title=terms(c['title']+' '+c.get('topics',''))
        abstract=terms(snippet(c))
        body=terms((ROOT/c['source']).read_text(encoding='utf8'))
        docs.append((c,title,abstract,body))
    weights={w:math.log((len(docs)+1)/(1+sum(w in t|a|b for _,t,a,b in docs)))+.1 for w in q}
    def score(doc):
        c,t,a,b=doc
        return sum(weights[w]*(5*(w in t)+3*(w in a)+(w in b)) for w in sorted(q))
    return [d[0] for d in sorted(docs,key=score,reverse=True) if score(d)>0]

def run(a):
    if a.build:
        build()
        return
    cards=get_cards()
    if a.check:
        keys={c['id'] for c in cards}
        missing=[roman(i) for i in range(1,113) if roman(i) not in keys]
        assert set(missing)<={'LXXVII'},missing
        for c in cards:
            assert snippet(c).strip()
            for k in ('source','guide','pdf'):
                if k in c:assert (ROOT/c[k]).is_file()
        for q,k in [('concealment parity degree','CXII'),('minimum differential order of reconstruction','CXI'),('local global determinant restriction','LXXI'),('deletion sparse interactions','CXI'),('spectral price curve','CX'),('tensor generator','CII'),('transcendental coefficient growth','I'),('joint conjugacy','LXXVI')]:
            assert k in [c['id'] for c in search(q,cards)[:3]],q
        print(len(cards),'indexed sources. Untracked slot',missing,'; 8 retrieval smoke tests passed.')
        return
    if not a.query:raise SystemExit('Give an ID or search words. See --help.')
    if a.record:
        db=library()
        for key in ('results','declarations'):
            if a.query in db[key]:
                return dict(snapshot=db['lean_revision'],record=db[key][a.query])
        raise SystemExit('No exact result or declaration ID in the historical snapshot.')
    if a.lean:
        rows=[]
        for path in (BASE/'lean.txt').read_text(encoding='utf8').splitlines():
            p=ROOT/path
            for n,l in enumerate(p.read_text(encoding='utf8').splitlines(),1):
                if re.search(r'\b(theorem|lemma|def|abbrev|structure|inductive)\s',l) and a.query.casefold() in (p.stem+' '+l).casefold():
                    rows.append(dict(source=p.relative_to(ROOT).as_posix(),line=n,header=l[:190]))
                    if len(rows)>=a.limit:return rows
        return rows
    k=a.query.upper()
    if k.isdigit():k=roman(int(k)) if 0<int(k)<500 else 'unknown'
    for c in cards:
        if c['id']==k:
            if a.outline:
                headings=[]
                for n,line in enumerate((ROOT/c['source']).read_text(encoding='utf8').splitlines(),1):
                    if re.match(r'^(?:\\(?:head|(?:sub)*section|begin\{(?:theorem|lemma|proposition)\})|[=#]{1,4} )',line):
                        headings.append([n,line[:140]])
                return dict(source=c['source'],sections=headings[:a.limit])
            return dict(c,source_excerpt=snippet(c))
    if k in ('LXXVII','77'):return dict(id=k,status='No tracked primary manuscript in this snapshot.')
    return [dict(id=c['id'],title=c['title'],source=c['source'],start=c['start']) for c in search(a.query,cards)[:a.limit]]

if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf8')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('query',nargs='?',help='quoted search terms or a paper ID')
    p.add_argument('--limit',type=int,choices=range(1,21),default=4)
    flags=p.add_mutually_exclusive_group()
    for k,h in [('outline','first matching section headers by paper ID'),('build','regenerate cards from tracked source paths in a clean checkout'),('check','test links and known queries'),('record','exact historical theorem or declaration ID'),('lean','substring of current Lean filename or declaration header')]:
        flags.add_argument('--'+k,action='store_true',help=h)
    r=run(p.parse_args())
    if r is not None:print(json.dumps(r,ensure_ascii=False,indent=2))
