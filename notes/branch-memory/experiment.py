"""Frozen delayed-edit panel. The answer stays in the scorer."""
import sys,json,random
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'identity-memory'))
from memory import encode,recover
from cpu.collect import wrap

arms=('flat','repeat','bit','flipped','reordered','literal')
# Two both-sensitive, one sensitive only at gap 1, one only at gap 2; also negate each tuple.
seeds=((2,3,5,7),(6,1,4,8),(2,3,7,5),(5,7,2,9))
trees=((3,3,4),(4,4,4))
def evaltree(x,h,g):
    a,b,c,d=x
    def op(i,u,v):return u+v if i==g else u-v
    return op(1,a,op(2,b,op(3,c,d))) if h else op(3,op(1,a,op(2,b,c)),d)
def render(x,h,g,arm):
    if arm=='literal':
        a,b,c,d=[f'({v:+d})' for v in x]
        p,q,r=['+' if i==g else '-' for i in (1,2,3)]
        return f'{a} {p} ({b} {q} ({c} {r} {d}))' if h else f'(({a} {p} ({b} {q} {c})) {r} {d})'
    depth,stored=encode(trees[h])
    assert depth==(0,1,0,1) and stored=={2:3+h}
    # The base signs and identical leaves survive. Only the one-bit channel differs.
    if arm in ('flat','repeat'):stored={2:3}
    if arm=='flipped':stored={2:7-stored[2]}
    signs=recover(depth,stored,[g])
    terms=[s*v for s,v in zip(signs,x)]
    if arm=='reordered':terms.reverse()
    return ' '.join(f'{v:+d}' for v in terms)
def panel():
    rows=[]
    for j,t in enumerate(seeds):
        for m in (1,-1):
            x=[v*m for v in t]
            for h in (0,1):
                for g in (1,2,3):
                    v=evaltree(x,h,g)
                    assert v!=0
                    for arm in arms:
                        expr=render(x,h,g,arm)
                        rows.append(dict(j=j,m=m,h=h,g=g,arm=arm,expr=expr))
    assert sum(evaltree(t,0,g)*evaltree(t,1,g)<0 for t in seeds for g in (1,2,3))==6
    random.Random(109).shuffle(rows)
    return rows
def prompt(expr,pad=0):
    return wrap('Sign of '+expr+' ? Answer + or -.'+' .' * pad).replace(' Reply A or B.','')
def run(out):
    from cpu import isolated
    out.mkdir(exist_ok=True)
    isolated.out=out
    rows=panel()
    path=out/'run.jsonl'
    done=[json.loads(l) for l in path.read_text().splitlines()] if path.exists() else []
    with isolated.local(False) as req, path.open('a') as fp:
        def tok(t):return req('tokenize',dict(content=t,add_special=False))['tokens']
        assert all(len(tok(c))==1 for c in '+-')
        ids=[tok(c)[0] for c in '+-']
        sizes={r['expr']:len(tok(prompt(r['expr']))) for r in rows}
        cap=37
        print('sizes',set(sizes.values()),'cap',cap,flush=True)
        assert all(len(tok(prompt(e,cap-n)))==cap for e,n in sizes.items())
        for i,r in enumerate(rows):
            r['pad']=cap-sizes[r['expr']]
            if i<len(done):
                assert all(done[i][k]==v for k,v in r.items()) and done[i]['n']==cap
                continue
            res=req('completion',dict(prompt=prompt(r['expr'],r['pad']),n_predict=1,
                temperature=1.,seed=109,samplers=['temperature'],logit_bias=[[a,60] for a in ids],
                n_probs=2,post_sampling_probs=True,cache_prompt=False))
            probs={z['id']:z['prob'] for z in res['completion_probabilities'][0]['top_probs']}
            assert set(probs)==set(ids) and abs(sum(probs.values())-1)<1e-4
            r.update(p=probs[ids[0]],n=res['tokens_evaluated'])
            assert r['n']==cap
            print(json.dumps(r),file=fp,flush=True)
            if i%36==0:print(i,flush=True)
if __name__=='__main__':run(Path(sys.argv[1]))
