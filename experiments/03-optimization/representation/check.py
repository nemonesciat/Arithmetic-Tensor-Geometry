"""Independent seed-one replay plus checks of the published counts. Python 3.10+."""
import csv, math, statistics as st
def rows(name):
    with open(name+'.csv') as f:
        return list(csv.DictReader(f))
data=rows('sweep')
def uniform():
    global state
    state=(1664525*state+1013904223)%(2**32)
    return 2*state/(2**32)-1
state=6791
D=[]
for _ in range(120):
    a,b,c=uniform(),uniform(),uniform()
    D.append((a/math.sqrt(2),b/(2*math.sqrt(2)),1 if a+.7*b+.6*c>0 else -1))
D.sort()
orders=[]
for s in range(1,60):
    if math.gcd(s,120)==1:
        order=[(37+s*i)%120 for i in range(120)]
        orders.extend([order,order[::-1]])
def objective(X,order):
    x=y=0
    for i in order*10:
        a,b,t=X[i]
        g=x*a+y*b-t
        x=math.floor(256*(.9975*x-.025*g*a)+.5)/256
        y=math.floor(256*(.9975*y-.025*g*b)+.5)/256
    return .05*(x*x+y*y)+math.fsum((x*a+y*b-t)**2 for a,b,t in X)/240
for angle,expected in [(0,23),(22.5,22),(45,7)]:
    c=math.cos(math.radians(angle))
    s=math.sin(math.radians(angle))
    X=[(c*a-s*b,s*a+c*b,t) for a,b,t in D]
    values=[objective(X,o) for o in orders]
    saved=next(r for r in data if r['seed']=='1' and r['model']=='ridge' and r['mode']=='nearest'
               and r['eta']=='0.025' and r['bits']=='8' and float(r['angle'])==angle)
    assert values.index(min(values))==expected==saved['win'].index('1')-1
    assert abs(min(values)-float(saved['best']))<1e-12
    print(angle,expected,min(values))
for mode,expected in [('nearest',454),('feedback',408),('random',460)]:
    v=[r for r in data if r['bits']=='8' and r['mode']==mode]
    assert len(v)==480 and sum(r['win'].count('1')==1 for r in v)==expected
    if mode=='nearest':
        triples=[v[i:i+3] for i in range(0,480,3)]
        eligible=[b for b in triples if all(r['win'].count('1')==1 for r in b)]
        assert len(eligible)==138 and sum(len(set(r['win'] for r in b))>1 for b in eligible)==95
for model in ['ridge','logistic']:
    v=[r for r in data if r['mode']=='float' and r['model']==model and r['angle']=='0']
    assert len(v)==80
    print(model,[sum(int(r[k+'Hit']) for r in v) for k in ['scalar','two','full']],sum(float(r['twoLoss'])<float(r['rr'])-1e-12 for r in v))
for k in [4,6,8,10,12,16]:
    print(k,[round(100*st.mean(float(r['agree']) for r in data if float(r['eta'])==h and int(r['bits'])==k and r['mode']=='nearest'),2) for h in [.025,.05,.1,.2,.4]])
