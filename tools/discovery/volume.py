"""Render Volume III in reading order. Run after library.py or on the current catalogue."""
from pathlib import Path
from html import escape
from collections import Counter
import hashlib, json, re, sys
from xml.sax.saxutils import escape as xml

B = Path(__file__).resolve().parents[2]
D = B/'docs'
W = Path(sys.argv[1]).resolve()
V = B/'notes/visibility'
def read(p): return p.read_text('utf8')
def save(p,text):
    p.parent.mkdir(parents=True, exist_ok=True)
    if not p.exists() or read(p)!=text:
        p.write_bytes(text.encode())
def dump(x): return json.dumps(x,ensure_ascii=False,indent=2)+'\n'
db=json.loads(read(D/'data/library.json'))
manifest=json.loads(read(D/'data/manifest.json'))
P=db['papers']
base=manifest['site']
gh=manifest['repository'].rstrip('/')
site=base+'research/volume-iii/'
slug='Volume-III-reading-map'
wiki=gh+'/wiki/'+slug
data=base+'data/volume-iii.json'
outline=gh+'/tree/main/volume-iii'
src=gh+'/blob/main/notes/visibility/'
books=[
('Generation','What does a short rule produce?',[
('The economy of transformation','III','XLVIII','Give two inputs the same label. Compare paying for two independent choices with paying for one shared choice. Which count survives when the wiring changes?'),
('Tensors as generative objects','VIII IX','','Project a multiplication table, erase the labels and try to recover the law from products of increasing length.'),
('Arithmetic emergence','I II','','Iterate a quadratic map. Record the smallest coefficient valuation at each depth. Which features of the critical curve justify an extrapolation?'),
('The origin of complexity','X XVIII XIX','XXXV','Move a parameter from a rule into its starting lattice. Compare the preparation cost and the choice of arithmetic representation.')]),
('Evolution','What survives the next operation?',[
('Tensor dynamics','XI XII','XXXIII','Feed the outputs back into the inputs. Try interchanging two operations. Which comparisons of the original maps still predict the next step?'),
('Changing tensors and fractal memory','XIII XIV XV','LI','Keep a copy of each unsent correction. Replay the same gradients over two routes and compare what the weights remember.'),
('The arithmetic of memory','XVI XVII','XXXIV','Round a small correction once, then round the running remainder at every step. Find the first point where the histories diverge.'),
('Renormalization and changes of scale','IV','XXXVIII XXXIX XL XLI','Merge the outcomes of a spin experiment. Compare the cost of reading a single bit with the cost of maintaining the system that carries it.')]),
('Observation','Which experiments can a system perform on itself?',[
('The geometry of measurement','V XX','XXXVI XLIX','Compare nine and twelve views. Then ask whether two different edge assignments can agree on the first two spectral moments.'),
('The geometry of learning','VI VII XXI','XXXVII XLV L','Give the observer a choice of questions and then impose deadlines. Separate the number of queries from the work of answering them and the number of bits sent.'),
('The price of consistency','XXIV XXV','XLII XLIII','Make two descriptions agree now. Apply the next update through both descriptions and measure what it costs to keep them compatible.'),
('Internal observers','XXII XXIII XXVI XXVII XXVIII XXIX XXX XXXI XXXII','XLIV XLVI XLVII LII','Return to the two universes. Which experiments distinguish them? Which complete histories can be reconstructed from local observations?')])]
parts=[]
for book,question,rows in books:
    for title,core,app,task in rows:
        parts.append(dict(part=len(parts)+1,book=book,title=title,question=task,core=core.split(),extensions=app.split()))
ids=[i for part in parts for i in part['core']+part['extensions']]
assert len(parts)==12 and Counter(ids)==Counter(P.keys())
title='Volume III · The geometry of mathematical information'
desc='Can the inhabitants of a mathematical world discover its laws using only the experiments their world permits?'
guide=dict(schema='atg.volume-iii.v1',title=title,question=desc,site=site,wiki=wiki,
    status='Research and teaching plan. Manuscripts are review drafts.',
    catalogue=base+'data/library.json',parts=parts,
    workshop=['L-4','LI-3','LI-4','L-6'])
assert all(i in db['results'] for i in guide['workshop'])
save(D/'data/volume-iii.json',dump(guide))
manifest['volume_iii']=dict(url=data,guide=site,parts=len(parts),papers=len(ids),
    sha256=hashlib.sha256((D/'data/volume-iii.json').read_bytes()).hexdigest())
save(D/'data/manifest.json',dump(manifest))
body=[]
md=['# '+title]
def link(u,l):return '<a href="'+escape(u)+'">'+escape(l)+'</a>'
def group(pairs):
    body.append('<p>'+' · '.join(link(*x) for x in pairs)+'</p>')
    md.append(' · '.join('['+l+']('+u+')' for u,l in pairs))
def para(text,lead=False):
    body.append(('<p class="lead">' if lead else '<p>')+escape(text)+'</p>')
    md.append('**'+text+'**' if lead else text)
def head(i,text,tag=2):
    body.append(f'<h{tag} id="{i}">'+escape(text)+f'</h{tag}>')
    md.append('#'*tag+' '+text)
body.append('<div class="kicker">Working outline · Three books · Twelve parts</div><h1>'+title+'</h1>')
para(desc,True)
para('Begin with two worlds whose instruments give the same reading. Learn how a tensor generates a record, how feedback changes that record and how an observer can test what remains. The closing experiment asks whether a system can afford to correct its own errors.')
group([(outline,'Book outline'),(base+'library/','Search all papers'),(data,'Reading order · JSON'),(gh+'/wiki/Volume-III-research-programme','Review priorities')])
body.append('<div class="quick">'+ ' · '.join(link('#book'+str(i),r[0]) for i,r in enumerate(books,1))+' · '+link('#lab','Feedback workshop')+' · '+link('#open','Next experiments')+' · '+link('#bsd','Strong BSD')+'</div>')
para('The core readings follow the original sequence. The extensions place later work beside the question it helps to answer. Each paper has one primary place on this map. The workshop revisits papers across parts. Follow a title for its PDF, assumptions and proof coverage.')
for j,(book,question,_) in enumerate(books,1):
    head('book'+str(j),str(j)+' · '+book)
    para(question,True)
    for p in parts:
        if p['book']!=book:continue
        head('part'+str(p['part']),str(p['part'])+' · '+p['title'],3)
        para(p['question'])
        for key,label in [('core','Core'),('extensions','Extension')]:
            if not p[key]:continue
            body.append('<ul class="papers">')
            entries=[]
            for i in p[key]:
                a=P[i]
                body.append('<li><span>'+label+' · '+i+'</span>'+link(a['url'],a['title'])+'</li>')
                entries.append('- '+label+' · '+i+' · ['+a['title']+']('+a['url']+')')
            body.append('</ul>')
            md.append('\n'.join(entries))
head('lab','Workshop · Can memory pay for a slower route?')
para('1. Set a deadline. A star has a known center and four leaves with four-bit labels. Request one more low bit of every difference each round. The number of unknown leaves falls through 4, 2, 1, 1 as full labels arrive for free. The standalone costs are 4, 4, 3, 4 bits. Meeting every deadline costs 4 + 2 + 1 + 1 = 8 bits. Identify the answers that cannot wait.')
group([(db['results']['L-4']['url'],'Paper L · Sharp deadline bound'),(src+'paradox_check.py','Check the finite games')])
para('2. Allow a delay. Send four corrections of one quarter through a link that carries integers. Round to the nearest integer with ties to even. Rounding each correction alone sends four zeros. Adding the previous unsent remainder before rounding sends 0, 0, 1, 0. The remainders are one quarter, one half, minus one quarter and zero. The final sum is correct. Three intermediate sums are wrong.')
para('Now round the stored remainder to the same integer grid after each step. The state returns to zero every time. Where did the missing unit go? A record can repair a limited channel only if the record itself preserves the distinctions needed to make the repair.')
group([(db['results']['LI-3']['url'],'Paper LI · Residual accounting'),(db['results']['LI-4']['url'],'Which packets fit?'),(db['modules']['ATG.FeedbackPrice']['url'],'Lean steps')])
para('3. Reverse the prices. In a small digit classifier the sender pays twice as much to update one half of the hidden units. Swap the cheap and expensive halves. Compare the two price assignments on the same starting weights and minibatches.')
columns=['Paired change, percentage points','Magnitude ranking','With residual memory']
rows=[['Left share of nonzero corrections','75.65','38.46'],['Left share of absolute input weights','53.54','1.06'],['Same weight measure on replayed gradients','45.44','0.22'],['Accuracy gap, cheap half alone minus dear half alone','26.44','0.64']]
body.append('<div style="overflow-x:auto"><table><thead><tr>'+''.join('<th>'+x+'</th>' for x in columns)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+x+'</td>' for x in row)+'</tr>' for row in rows)+'</tbody></table></div>')
md.append('\n'.join('| '+' | '.join(r)+' |' for r in [columns,['---','---:','---:']]+rows))
para('The first three rows subtract right-cheap from left-cheap. The last row averages the within-run accuracy gap over both assignments. The replay fixes the gradient stream. The bank removal test measures predictions without retraining. The different questions need different controls.')
para('Evidence boundary. These exploratory measurements use twelve paired seeds on one dataset with a fixed 64–32–10 network. Feedback traffic remained uneven while the imbalance in predictive ability nearly disappeared. The sender retained a local record without paying for its storage. No general law of architectural emergence follows.')
group([(gh+'/wiki/Memory-and-the-price-of-feedback','Workshop notes'),(P['LI']['wiki'],'Pilot and trial tables'),(src+'feedback_protocol.md','Protocol'),(src+'feedback_routing.py','Replay'),(src+'feedback_ablation.py','Bank removal')])
head('open','Next experiments')
para('First, put a budget on the remainder. Keep the gradient stream and channel fixed. Compare no memory, full precision and finite formats. Count metadata and report storage in bits separately from bit-hops sent. Measure the final discrepancy and the largest missed intermediate correction before retraining.')
para('Then vary retention time and route prices separately. Compare a fixed mask, a mask that can change at a charge, and unrestricted routing. Repeat on another dataset and test whether either bank can still perform the task alone.')
para('Finally return to foundations. A different question arises when local tests always pass. Can one choose a globally consistent assignment? In Paper L the mixed dyadic lifting problem on arbitrary graphs is equivalent over ZF to choice for pairs. The rooted tree calculation needs no simultaneous choice. This distinction is separate from the cost of a finite code.')
group([(db['results']['L-6']['url'],'Mixed dyadic lifting'),(P['XLVI']['url'],'Local records and global histories'),(src+'volume-iii-research.md','Editorial notes'),(base+'research/','Earlier synthesis · I–XLIII')])
head('bsd','Synthetic arithmetic cohomology and strong BSD')
para('Both 3t² and 17t² vanish to order two. What measurement distinguishes their scales? The 25 December 2026 OpenAI manuscripts give a leading coefficient formula for abelian varieties over number fields. Follow the comparison from local point classes to global volumes, then test when two equal Selmer counts certify rational spanning.')
para('External reading guide. The formalization is reported by OpenAI. We have not replayed it locally.')
group([(gh+'/wiki/Synthetic-arithmetic-cohomology','Worked examples'),(gh+'/blob/main/notes/applied-atg/synthetic-arithmetic-cohomology.md','Research note'),('https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/docs/387.md','External Lean scope')])
head('scope','How to read the evidence')
para('This is a guide to review drafts, not a completed volume. A linked Lean declaration may establish one step. The manuscript states the scope and assumptions. The trial tables describe finite measurements. The proposed experiments above are open work.')
group([(base+'library/reuse/','Check a formal result'),(gh+'/wiki/Four-proof-reviews','Review notes')])
doc='\n\n'.join(md)+'\n'
save(W/(slug+'.md'),doc)
save(B/'volume-iii/Research-map.md',doc)
header=read(D/'index.html').split('<header>',1)[1].split('</header>',1)[0]
schema=json.dumps({'@context':'https://schema.org','@type':'CollectionPage','name':title,'url':site,'description':desc})
styles="""h3{font:1.6rem var(--serif);margin:2rem 0 .5rem}.papers{list-style:none;margin:.65rem 0;padding:0}.papers li{display:grid;grid-template-columns:minmax(10rem,19%) 1fr;gap:.8rem;border-top:1px solid var(--rule);padding:.6rem 0}.papers span{font-size:.85rem;color:var(--muted)}.papers a{font:1.17rem/1.45 var(--serif)}table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}th,td{padding:.7rem;text-align:right;border-bottom:1px solid var(--rule)}th:first-child,td:first-child{text-align:left}h2,h3{scroll-margin-top:1rem}@media(max-width:560px){.papers li{grid-template-columns:1fr;gap:.15rem}th,td{padding:.4rem;font-size:.84rem}}"""
html=f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{site}"><link rel="stylesheet" href="{base}style.css">
<link rel="alternate" type="application/json" href="{data}">
<script type="application/ld+json">{schema}</script><style>{styles}</style></head>
<body><a class="skip" href="#main">Skip navigation</a><header>{header}</header>
<main id="main">"""+'\n'.join(body)+f'</main><footer>{link(wiki,"Read on the wiki")} · {link(gh,"Repository")}</footer></body></html>\n'
save(D/'research/volume-iii/index.html',html)
for path in ['','research','library','wiki','optimization','data','library/l','library/li']+['wiki/'+p.parent.name for p in (D/'wiki').glob('*Volume-III*/index.html')]:
    p=D/path/'index.html'
    if not p.exists():continue
    s=re.sub('<!-- volume3 -->.*?<!-- /volume3 -->','',read(p),flags=re.S)
    new='<!-- volume3 --><p class="meta">'+link(site,'Volume III · 12 parts and '+str(len(P))+' papers')+' · '+link(site+'#lab','Feedback workshop')+' · '+link(site+'#open','Open experiments')+'</p><!-- /volume3 -->'
    point='<!-- /reuse -->'
    if point in s:s=s.replace(point,point+new,1)
    else:s=re.sub(r'<main\b[^>]*>',lambda m:m[0]+new,s,count=1)
    if path=='research':s=s.replace('43 review drafts ·','Earlier synthesis · 43 review drafts ·').replace('Earlier synthesis · Earlier synthesis ·','Earlier synthesis ·')
    if path=='':s=s.replace('Research guide · Papers I–XLIII','Earlier synthesis · Papers I–XLIII')
    save(p,s)
f=D/'llms.txt'
s=re.sub('<!-- volume3 -->.*?<!-- /volume3 -->\\n\\n','',read(f),flags=re.S)
point='<!-- /library -->\n\n'
save(f,s.replace(point,point+f'<!-- volume3 -->\n[Volume III reading map]({site}) · [Parts and paper IDs]({data}). Join core and extensions to papers in library.json.\n<!-- /volume3 -->\n\n',1))
save(D/'sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('  <url><loc>'+xml(base+p.relative_to(D).as_posix()[:-10])+'</loc></url>\n' for p in sorted(D.rglob('index.html')) )+'</urlset>\n')
print('Volume III:',len(ids),'unique papers in',len(parts),'parts')
