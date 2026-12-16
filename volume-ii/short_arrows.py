"""Euclidean lattice diagrams and coefficient grids for Chapter 7."""
from math import sqrt,hypot
from reportlab.graphics.shapes import Circle,Polygon
from reportlab.lib.colors import HexColor

sizes=dict(start7=108,skip7=143,grid7=174,parity7=145,halve7=151,tile7=132,
           compare7=104,slide7=155,round7=105,loop7=119,alt7=149,rows7=187,
           disks7=170,thin7=170,twins7=175,hex7=168,cost7=109)

def draw_short(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    h=d.height
    faint=HexColor('#B6C9C6')
    def arrow(o,p,k=teal,w=2):
        x,y=o;u,v=p
        f=7/hypot(u-x,v-y);a,b=f*(u-x),f*(v-y)
        line(x,y,u-a/2,v-b/2,k,w)
        d.add(Polygon([u,h-v,u-a-b*.48,h-v+b-a*.48,u-a+b*.48,h-v+b+a*.48],fillColor=k,strokeColor=None))
    def disk(x,y,r,k,fill=None):
        d.add(Circle(x,h-y,r,strokeWidth=1.35,strokeColor=k,fillColor=fill))
    def cell(x,y,u,v,fill=pale):
        a,b=u;c,e=v
        d.add(Polygon([x,h-y,x+a,h-y-b,x+a+c,h-y-b-e,x+c,h-y-e],fillColor=fill,strokeColor=teal,strokeWidth=1.2))
    def grid(x,y,dx,dy,m,n,emph):
        for i in range(-m,m+1):
            for j in range(-n,n+1):
                on=emph(i,j)
                dot(x+i*dx,y-j*dy,teal if on else faint,3.5 if on else 2.4)
    if name=='start7':
        table([['Remove','Remaining arrow','Squared length'],['99 copies','(1, 1, 5)','27'],['100 copies','(0, 1, 3)','10'],['101 copies','(−1, 1, 1)','3']],[116,175,139])
    elif name=='skip7':
        for x,t,k in [(106,'Steps of two and one',2),(324,'Steps of one and one',1)]:
            grid(x,60,21,21,4,2,lambda i,j:i%k==0)
            arrow((x,60),(x+21*k,60),rust);arrow((x,60),(x,39),rust)
            label(x,134,t)
        line(215,5,215,112,faint)
    elif name=='grid7':
        # Project (x,y,z) to (30x−24y, 9x+8y−17z) on the right.
        for x,y,a,b,c,e,t in [(59,110,41,0,0,-41,'Floor addresses'),(307,146,30,-25,-24,-43,'Lifted grid')]:
            for i in range(3):
                for j in range(3):
                    X=x+i*a+j*c;Y=y+i*b+j*e
                    if i<2:line(X,Y,X+a,Y+b,gray,.9)
                    if j<2:line(X,Y,X+c,Y+e,gray,.9)
            for i,j in [(0,0),(1,0),(0,1),(1,1),(2,0),(0,2),(1,2),(2,1),(2,2)]:
                X=x+i*a+j*c;Y=y+i*b+j*e
                key={(0,0):'O',(2,0):'R',(0,2):'S'}.get((i,j))
                dot(X,Y,rust if key else teal,3.6 if key else 2.3)
                if key:label(X+(12 if i else -13),Y+4,key)
            label(x+41 if not b else x+2,166,t,teal)
    elif name=='parity7':
        grid(127,72,27,27,4,2,lambda i,j:(i+j)%2==0)
        for s in [-1,1]:arrow((127,72),(154,72+27*s),rust)
        for i,(k,t) in enumerate([(teal,'Same parity'),(faint,'Mixed parity'),(rust,'Allowed steps')]):
            dot(282,41+32*i,k,4);label(351,45+32*i,t)
    elif name=='halve7':
        for x,v,t in [(61,(50,50),'A and B   /   area 2'),(299,(0,50),'A and −V   /   area 1')]:
            cell(x,64,(50,-50),v)
            for i in range(3):
                for j in [-1,0,1]:dot(x+i*50,64+j*50,gray,2.2)
            arrow((x,64),(x+50,14));arrow((x,64),(x+v[0],64+v[1]),rust)
            label(x+40,143,t)
        arrow((189,64),(242,64),gray)
    elif name=='tile7':
        for x,t,s in [(100,'One cell',0),(324,'After a shear',1)]:
            for j in [-1,0,1]:
                for i in range(-3,3):
                    if -3<=i+s and i+s+1<=3:
                        cell(x+i*29,52+j*29,(29,0),(29*s,29),gold if i==-1 and not j else pale)
            for i in range(-3,4):
                for j in range(-1,3):dot(x+i*29,52+j*29,ink,2)
            label(x,128,t)
    elif name=='compare7':
        table([['View','12','13','23','Sum'],['Absolute area','1','3','2','—'],['Square','1','9','4','14']],[138]+[73]*4)
    elif name=='slide7':
        line(18,29,408,29,gray)
        for j in range(-2,4):
            x=196+64*j
            line(210,127,x,29,faint,.75);dot(x,29,teal,3.5)
        line(210,29,210,127,rust,1)
        arrow((210,127),(196,29));arrow((210,127),(274,127),ink)
        label(196,14,'Nearest tip',teal);box(216,68,50,17,cream);label(241,80,'Altitude',rust,10);label(231,146,'A',ink)
        dot(210,127,ink,3.2)
    elif name=='round7':
        line(32,53,398,53,gray)
        for i in range(11):
            x=44+34*i
            line(x,49,x,57,gray)
            if i%5==0:dot(x,53,teal,4);label(x,79,100+i//5)
        arrow((248,24),(248,50),rust);label(248,14,'101 + 1/5',rust)
    elif name=='loop7':
        for x,w,t in [(63,120,'Shorter first'),(215,135,'Within half a step?'),(371,99,'Reduced')]:
            box(x-w/2,9,w,34,pale if x!=371 else gold);label(x,30,t)
        arrow((124,26),(146,26));arrow((284,26),(320,26));label(302,16,'Yes',teal,9)
        arrow((215,44),(215,75),rust);label(232,62,'No',rust,10)
        box(126,77,178,31,pale);label(215,97,'Slide the longer arrow')
        line(126,92,63,92,rust);arrow((63,92),(63,44),rust)
    elif name=='alt7':
        cell(122,118,(117,0),(50,-103))
        arrow((122,118),(239,118),ink);arrow((122,118),(172,15))
        line(172,15,172,118,rust,1.5)
        line(172,109,181,109,rust);line(181,109,181,118,rust)
        label(131,65,'b',teal,14);label(186,60,'h',rust,14)
        label(147,136,'At most a/2',rust,10);label(229,136,'a',ink,14)
    elif name in ('rows7','disks7'):
        # Equal to the Gram data (3,1,5) of C and U, in an orthonormal chart.
        x=210;y=h/2;a=49;q=a/3;alt=a*sqrt(14)/3;b=hypot(q,alt)
        if name=='rows7':
            a=30;q=a/3;alt=a*sqrt(14)/3;b=hypot(q,alt)
            for j in range(-2,3):
                line(47,y-j*alt,367,y-j*alt,faint,.8)
                label(397,y-j*alt+4,'n = '+str(j),gray)
        disk(x,y,b,rust,pale)
        if name=='disks7':disk(x,y,a,teal,cream)
        for j in range(-2,3):
            for i in range(-6,7):
                X=x+i*a+j*q;Y=y-j*alt
                if 46<X<368 and 6<Y<h-6:dot(X,Y,ink,2.5)
        arrow((x,y),(x+a,y));arrow((x,y),(x+q,y-alt),rust)
        label(x+a-6,y+17,'A',teal);label(x+q+14,y-alt+2,'B',rust)
    elif name=='thin7':
        disk(215,83,51,teal,pale)
        for j in [-1,0,1]:
            line(20,83+j*69,410,83+j*69,faint)
            for i in range(-11,12):dot(215+69/sqrt(17)*i,83+j*69,ink if j else teal,2.7)
        arrow((215,83),(215,14),rust);label(283,44,'Another row',rust)
    elif name=='twins7':
        for x,a,b,t in [(106,13,65,'1 by 5'),(323,13*sqrt(5),13*sqrt(5),'Equal sides')]:
            cell(x,75,(a,0),(0,-b),gold)
            grid(x,75,a,b,int(88/a),int(68/b),lambda i,j:True)
            label(x,166,t)
    elif name=='hex7':
        x,y,a=215,84,67
        disk(x,y,a,teal,pale)
        for i,j in [(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]:
            dot(x+a*(i+j/2),y-j*a*sqrt(3)/2,ink,3.6)
        arrow((x,y),(x+a,y));arrow((x,y),(x+a/2,y-a*sqrt(3)/2),rust)
        line(x+a/2,y-a*sqrt(3)/2,x+a/2,y,gray,1)
        dot(x,y,ink,3);label(301,88,'A',teal);label(258,15,'B',rust)
        label(103,81,'Six shortest');label(103,97,'arrows')
    elif name=='cost7':
        table([['Basis','Squared area','Squared tensor norm'],['U, W','14','256 050'],['U, V','14','50'],['C, U','14','15']],[98,140,192])
    else:raise ValueError(name)
