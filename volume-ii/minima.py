"""Chapter 9. Orthographic projections use intrinsic coordinates in the solution space."""
from math import cos,sin,pi,hypot,sqrt
from reportlab.graphics.shapes import Polygon,Ellipse
from reportlab.lib.colors import HexColor

minima_sizes=dict(ring9=164,layers9=205,gap9=129,jump9=119,index9=134,
    cells9=143,mid9=124,axes9=125,egg9=200,last9=89,bounds9=116,
    interval9=88,odd9=148,bridge9=105)

def draw_minima(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    h=d.height
    light=HexColor('#B5CECB')
    def poly(points,k):
        d.add(Polygon([v for x,y in points for v in (x,h-y)],fillColor=k,strokeColor=None))
    def oval(x,y,a,b,k,fill=None):
        d.add(Ellipse(x,h-y,a,b,strokeColor=k,strokeWidth=1,fillColor=fill))
    def arrow(p,q,k=teal):
        x,y=p
        u,v=q
        s=7/hypot(u-x,v-y)
        a,b=s*(u-x),s*(v-y)
        line(x,y,u-a/2,v-b/2,k,1.8)
        poly([q,(u-a+.4*b,v-b-.4*a),(u-a-.4*b,v-b+.4*a)],k)
    def panel(x,y,w,t,k=pale):
        box(x,y,w,28,k)
        label(x+w/2,y+18,t)
    if name=='ring9':
        o=(215,81)
        def pt(i,r):return (215+r*cos(i*pi/3),81-r*sin(i*pi/3))
        poly([pt(i,66) for i in range(6)],pale)
        for i,t in enumerate(['A','C','B','-A','-C','-B']):
            line(*pt(i,66),*pt(i+1,66),light)
            arrow(o,pt(i,66),rust if i%3==1 else teal)
            x,y=pt(i,84)
            label(x,y+4,t,rust if i%3==1 else teal)
        dot(*o,ink,3)
        label(215,101,'O')
    elif name=='layers9':
        # A,B have lengths sqrt(2), angle 120 degrees. D is perpendicular.
        for w in (1,0,-1):
            def pt(a,b):
                return 209+48*(a-b/2),103-66*w-10*b
            corners=[pt(i,j) for i,j in [(-2,-2),(2,-2),(2,2),(-2,2)]]
            poly(corners,pale if w else HexColor('#C6E6DE'))
            for i in range(-2,3):
                line(*pt(i,-2),*pt(i,2),light,.8)
                line(*pt(-2,i),*pt(2,i),light,.8)
                for j in range(-2,3):dot(*pt(i,j),gray if w else teal,2.1)
            label(375,107-66*w,'w = '+str(w),gray)
            if w==0:
                for a,b,t in [(1,0,'A'),(-1,-1,'-C')]:
                    arrow(pt(0,0),pt(a,b))
                label(268,99,'A',teal)
                label(159,121,'-C',teal)
        arrow((209,103),(209,37),rust)
        dot(209,103,ink,3)
        label(219,120,'O')
        label(217,32,'D',rust)
    elif name=='gap9':
        for i,m in enumerate((1,2)):
            x=106+i*218
            v=22*sqrt(3*m*m+1)
            for y in (96,96-v):
                line(x-87,y,x+87,y,light)
                for j in range(-3,4):dot(x+j*26,y,teal,2.7)
            arrow((x,96),(x,96-v),rust)
            label(x+22,101-v/2,'D',rust)
            label(x,121,'m = '+str(m))
    elif name=='jump9':
        x=62
        line(x,91,391,91,gray)
        line(x,91,x,8,gray)
        for j in range(4):label(48,95-25*j,j)
        for r,s,j in [(0,sqrt(2),0),(sqrt(2),2,2),(2,2.6,3)]:
            a,b=x+120*r,x+120*s
            y=91-25*j
            line(a,y,b,y,teal,2.3)
            dot(a,y,rust,3)
            if r:line(a,y+4,a,91,light,.8)
        label(232,111,'1.414...',gray)
        label(302,111,'2',gray)
        label(370,111,'radius')
        label(129,17,'dimension')
    elif name=='index9':
        for i in range(2):
            x=105+218*i
            for j in range(-2,3):
                for k in range(-2,3):
                    dot(x+j*23,55+k*23,teal if i or (j+k)%2==0 else light,2.8)
            for j,k in [(1,1),(1,-1)]:arrow((x,55),(x+j*23,55-k*23))
            if i:arrow((x,55),(x+23,55),rust)
            label(x,128,['Diagonal steps','Half their sum'][i])
    elif name=='cells9':
        for i in range(2):
            x=34+218*i
            def pt(a,b,c):
                return x+85*a+41*b+(0 if i else 38)*c,110-22*b-(74 if i else sqrt(74**2-38**2))*c
            for k,corners in [(pale,[(0,0,0),(1,0,0),(1,0,1),(0,0,1)]),
                              (light,[(1,0,0),(1,1,0),(1,1,1),(1,0,1)]),
                              (gold,[(0,0,1),(1,0,1),(1,1,1),(0,1,1)])]:
                poly([pt(*t) for t in corners],k)
            u,v=pt(0,0,1)
            line(u,v,u,110,rust,1.5)
            line(x,110,x+85,110,teal)
            line(x,110,u,v,teal)
            if not i:label(u+12,88,'h',rust)
            label(x+72,132,['Slanted edge','Upright edge'][i])
    elif name=='mid9':
        oval(215,61,178,57,teal,pale)
        oval(215,61,89,28.5,gray,cream)
        line(111,81,253,23,rust)
        for x,y,t in [(163,71,'u'),(196,80,'v'),(111,81,'2u'),(253,23,'-2v'),(182,52,'u - v'),(215,61,'O')]:
            dot(x,y,rust if t=='u - v' else ink,2.6)
            if t=='u - v':
                line(161,31,180,49,rust,.7)
                label(149,29,t,rust)
            elif t=='2u':label(94,86,t)
            else:label(x+12,y-4,t)
    elif name=='axes9':
        line(89,103,345,103,gray)
        line(89,103,89,6,gray)
        line(269,102,269,17,light)
        arrow((89,103),(269,17),rust)
        arrow((89,103),(158,103))
        arrow((89,103),(89,34))
        label(80,117,'O')
        label(160,119,'e1',teal)
        label(73,32,'e2',teal)
        label(292,16,'second',rust)
        label(271,117,'projection',gray)
    elif name=='egg9':
        # Orthographic image of a spheroid, viewed from 18 degrees above the equator.
        a=64
        b=a*sqrt(2)
        t=pi/10
        v=hypot(b*cos(t),a*sin(t))
        for j in range(40):
            f=j/40
            col=HexColor('#%02x%02x%02x'%(int(164+70*f),int(209+38*f),int(202+39*f)))
            d.add(Ellipse(214-13*f,h-99+13*f,a*(1-.71*f),v*(1-.71*f),fillColor=col,strokeColor=None))
        oval(214,99,a,v,teal)
        oval(214,99,a,a*sin(t),teal,cream)
        line(214,99,214,99+b*cos(t),light,.8)
        arrow((214,99),(214,99-b*cos(t)),rust)
        arrow((214,99),(214+a*cos(.5),99-a*sin(t)*sin(.5)))
        arrow((214,99),(214+a*sin(.5),99+a*sin(t)*cos(.5)))
        dot(214,99,ink,2.5)
        label(202,96,'O')
        label(230,28,'2',rust)
        label(324,103,'equator',teal)
        label(103,103,'radius 1.414...',teal)
    elif name=='last9':
        for j,t in enumerate(['3','-1','2','0','0']):
            panel(42+j*70,10,66,t,gold if j==2 else pale)
        line(42,46,248,46,teal)
        label(145,67,'first three axes',teal)
        label(323,67,'unused',gray)
    elif name=='bounds9':
        table([['dimension','ball volume','upper factor'],['1','2','1'],['2','π','4 / π'],['3','4π / 3','6 / π']],[125,151,154])
    elif name=='interval9':
        line(37,42,395,42,gray)
        line(62,42,62+286*6/pi-286,42,teal,5)
        for x,t in [(62,'1'),(348,'2')]:
            dot(x,42,ink,3.8)
            label(x,65,t)
        dot(62+286*(6/pi-1),42,rust,3.8)
        label(322,27,'6 / π',rust)
    elif name=='odd9':
        rows=[['step','1','2','3','4','5']]
        for i in range(5):rows.append([chr(65+i)]+['2' if i==j else '0' for j in range(5)])
        table(rows+[['missing']+['1']*5],[95]+[67]*5)
    else:
        assert name=='bridge9'
        for i,t in enumerate(['equations','solutions','integer cells']):
            x=5+i*147
            panel(x,8,126,t)
            label(x+63,63,['row height','space height','covolume'][i],gray)
            label(x+63,88,'E',teal,14)
            if i:label(x-10,88,'=',rust,14)
