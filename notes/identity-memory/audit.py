"""Check the frozen synthetic panel, physical budgets, and the answer implied by each record."""
import csv, json, sys, ast, operator
from pathlib import Path
from pilot import panel,score
from cpu.collect import wrap

def evaluate(node):
    if isinstance(node,ast.Constant) and type(node.value)==int:return node.value
    assert isinstance(node,ast.BinOp)
    return {ast.Add:operator.add,ast.Sub:operator.sub}[type(node.op)](evaluate(node.left),evaluate(node.right))

def check(rows):
    assert len(rows)==360
    by={}
    for obs,expected in zip(rows,panel()):
        assert all(obs[k]==v for k,v in expected.items())
        assert obs['n']==44 and 0<=obs['p']<=1
        assert obs['prompt'] in [wrap(obs['question']+' .' * k) for k in (2,3)]
        expr=obs['question'].split(' of ')[1].split(' positive')[0]
        val=evaluate(ast.parse(expr,mode='eval').body)
        assert val!=0
        obs['shown']=int((val>0)^obs['flip'])
        key=(obs['family'],obs['pair'],obs['member'],obs['flip'])
        assert obs['arm'] not in by.setdefault(key,{})
        by[key][obs['arm']]=obs
    assert all(z['repeat']['prompt']==z['bag']['prompt'] for z in by.values())
    score(rows)
    print('arm, correct for visible question, exact evaluator vs original, ambiguous pairs separated')
    for a in ['bag','repeat','list','tree','signed']:
        visible=exact=sep=0
        for key,z in by.items():
            v=z[a]; visible+=int((v['p']>.5)==v['shown']);exact+=int(v['shown']==v['y'])
            f,j,i,m=key
            if f!='control' and i==0:
                w=by[f,j,1,m][a]
                sep+=int((v['p']>.5)==v['y'] and (w['p']>.5)==w['y'])
        print(a,visible,exact,sep)
    print('repeat disagreements',sum((z['bag']['p']>.5)!=(z['repeat']['p']>.5) for z in by.values()))
    print('distinct prompts',len({r['prompt'] for r in rows}))
    for r in [0,1]:
        g=[z for z in by.values() if z['tree']['source'][3]==r]
        assert all((z['list']['shown']==z['list']['y'])==(r==0) for z in g)
        for a in ('tree','signed'):
            pairs=[tuple((z[arm]['p']>.5)==z[arm]['y'] for arm in ('list',a)) for z in g]
            print('right nested',r,a,'gain/loss/kept/miss vs list',
                  *[pairs.count(t) for t in [(0,1),(1,0),(1,1),(0,0)]])
    for a in ('tree','signed'):
        pairs=[tuple((z[arm]['p']>.5)==z[arm]['y'] for arm in ('tree',a)) for z in by.values()]
        print(a,'gain/loss/kept/miss vs tree',*[pairs.count(t) for t in [(0,1),(1,0),(1,1),(0,0)]])

if __name__=='__main__':
    if len(sys.argv)>1:
        rows=[json.loads(s) for s in Path(sys.argv[1]).read_text().splitlines()]
        check(rows)
        with open('choices.csv','x',newline='') as f:
            w=csv.writer(f);w.writerow(['pB','n','pad'])
            for r in rows:w.writerow([r['p'],r['n'],len(r['prompt'])-len(wrap(r['question']))])
    else:
        rows=panel()
        with open('choices.csv') as f: raw=list(csv.DictReader(f))
        assert len(raw)==len(rows)
        for r,d in zip(rows,raw):
            r.update(p=float(d['pB']),n=int(d['n']),prompt=wrap(r['question']+' .'*(int(d['pad'])//2)))
        check(rows)
