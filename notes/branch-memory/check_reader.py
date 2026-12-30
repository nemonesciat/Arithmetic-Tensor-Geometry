"""Cross-check the hybrid reader on all ordered tree shapes with 2..7 leaves."""
from pathlib import Path
import subprocess,json,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'identity-memory'))
from trees import forms
from memory import encode
from test_memory import evaluate
requests=[];expected=[]
for n in range(2,8):
    for signs,ends in forms(1,n):
        d,p=encode(ends)
        names=[str(i) for i in range(1,n+1)]
        for edits in [[],[1],list(range(1,n,2))]:
            requests.append(json.dumps(dict(record=dict(leaves=names,signs=''.join('+-'[i] for i in d),
                hints=list(p.values())),plus=edits)))
            expected.append(dict(endpoints=list(ends),terms=[list(t) for t in zip(evaluate(ends,edits),names)]))
cli=Path(__file__).with_name('reader.mjs')
r=subprocess.run(['node',str(cli),sys.argv[1]],input='\n'.join(requests),text=True,stdout=subprocess.PIPE,check=True)
assert [json.loads(l) for l in r.stdout.splitlines()]==expected
print(len(expected),'record checks')
