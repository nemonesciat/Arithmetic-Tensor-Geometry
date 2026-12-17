"""Signed pair coordinates for Chapter 24, in lexicographic order."""
from itertools import combinations
from reportlab.graphics.shapes import Polygon
area_sizes=dict(swap24=137,shadows24=134,pairs24=185,mixed24=124,
    routes24=121,survive24=106,count24=120,dial24=116,reverse24=122,
    intersection24=152,sign24=122,prime24=140,divisors24=128)
pairs=list(combinations(range(4),2))
names=[str(i+1)+str(j+1) for i,j in pairs]
def compound(a):
    return [[a[i][u]*a[j][v]-a[i][v]*a[j][u] for u,v in pairs] for i,j in pairs]
swap=[[int((i+2)%4==j) for j in range(4)] for i in range(4)]

def draw_area(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    def poly(points,k):
        d.add(Polygon([a for x,y in points for a in (x,d.height-y)],fillColor=k,strokeColor=teal,strokeWidth=1.3))
    def board(x,y,rows):
        for i,row in enumerate(rows):
            for j,v in enumerate(row):
                a=x+j*30;b=y+i*28
                box(a,b,28,26,teal if v else pale)
                label(a+14,b+17,v,cream if v else gray,12)
    def arrow(x,y,u,v,k=teal):
        from math import hypot
        r=hypot(u-x,v-y);a=(u-x)/r;b=(v-y)/r
        line(x,y,u,v,k,2)
        for s in [-1,1]:line(u,v,u-7*a+s*4*b,v-7*b-s*4*a,k,2)
    if name=='swap24':
        for j in range(2):
            x=112+206*j
            label(x,13,['Test 1','Test 2'][j])
            for s in range(2):
                board(x-75+s*91,32,[[int(i==j and k==s) for k in range(2)] for i in range(2)])
                label(x-46+s*91,110,['Input','Returned'][s],teal)
            arrow(x-10,59,x+23,59,rust)
    elif name in ('shadows24','reverse24'):
        for j,x in enumerate((82,296)):
            y=90
            line(x-22,y,x+89,y,gray);line(x,y+13,x,7,gray)
            if name=='shadows24' and j==0:
                dot(x,y,rust,5);label(x+19,y-10,'0',rust)
            else:
                poly([(x,y),(x+62,y),(x+62,y-62),(x,y-62)],pale)
                t=j if name=='reverse24' else 0
                u=x+62*t;v=y-62*t
                arrow(u,v,x+62*(1-t),v);arrow(u,v,u,y-62*(1-t),rust);dot(u,v,ink,3)
            label(x+27,117,(['Plane 12','Plane 34'] if name=='shadows24' else ['Original pair','Both reversed'])[j])
    elif name=='pairs24':
        a=compound(swap)
        label(53,20,'Out / In',gray)
        for i,t in enumerate(names):
            label(115+50*i,20,t,ink)
            label(53,45+i*25,t,ink)
            for j,v in enumerate(a[i]):
                x=115+j*50;y=41+i*25
                box(x-24,y-11,48,23,teal if v==1 else rust if v else pale)
                label(x,y+4,v,cream if v else gray)
    elif name=='mixed24':
        table([['Rows','12','13','14','23','24','34'],['First side','1, 2','1, 0','1, 0','2, 0','2, 0','0, 0'],
               ['Second side','0, 0','0, 1','0, 2','0, 1','0, 2','1, 2'],['Area','0','1','2','2','4','0']],[100]+[55]*6)
    elif name=='routes24':
        for i,t in enumerate(names):
            x=52+65*i
            line(215,21,x,58,teal);line(x,58,215,99,rust)
            box(x-18,46,36,24,pale);label(x,62,t)
        label(215,14,'Two input arrows',teal,12);label(215,116,'Shadow in rows 1 and 4',rust,12)
    elif name=='survive24':
        table([['Input','First image','Second image','Area'],['12','(1, 2, 0, 0)','(2, 4, 0, 0)','0'],
              ['13','(1, 2, 0, 0)','(0, 0, 1, 2)','5']],[70,142,148,70])
    elif name=='count24':
        for q,r in enumerate((4,3,2,1)):
            x=57+q*105
            for i,j in pairs:
                a=x+22*(j-2);b=24+22*i
                dot(a,b,teal if j<r else pale,8)
                label(a,b+3,str(i+1)+str(j+1),cream if j<r else gray,8)
            label(x,96,'Rank '+str(r),ink);label(x,115,'1 pair' if r==2 else str(r*(r-1)//2)+' pairs',teal)
    elif name=='dial24':
        table([['Pairs','Factor','t = 3/4','t = 1/2'],['UV, UD, VD','1','1','1'],
               ['UI, VI, DI','4t - 3','0','-1']],[143,105,91,91])
    elif name=='intersection24':
        o=(166,74);u=(147,0);v=(-65,-51);w=(-65,51)
        for k,col in [(v,pale),(w,gold)]:
            poly([o,(313,74),(313+k[0],74+k[1]),(101,74+k[1])],col)
        arrow(*o,313,74,rust);dot(*o,ink,3)
        label(188,15,'Plane 12',teal);label(188,144,'Plane 13',ink)
        label(356,78,'Line 1',rust,12);label(151,78,'0')
        label(88,26,'2');label(88,129,'3')
    elif name=='sign24':
        for x,t in [(75,'b'),(215,'c'),(355,'d')]:
            line(215,18,x,92);dot(x,92,teal,5);label(x,113,t)
        dot(215,18,ink,5);label(231,17,'a')
        line(80,92,210,92,rust,2);label(145,108,'bc = 1',rust)
        for x,t in [(116,'ab'),(237,'ac'),(313,'ad')]:label(x,49,t+' = 1',ink)
    elif name=='prime24':
        for x,t,r in [(82,'X modulo 2',2),(286,'A modulo 2',4)]:
            label(x,13,t);board(x-15*r,22 if r==4 else 50,[[int(i==j and i%2==0) for j in range(r)] for i in range(r)])
    elif name=='divisors24':
        table([['Size','A smallest nonzero product','GCD'],['1','1','1'],['2','1 x 1','1'],
              ['3','1 x 1 x 2','2'],['4','1 x 1 x 2 x 2','4']],[78,262,90])
