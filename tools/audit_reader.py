"""Rebuild the reader index and the question inventory from both editions.
Run from any directory. No network access. Standard library only.
"""
from pathlib import Path
import re,csv
from urllib.parse import unquote
root=Path(__file__).resolve().parents[1]
def rd(p):return p.read_text(encoding='utf8')
def rel(p):return p.relative_to(root).as_posix()
def md(t):return t.replace('|',r'\|')
def clean(t):
    t=re.sub(r'\[([^]]+)\]\([^)]+\)',r'\1',t)
    return re.sub(r'\s+',' ',t).strip('# ')
cue=re.compile(r'\b(?:we (?:will|shall|have not|do not know|cannot yet|leave)|remains? (?:open|to be)|unproved|unknown whether|not yet|left open|outside (?:this|our)|beyond (?:this|our)|no general|do(?:es)? not (?:establish|prove|settle|give a general)|[Nn]o solution printed|[Ii]nvestigation|carry forward|next chapter|later chapter|next volume|open question|conjecture)\b',re.I)
topics={
'Adelic and local comparison':r'adelic|product formula|local cost|local reading|all places|orbit minimum|local minim',
'Angles, orthogonality and squares':r'perpendicular|Pythagor|polarization|parallelogram|right angle|orthogon|two.squares',
'Capacity and balance':r'\bcapacity\b|balanced tensor|Gram (matrix|table)|null cone|semistab',
'Compression, support and error':r'compress|typical (set|word|address)|condition number|coefficient rate|relative squared|integer recovery|prefix',
'Copies, limits and asymptotic cost':r'asymptotic|per copy|Fekete|limiting price|many copies',
'Discriminants and quadratic pencils':r'discriminant|pencil|quadratic formula',
'Entropy and information':r'entropy|information per|squared share|surprise',
'Fourier analysis and the prime dials':r'Fourier|Bohr lift|prime dial|Parseval|Dirichlet polynomial|fourth mean',
'Geometry of numbers':r'Minkowski|covolume|primitive (arrow|point|direction)|fundamental (region|cell)|shortest (vector|arrow)',
'Height, volume and saturation':r'projective height|height of|surviving volume|saturat|exterior power|Plücker|Smith (form|factor|product|step)',
'Graph volume and the hypotenuse':r'graph volume|hypotenuse|order of minor|slanting arrow',
'Hinge, mirror and orientation':r'hinge|leaning frame|reciprocal lattice|reference phase|orientation',
'Integer algorithms':r'Chinese remainder|CRT\b|modular multiplication|moduli|root of unity|roots of unity|digit lift',
'Invariants, drawings and wires':r'invariant polynomial|polynomial invariant|closed drawing|pairing diagram|wire product',
'Matrix multiplication':r'matrix multiplication|seven products|Strassen|Jacobian|bilinear rank',
'Measurements and recovery':r'Vandermonde|interpolation|fifth visitor|amplification|worst error|measurement matrix|reconstruction',
'Multiplicative energy':r'multiplicative energy|equal products|divisor function|divisor count|squared divisor',
'Prime factorization and local fields':r'p-adic|prime ideal|valuation|ramified|finite place|local field|inert prime',
'Rigidity of length':r'quadratic exponent|Jordan.von Neumann|octagon|multiplicative norm|common gain|mixer',
'Spectra and restrictions':r'spectral point|asymptotic spectrum|tensor restriction|degeneration|mean width|cut rank|subrank',
'Transcendence and detection':r'transcenden|algebraic independence|algebraically independent|evaluation table|Liouville|monomial',
'Zeta and analytic continuation':r'zeta|nontrivial zero|functional equation|theta transformation|Poisson summation|critical (line|strip)|Mellin|analytic continuation'}
index=['# Reader index · Volumes I and II','','[Audit](AUDIT.md) · [Notation and glossary](reference.md) · [Question inventory](notes/reader-questions.csv)','','Page numbers are printed folios. The topic lists use explicit word and phrase matches in the body and headings, including workshops. They provide a concordance. A mention alone does not identify a theorem. Each chapter link opens its source.','','## Topics','']
catalog=[];questions=[];hits={t:{} for t in topics}
links=0
for vol,base,start,end in [('I',root,4,815),('II',root/'volume-ii',5,1682)]:
    book=rd(base/'README.md')
    cursor=start
    catalog.extend(['','## Volume '+vol,'','| Chapter or interlude | Pages | Heading of the closing page | Questions and cues |','| --- | --- | --- | ---: |'])
    files=sorted((base/'chapters').glob('*.md'))
    if vol=='I':files.insert(17,base/'study-guide.md')
    for f in files:
        doc=rd(f)
        r='Pages 292–295' if f.name=='study-guide.md' else next(l for l in book.splitlines() if '(chapters/'+f.name+')' in l)
        title, *pages=doc.split('\n## ')
        n=cursor
        if vol=='I':
            a,b=map(int,re.search(r'Pages (\d+)–(\d+)',r).groups())
            assert (a,b)==(n,n+len(pages)-1),f
        else:assert int(r.split('|')[2])==n,f
        before=len(questions)
        line=doc.splitlines().index('## '+pages[0].splitlines()[0])+1
        workshop=False
        for page in pages:
            h=page.splitlines()[0]
            if re.search('workshop|^problems|^exercises',h,re.I):workshop=True
            if re.search('solution|^answers',h,re.I):workshop=False
            for i,l in enumerate(page.splitlines()):
                if not l or l.startswith(('![','|','> ')):continue
                s=clean(l)
                if not s:continue
                if '?' in s or cue.search(s):
                    kind='scope or forward reference' if cue.search(s) else 'workshop' if workshop else 'question'
                    questions.append((vol,f.stem,cursor,h,kind,rel(f),line+i,s))
            for t,pat in topics.items():
                if re.search(pat,clean(page),re.I):
                    hits[t].setdefault((vol,rel(f)),[]).append(cursor)
            line+=page.count('\n')+1
            cursor+=1
        label=clean(title) if title.strip()!='# Interlude' else 'Interlude · '+pages[0].splitlines()[0]
        catalog.append(f'| [{f.stem.split("-")[0]} · {md(label)}]({rel(f)}) | {n}–{cursor-1} | {md(clean(h))} | {len(questions)-before} |')
    assert cursor==end+1
    print(vol,cursor-start,'source pages')
    for f in list(base.glob('*.md'))+list((base/'chapters').glob('*.md')):
        for link in re.findall(r'\]\(([^()\n]+)\)',rd(f)):
            if ':' in link or f.name=='INDEX.md':continue
            dest=f.parent/unquote(link.split('#')[0])
            if dest.name in ('reader-questions.csv','INDEX.md') and not dest.exists():continue
            assert dest.exists(),(f,link)
            links+=1
def compact(xs):
    out=[];i=0
    while i<len(xs):
        j=i
        while j+1<len(xs) and xs[j+1]==xs[j]+1:j+=1
        out.append(str(xs[i])+('–'+str(xs[j]) if j>i else ''));i=j+1
    return ', '.join(out)
for t,vals in hits.items():
    index+=['### '+t,'']
    for v in ['I','II']:
        entries=[f'[{compact(nums)}]({f})' for (vol,f),nums in vals.items() if vol==v]
        if entries:index+=['**'+v+'** · '+' · '.join(entries),'']
(root/'INDEX.md').write_text('\n'.join(index+catalog)+'\n',encoding='utf8',newline='\n')
with (root/'notes/reader-questions.csv').open('w',encoding='utf-8-sig',newline='') as out:
    w=csv.writer(out,lineterminator='\n')
    w.writerow(['Volume','Chapter file','Page','Section','Signal','Source','Line','Passage'])
    w.writerows(questions)
from functools import lru_cache
@lru_cache(None)
def lines(source):return rd(root/source).splitlines()
for _,_,_,_,_,source,line,s in questions:
    assert clean(lines(source)[line-1])==s,(source,line)
for v in ['I','II']:
    print(v,sum(q[0]==v for q in questions),'candidates')
print(links,'local link targets checked')
