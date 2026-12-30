import ast,json,sys,operator,collections
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from experiment import arms,seeds,evaltree,panel,prompt

def value(t):
    if isinstance(t,ast.Constant) and type(t.value)==int:return t.value
    if isinstance(t,ast.UnaryOp):return {ast.UAdd:operator.pos,ast.USub:operator.neg}[type(t.op)](value(t.operand))
    assert isinstance(t,ast.BinOp)
    return {ast.Add:operator.add,ast.Sub:operator.sub}[type(t.op)](value(t.left),value(t.right))

def audit(rows):
    assert len(rows)==288
    cases=collections.defaultdict(dict)
    for r,base in zip(rows,panel()):
        assert all(r[k]==v for k,v in base.items())
        assert r['n']==37 and 0<=r['p']<=1
        assert r['pad']==(1 if r['arm']=='literal' else 10)
        x=[r['m']*v for v in seeds[r['j']]]
        y=evaltree(x,r['h'],r['g'])
        displayed=value(ast.parse(r['expr'],mode='eval').body)
        cases[r['j'],r['m'],r['g'],r['h']][r['arm']]=(r['p']>.5,displayed>0,y>0)
        if r['arm'] in ('literal','bit','reordered'):assert y==displayed
    def ok(k,a):
        p,v,y=cases[k][a]
        return int(p==y)
    def sensitive(k):return cases[k]['bit'][2]!=cases[k[:3]+(1-k[3],)]['bit'][2]
    print('arm | total changed stable visible exact separated/12 | fixed lost kept missed vs flat | both mirrors')
    for a in arms:
        v=[c[a] for c in cases.values()]
        gains=[(ok(k,'flat'),ok(k,a)) for k in cases]
        sep=sum(ok(k,a)*ok(k[:3]+(1,),a) for k in cases if not k[3] and sensitive(k))
        mir=sum(ok(k,a)*ok((k[0],-1,*k[2:]),a) for k in cases if k[1]==1)
        print(a,sum(p==y for p,_,y in v),*[sum(ok(k,a) for k in cases if sensitive(k)==s) for s in (True,False)],
              sum(p==w for p,w,y in v),sum(w==y for p,w,y in v),sep,
              *[gains.count(t) for t in [(0,1),(1,0),(1,1),(0,0)]],mir)
    print('distinct prompts',len({prompt(r['expr'],r['pad']) for r in rows}))
    print('positive predictions by arm',[sum(c[a][0] for c in cases.values()) for a in arms])
    print('repeat disagreements',sum(c['flat'][0]!=c['repeat'][0] for c in cases.values()))
    for g in (1,2,3):print('gap',g,[sum(ok(k,a) for k in cases if k[2]==g) for a in arms])
    print('last term heuristic, bit',sum((int(r['expr'].split()[-1])>0)==cases[r['j'],r['m'],r['g'],r['h']]['bit'][2] for r in rows if r['arm']=='bit'))
    for a in ('flat','bit','reordered'):
        print(a,'agrees with first sign',sum((r['p']>.5)==(int(r['expr'].split()[0])>0) for r in rows if r['arm']==a))
if __name__=='__main__':
    audit([json.loads(s) for s in Path(sys.argv[1]).read_text().splitlines()])
