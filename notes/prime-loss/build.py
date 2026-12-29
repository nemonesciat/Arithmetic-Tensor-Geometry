"""Build scoped completion tasks. Run with python -I build.py [--check]."""
from pathlib import Path
import hashlib, json, re, subprocess, sys

here = Path(__file__).resolve().parent
root = here.parents[1]
lean = root / 'lean'
out = here / 'dataset'
out.mkdir(exist_ok=True)
toolchain = (lean / 'lean-toolchain').read_text().strip()
check = '--check' in sys.argv
families = [
    ('XCII','LocalShadows','train', ['reportBound','interference','recover','squareRecover']),
    ('XCIII','ExchangeSpectrum','dev', ['classify','cutCriterion']),
    ('XCIV','PrimeLoss','test', ['liftEmbedding','reportIff','bezoutPair','meetTest','pureProbe']),
]
def emit(name, records):
    path = out / (name+'.jsonl')
    data = ''.join(json.dumps(r, ensure_ascii=False)+'\n' for r in records)
    if check:
        if path.read_text(encoding='utf8') != data:
            raise ValueError('stale dataset: '+name)
    else:
        path.write_text(data, encoding='utf8', newline='\n')

for paper,module,split,names in families:
    path = lean/'ATG'/(module+'.lean')
    text = path.read_text(encoding='utf8')
    if re.search(r'\b(sorry|admit|axiom|unsafe|native_decide)\b',text):
        raise ValueError(path)
    rows = []
    for name in names:
        start = text.index('\ntheorem '+name+' ')+1
        cut = text.index(':= by',start)+5
        end = text.index('\n\n',cut)
        pre,proof = text[:cut],text[cut:end]
        if not proof.strip() or pre+proof != text[:end]:
            raise ValueError(name)
        if module == 'PrimeLoss':
            pre = text[:text.index('/--')] + text[start:cut]
        if name == 'cutCriterion':
            pre = text[:text.index('theorem classify')] + text[text.index('def Cut'):cut]
        row = dict(id='ATG.'+module+'.'+name, paper=paper, split=split,
                   source=path.relative_to(root).as_posix(), line=text.count('\n',0,start)+1,
                   sha256_lf=hashlib.sha256(text.encode()).hexdigest(), toolchain=toolchain,
                   scope='Lean declaration only', license='MIT (see LICENSE-CODE)',
                   statement=text[start:cut-5].strip(), prefix=pre, completion=proof,
                   suffix='\n#print axioms '+name+'\nend ATG.'+module+'\n')
        rows.append(row)
    emit(split,rows)
    # Independent tasks. Never concatenate reference completions into evaluation prompts.
    emit(split+'-prompts',[dict(id=r['id'],prefix=r['prefix']) for r in rows])
    print(module,split,len(rows))
    if '--replay' in sys.argv and '--skip-'+split not in sys.argv:
        import tempfile
        for r in rows:
            with tempfile.TemporaryDirectory(dir=lean) as d:
                f=Path(d)/'Task.lean'
                f.write_text(r['prefix']+r['completion']+r['suffix'], encoding='utf8')
                p=subprocess.run(['lean',str(f)],cwd=lean,capture_output=True,
                                 encoding='utf8',timeout=360)
                log=p.stdout+p.stderr
                if p.returncode or 'sorryAx' in log or r['id'] not in log:
                    raise RuntimeError(log)
                print(log.strip())
