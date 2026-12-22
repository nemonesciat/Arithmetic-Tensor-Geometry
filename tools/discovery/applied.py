"""Refresh the applied supplement without changing the frozen retrieval benchmark."""
from pathlib import Path
from html import escape as e
import json, re, hashlib, runpy

root = Path(__file__).resolve().parents[2]
out = root/'docs'
base = json.loads((out/'data/manifest.json').read_text('utf8'))['site']
repo = 'https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/'
home = base+'applied/'
data = base+'data/applied.json'
records = []
papers = [
 ('XXXIII','order','Arithmetic spectra and the geometry of learning order',
  ['Ordered expansion of a quadratic update','Divisor decomposition of the schedule'],
  {1:'Schedule',2:'Schedule'}),
 ('XXXIV','resolution','Arithmetic resolution and the geometry of predictability',
  ['A change of frame reverses the better order','A uniform bound on residual memory'],
  {1:'Orientation',2:'Residual'}),
 ('XXXV','realizations','The arithmetic dynamics of representation',[
  'Every finite transition table inside a contraction','Quadratic and gradient realizations',
  'Precision and rational centers','One versus two positive definite phases',
  'Binary differences detect rationality','Global capture without extra cycles',
  'Uniform local computation on an unbounded tape','Rank bounds the recurrent state count',
  'Limits of observing block frequencies','Computing the recurrent spectrum',
  'Small rank-one operators','A longest rank-one cycle with controlled margin',
  'Programming by rational frames at a fixed origin','How many bits must a frame encode?',
  'Seven states on one rank-two cycle',
  'Compiling a NAND circuit by rational orientation',
  'Capacity of closed and refreshed observations',
  'Universal local computation with a persistent noise margin',
  'Equal frame budgets and PSPACE-complete versus constant prediction',
  'Spatial dimension and permutation latency on a mesh',
  'Refreshing stored bits under a local fault budget'],{1:'RoundedDynamics',5:'RoundedDynamics',6:'Entire',11:'RankOneOrder',12:'RankOneOrder',13:'RankOneOrder',14:'FrameBudget',15:'FrameBudget',16:'WireFrame',17:'WireFrame',18:'WireFrame',20:'MeshRadix',21:'MeshRadix'}),
 ('XXXVI','radix','Radix, orthogonal frames and the loss of arithmetic memory',
  ['Which orthogonal frames can change a periodic graph?',
   'Switching between reliable computation and erasure on a line',
   'How a spatial cut limits arithmetic exchange',
   'Five axes, two precisions and a tick saved',
   'Exactly when one extra tick suffices on a path',
   'When finite radix frames approximate every orientation',
   'Which costs disappear when two circuits have the same response?'],
  {1:'MeshRadix',2:'MeshRadix',3:'Exchange',4:'Exchange',5:'Exchange',7:'Exchange'}),
 ('XXXVII','prediction','What must two predictors agree on? Minimal states and the cost of updating them',
  ['Which geometry must accurate predictors share?',
   'Which parity questions fit a record that must update?',
   'How cyclic shifts erase the advantage of a partial coordinate record',
   'When readable information forces update errors'],
  {i:'Predictive' for i in range(1,5)}),
 ('XXXVIII','transport','Hidden modes on metric graphs and readout bounds for rigid profiles',
  ['Separated modes on a product with a metric graph',
   'Which paths allow an earlier hidden mode?',
   'Minimum length for a hidden mode after cuts',
   'How many probes read a trapped pattern?',
   'Which assumption sets the size of a trapped mode?',
   'How long does a detuned wave survive?',
   'When does parity replace primes?',
   'Can a field bind itself without a wall?',
   'How much vibration does a reading leave?',
   'Can overlaps reveal the underlying graph?',
   'What is the inertia of a moving internal current?',
   'How much energy protects a moving bit?',
   'Can momentum remove the protection of a record?',
   'Does carrying more shapes increase inertia?',
   'When does an internal frequency determine mass?',
   'Readout bounds for a library of rigid profiles'],
  {i:'Transport' for i in (1,2,3,4,5,8,9,11,12,13,16)}),
 ('XXXIX','inertia','Traveling transitions and metric recovery in a nonlinear field model',
  ['A localized transition with positive rest energy',
   'What does it cost to compress the angular response?',
   'When does motion release a width constraint?',
   'Can inertial measurements reconstruct an internal metric?',
   'How many digits does a geometric probe need?',
   'Does a finite radius protect a moving record?',
   'Can a system select its own scale?',
   'How much energy is needed to form a pair?',
   'Can an observer recover both metric and interaction?'],
  {i:'Inertia' for i in (1,2,3,4,6,7,8,9)}),
 ('XL','support','Coding costs for oscillator registers with fixed or writable supports',
  ['How much does a fixed frame cost?', 'What does moving everything together miss?',
   'What is the least cost of a readable record?', 'Why do binary and golden ratios appear?',
   'How many states can a calibrated internal reader distinguish?', 'What changes if a whole record can disappear?', 'What if every register must survive?'],
  {i:'SupportCost' for i in (1,3,4,6,7)}),
 ('XLI','scale','Radius optimization for cyclic phase codes under prescribed tension',
  ['When does a record select a preferred radius?', 'Which phase labels can the reader recover?',
   'How many modes are worth installing?', 'What does a second persistent copy cost?',
   'How would an equilibrium compactness ceiling change capacity?'],
  {i:'CarrierScale' for i in (1,3,4,5)}),
 ('XLII','geometry','Can persistence select a geometry?',
  ['Which network best preserves every comparison after damage?', 'When do whole records force a cycle?',
   'Can local exchanges reach the optimum?', 'How can the surviving network read itself?',
   'Why can one exact reader need exponentially high degree?', 'Can reliable updates reveal a hidden quotient space?'],
  {1:'PersistentGeometry',3:'PersistentGeometry',5:'PersistentGeometry',6:'Persistence'}),
 ('XLIII','calibration','Calibrating edge precisions from alternate paths',
  ['Do simultaneous precision updates converge?', 'Which missing links can the observers rebuild?',
   'Does rounding down stop the iteration?', 'Does calibration commute with changing resolution?',
   'How much precision buys a given resolution?', 'How many bits must observers send to recalibrate a cycle?'],
  {i:'ObserverCalibration' for i in (1,4,5,6)})]
paths = set()
def save(path, text):
    path.parent.mkdir(exist_ok=True,parents=True)
    path.write_text(text,encoding='utf8',newline='\n')

def page(path,title,body):
    url = base+path
    paths.add(url)
    schema = json.dumps({'@context':'https://schema.org','@type':'WebPage','name':title,'url':url})
    save(out/path/'index.html',f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} · ATG</title><link rel="canonical" href="{url}">
<script type="application/ld+json">{schema}</script>
<style>body{{margin:auto;padding:4vw;max-width:850px;background:#faf9f4;color:#172f43;font:17px/1.55 system-ui}}h1,h2{{font:normal 2.5rem/1.12 Georgia}}h2{{font-size:1.55rem;margin-top:2em}}a{{color:#00665e;text-underline-offset:3px}}li{{margin:10px 0}}input,pre{{box-sizing:border-box;padding:1rem;width:100%;background:white;border:1px solid #bccdc9;font-size:1rem}}pre{{white-space:pre-wrap;overflow-wrap:anywhere}}small{{letter-spacing:.06em}}</style></head>
<body><nav><a href="{base}">ATG</a> / <a href="{home}">Applied theorems</a> / <a href="{data}">JSON</a></nav>
<main><h1>{e(title)}</h1>{body}</main><hr>Independent review drafts · Mathematics and selected formalizations by OpenAI Codex · Research direction and curation by Ben Krueger</body></html>
''')

index = '''<p>Search 85 statements across Papers XXXIII–XLIII. These drafts extend the original 32-paper benchmark. Each entry includes the source statement and links to the argument in context.</p>
<label for="query">Filter by paper, title or statement</label><input id="query" type="search" placeholder="Try rank, rounding or XXXIV"><p id="count" aria-live="polite"></p>'''
for num,slug,title,names,lean in papers:
    stem = 'notes/visibility/paper-'+num.lower()+'-'+slug
    pdf_path = 'manuscripts/'+num.lower()+'.pdf'
    pdf = base+pdf_path
    (out/'manuscripts').mkdir(exist_ok=True)
    (out/pdf_path).write_bytes((root/(stem+'.pdf')).read_bytes())
    source = (root/(stem+'.tex')).read_text('utf8')
    statements = re.findall(r'\\begin\{theorem\}(.*?)\\end\{theorem\}',source,re.S)
    assert len(names) == len(statements)
    index += f'<section><h2>{num} · {e(title)}</h2><a href="{pdf}">Read paper PDF</a><ol>'
    for i,(name,statement) in enumerate(zip(names,statements),1):
        path = f'applied/{num.lower()}-{i}/'
        key = f'{num} · Theorem {i}'
        module = lean.get(i)
        link = repo+'lean/ATG/'+module+'.lean' if module else None
        scope = 'Written proof. No formal coverage claimed here.'
        if link:
            assert (root/('lean/ATG/'+module+'.lean')).is_file()
            scope = 'Related Lean results only. Check the hypotheses in the module.'
            if num=='XXXIII':
                scope = 'Related ranking and regret results only. The expansion and decomposition are written proofs.'
            if num=='XXXV' and i==14:
                scope = 'Lean proves the exact counting lower bound. The covering bound and compiler are written proofs.'
            if num=='XXXV' and i==15:
                scope = 'Lean checks the seven integer transitions. The rank and upper bound are written proofs.'
            if num=='XXXV' and i==16:
                scope = 'Lean checks the scaled reflection norm and read exchange, NAND predicate, cancellation and signed threshold. The compiler is a written proof.'
            if num=='XXXV' and i==17:
                scope = 'Lean checks counting from injective encodings. The region bound and interface reduction are written proofs.'
            if num=='XXXV' and i==18:
                scope = 'Lean checks the scalar margin inequality. The tape simulation is a written proof.'
            if num=='XXXV' and i==20:
                scope = 'Lean checks transcript counting given injectivity. Mesh routing and dimension bounds are written proofs.'
            if num=='XXXV' and i==21 or num=='XXXVI' and i==2:
                scope = 'Lean checks the scalar repair inequality. The network realization and fault analysis are written proofs.'
            if num=='XXXVI' and i==1:
                scope = 'Lean checks dyadic three-coordinate divisibility. General heights and the dynamical criterion are written proofs.'
            if num=='XXXVI' and i>=3:
                scope = {3:'Lean checks counting given an injective transcript. The network reduction is a written proof.',
                         4:'Lean checks the scaled norm, odd overlap and pulse bounds. Optimality and routing are written proofs.',
                         5:'Lean rules out every causal encoder for five decimal inputs with six base-nine ticks and a one-tick deadline. Reduction from the physical path and the general routing construction remain written.',
                         7:'Lean checks the rounding counterexample. The categorical argument is a written proof.'}[i]
            if num=='XXXVII':
                scope = {1:'Lean checks response separation and a scalar gap lemma. The quotient and profile metric argument are written proofs.',
                         2:'Lean checks the translation collision equivalence. The subspace optimization is a written proof.',
                         3:'Lean checks the conditional hidden flip argument. The transitivity and counting steps are written proofs.',
                         4:'Lean sums the costs of disjoint matched pairs and bounds the orbit bias under explicit matching, score and reindexing hypotheses. Constructing the matching and deriving the entropy bound remain written.'}[i]
            if num=='XXXVIII':
                scope = {1:'Lean checks integer port cancellation. The spectral and dispersion arguments are written proofs.',
                         2:'Lean checks sharp deletion arithmetic and selected parity implications. The full gcd argument is written.',
                         3:'Lean checks the comparison of two candidate costs and deletion arithmetic. The prime lower bound and attaining constructions are written proofs.',
                         4:'Lean checks the balancing identity over integers. The real dimension and adaptive lower bounds are written proofs.',
                         5:'Lean checks the cleared square identity on integers. Positive real optimization and physical assumptions remain in the manuscript.',
                         8:'Lean checks the gap identity, crossing contradiction and leakage inequality over rationals under local hypotheses. Stability and dynamics are written proofs.',
                         9:'Lean checks the projection inequality and half-turn energy over rationals. Scheduling and decoding are written proofs.',
                         11:'Lean checks scalar boost identities. Field solutions and energy infima are written proofs.',
                         12:'Lean checks cubic splitting, the half-charge contradiction and barrier constants. Path lifting is a written proof.',
                         13:'Lean checks the simplex decomposition and threshold polynomial bound. The continuum minimax theorem is a written proof.',
                         16:'Lean checks scalar dilation, trace-bound arithmetic and equality steps. The spectral proof and attaining code are written.'}[i]
            if num=='XXXIX':
                scope = 'Lean checks ' + {1:'square completion and a conditional mass shell identity',2:'the scalar dual cancellation',3:'the moving square identity',4:'paired probe subtraction',6:'the contact identity and a conditional radius inequality',7:'the fixed-scale obstruction',8:'the pair threshold rearrangement',9:'metric recovery and gauge algebra'}[i] + ' over rationals. The continuum proof remains written.'
            if num=='XL':
                scope = 'Lean checks ' + {1:'the odd-level sum and filling identity',3:'scalar tail and cost inequalities',4:'rank comparison and quadratic identities',6:'the scalar erasure rearrangement',7:'the joint survival threshold only'}[i] + '. The spectral and asymptotic arguments remain written proofs.'
            if num=='XLI':
                scope = 'Lean checks ' + {1:'the rational radial gap, balance and dilation inequalities',3:'the finite group averaging lemma for simultaneous shifts',4:'the polynomial cross terms',5:'the rational equilibrium identity'}[i] + '. The coding, physical assumptions and asymptotic bounds remain written arguments.'
            if num=='XLII' and i==6:
                scope = 'Claude (Opus 5.6) supplied the uniform finite-group theorem and Lean proof of its worst-state variant. The spectral-gap, compact-group and decoding extensions by Codex are written proofs.'
            if num=='XLII' and i!=6:
                scope = 'Lean checks ' + {1:'the scalar star value and the gain from a hub adjustment',3:'the averaging drop and scalar balance identities',5:'the injectivity and bounds of the recursive decoder at a fixed spectral parameter'}[i] + '. Network and spectral arguments remain written proofs.'
            if num=='XLIII':
                scope = 'Lean checks ' + {1:'the scalar marginal identity and the mixing estimate for a stochastic row',4:'cycle sum preservation and the exact contrast recurrence',5:'related arc algebra only',6:'the residual under repeated sample reuse'}[i] + '. The network, resolution and communication bounds are written proofs.'
        records.append(dict(id=f'{num}-{i}',url=base+path,paper=num,title=title,heading=name,
          statement_tex=statement.strip(),source=repo+stem+'.tex',pdf=pdf,
          source_sha256_lf=hashlib.sha256(source.encode()).hexdigest(),related_lean=link,scope=scope))
        index += f'<li data-text="{e(num+" "+name+" "+statement.strip())}"><a href="{base}{path}">{e(name)}</a></li>'
        body = f'''<small>{key}</small><p>{e(title)} · <a href="{pdf}">Paper {num} PDF</a> · <a href="{repo}{stem}.tex">Source</a></p>
<h2>Statement in the manuscript’s TeX notation</h2><pre>{e(statement.strip())}</pre>
<p>Definitions and standing assumptions are in the linked manuscript.</p><h2>Proof coverage</h2><p>{scope}</p>'''
        if link:
            body += f'<a href="{link}">ATG.{module}</a>'
        if num=='XXXV' and 16<=i<=19:
            body += f'<h2>Reproduce the examples</h2><p><a href="{repo}experiments/04-realizations/wire_frame.py">NAND compiler</a> · <a href="{repo}experiments/04-realizations/local_margin.py">Rule 110 checks</a> · <a href="https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Circuits-in-a-frame">Research guide</a></p>'
        if num=='XXXV' and i>=20 or (num=='XXXVI' and i<=2):
            body += f'<h2>Reproduce the examples</h2><p><a href="{repo}experiments/04-realizations/mesh.py">Routing and fault tests</a> · <a href="{repo}experiments/04-realizations/radix.py">Exact radix witnesses</a> · <a href="https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Space-faults-and-radix">Research guide</a></p>'
        if (num,i) in [('XXXVI',5),('XXXVII',4)]:
            body += f'<p><a href="{repo}lean/ATG/ReviewBounds.lean">Review lemmas in Lean</a> · <a href="{repo}lean/ATG/Protocols.lean">Protocol proofs</a></p>'
        if num=='XXXVI' and i==1:
            body += (root/'tools/discovery/radix.html').read_text('utf8')
        if num=='XXXVI' and i>=3:
            body += f'<p><a href="{repo}experiments/04-realizations/exchange.py">Exact experiment</a> · <a href="https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Arithmetic-links-and-spatial-cuts">Research guide</a> · <a href="https://github.com/nemonesciat/TensorScript/blob/main/examples/realization.thm">TensorScript frame calculation</a></p>'
            if i in (4,5):
                body += (root/'tools/discovery/exchange.html').read_text('utf8')
        if num=='XXXVII':
            body += f'<h2>Replication</h2><a href="{repo}experiments/05-prediction/predict.py">Python</a> · <a href="{repo}experiments/05-prediction/results.json">Raw results</a> · <a href="https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Minimum-predictive-geometry">Research guide</a> · <a href="https://github.com/nemonesciat/TensorScript/blob/main/examples/realization.thm">TensorScript</a>'
            if i==4:
                trials=json.loads((root/'experiments/05-prediction/results.json').read_text('utf8'))['trials']
                series={w:row['by_seed'] for w,row in trials.items()}
                body += (root/'tools/discovery/prediction.html').read_text('utf8').replace('__SWEEP__',json.dumps(series))
        if num=='XXXVIII' and i==16:
            body += f'<p><a href="{repo}experiments/06-transport/readout.py">Verify the readout code</a></p>'
        if num=='XXXIX' and i==9:
            body += f'<p><a href="{repo}experiments/07-inertia/joint.py">Compare two indistinguishable geometries</a></p>'
        if num=='XXXVIII':
            body += f'<h2>Replication</h2><a href="{repo}experiments/06-transport/transport.py">Exact search</a> · <a href="{repo}experiments/06-transport/results.json">Minima</a> · <a href="https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Internal-transport-and-effective-mass">Research guide</a> · <a href="https://github.com/nemonesciat/TensorScript/blob/main/examples/realization.thm">TensorScript</a>'
            if i==3:
                body += (root/'tools/discovery/transport.html').read_text('utf8')
        if num=='XXXIX':
            body += f'<h2>Replication</h2><a href="{repo}experiments/07-inertia/inertia.py">Python checks</a> · <a href="{repo}experiments/07-inertia/results.json">Results</a> · <a href="https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/The-geometry-of-persistence-and-the-cost-of-motion">Research guide</a>'
        if num=='XL':
            body += f'<p><a href="{repo}experiments/08-support/support.py">Exact checks</a> · <a href="{repo}experiments/08-support/results.json">Counts</a> · <a href="https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/The-inertia-of-information">Research wiki</a></p>'
        if num=='XLI':
            body += f'<p><a href="{repo}experiments/09-scale/scale.py">Exact search</a> · <a href="{repo}experiments/09-scale/results.json">Finite designs</a> · <a href="https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Paper-XLI-Can-a-persistent-record-select-its-own-size">Research wiki</a></p>'
        if num=='XLII':
            records[-1]['contributions']='Claude (Opus 5.6) supplied the uniform finite-group theorem, its worst-state Lean variant and a companion erasure argument. Codex developed the network results and extensions. Ben Krueger directed the research.'
            body += '<p>'+records[-1]['contributions']+'</p>'
            body += f'<p><a href="{repo}experiments/10-geometry/geometry.py">Exact enumeration</a> · <a href="{repo}experiments/10-geometry/results.json">Failure counts</a> · <a href="https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Paper-XLII-Can-persistence-select-a-geometry">Research wiki</a></p>'
        if num=='XLIII':
            body += f'<p><a href="{repo}experiments/11-calibration/calibration.py">Exact checks</a> · <a href="{repo}experiments/11-calibration/results.json">Results</a> · <a href="https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Paper-XLIII-Calibrating-edge-precisions-from-alternate-paths">Research wiki</a></p>'
        page(path,key+' · '+name,body)
    index += '</ol></section>'
page('applied/','Arithmetic, learning and finite dynamics',index+'''<script>
const q=document.querySelector('#query')
q.oninput=()=>{let count=0;for(const s of document.querySelectorAll('section')){
for(const l of s.querySelectorAll('li')){l.hidden=!l.dataset.text.toLowerCase().includes(q.value.trim().toLowerCase());if(!l.hidden)count++}
s.hidden=!s.querySelector('li:not([hidden])')}
document.querySelector('#count').textContent=count+' matching statements'}</script>''')
save(out/'data/applied.json',json.dumps(records,indent=2,ensure_ascii=False)+'\n')
for d in ('','papers','results','data','optimization','explore'):
    p=out/d/'index.html'
    s=p.read_text('utf8')
    if d=='optimization':
        paths.add(base+'optimization/')
        if 'rel="canonical"' not in s:
            s=s.replace('<title>',f'<link rel="canonical" href="{base}optimization/"><script type="application/ld+json">{{"@context":"https://schema.org","@type":"WebPage","name":"Learning order"}}</script><title>',1)
    s=re.sub(r'Applied papers XXXIII–(?:XXXVI{0,3}|XXXIX|XLI{0,3}) · \d+ theorem statements', f'Applied papers XXXIII–XLIII · {len(records)} theorem statements',s)
    if home not in s:
        s=re.sub(r'<main[^>]*>',lambda m:m[0]+f'<p><a href="{home}">Applied papers XXXIII–XLIII · {len(records)} theorem statements and proof links</a></p>',s,count=1)
    assert home in s
    save(p,s)
p=out/'sitemap.xml'
s=p.read_text('utf8')
save(p,s.replace('</urlset>',''.join(f'<url><loc>{u}</loc></url>\n' for u in sorted(paths) if u not in s)+'</urlset>'))
p=out/'llms.txt'
s=p.read_text('utf8')
s=re.sub(r'Papers XXXIII–(?:XXXVI{0,3}|XXXIX|XLI{0,3})\]', 'Papers XXXIII–XLIII]', s)
save(p,s)
if home not in s:
    save(p,s+f'\n## Applied supplement\n\n- [Papers XXXIII–XLIII]({home})\n- [Theorem statements and proof scope]({data})\n')

runpy.run_path(str(Path(__file__).with_name('contextualize.py')))
runpy.run_path(str(Path(__file__).with_name('synthesis.py')))

runpy.run_path(str(Path(__file__).with_name('proof_links.py')))
