"""Tables, lattices and counting diagrams for Chapter 10."""
from math import hypot
from reportlab.graphics.shapes import Polygon
from reportlab.lib.colors import HexColor

tensor_sizes=dict(sum10=128,outer10=133,slot10=102,factor10=113,rows10=130,
                  areas10=134,dual10=165,identity10=146,sieve10=169,scale10=92,
                  weights10=116,marks10=100,win10=90,cases10=110)

def draw_tensor(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    h=d.height
    light=HexColor('#B3CCC9')
    def poly(points,k):
        d.add(Polygon([v for x,y in points for v in (x,h-y)],fillColor=k,strokeColor=None))
    def arrow(x,y,u,v,k=teal):
        f=6/hypot(u-x,v-y)
        a,b=f*(u-x),f*(v-y)
        line(x,y,u-a/2,v-b/2,k,1.8)
        poly([(u,v),(u-a+.44*b,v-b-.44*a),(u-a-.44*b,v-b+.44*a)],k)
    def grid(x,y,rows,w=34,t=30,accent=(),color=gold):
        for i,row in enumerate(rows):
            for j,val in enumerate(row):
                u,v=x+w*j,y+t*i
                k=color if (i,j) in accent else pale
                box(u,v,w-2,t-2,k)
                label(u+w/2-1,v+t/2+3,str(val),ink,12)
    if name=='sum10':
        for i,(row,col,Z) in enumerate([([1,-3],[1,0],[[1,-3],[0,0]]),
                                        ([0,1],[3,1],[[0,3],[0,1]])]):
            x=32+i*156
            grid(x,37,Z,37,36,[(0,1)])
            for j in range(2):
                label(x+17+j*37,24,row[j],teal,13)
                label(x-16,59+36*j,col[j],teal,13)
        label(132,78,'+',ink,20)
        label(300,78,'=',ink,20)
        grid(339,37,[[1,0],[0,1]],37,36,[(0,1)])
    elif name=='outer10':
        grid(121,40,[[6,-2,8],[15,-5,20]],77,42,[(1,i) for i in range(3)])
        for j,v in enumerate([3,-1,4]):label(159+j*77,26,v,teal,14)
        for i,v in enumerate([2,5]):label(98,66+42*i,v,teal,14)
    elif name=='slot10':
        grid(23,17,[[0,0],[1,0]],35,35,[(1,0)])
        arrow(111,51,159,51,gray)
        box(180,9,225,37,pale)
        box(180,51,225,37,pale)
        label(292,32,'B     /     column 2',teal,12)
        label(292,74,'D     /     column 1',teal,12)
    elif name=='factor10':
        grid(12,20,[[6,-4,0],[9,-6,0]],40,36)
        label(160,61,'=',ink,16)
        grid(186,20,[[2],[3]],40,36,[(0,0),(1,0)])
        label(259,61,'×',gray,14)
        grid(296,38,[[3,-2,0]],40,36)
    elif name=='rows10':
        for i in range(3):
            x=11+i*143
            for j in range(3):
                box(x,4+32*j,120,29,pale if j!=i else teal)
                label(x+60,23+32*j,['U with s','V with t','W with u'][i] if j==i else '0',cream if j==i else gray)
            if i<2:label(x+131,55,'+',teal,14)
    elif name=='areas10':
        for i,(a,b,c,e) in enumerate([(94,0,47,-81),(94,0,-47,-81)]):
            x=34+i*264
            poly([(x,106),(x+a,106),(x+a+c,106+e),(x+c,106+e)],pale)
            line(x+c,106+e,x+c,106,gray,1)
            line(x+a,106,x+a+c,106+e,light)
            line(x+c,106+e,x+a+c,106+e,light)
            for u,v,t in [(a,b,'Us'[i]),(c,e,'Vt'[i])]:
                arrow(x,106,x+u,106+v)
                label(x+u,106+v+(-8 if v else 17),t,teal,13)
            dot(x,106,ink,2.7)
            label(x-10,119,'O')
        line(251,106,298,106,gray,.7)
    elif name=='dual10':
        for i,(x,y) in enumerate([(56,111),(282,52)]):
            for j in range(-1,5):
                for k in range(-1,2) if not i else range(-3,2):
                    dot(x+28*j,y-28*k,light,1.65)
            line(x-28,y,x+112,y,light,.75)
            line(x,y+28*(3 if i else 1),x,y-28,light,.75)
            for u,v,k in ([(1,0,teal),(3,1,rust)] if not i else [(1,-3,teal),(0,1,rust)]):
                arrow(x,y,x+28*u,y-28*v,k)
                label(x+28*u+22,y-28*v-5,f'({u},{v})',k)
            label(x-10,y+14,'O')
            label(x+42,162,['Basis','Dual basis'][i],ink)
    elif name=='identity10':
        for i in range(6):
            for j in range(6):
                box(145+24*j,2+24*i,22,22,teal if i==j else pale)
                label(156+24*j,17+24*i,1 if i==j else 0,cream if i==j else gray,10)
    elif name=='sieve10':
        x,y=211,82
        for a in range(-6,7):
            for b in range(-4,5):
                active=(a-b)%3==0
                dot(x+a*17,y-b*17,teal if active else light,3.3 if active else 1.75)
        line(x-111,y,x+111,y,gray,.65)
        line(x,y-75,x,y+75,gray,.65)
        dot(x,y,rust,3)
        label(x-10,y+13,'O')
        label(x+122,y+4,'x')
        label(x+11,10,'y')
    elif name=='scale10':
        for x,t in [(12,'second grid'),(287,'dual grid')]:
            box(x,28,130,38,pale)
            label(x+65,52,t,teal,13)
        arrow(156,47,271,47)
        label(214,35,'divide by p')
    elif name=='weights10':
        line(35,83,395,83,gray,.8)
        for j,t in enumerate(['1/16','1/2','1','1/2','1/16']):
            x=75+70*j
            y=82-58*2**(-(j-2)**2)
            box(x-17,y,34,83-y,teal)
            label(x,y-8,t,ink,12)
            label(x,102,j-2,gray)
    elif name=='marks10':
        for i,val in enumerate([1,0,2,0,1,0]):
            x=46+49*i
            box(x,16,44,42,pale if val else gold)
            label(x+22,42,val,ink,14)
        label(191,83,'4 marks in 6 choices',teal,12)
        label(368,42,'4 / 6 < 1',ink,12)
    elif name=='win10':
        line(55,43,193,43,gray)
        dot(193,43,ink,4)
        arrow(201,43,393,43)
        label(193,67,'32')
        label(147,30,'identity')
        label(299,30,'pure products',teal)
    else:
        assert name=='cases10'
        table([['minimum','types at the minimum'],['less than ab','higher rank only'],
               ['equal to ab','pure and higher rank, if tied'],['equal to ab','pure only']],[155,275])
