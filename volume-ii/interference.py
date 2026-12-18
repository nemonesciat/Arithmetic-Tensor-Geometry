"""Part X. Product addresses, clocks and the return of the hinge."""
from math import cos,log
sizes10=dict.fromkeys('file86 diag86 gain87 corners88 ramp88 six89 square89 shops90 rays90 pairs91 borders91 bill92 beat93 box94 strip95 project96 hinge97 meet97'.split(),142)
sizes10['ledger75prices']=112
def draw10(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    def grid(x,y,w,h,rows,hit=()):
        for i,row in enumerate(rows):
            for j,s in enumerate(row):
                k=rust if (i,j) in hit else teal if i==0 else pale
                box(x+j*w,y+i*h,w-2,h-2,k)
                label(x+j*w+w/2-1,y+i*h+h/2+3,s,ink if k==pale else cream)
    def path(ps,k=teal,t=1.7):
        for a,b in zip(ps,ps[1:]):line(*a,*b,k,t)
    if name=='ledger75prices':
        table([['Reading','At p','Real normalization here'],['c','Row player only','Divide by row count'],['C','All players over the base field','Divide by two for cubes'],['G','Allow finite extensions','Compare with cube C at ∞'],['I','Invariant bound','Square root of size of Δ']],[62,193,175])
    elif name=='file86':
        for x,u,s in zip([58,161,269,372],[75,215,215,355],['00','01','10','11']):
            col=rust if u==215 else teal
            line(x,35,u,95,col,2)
            box(x-30,9,60,27,col);label(x,27,s,cream)
        grid(25,92,140,35,[['0','1','2']],[(0,1)])
    elif name=='diag86':
        for j in range(2):
            x=97+217*j
            path([(x-49,8),(x+49,8),(x+49,106),(x-49,106),(x-49,8)],gray,1)
            line(x-49,106-98*j,x+49,8+98*j,[teal,rust][j],2.5)
            label(x,130,['Sum','Difference'][j],[teal,rust][j])
    elif name=='gain87':
        grid(15,14,100,36,[['Slips','Sum','Sum²','Gain'],[10,10,100,10],[90,90,8100,90]])
    elif name=='corners88':
        for j in range(2):
            x=67+214*j
            for y in [30,88]:
                line(x,y,x+82,y,gray,1)
            for u in [x,x+82]:line(u,30,u,88,gray,1)
            for a in range(2):
                for b in range(2):dot(x+a*82,30+58*b,teal if a!=b else rust if j else pale,10)
            label(x+41,129,['Two chosen corners','A product lights all four'][j])
    elif name=='ramp88':
        for i,v in enumerate([1,2,3,3,3,3,3,3,2,1]):
            box(17+40*i,112-30*v,36,30*v,teal if v==3 else rust)
            label(35+40*i,130,v)
    elif name=='six89':
        grid(23,11,96,38,[['Power of 3','1','2','4'],['0',1,2,1],['1',1,0,'−1']],[(2,2)])
    elif name=='square89':
        grid(11,7,68,32,[['3 / 2','0','1','2','3','4'],[0,1,4,6,4,1],[1,2,4,0,'−4','−2'],[2,1,0,'−2',0,1]],[(2,3)])
    elif name=='shops90':
        for j,x in enumerate([[1,2,3,4],[1,2,4,8]]):
            grid(12+215*j,8,48,31,[[a*b for b in x] for a in x],[(u,v) for u in range(4) for v in range(4) if x[u]*x[v]==4*(j+1)])
    elif name in ['rays90','borders91']:
        if name=='rays90':
            for a,b,k,s in [(4,4,teal,'1'),(4,2,rust,'1/2'),(2,4,ink,'2')]:
                line(125,129,125+34*a,129-27*b,k,2)
                label(144+34*a,133-27*b,s,k)
            for i in range(1,5):
                for j in range(1,5):dot(125+34*i,129-27*j,ink if i==j or i==2*j or j==2*i else gray,3)
            label(103,132,'0')
        else:
            from math import gcd
            for i,k in [(8,pale),(4,teal),(2,rust)]:box(60,132-15*i,15*i,15*i,k)
            for i in range(1,9):
                for j in range(1,9):
                    if gcd(i,j)==1:dot(52.5+i*15,139.5-j*15,cream if max(i,j)<=4 else ink,2.6)
            for i,k in enumerate([rust,teal,pale]):
                box(228,24+34*i,20,20,k);label(313,38+34*i,['Through 2','3 through 4','5 through 8'][i])
    elif name=='pairs91':
        grid(8,18,59,34,[['d',1,2,3,4,6,12],['12/d',12,6,4,3,2,1],['Fits','No','Yes','Yes','Yes','Yes','No']],[(2,1),(2,6)])
    elif name=='bill92':
        for i,v in enumerate([70,40,6]):
            label(45,35+40*i,['1','w','w²'][i])
            box(76,17+40*i,4*v,26,[teal,ink,rust][i])
            label(98+4*v,35+40*i,v)
    elif name=='beat93':
        for j,r in enumerate([2,1.01]):
            x=17+214*j
            line(x,101,x+181,101,gray,1)
            path([(x+i,61-40*cos(i/9*log(r))) for i in range(181)],[teal,rust][j])
            label(x+90,126,['1 and 2     /     20 time units','100 and 101     /     20 time units'][j])
    elif name=='box94':
        grid(5,21,60,32,[['Shelf',1,2,3,4,5,6],['Box',1,2,3,4,12,6]],[(0,5),(1,5)])
        label(215,115,'Which address has changed?',teal)
    elif name=='strip95':
        for i in range(5):
            for j in range(5):
                dot(79+37*i,18+26*j,rust if i+j==4 else teal if i+j<4 else pale,7)
        label(330,60,'Exponent 4',rust);label(330,84,'Five choices')
    elif name=='project96':
        line(79,114,366,114,gray,1)
        line(79,114,319,14,teal,2)
        line(79,114,124,38,rust,2)
        line(124,38,144.31,86.79,gray,1)
        dot(144.31,86.79,ink,3)
        label(89,28,'Unit list',rust);label(359,25,'Weights',teal)
    elif name=='hinge97':
        path([(36,119),(136,119),(196,39),(96,39),(36,119)])
        line(36,119,196,39,rust,2)
        for x,y,s in [(23,125,'0'),(150,126,'1'),(86,26,'q'),(192,26,'1 + q')]:label(x,y,s)
        grid(222,31,40,37,[['n',1,2,3,6],['a',1,1,1,'q']],[(1,4)])
    elif name=='meet97':
        grid(18,14,63,37,[[1,2,4],[3,6,12],[9,18,36]],[(1,1)])
        label(322,43,'1 × 6     and     6 × 1')
        label(322,69,'2 × 3     and     3 × 2')
        label(322,102,'2q + 2',rust,14)
    else:raise KeyError(name)
