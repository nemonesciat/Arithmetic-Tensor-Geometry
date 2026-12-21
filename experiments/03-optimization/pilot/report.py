from analysis import *
def load(name):return data(name+'-summary')
summary={n:load(n) for n in ('iris','wine')}
doc="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Arithmetic and the order of learning</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#faf9f4;color:#152c40;font:17px/1.58 system-ui}main{max-width:960px;padding:5vw 4vw;margin:auto}h1,h2{font:normal 3.6rem/1.04 Georgia;letter-spacing:-.03em;margin:18px 0}h2{font-size:2rem}section{border-top:1px solid #b8c9c8;margin-top:34px;padding-top:20px}p{max-width:76ch}small,strong,a{color:#136b66}small{font:bold .85rem monospace;letter-spacing:.06em}.panel,details{background:white;padding:20px;border:1px solid #ccd6d8;border-radius:9px}button,select{font:inherit;padding:5px;border:1px solid #99aeae;margin:2px;background:white;border-radius:4px}label{display:inline-block;font-size:15px;margin-right:15px}svg{width:100%;display:block;min-width:575px}figure{margin:18px 0 8px;overflow:auto}output{display:block;background:#e4f2ec;padding:12px;font-weight:600}summary{cursor:pointer}code{overflow-wrap:anywhere}table{width:100%;font-size:15px;border-collapse:collapse}td,th{text-align:left;border-bottom:1px solid #dae3e3;padding:6px} @media(max-width:600px){h1{font-size:2.55rem}.panel{padding:10px}}
</style><main><small>ARITHMETIC TENSOR GEOMETRY / EXPERIMENT 01</small>
<h1>Arithmetic and the order of learning</h1>
<p>Each epoch uses exactly the same examples. Only their order changes. A modular walk can reduce the final optimization error when nearby rows have related gradients. Scrambling the row labels largely removes that advantage.</p>
<section><small>01 / MEASURED</small><h2>When does a stride help?</h2>
<p>Each point compares one stride against a fresh random permutation every epoch. The vertical axis is the median of 80 paired training gap ratios on a logarithmic scale. A value of 0.5 means half the excess objective above the exact optimum. Lower is better.</p>
<div class="panel"><label>Dataset <select id="ds"><option value="iris">Iris</option><option value="wine">Wine</option></select></label>
<label>Step size <select id="lr"><option>0.05</option><option>0.2</option></select></label>
<label>Stride <select id="stride"></select></label>
<figure id="plot"></figure><output id="result"></output>
<p id="test"></p></div>
<p>Teal rows are sorted by petal length for Iris and alcohol for Wine. Orange rows are randomly relabeled once. Each modular pass starts at a fresh random offset. All 32 strides coprime to 120 appear. The sweep is exploratory. Overlapping splits from two small datasets cannot establish generalization.</p>
<section><small>02 / EXACT MODEL</small><h2>One step size, opposite outcomes</h2>
<p>Start at x = 0. Visit 89 scalar losses ½(x − cos(2πfj/89))², once each in order j = a + 55k modulo 89. With learning rate 0.1, we average the final excess loss over all starting offsets a. Compare with the exact expectation for a uniformly random permutation.</p>
<table><thead><tr><th>Frequency f</th><th>Folded residue</th><th>Loss / random</th></tr></thead><tbody>"""
for r in data('iris-harmonics'):
 if r['s']=='55':doc+=f"<tr><td>{r['f']}</td><td>{r['residue']}</td><td>{float(r['ratio']):.4f}×</td></tr>"
doc+="""
</tbody></table><p>At frequency 34, the product 55 × 34 is 1 modulo 89. The modular walk follows nearly identical targets in succession. At frequency 1 it jumps across the cycle, allowing opposite errors to cancel.</p>
<details open><summary>Derivation and a limit on the claim</summary>
<p>For odd prime n, 0 &lt; f &lt; n, nonzero stride s and r = 1 − η, the scalar update is x ← rx + η cos(2πfj/n). The global minimizer is zero. After one epoch, averaging over the starting offset gives</p>
<p><code>Eₐ[excess] = η²(1 − rⁿ)² / [4(1 + r² − 2r cos(2πfs/n))].</code></p>
<p>Write the cosine as the real part of a complex exponential. Sum the weighted sequence as a geometric series with phase 2πfs/n. Squaring the real part and averaging over phases contributes ½. Excess loss contributes another ½. All 440 frequency–stride cases agreed with explicit iteration to absolute tolerance 10⁻¹².</p>
<p><b>Why a blind random stride breaks even.</b> Pick a uniformly random offset and a uniformly random nonzero stride. At any two distinct times the two row indices are uniform over ordered distinct pairs, since two points determine a unique affine map over a prime field. Therefore this schedule matches the first and second moments of a uniform permutation. For quadratic losses with a common Hessian, the terminal iterate is a sum of fixed matrix weights times the selected linear coefficients plus a deterministic term. Expected quadratic loss only uses those moments. This holds for one pass with fixed initial state and predetermined learning rates. It need not hold for 120 rows or unequal Hessians.</p></details></section>
<section><small>03 / EXPLORATORY</small><h2>Can we predict a good order?</h2>
<p>After inspecting the results, we scored each stride by the smallest distance of s, 2s or 3s to a multiple of 120. Larger scores keep three low-frequency modes away from zero. Spearman correlations with the median gap ratio across the 32 strides follow. Negative means larger scores tended to help.</p>
<table><tr><th>Data</th><th>Step</th><th>Sorted</th><th>Scrambled</th></tr>"""
for name in summary:
 for eta in [.05,.2]:
  doc+=f'<tr><td>{name.title()}</td><td>{eta}</td>'
  for layout in ['ordered','scrambled']:
   a=[r for r in rows if r['dataset']==name and r['eta']==eta and r['layout']==layout]
   doc+=f'<td>{corr([r["clearance"] for r in a],[r["medianRatio"] for r in a]):.3f}</td>'
  doc+='</tr>'
doc+="""
</table><p>These are descriptive correlations. Test the score on fresh datasets before treating it as a selection rule.</p></section>
<section><small>04 / REVERSAL TEST</small><h2>What the commutator predicts</h2>
<p>Starting at the optimum, compare one epoch to its exact reversal. For gradients gᵢ at that point and Hessians Hᵢ, the leading difference is η² times the sum of Hⱼgᵢ − Hᵢgⱼ over i visited before j. This includes the affine part of each update. The table shows median relative vector error of that prediction over both layouts, 80 splits and three orders (fresh shuffle, strides 1 and 73). A local approximation can fail over 120 finite steps.</p><table><tr><th>Step</th><th>Iris</th><th>Wine</th></tr>"""
for eta in [.0001,.001,.01,.05,.2]:
 doc+=f'<tr><td>{eta}</td>'
 for name in summary:
  err=st.median(float(r['relativeError']) for r in data(name+'-reversal') if float(r['eta'])==eta)
  doc+=f'<td>{err:.2%}</td>'
 doc+='</tr>'
doc+="""
</table></section>
<section><h2>Protocol</h2><p>For each dataset and seed, use 40 randomly chosen examples per class for training and the rest for testing. Standardize features using training statistics, append an intercept and divide by the largest training row norm. Fit a three-output linear model from zero to one-hot labels with mean half squared error plus 0.05 times squared weight norm, including the intercept. Compute the optimum from the normal equations. Use 20 epochs of single-row updates for every schedule. No early stopping. Test loss excludes regularization.</p>
<p>35 schedules × 80 splits × 2 layouts × 2 step sizes × 2 datasets = 22,400 trajectories. Three controls complement the modular walks: fresh reshuffling, alternating a fresh permutation and its reversal, and random rotations of a fixed random permutation. Stride 73 was part of the initial Iris pilot with 1 and 7. Wine and the full sweep were added after that pilot. The best observed stride is not an out-of-sample estimate.</p>
<p>Data from <a href="https://archive.ics.uci.edu/dataset/53/iris">UCI Iris</a> and <a href="https://archive.ics.uci.edu/dataset/109/wine">UCI Wine</a>. Related work on <a href="https://arxiv.org/abs/2205.10733">gradient balancing</a> and <a href="https://proceedings.mlr.press/v306/sweeney26a.html">Lie-bracket prediction</a>. Exploratory computational note. No novelty or neural pretraining claim.</p></section></main>
<script>const data="""+json.dumps(summary)+"""
const el=id=>document.getElementById(id)
const stride=el('stride')
for(const r of data.iris.slice(3,35))stride.add(new Option(r.name.slice(6),r.name))
stride.value='stride73'
function draw(){
const a=data[el('ds').value].filter(r=>r.eta===el('lr').value)
const x=s=>52+652*s/120,y=v=>28+245*(Math.log(32)-Math.log(v))/Math.log(256)
let h='<svg viewBox="0 0 730 327" role="img" aria-label="Median training gap ratios by stride" font-size="13" fill="#152c40"><text x="52" y="16" fill="#096d67">● Sorted</text><text x="160" y="16" fill="#b24c13">◆ Scrambled</text>'
for(const v of [.125,.25,.5,1,2,4,8,16,32])h+='<path stroke="'+(v===1?'#263f50':'#e2e7e6')+'" d="M52 '+y(v)+'h652"/><text x="46" y="'+(y(v)+4)+'" text-anchor="end">'+v+'×</text>'
for(let i=0;i<=120;i+=10)h+='<text x="'+x(i)+'" y="294" text-anchor="middle">'+i+'</text>'
h+='<text x="380" y="319" text-anchor="middle">Stride modulo 120</text>'
let result=[],test=[]
for(const layout of ['ordered','scrambled']){
 const g=a.filter(r=>r.layout===layout),sorted=layout==='ordered',label=sorted?'Sorted':'Scrambled'
 for(const r of g.filter(t=>t.name.startsWith('stride'))){
 const s=+r.name.slice(6),cx=x(s),cy=y(r.medianRatio)
 h+='<g transform="translate('+cx+' '+cy+')"><title>'+label+' · '+s+' · '+Number(r.medianRatio).toFixed(3)+'×</title>'+(sorted?'<circle r="4" fill="#096d67"/>':'<path d="M0 -5L5 0 0 5 -5 0Z" fill="#b24c13"/>')
 if(r.name===stride.value){
 h+='<circle r="8" fill="none" stroke="#132b42" stroke-width="2"/>'
 result.push(label+' '+Number(r.medianRatio).toFixed(3)+'× ('+r.wins+'/80 wins)')
 test.push(label+' '+(100*(r.meanTestLoss/g.find(v=>v.name==='reshuffle').meanTestLoss-1)).toFixed(2)+'%')
 }
 h+='</g>'
 }}
el('plot').innerHTML=h+'</svg>'
el('result').textContent=result.join('   ·   ')
el('test').textContent='Mean held-out loss change versus reshuffling. '+test.join('   ·   ')
}
for(const id of ['ds','lr','stride'])el(id).onchange=draw
draw()</script>"""
pathlib.Path('report.html').write_text(doc,encoding='utf8')
