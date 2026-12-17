"""Rank-one changes in the column ordering of Chapter 22."""
from reportlab.graphics.shapes import Polygon

dial_sizes=dict(dial23=155,ledger23=186,trace23=119,basis23=119,fold23=152,
    ranks23=161,choices23=126,shear23=120,path23=101,plane23=145,
    minors23=163,groups23=136,prime23=132)

# Each output column uses P,R,Q,S and each input row uses e,g,f,h.
out23=[(1,0,0,1),(0,1,0,-1),(0,0,1,1),(1,1,0,0),(-1,0,1,0),(0,0,0,1),(1,0,0,0)]
read23=[(1,0,0,1),(1,0,0,0),(0,0,1,-1),(-1,1,0,0),(0,0,0,1),(1,0,1,0),(0,1,0,1)]
groups23={2:['1237','1456'],1:['2346','2567','3457'],
          -1:['2347','2357','2367','2456','3456','4567']}

def draw_dial(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    def tile(x,y,t,w=38,k=pale,z=12):
        box(x-w/2,y-13,w,26,k)
        label(x,y+4,str(t),cream if k in (ink,teal,rust) else ink,z)
    def board(x,y,values,step=30,hi=()):
        n=int(len(values)**.5)
        for i,v in enumerate(values):
            tile(x+step*(i%n-(n-1)/2),y+28*(i//n),v,step-2,
                 gold if i in hi else pale if v in (0,'0') else teal)
    def poly(points,k=pale):
        d.add(Polygon([a for x,y in points for a in (x,d.height-y)],fillColor=k,strokeColor=teal,strokeWidth=1.5))
    if name=='dial23':
        for i,(title,a,b) in enumerate([('Full strength',4,1),('Three quarters',3,0)]):
            x=103+224*i
            label(x,16,title,ink,13)
            tile(x-45,48,a,44,teal)
            tile(x+45,48,'-3',44,rust)
            line(x-45,62,x,82,gray);line(x+45,62,x,82,gray)
            board(x,96,[b,0,0,b],36,(0,3))
        line(215,10,215,141,pale,2)
    elif name=='ledger23':
        vals=[4,1,-1,-1,1,-1,-1]
        rows=[['Product','Value','P','Q','R','S']]
        for i,v in enumerate(vals):
            rows.append([str(i+1),str(v)]+[str(v*out23[i][j]) for j in [0,2,1,3]])
        table(rows,[85,77,67,67,67,67])
    elif name=='trace23':
        for x,caption,entries in [(65,'Input',[5,2,-1,3]),(215,'Correction',[-4,0,0,-4]),(365,'Output',[1,2,-1,-1])]:
            label(x,17,caption,ink)
            board(x,49,entries,41,(0,3))
        label(140,68,'+',teal,17);label(290,68,'=',teal,17)
    elif name=='basis23':
        for i,entries in enumerate([[0,1,0,0],[0,0,1,0],[1,0,0,-1],[1,0,0,1]]):
            x=48+111*i
            board(x,33,entries,36,(0,3) if i==3 else ())
            label(x,99,'Fixed' if i<3 else 'Erased',teal if i<3 else rust)
    elif name=='fold23':
        for x,t,title in [(70,1,'t = 1'),(215,0,'t = 3/4'),(360,-1,'t = 1/2')]:
            label(x,14,title,ink,12)
            line(x-50,78,x+50,78,gray,.7);line(x,28,x,128,gray,.7)
            label(x+56,82,'e',gray,10);label(x-10,32,'h',gray,10)
            pts=[(x+19*(a-b+t*(a+b)),78-19*(b-a+t*(a+b))) for a,b in [(0,0),(1,0),(1,1),(0,1)]]
            if t:poly(pts)
            else:line(*pts[1],*pts[3],teal,2)
            for i,k in [(0,ink),(1,teal),(3,rust)]:dot(*pts[i],k,3.7)
            label(x,147,{1:'Original',0:'One line',-1:'Reversed'}[t],ink)
    elif name=='ranks23':
        label(81,16,'Output direction',ink)
        board(81,65,[1,0,0,1],39)
        label(81,143,'Rank 2',teal,12)
        label(310,16,'Map on four entries',ink)
        board(310,40,[2*v*w for v in out23[0] for w in read23[0]],34)
        label(310,154,'Rank 1',teal,12)
    elif name=='choices23':
        for i,t in enumerate(['Old only','One new','Two new','Three new']):
            x=51+109*i
            label(x,16,t,ink)
            for j in range(3):
                a=x+26*(j-1)
                box(a-12,30,24,49,gold if j<i else pale)
                label(a,59,'u' if j<i else 'abc'[j],ink,13)
            label(x,104,['Constant','Linear','Zero','Zero'][i],rust if i>1 else teal)
    elif name=='shear23':
        for x,s in [(40,0),(161,1),(298,2)]:
            y=81
            poly([(x,y),(x+40,y),(x+40+40*s,y-40),(x+40*s,y-40)])
            line(x-6,y,x+50,y,gray)
            line(x,y,x,y-40,rust)
            label(x+20+20*s,106,'s = '+str(s),ink)
    elif name=='path23':
        for i,(x,t,k) in enumerate([(35,'Input',pale),(125,'B',teal),(215,'C',ink),(305,'U',teal),(395,'Output',pale)]):
            if i:line(x-62,42,x-30,42,gray,1.6)
            tile(x,42,t,61,k)
            label(x,81,['4 entries','7 readings','7 scaled','4 sums','4 entries'][i],gray,10)
    elif name=='plane23':
        for x,t in [(105,'First column'),(315,'Second column')]:
            label(x,15,t,ink,12)
            x-=45
            p=(x,114);q=(x+44,114) if x<150 else (x,70)
            r=(q[0]+41,q[1]-41)
            line(*p,*q,teal,2.5);line(*q,*r,rust,2.5)
            for a in (p,q,r):dot(*a,ink,3)
            label(x+22 if x<150 else x-13,130 if x<150 else 94,'a' if x<150 else 'b',teal,13)
            label(q[0]+31,q[1]-9,'c',rust,13)
            label(r[0]+36,r[1]+3,'(a+c, c)' if x<150 else '(c, b+c)',ink,11)
    elif name=='minors23':
        for x,title,M in [(107,'Output columns',list(zip(*out23))),(323,'Reading rows',read23)]:
            label(x,15,title,ink,12)
            rows=list('PRQS') if x==107 else '1237'
            cols='1237' if x==107 else 'egfh'
            for i in range(4):
                label(x+(i-1.5)*34,35,cols[i],gray)
                label(x-81,59+i*28,rows[i],gray)
            board(x,55,[M[i][j] for i in ([0,1,2,3] if x==107 else [0,1,2,6])
                        for j in ([0,1,2,6] if x==107 else [0,1,2,3])],34)
    elif name=='groups23':
        table([['Products selected','Each gives','Total']]+
              [['   '.join(s),str(v),str(len(s)*v)] for v,s in groups23.items()],[286,84,60])
    elif name=='prime23':
        table([['Prime','Determinant modulo the prime','Singular setting'],
               ['2','1','None'],['3','t','0'],['5','4t + 2','2'],['7','4t + 4','6']],[75,224,131])
