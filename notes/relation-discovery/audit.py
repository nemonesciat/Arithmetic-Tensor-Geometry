"""Summarize budgets and independently certify the generated basis by integer expansion."""
import csv, json, itertools
from pathlib import Path
root=Path(__file__).parent
def terms(t):
    if isinstance(t,str):
        return {t:1}
    d={}
    for a,x in terms(t["a"]).items():
        for b,y in terms(t["b"]).items():
            d[a+b]=d.get(a+b,0)+x*y
            if not t["join"]:
                d[b+a]=d.get(b+a,0)-x*y
    return d
def rank(rows):
    piv={}
    for row in rows:
        a=[x%101 for x in row]
        for i in range(len(a)):
            v=a[i]
            if not v: continue
            if i not in piv:
                piv[i]=[x*pow(v,-1,101)%101 for x in a]
                break
            a=[(x-v*y)%101 for x,y in zip(a,piv[i])]
    return len(piv)
for line in (root/'concepts.jsonl').read_text(encoding='utf-8-sig').splitlines():
    r=json.loads(line)
    s='ABCDE'[:r['k']]
    W=[''.join(w) for w in itertools.permutations(s)]
    V=[[terms(t).get(w,0) for w in W] for t in r['terms']]
    D=[[int(w.replace(x,'')==u) for w in W] for x in s for u in sorted({w.replace(x,'') for w in W})]
    assert all(sum(x*y for x,y in zip(v,d))==0 for v in V for d in D)
    assert rank(V)==len(V)==len(W)-rank(D)==r['dimension']
    if len(s)==3:
        c=r['dependency']
        assert sum(bool(x) for x in c)==3
        for w in W:
            assert sum((a if a<51 else a-101)*terms({'a':{'a':i,'b':j,'join':False},'b':k,'join':False}).get(w,0) for a,(i,j,k) in zip(c,W))==0
    print(s,len(W),len(V))
rows=list(csv.DictReader((root/'paired.csv').open(encoding='utf-8-sig')))
assert len(rows)==160
for k,r,n in [(4,15,24),(5,76,120)]:
    for p in ['designed','shuffled','dense','units','small']:
        g=[v for v in rows if int(v['arity'])==k and v['policy']==p]
        assert sorted(int(v['seed']) for v in g)==list(range(1,17))
        assert all(int(v['deletion_budget'])==r and int(v['value_budget'])==n-r for v in g)
        D=[int(v['deletion_rank']) for v in g]
        J=[int(v['combined_rank']) for v in g]
        assert all(0<=a<=r and a<=b<=a+n-r for a,b in zip(D,J))
        print(k,p,sum(D)/16,sum(J)/16,D.count(r),J.count(n))
