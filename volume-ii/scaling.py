"""Chapter 34. The same orbit drawn with and without its common factor."""
from math import sqrt

sizes34 = dict(start34=138, split34=128, root34=130, second34=142,
               cycle34=196, scale34=165, rulers34=203, drop34=144,
               bound34=145, chase34=161, stop34=137)


def history34(n):
    weights = [1, 1, 1]
    denominator = 1
    yield tuple(weights), denominator
    for i in range(n):
        j = i % 3
        single = weights[j]
        pair = sum(weights) - single
        assert denominator * pair % single == 0
        denominator = denominator * pair // single
        weights[j] = pair
        yield tuple(weights), denominator


def draw34(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    colors = (teal, rust, ink)
    addresses = ('211','121','112')
    rows = list(history34(12))

    def stack(x,y,values,unit):
        for v,color in zip(values,colors):
            box(x,y,v*unit,15,color)
            x += v*unit

    def key():
        for j,addr in enumerate(addresses):
            box(69+130*j,4,12,12,colors[j])
            label(104+130*j,14,addr)

    if name == 'start34':
        for j,addr in enumerate(addresses):
            x = 75+140*j
            label(x,16,addr,colors[j],13)
            for k,v in enumerate(addr):
                box(x-44+k*30,33,28,30,colors[j] if v=='2' else pale)
                label(x-30+k*30,52,v,cream if v=='2' else ink,13)
            label(x,85,('First','Second','Third')[j]+' switch')
            label(x,115,'1',colors[j],15)
    elif name in ('split34','second34'):
        first = name=='split34'
        for i,(x,ids) in enumerate([(100,(1,2) if first else (0,2)),(330,(0,) if first else (1,))]):
            label(x,15,'Position '+str(i+1))
            for k,j in enumerate(ids):
                a = x+(k-(len(ids)-1)/2)*82
                box(a-38,28,76,48,colors[j])
                label(a,46,addresses[j],cream)
                label(a,66,rows[int(not first)][0][j],cream,13)
            label(x,100,'Weight   '+str(sum(rows[int(not first)][0][j] for j in ids)),teal,13)
        line(215,5,215,113,gray,.7)
    elif name=='root34':
        table([['Slice','Old weight','Weight factor','New weight'],
               ['Position 1','2','1/√2','√2'],['Position 2','1','√2','√2']],[105,100,125,100])
    elif name=='cycle34':
        table([['Step','Switch',*addresses]]+[[str(i),('Start' if not i else ('First','Second','Third')[(i-1)%3]),*map(str,w)] for i,(w,_) in enumerate(rows[:7])],[76,114,80,80,80])
    elif name=='scale34':
        table([['Step','Weights in ratio','Divide by','Squared length']]+[[str(i),'   '.join(map(str,w)),('1' if not i else '√'+str(q)),f'{sum(w)/sqrt(q):.3f}'] for i,(w,q) in enumerate(rows[:5])],[62,138,102,128])
    elif name=='rulers34':
        key()
        label(135,43,'Ratio units')
        label(323,43,'Actual squared length')
        for k,i in enumerate((0,1,3,5,6)):
            w,q = rows[i]
            y = 57+k*29
            label(26,y+11,str(i))
            stack(60,y,w,150/42)
            stack(246,y,w,50/sqrt(q))
        line(226,31,226,194,gray,.6)
    elif name=='drop34':
        for j,(s,t) in enumerate([(1,1),(1,2),(1,3)]):
            x=71+144*j
            label(x,15,f'{s}   and   {t}')
            box(x-36,108-22*(s+t),28,22*(s+t),pale)
            box(x+8,108-44*sqrt(s*t),28,44*sqrt(s*t),teal)
            line(x-45,108,x+45,108,gray,.7)
            label(x-22,129,str(s+t))
            label(x+22,129,f'{2*sqrt(s*t):.2f}',teal)
    elif name=='bound34':
        label(215,14,'Squared length',ink,12)
        for i,(w,q) in enumerate(rows):
            x=29+31*i
            h=29*sum(w)/sqrt(q)
            box(x-8,112-h,16,h,teal)
            label(x,132,str(i))
        line(10,112,420,112,gray,.7)
    elif name=='chase34':
        key()
        for j,i in enumerate((4,5,6)):
            w,_=rows[i]
            y=38+42*j
            label(45,y+11,'Step '+str(i))
            stack(80,y,w,318/sum(w))
            dot(239,y-6,ink,2.4)
    elif name=='stop34':
        table([['Array','Slice weights','After one adjustment'],
               ['D','1 and 1','Unchanged'],['W','2 and 1','Two equal weights'],
               ['111 alone','1 and 0','No finite minimum']],[110,130,190])
