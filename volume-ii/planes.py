"""Coordinate projections for Chapter 6, with a common scale in each family."""
from itertools import combinations
from math import hypot
from reportlab.graphics.shapes import Polygon
from reportlab.lib.colors import HexColor

heights=dict(room6=191,views6=204,minors6=139,stairs6=159,straight6=110,edge6=153,
    add6=138,tiles6=148,expand6=143,basis6=158,units6=131,height6=99,gram6=129,
    three6=100,six6=278,hidden6=141,chart6=107,cancel6=141,pairs6=153,flow6=100,pivot6=91,
    impossible6=143,signs6=99,parity6=102,bound6=103,last6=125)

def draw_plane(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    h=d.height
    faint=HexColor('#BCCDC9')
    def arrow(a,b,k=ink,w=2):
        x,y=a
        u,v=b
        L=hypot(u-x,v-y)
        if not L:return
        r=min(6,L*.35)
        dx,dy=(u-x)*r/L,(v-y)*r/L
        line(x,y,u-dx*.45,v-dy*.45,k,w)
        d.add(Polygon([u,h-v,u-dx-dy*.5,h-v+dy-dx*.5,u-dx+dy*.5,h-v+dy+dx*.5],fillColor=k,strokeColor=None))
    def tile(o,a,b,k=pale):
        x,y=o
        u,v=a
        r,s=b
        t=(u+r-x,v+s-y)
        d.add(Polygon([x,h-y,u,h-v,t[0],h-t[1],r,h-s],fillColor=k,strokeColor=None))
        line(*a,*t,rust,1);line(*b,*t,teal,1)
        arrow(o,a,teal);arrow(o,b,rust);dot(*o,ink,2.4)
    def panel(x,y,u,v,z,caption,grid=True):
        pts=[(0,0),u,v,(u[0]+v[0],u[1]+v[1])]
        lx,ly=map(min,zip(*pts));rx,ry=map(max,zip(*pts))
        ox=x-z*(lx+rx)/2;oy=y+z*(ly+ry)/2
        def pt(a,b):return ox+z*a,oy-z*b
        if grid:
            for i in range(lx,rx+1):
                line(*pt(i,ly-.28),*pt(i,ry+.28),gray if not i else faint,.55)
            for j in range(ly,ry+1):
                line(*pt(lx-.28,j),*pt(rx+.28,j),gray if not j else faint,.55)
        tile((ox,oy),pt(*u),pt(*v))
        label(x,caption[0],caption[1],ink,11)
    def cells(x,y,rows,w=44,hh=26,active=()):
        for i,row in enumerate(rows):
            for j,val in enumerate(row):
                box(x+w*j,y+i*hh,w-2,hh-2,gold if j in active else pale)
                label(x+w*(j+.5)-1,y+hh*(i+.5)+3,str(val),ink,12)
    if name=='room6':
        o=(100,180)
        a=(171,116);b=(42,86)
        tile(o,(171,156),(42,146),HexColor('#E9EEEA'))
        tile(o,a,b)
        for x,y,z in [(171,156,116),(42,146,86),(113,122,22)]:
            for t in range(z+2,y,7):line(x,t,x,min(t+3,y),gray,.85)
        for x,y,t,k in [(186,118,'U',teal),(29,88,'V',rust),(113,13,'U + V',ink),(86,189,'O',ink)]:label(x,y,t,k)
        line(217,9,217,184,faint,.7)
        panel(326,93,(1,0),(0,1),84,(177,'View 12   /   floor'),False)
        label(384,138,'U',teal);label(281,39,'V',rust)
    elif name in ('views6','six6'):
        pairs=list(combinations(range(3 if name=='views6' else 4),2))
        for j,(a,b) in enumerate(pairs):
            u=[1,0,2,1];v=[0,1,3,-1]
            det=u[a]*v[b]-u[b]*v[a]
            first=name=='views6'
            y=88 if first else 57+j//3*140
            panel(72+143*(j%3),y,(u[a],u[b]),(v[a],v[b]),29 if first else 18,
                  (190 if first else y+68,f'{a+1}{b+1}     /     {det:+d}'))
        for x in (143,286):line(x,4,x,h-8,faint,.6)
    elif name=='minors6':
        for j,((a,b),val,eq) in enumerate(zip(combinations(range(3),2),[1,3,-2],['1 × 1 − 0 × 0','1 × 3 − 2 × 0','0 × 3 − 2 × 1'])):
            x=13+j*143
            label(x+57,14,f'View {a+1}{b+1}',teal)
            cells(x,26,[[1,0,2],[0,1,3]],39,28,(a,b))
            label(x+57,103,eq);label(x+57,129,val,rust,14)
    elif name=='stairs6':
        for x in [26,78,130]:line(x,39,x,91,faint)
        for y in [39,91]:line(26,y,130,y,faint)
        for i in [26,78]:arrow((i,91),(i+52,91),teal)
        arrow((130,91),(130,39),rust)
        label(131,26,'(2, 1)');label(29,109,'(0, 0)')
        for i,y in enumerate([119,91,63,21]):
            x=233+52*i
            line(x,119,x,y,faint,.7)
            if i:arrow((x-52,[119,91,63][i-1]),(x,y),teal if i<3 else rust)
            label(x,y-9,[0,2,4,7][i])
        label(83,148,'Floor address',teal);label(312,148,'Height after each step',teal)
    elif name=='straight6':
        cells(11,29,[[1,1,5],[1,-1,-1]],40)
        cells(300,29,[[1,0,2],[0,1,3]],40,26,(0,1))
        for i,t in enumerate(['Half-sum','Half-difference']):
            arrow((142,45+26*i),(287,45+26*i),gray,1)
            label(215,39+26*i,t,teal,10)
    elif name=='edge6':
        for j,(a,b,t) in enumerate([((2,3),(0,0),'12   /   0'),((2,0),(0,1),'13   /   2'),((3,0),(0,1),'23   /   3')]):
            panel(71+143*j,62,a,b,32,(143,t))
    elif name=='add6':
        for j,(u,t) in enumerate([((2,1),'U   /   4'),((1,-1),'W   /   2'),((3,0),'U + W   /   6')]):
            panel(65+j*150,56,u,(0,2),29,(129,t))
        label(140,62,'+',ink,16);label(290,62,'=',ink,16)
    elif name=='tiles6':
        for i in range(3):
            for j in range(3):
                x=29+55*j;y=12+42*i
                box(x,y,53,40,HexColor('#E7EBE9') if i==j else pale if i<j else gold)
                label(x+26,y+24,'0' if i==j else ('−' if i>j else '+')+str(min(i,j)+1)+str(max(i,j)+1),gray if i==j else ink,13)
        for i,t in enumerate(['Rows give the first index','Columns give the second','+13   means   e1 wedge e3','−13   reverses the order']):
            label(316,33+i*29,t,teal if i<2 else ink)
    elif name=='expand6':
        table([['First term','Second term','After ordering'],['e1','e2','e1 wedge e2'],['e1','3e3','3 (e1 wedge e3)'],['2e3','e2','−2 (e2 wedge e3)'],['2e3','3e3','0']],[113,122,195])
    elif name=='basis6':
        for j,(a,b,t) in enumerate([((1,0),(0,1),'U, V     /    +1'),((1,0),(1,1),'U, U + V    /    +1'),((0,2),(1,0),'2V, U    /    −2')]):
            panel(65+150*j,65,a,b,47,(148,t))
    elif name=='units6':
        for x,n,t in [(68,2,'Two old units'),(278,1,'One new unit')]:
            line(x,96,x,16,gray,1);line(x,96,x+85,96,gray,1)
            for i in range(n+1):
                y=96-80*i/n;line(x-4,y,x+4,y);label(x-17,y+4,i)
            arrow((x,96),(x+78,16),teal,2)
            label(x+40,121,t)
    elif name=='height6':
        table([['List','Ordinary','At 2','Other primes','Height'],['1, 3, −2','3','1','1','3'],['−2, −6, 4','6','1/2','1','3']],[112,79,62,103,74])
    elif name=='gram6':
        for x,n in [(51,1),(167,3),(297,2)]:
            j=27*n
            for a in range(n):
                for b in range(n):box(x-j/2+27*a,92-j+27*b,26,26,pale if n!=2 else gold)
            label(x,115,{1:'1 squared',3:'3 squared',2:'(−2) squared'}[n])
        for x,t in [(98,'+'),(245,'+'),(358,'='),(399,'14')]:label(x,70,t,ink,16)
    elif name=='three6':
        table([['Data','First row','Second row'],['A nonzero','(1, 0, −C/A)','(0, A, B)'],['A = 0','(B, C, 0)','(0, 0, 1)']],[128,152,150])
    elif name in ('hidden6','chart6'):
        for j,t in enumerate(['1','2','3','4']):label(96+j*80,16,'Column '+t,teal)
        if name=='hidden6':
            cells(56,29,[[1,0,'−(−2)','−(−1)'],[0,1,3,-1]],80,31,(2,3))
            label(135,115,'Identity',gray)
            label(295,115,'Top from 23, 24',teal)
            label(295,132,'Bottom from 13, 14',teal)
        else:cells(56,29,[[1,0,'−q23','−q24'],[0,1,'q13','q14']],80,31,(2,3))
    elif name=='cancel6':
        for a,b,k in [((155,119),(223,17),teal),((223,17),(223,119),rust),((223,119),(155,119),ink)]:arrow(a,b,k,2)
        label(158,49,'(2, 3)',teal);label(280,72,'(0, −3)',rust);label(189,136,'(−2, 0)')
    elif name=='pairs6':
        for j,(edges,t) in enumerate([([(0,1),(2,3)],'+   p12 p34'), ([(0,2),(1,3)],'−   p13 p24'), ([(0,3),(1,2)],'+   p14 p23')]):
            x=71+143*j;pts=[(x-36,27),(x+36,27),(x+36,99),(x-36,99)]
            for i,(a,b) in enumerate(pts):
                line(a,b,*pts[(i+1)%4],faint,.8)
                label(a,b-11 if i<2 else b+17,i+1)
            for a,b in edges:line(*pts[a],*pts[b],rust if j==1 else teal,2.5)
            for pt in pts:dot(*pt,ink,3)
            label(x,143,t,teal if j!=1 else rust,12)
    elif name=='flow6':
        for i,(a,b) in enumerate([('Nonzero pair','Choose columns'),('Identity','Recover the rows'),('Final minor','Check the equation')]):
            x=72+143*i
            box(x-57,12,114,40,gold if i==1 else pale);label(x,36,a)
            label(x,77,b,teal)
            if i<2:arrow((x+60,32),(x+83,32),gray,1)
    elif name=='pivot6':
        table([['Order','12','13','14','23','24','34'],['Original','0','2','4','3','6','1'],['After swap','2','0','4','−3','1','6']],[100]+[55]*6)
    elif name=='impossible6':
        for j,t in enumerate(['12','13','14','23','24','34']):
            x=40+j*70
            if j in (0,5):tile((x-25,87),(x+25,87),(x-25,37))
            else:
                box(x-25,37,50,50,HexColor('#EFF2EF'));label(x,66,0,gray,15)
            label(x,111,t,teal)
        label(215,137,'Proposed signed areas',gray)
    elif name=='signs6':
        table([['List','12','13','14','23','24','34','Test'],['Magnitudes','1','3','1','2','1','5','4'],['Ordered','1','3','−1','−2','−1','−5','0']],[98]+[45]*6+[62])
    elif name=='parity6':
        table([['Modulo 2','12','13','14','23','24','34','Test'],['Original','1','1','1','0','1','1','0'],['Altered','1','1','1','0','1','0','1']],[98]+[45]*6+[62])
    elif name=='bound6':
        box(65,27,300,38,pale);line(13,46,417,46,gray)
        for v in [-88,-75,0,75,88]:
            x=215+2*v
            dot(x,46,rust if abs(v)==88 else teal,4)
            label(x,15 if abs(v)==88 else 84,v)
    elif name=='last6':
        for i,(x,j) in enumerate([(57,0),(178,1),(337,3)]):
            panel(x,49,(1,0),(j,1),37,(115,['V','V + U','V + 3U'][i]))
    else:raise ValueError(name)
