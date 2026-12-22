"""Build a 43-paper reading route without modifying the original benchmark."""
from pathlib import Path
from html import escape as esc
import json,re
root=Path(__file__).resolve().parents[2]
out=root/'docs'
def read(name):
    return json.loads((out/'data'/f'{name}.json').read_text('utf8'))
def save(path,s):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(s.rstrip()+'\n','utf8',newline='\n')

base=read('manifest')['site']
url=base+'research/'
repo='https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/'
raw=repo+'blob/main/'
original=read('theorems')
supp=read('applied')
results={r['id']:r for r in original+supp}
papers={p['id']:(p['title'],p['pdf']) for p in read('papers')}
for r in supp:
    papers[r['paper']]=(r['title'],r['pdf'])
def review_status(i):
    earlier = {'I':'31 and 33','II':'33','III':'33','IV':'34','V':'35','VI':'35'}
    if i in earlier:
        evidence = 'Earlier draft feedback in project issues '+earlier[i]+'.'
    elif i in ('XL','XLI'):
        evidence = 'Claude reports reading an earlier draft in full and testing selected claims.'
    elif i in ('XX','XXIV','XXXV','XXXVI','XXXVII','XXXVIII'):
        evidence = 'Claude reports selected checks on an earlier draft.'
    else:
        evidence = 'No claim of a full second reading in this guide.'
    if i in ('VI','XXIV','XXXVI','XXXVII'):
        evidence += ' ' + {'VI': 'For the nine-coordinate residue model, Lean proves the exact nine-question optimum at caps one and two and the upper bound 8H − 7 for every H ≥ 2. It derives the matching lower bound from a two-question family certificate. Constructing that certificate for the actual probes at higher caps remains open in Lean.', 'XXIV': 'Lean proves the minimum common clock alphabet is twice the least prime factor of n for every n ≥ 2, including the reduction from both readers and the attaining code.', 'XXXVI': 'Lean rules out every causal encoder for five decimal inputs with six base-nine ticks and a one-tick deadline. Reduction from the physical path and the general routing construction remain written.', 'XXXVII': 'Lean sums the costs of disjoint matched pairs and bounds the orbit bias under explicit matching, score and reindexing hypotheses. Constructing the matching and deriving the entropy bound remain written.'}[i]
    return 'Review draft. '+evidence+' Independent specialist review pending.'

routes=[
('Generation','Which complexity comes from the rule?',
 'III VIII IX I II X XVIII XIX',
 'A three-variable quadratic with integer coefficients can generate a Liouville number from the divisibility of its iterates. To test a claim of emergence, first list what was supplied in the rule, seed and readout. The construction gives specific limits. Whether an integer seed in a regular integral quadratic can generate an algebraic irrational rate remains a separate question.',
 ['i-theorem-1','xvii-theorem-5']),
('Evolution','What survives when outputs become inputs?',
 'XI XII XIII XIV XV XVI XVII IV',
 'Paper XI keeps the static tensor orbit fixed while changing the feedback. The number of distinguishable growth rates can then follow four different laws. Paper XVII gives a conditional restriction on one possible rate. A lower bound on the memory it would need does not produce an example.',
 ['xi-theorem-1','xvi-theorem-1']),
('Observation','Which measurements identify a law?',
 'V XX VI VII XXI XXII XXIII XXIV XXV XXVI XXVII XXVIII XXIX XXX XXXI XXXII',
 'The value of adaptivity depends on the question. At cap three a binary biquadratic divisibility profile needs 17 adaptive probes or 36 fixed ones. For exact recovery of an unrestricted real linear map from partial views, adapting the views gives no worst-case saving. A separate obstacle arises when different laws agree on every allowed experiment.',
 ['vi-theorem-4','xx-theorem-3','xxiii-theorem-1','xxxii-theorem-2']),
('Applications','What does it cost to keep a useful record?',
 'XXXIII XXXIV XXXV XXXVI XXXVII XXXVIII XXXIX XL XLI XLII XLIII',
 'Rounding can change the preferred training order or turn a contraction into a finite machine. Communication adds deadlines. A record also has to survive the next transformation if the original input is no longer available. This last requirement connects the consistency problem of Paper XXIV to the predictive experiment in XXXVII. In XXXVIII, count what can oscillate inside a network while both exits remain silent. A separate field-driven lattice binds a pair without walls and permits two readings that cancel residual vibration. Moving pulses distinguish inertia from the energy barrier against a change of internal record. In XXXIX, a massive transition coexists with massless vacuum waves. Angular probes recover an internal metric that translation alone cannot see. XL charges the support of a readable record. Relative motion defeats a common translation test, while charging every occupied mode gives a sharp logarithmic law. If every register must survive and protection has a price, even the order of the optimal cost changes. XLI asks which length a phase record selects when its support has tension. Optimal mode count tracks excitation count. The unit of length still comes from the energy law. A second bank that retains a copy doubles the leading energy in this model. XLII starts with sites and no distance. Recovering every difference after damage selects a complete network with divisible precision and a cycle at the minimum whole-record budget. A reader that cannot adapt to damage may need exponentially high polynomial degree. Claude (Opus 5.6) contributed the finite uniform-move subgroup result and a Lean proof for worst-state errors. The extension asks when an observer can decode its position in a quotient space. XLIII asks whether the precision of every link can be calibrated from all the others. The rule converges under explicit assumptions. Copying the measured values around a cycle can amplify errors.',
 ['XXXIV-1','XXXV-1','XXXVI-5','xxiv-theorem-1','XXXVII-4','XXXVIII-3','XXXVIII-8','XXXVIII-9','XXXVIII-13','XXXVIII-16','XXXIX-4','XXXIX-6','XXXIX-9','XL-2','XL-3','XL-4','XL-7','XLI-2','XLI-3','XLI-4','XLII-1','XLII-2','XLII-5','XLII-6','XLIII-1','XLIII-5','XLIII-6'])]
questions=[
('Indispensable concepts','Can we identify what every minimum set of generators has in common? On the sign cube, compare the bases (a, b) and (a, ab). They recover the same answers but use different primitive features.'),
('Size and computation','Hold the bit budget fixed. Compare linear and multiplicative readers on the same questions and count operations as well as stored labels. Two signs generate three orthogonal parity features, yet linear readout of all three needs three coordinates.'),
('Compression over time','Replace uniform masks with one random bit flip per tick. Measure how the prediction error and the probability of a wrong record change with the number of ticks. The uniform-action proof does not settle the local case.'),
('When geometry is forced','Test whether fixing a cost for both the encoder and decoder rules out shears. Use unequal singular values as a diagnostic, and compare with a free inverse in the decoder.'),
('Independent discovery','Train predictors on disjoint observations and test their agreement on withheld interventions. Shared response classes would support a task-relative claim. Stronger claims about intelligence or inevitable mathematical discovery need additional evidence.')]
example='Three fair independent bits arrive. You may keep one bit, then someone asks for a uniformly chosen coordinate. Store the majority and answer with it. You succeed in 18 of 24 cases. But 100 and 010 both have majority zero. Flipping the first bit sends them to 000 and 110, with opposite majorities. The old majority and the instruction cannot determine the new majority.'
conclusion='When every flip and cyclic shift must update the stored label exactly, even two bits cannot beat chance on individual coordinates. One bit still tracks total parity perfectly. The question and the permitted changes jointly determine what a small memory can preserve.'
pilot='All 4,140 partitions of the eight states were checked. In a separate pilot, 40 linear predictors retained every answer under compensated rotation before rounding. Keeping only signs changed the best recoverable score across rotations for 19 of 20 width-three networks and 5 of 20 width-six networks. Width and storage changed together. This tests a finite example, not convergence of large models.'
priority='For XLIII, compare the simultaneous calibration bounds with spanning tree marginal algorithms. For XLII, test the hub certificate and the tree spectrum lower bound against prior network design results. For XLI, check simultaneous coverage after mode outages against known Cayley diameter bounds. For XL, test the uniform state count when the ranks and the number of registers both vary. I would ask reviewers to examine the paired-mask bound in XXXVII and the one-extra-tick criterion in XXXVI first. Both have short finite examples and proofs with clear assumptions. Paper I remains the priority for a deeper arithmetic review. The minimum response quotient itself has classical precedents in causal states and predictive state representations. For XXXVIII, review the prime cost under distinct lengths and compare with established quantum graph multiplicity formulas. For XXXVIII theorem 16, compare the readout optimum to energy-constrained discrimination. For XXXIX theorem 9, check what a calibration adds. Priority for the newer bounds remains open.'
total=len(results)
intro=f'{len(papers)} review drafts · {len(original)} original catalogue entries · {len(supp)} applied statements'
coverage=f'Of {total} entries, {sum(bool(r["lean"]) for r in original)} original records point to Lean declarations and {sum(bool(r["related_lean"]) for r in supp)} applied statements point to related Lean modules. These links cover selected steps. The count includes lemmas, propositions and proposals. It cannot be read as a count of fully formalized theorems.'
title='What can a system afford to remember?'
links=[('Calibrating a network',base+'applied/xliii-1/'),('Geometry after damage',base+'applied/xlii-1/'),('Scale selection',base+'applied/xli-3/'),('Oscillator coding costs',base+'applied/xl-3/'),('Traveling transitions',base+'applied/xxxix-1/'),('Hidden graph modes',base+'applied/xxxviii-3/'),('Rotation experiment',base+'applied/xxxvii-4/'),('Five-tick exchange',base+'applied/xxxvi-5/'),('Exact checks and training data',repo+'tree/main/experiments/05-prediction/'),('Lean scope',raw+'lean/ATG/Predictive.lean'),('Research wiki',repo+'wiki/Minimum-predictive-geometry'),('Causal states','https://arxiv.org/abs/cond-mat/9907176'),('Predictive representations','https://proceedings.neurips.cc/paper_files/paper/2001/hash/1e4d36177d71bbb3558e43af9577d70e-Abstract.html')]
records=[]
seen=[]
for book,question,ids,text,featured in routes:
    section=dict(topic=book,question=question,summary=text,papers=[],featured=[dict(id=i,url=results[i]['url'],description=results[i]['description']) for i in featured])
    for i in ids.split():
        seen.append(i)
        parts=[r for r in results.values() if r['paper']==i]
        assert parts
        section['papers'].append(dict(id=i,review_status=review_status(i),title=papers[i][0],pdf=papers[i][1],results=[dict(id=r['id'],url=r['url']) for r in parts]))
    records.append(section)
assert sorted(seen)==sorted(papers) and total==len(original)+len(supp)
save(out/'data/research.json',json.dumps(dict(title=title,status=intro,scope=coverage,sections=records,open_questions=questions),ensure_ascii=False,indent=2))
md=['# '+title,intro,'[All papers and result links]('+url+') · [Machine-readable guide]('+base+'data/research.json)',coverage,'## One bit, two jobs',example,conclusion,pilot,' · '.join(f'[{s}]({u})' for s,u in links)]
def link(s,u):
    return f'<a href="{esc(u)}">{esc(s)}</a>'
h=[f'<nav>{link("ATG",base)} / {link("Original results",base+"results/")} / {link("Applied results",base+"applied/")} / {link("JSON",base+"data/research.json")}</nav><main><small>{intro}</small><h1>{title}</h1>',
'<p class="lead">A good answer today can be a poor memory for tomorrow. Which distinctions must survive the next operation?</p>',
'<nav>'+' · '.join(link(r['topic'],'#'+r['topic'].lower()) for r in records)+' · '+link('Open questions','#open')+'</nav>',
'<section><h2>One bit, two jobs</h2><p>'+example+'</p><p class="call">'+conclusion+'</p><p>'+pilot+'</p><p>'+' · '.join(link(*pair) for pair in links)+'</p></section>']
h.append('<p>'+link('Four proof reviews and literature comparisons',repo+'wiki/Four-proof-reviews')+' · '+link('Lean checks',raw+'lean/ATG/ReviewBounds.lean')+'</p>')
h.append('<p>'+link('Review questions and programme','https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Volume-III-research-programme')+' · '+link('Scope of the collaborator checks',repo+'wiki/Third-party-assessment-21-December-2026')+'</p>')
for r in records:
    head=r['topic']+' · '+r['question']
    md+=['## '+head,r['summary']]
    h+=[f'<section id="{r["topic"].lower()}"><small>{r["topic"]}</small><h2>{r["question"]}</h2><p>{r["summary"]}</p>']
    for f in r['featured']:
        t=results[f['id']]
        label=t['paper']+' · '+(t.get('label') or 'Theorem '+t['id'].split('-')[-1])
        md.append(f'[{label}]({f["url"]}) — '+f['description'])
        h.append('<p>'+link(label,f['url'])+' · '+link('Paper PDF',papers[t['paper']][1])+' — '+esc(f['description'])+'</p>')
    h.append(f'<details><summary>Browse {len(r["papers"])} papers and their results</summary>')
    for p in r['papers']:
        md.append('**'+p['id']+'** · '+p['review_status'])
        h.append('<h3>'+link(p['id']+' · '+p['title'],p['pdf'])+'</h3><p>'+esc(p['review_status'])+'</p><ul>')
        for f in p['results']:
            t=results[f['id']]
            h.append('<li>'+link(t.get('heading') or t.get('summary') or t['id'],f['url'])+' · '+link('Paper '+p['id']+' PDF',p['pdf'])+'</li>')
        h.append('</ul>')
    h.append('</details></section>')
md+=['## What needs review',priority,'## Five questions for the next experiments']
h+=['<section id="open"><h2>What needs review</h2><p>'+priority+'</p><p>'+coverage+'</p><h2>Five questions for the next experiments</h2>']
for name,q in questions:
    md+=['**'+name+'** — '+q]
    h.append('<p><b>'+name+'</b> — '+q+'</p>')
credit='OpenAI Codex developed the mathematical arguments, code and selected formalizations under Ben Krueger’s research direction and curation. See individual credits for additional contributions and review.'
md.append(credit)
h.append('</section></main><footer>'+credit+' '+link('Original paper credits',base+'review/')+'</footer>')
save(root/'notes/visibility/research-synthesis.md','\n\n'.join(md))
css="""body{margin:auto;padding:4vw;max-width:800px;background:#faf9f4;color:#16342f;font:17px/1.6 system-ui}a{color:#075f57;text-underline-offset:3px}h1,h2,.lead{font:normal clamp(2.2rem,6vw,4rem)/1.1 Georgia}h2{font-size:2rem;margin:.5em 0}.lead{font-size:1.45rem;line-height:1.4}section,nav,footer{margin:2rem 0;padding:1.4rem 0;border-top:1px solid #b4c7bc}.call,details{background:#eaf1ed;padding:1rem;border-left:4px solid #08564a}summary{cursor:pointer;font-weight:bold}small,footer{font-size:.9rem}li{margin:.5rem 0}"""
schema=json.dumps({'@context':'https://schema.org','@type':'CollectionPage','url':url,'name':title})
save(out/'research/index.html',f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · ATG</title><link rel="canonical" href="{url}"><meta name="description" content="A guide to tensor iteration, arithmetic memory and observation with experiments, proof coverage and open questions.">
<script type="application/ld+json">{schema}</script><style>{css}</style></head><body>'''+'\n'.join(h)+'</body></html>')
for d in ('','papers','results','data','lean','applied','explore'):
    p=out/d/'index.html'
    s=re.sub('<!-- synthesis -->.*?<!-- /synthesis -->','',p.read_text('utf8'),flags=re.S)
    banner='<!-- synthesis --><p>'+link(f'Research guide · All {len(papers)} drafts, {total} entries and five open questions',url)+'</p><!-- /synthesis -->'
    if not d:
        picks = [('Adaptive divisibility tests','vi-theorem-4'),('Maintaining a shared bit','xxiv-theorem-2'),('One extra tick on a path','XXXVI-5'),('Prediction and update errors','XXXVII-4')]
        banner=banner.replace('<!-- /synthesis -->','<section><h2>Four results for review</h2><p>'+' · '.join(link(label,results[key]['url']) for label,key in picks)+'</p><p>The catalogue includes lemmas and consequences. Independent specialist review is pending. '+link('Programme and review questions','https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Volume-III-research-programme')+'</p></section><!-- /synthesis -->')
    s=re.sub('<main[^>]*>',lambda m:m[0]+banner,s,count=1)
    assert banner in s
    save(p,s)
p=out/'sitemap.xml'
s=p.read_text('utf8')
if url not in s:
    save(p,s.replace('</urlset>',f'<url><loc>{url}</loc></url>\n</urlset>'))
p=out/'llms.txt'
s=p.read_text('utf8')
if url not in s:
    save(p,s+'\n## Research guide\n\n- [All papers by theme]('+url+')\n- [Paper and result map]('+base+'data/research.json)')
