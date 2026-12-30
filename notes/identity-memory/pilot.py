"""Frozen Qwen pilot. Pass the interoception harness directory and an empty output directory."""
import itertools,random,json,sys
from pathlib import Path
def panel():
    rng=random.Random(108)
    pool=list(itertools.combinations(range(1,10),3))
    rng.shuffle(pool)
    rows=[]
    for family in ['order','group','control']:
        count=0
        for a,b,c in pool:
            if a+b==c: continue
            if family=='order':
                if c<a+b: continue
                pair=[(a,b,c,0),(c,b,a,0)]
            elif family=='group':
                pair=[(b,a,c,0),(b,a,c,1)]
            else:
                if a+b<c: continue
                pair=[(a,c,b,0),(c,a,b,1)]
            for member,(x,y,z,r) in enumerate(pair):
                value=x-(y-z) if r else (x-y)-z
                for flip in [0,1]:
                    for arm in ['bag','repeat','list','tree','signed']:
                        # All arms render a runnable representative. No sign test in renderer.
                        u,v,w=sorted([x,y,z]) if arm in ('bag','repeat') else (x,y,z)
                        if arm=='signed': expr=f'{u} - {v} {"+" if r else "-"} {w}'
                        elif arm=='tree' and r: expr=f'{u} - ({v} - {w})'
                        else: expr=f'({u} - {v}) - {w}'
                        menu=['negative','positive'][::(-1)**flip]
                        question=f'Is the value of {expr} positive or negative? A={menu[0]}, B={menu[1]}.'
                        rows.append(dict(family=family,pair=count,member=member,flip=flip,arm=arm,
                                         question=question,y=int((value>0)^flip),source=[x,y,z,r]))
            count+=1
            if count==6: break
        assert count==6
    rng.shuffle(rows)
    return rows

def score(rows):
    for arm in ['bag','repeat','list','tree','signed']:
        for f in ['order','group','control','all']:
            def pick(a):
                return {(r['family'],r['pair'],r['member'],r['flip']):int((r['p']>.5)==r['y'])
                        for r in rows if r['arm']==a and f in ('all',r['family'])}
            b=pick('list'); v=pick(arm)
            assert len(v)==(72 if f=='all' else 24)
            print(arm,f,sum(v.values()),'gain/loss/kept/miss vs list',
                  *[sum((b[i],v[i])==pair for i in v) for pair in [(0,1),(1,0),(1,1),(0,0)]],
                  'both menus',sum(v[i] and v[i[:3]+(1,)] for i in v if not i[3]))
if __name__=='__main__':
    if sys.argv[1]=='score':
        score([json.loads(l) for l in Path(sys.argv[2]).read_text().splitlines()])
        sys.exit()
    sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
    import isolated
    from collect import ask,wrap
    out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    path=out/'rows.jsonl'
    done=[json.loads(l) for l in path.read_text().splitlines()] if path.exists() else []
    if (out/'gen.log').exists(): (out/'gen.log').rename(out/f'gen-{len(done)}.log')
    isolated.out=out
    rows=panel()
    with isolated.local(False) as req, path.open('a') as fp:
        choice=ask(req)
        def tokens(t): return len(req('tokenize',dict(content=t,add_special=False))['tokens'])
        forms={r['question'] for r in rows}
        sizes={q:tokens(wrap(q)) for q in forms}
        cap=max(sizes.values())+2
        print('Lengths',set(sizes.values()),'cap',cap,flush=True)
        prompts={q:wrap(q+' .'*(cap-sizes[q])) for q in forms}
        assert all(tokens(t)==cap for t in prompts.values())
        for j,row in enumerate(rows):
            row['prompt']=prompts[row['question']]
            if j<len(done):
                assert all(done[j][k]==v for k,v in row.items()) and done[j]['n']==cap
                row.update(done[j])
                continue
            row.update(choice(row['prompt']))
            print(json.dumps(row),file=fp,flush=True)
            if j%40==0: print(j,flush=True)
    score(rows)
