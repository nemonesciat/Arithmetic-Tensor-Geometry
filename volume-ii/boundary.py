"""Chapter 30. Coordinates in each pair use the order 11, 21, 12, 22."""
from fractions import Fraction as Q
from itertools import product

signs=list(product((1,-1),repeat=2))
recipe30=[((1,0,0,1),Q(1,2)),((-1,0,0,1),Q(1,2)),((0,0,0,1),Q(-1))]
recipe30 += [((1,s,t,0),Q(s*t,4)) for s,t in signs]
def winning(i,j):
    return ''.join('abcd'[(i==k)+2*(j==k)] for k in range(3))
sizes30=dict(cubes30=154,slots30=100,maps30=99,fade30=143,boards30=137,
    mix30=108,disc30=116,rays30=123,cancel30=109,group30=140,general30=94,
    wins30=123,cubic30=110,list30=100,signs30=130,seven30=202,tri30=144,
    silent30=113,bills30=136)

def draw30(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    def arrow(x,y,X,Y,k=teal):
        from math import hypot
        r=hypot(X-x,Y-y)
        a,b=(X-x)/r,(Y-y)/r
        line(x,y,X,Y,k,1.6)
        for s in (-3,3):line(X,Y,X-6*a+s*b,Y-6*b-s*a,k,1.6)
    def tag(x,y,s,w=96,k=pale):
        box(x-w/2,y-12,w,24,k)
        label(x,y+4,s,cream if k in (ink,teal,rust) else ink)
    def cube(x,r,mode,score):
        def point(i,j,k):return x+r*(i+.47*k-.735),102-r*(j+.44*k)
        for a in product(range(2),repeat=3):
            for i in range(3):
                if a[i]==0:
                    b=list(a);b[i]=1
                    line(*point(*a),*point(*b),gray,1)
        for a in product(range(2),repeat=3):
            win=(sum(a) in (0,3) if mode=='D' else sum(a)==1)
            dot(*point(*a),teal if win else pale,6 if win else 3)
        if score:
            dot(*point(1,1,1),rust if score!='0' else pale,{'1':6,'1/4':4,'1/16':2.5,'0':3}[score])
            label(point(1,1,1)[0],17,score,rust)
        else:label(point(0,0,0)[0],119,'111',gray,10)
    def board(x,y,rows,w):
        for j,row in enumerate(rows):
            for i,s in enumerate(row):
                k=teal if s in '1a' else pale if s=='0' else ink
                tag(x+(i-(len(row)-1)/2)*w,y+j*26,s,w-2,k)
    if name=='cubes30':
        for x,s in [(110,'D'),(320,'W')]:
            cube(x,61,s,None);label(x,143,s,teal,14)
    elif name=='slots30':
        table([['Term','First','Second','Third'],['eee','Ae','Be','Ce'],['fff','Af','Bf','Cf']],[100,110,110,110])
    elif name=='maps30':
        table([['Column','First slot','Second slot','Third slot'],['e','p / (2t)','p','p'],['f','−q / (2t)','q','q']],[90,120,110,110])
    elif name=='fade30':
        for j,(s,t) in enumerate(zip(['1','1/4','1/16','0'],['t = 1','t = 1/2','t = 1/4','W'])):
            x=53+108*j;cube(x,50,'W',s);label(x,128,t)
    elif name=='boards30':
        for i,(m,n,s) in enumerate([('1000','0001','xy'),('0110','1000','−x²')]):
            x=104+222*i
            label(x,14,'DW'[i],teal,13)
            for u,t,k in [(x-39,m,'U'),(x+39,n,'V')]:
                board(u,40,[t[:2],t[2:]],26);label(u,96,k)
            label(x,122,'det = '+s,rust,12)
    elif name=='mix30':
        tag(47,53,'x, y',70)
        for y,s in [(23,'ax + cy'),(83,'bx + dy')]:
            arrow(85,53,141,y);tag(194,y,s)
            arrow(246,y,287,53)
        tag(359,53,'det(A) det(B) F',134,teal)
    elif name=='disc30':
        table([['Array','Determinant','(a, b, c)','Discriminant'],['D','xy','(0, 1, 0)','1'],['C(t)','−x² + t²y²','(−1, 0, t²)','4t²'],['W','−x²','(−1, 0, 0)','0']],[70,133,118,109])
    elif name=='rays30':
        for j,k in [(-1,teal),(1,rust)]:
            line(68,61,363,61+46*j,k)
            for n in range(5):dot(68+295/2**n,61+46*j/2**n,k,4)
            label(381,65+46*j,'X' if j<0 else 'Y',k)
            arrow(307,61+26*j,219,61+12*j,k)
        dot(68,61,ink,5);label(49,65,'0')
    elif name=='cancel30':
        for j,(s,n,k) in enumerate([('4 H(1)',4,4),('H(4)',1,4),('Difference',3,0)]):
            y=19+35*j;label(54,y+4,s)
            for i in range(n):tag(124+37*i,y,'W',33,teal)
            for i in range(k):tag(283+37*i,y,'Z',33,rust)
    elif name=='group30':
        for j,k in enumerate([teal,ink,rust]):
            for i in range(2):
                x=40+210*i+64*j;X=52+143*j+38*i
                line(x,40,X,98,k,1.6)
                tag(x,28,'ABC'[j]+str(i+1),43,k);tag(X,111,'ABC'[j]+str(i+1),35,k)
    elif name=='general30':
        for x,s,t in [(70,'Degree','nd'),(215,'Settings','nd + 1'),(360,'Terms per run','r to the power n')]:
            label(x,23,s);tag(x,58,t,128,teal)
    elif name=='wins30':
        table([['First / second','Player 1','Player 2','Player 3']]+[['Player '+str(i+1)]+[winning(i,j) for j in range(3)] for i in range(3)],[115,105,105,105])
    elif name=='cubic30':
        for y,s,t in [(26,'aad    ada    daa','3a²d'),(82,'abc    acb    bac    bca    cab    cba','6abc')]:
            tag(130,y,s,246);arrow(261,y,308,y);tag(367,y,t,105,teal)
    elif name=='list30':
        for i in range(3):
            for j,t in enumerate(['1','1','−1','0']):
                x=29+146*i+29*j
                label(x,20,'abcd'[j]);tag(x,47,t,27,[teal,teal,rust,pale][j])
            label(73+i*146,86,'a + b − c')
    elif name=='signs30':
        table([['s','t','Linear form','st']]+[[str(s),str(t),'a '+('+ b ' if s>0 else '− b ')+('+ c' if t>0 else '− c'),str(s*t)] for s,t in signs],[77,77,192,84])
    elif name=='seven30':
        table([['Row','a','b','c','d','Multiplier']]+[[str(i+1),*map(str,v),str(w)] for i,(v,w) in enumerate(recipe30)],[61,66,66,66,66,105])
    elif name=='tri30':
        rows=['dcba','c0a0','ba00','a000']
        for j,x in enumerate((95,335)):
            board(x,20,[r[::-1] if j else r for r in rows],28)
            label(x,133,'Reversed columns' if j else 'Original order')
        arrow(170,59,260,59)
    elif name=='silent30':
        for j in range(7):
            tag(41+j*58,40,'0' if j<3 else '1 term',53,pale if j<3 else teal)
        label(99,84,'Three silenced',rust);label(302,84,'At least four more',teal)
    elif name=='bills30':
        table([['Copies','Separate','Pairs','Interpolation']]+[[str(n),f'{3**n:,}',f'{7**(n//2):,}' if n>1 else '—',f'{(n+1)*2**n:,}'] for n in [1,2,4,16]],[73,119,112,126])
