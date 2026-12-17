"""Directed determinant pairings. A path runs from the lower copy number to the higher."""
from math import pi,cos,sin
sizes38=dict(twin38=150, bracket38=145, two38=150, signs38=148,
             local38=149, routes38=172, four38=196, test38=165,
             agree38=143, alternate38=144, order38=142, double38=170,
             count38=137, fade38=158, end38=149)
MATCH38={'A':((0,1),(2,3)),'B':((0,2),(1,3)),'C':((0,3),(1,2))}


def draw38(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    def arrow(x,y,X,Y,color=teal):
        line(x,y,X,Y,color,1.7)
        for i in (-1,1):line(X,Y,X-6,Y+3*i,color,1.7)

    def arc(l,r,y,h,color,cut=False):
        # The two B arcs intersect at the midpoint between the inner ports.
        for i in range(60):
            def point(j):
                t=pi*j/60
                return (l+(r-l)*(1-cos(t))/2,y-h*sin(t))
            if cut and 18<=i<22:continue
            line(*point(i),*point(i+1),color,1.65)
        for dx,dy in [(-5,-5),(3,-6)]:
            line(r,y-3,r+dx,y-3+dy,color,1.5)

    def row(x,y,w,code,title,h=27):
        label(x-40,y+3,title,ink)
        for j,(a,b) in enumerate(MATCH38[code]):
            arc(x+a*w,x+b*w,y,h*(.52 if code=='C' and j else 1),
                teal if not j else rust,code=='B' and j==1)
        for i in range(4):dot(x+i*w,y,ink,2.5)

    if name=='twin38':
        for j,vals in enumerate([('0','0','0','0'),('1','1','1','−1')]):
            x=105+220*j
            for i in range(4):
                for k in range(4):
                    u=x-52+26*i
                    v=6+26*k
                    box(u,v,24,24,(rust if vals[i]=='−1' else teal) if k==i and j else pale)
                    if k==i:label(u+12,v+16,vals[i],cream if j else ink)
            label(x,132,['Empty','Four lamps'][j])
    elif name=='bracket38':
        for i,(a,b,t) in enumerate([(1,1,'0'),(1,2,'+1'),(2,1,'−1'),(2,2,'0')]):
            x=53+108*i
            for k,n in enumerate((a,b)):
                u=x-34+68*k
                box(u-12,26,24,30,pale)
                label(u,45,n,ink,12)
            arrow(x-18,41,x+18,41)
            label(x,96,t,rust if i==2 else teal,15)
        label(215,130,'Weight of a directed wire')
    elif name=='two38':
        for j in range(2):
            x=110+j*210
            box(x-31,26,62,117,pale)
            label(x,15,'Copy '+str(j+1))
            for i,v in enumerate(('1212','2121')[j]):
                label(x,47+28*i,v,ink,13)
        for i,s in enumerate(('+','−','+','−')):
            y=43+28*i
            arrow(148,y,281,y,teal if s=='+' else rust)
            label(49,y+4,'Slot '+str(i+1))
            label(381,y+4,s,ink,14)
    elif name=='signs38':
        table([['Copies read in order','Wire signs','Contribution'],
               ['1111, 2222','+ + + +','2'],['2222, 1111','− − − −','2'],
               ['1212, 2121','+ − + −','1'],['2121, 1212','− + − +','1']],[172,124,134])
    elif name=='local38':
        for i,x in enumerate((101,329)):
            label(x,19,['Before','After'][i])
            for j,t in enumerate([('u','v'),('Mu','Mv')][i]):
                a=x-67+j*134
                box(a-24,48,48,36,pale)
                label(a,71,t,ink,13)
            arrow(x-37,66,x+37,66)
            label(x,119,['det[u  v]','det[Mu  Mv]'][i])
        line(215,10,215,133,gray,.7)
    elif name=='routes38':
        for i in range(4):label(118+81*i,14,'Copy '+str(i+1))
        for i,k in enumerate('ABC'):row(118,54+i*51,81,k,k,28)
    elif name in ('four38','double38'):
        for j,word in enumerate(('AAAA','ABBA') if name=='four38' else ('ABAB','ABBA')):
            x=68+218*j
            label(x+59,15,word,ink,12)
            for i in range(4):label(x+39*i,35,i+1,gray,10)
            for i,code in enumerate(word):row(x,(69+38*i if name=='four38' else 62+32*i),39,code,code,20)
    elif name=='test38':
        table([['Copy','Slot 1','Slot 2','Slot 3','Slot 4','Score'],
               ['1','1','1','1','1','a'],['2','2','2','2','2','d'],
               ['3','2','2','2','2','d'],['4','1','1','1','1','a']],[70,72,72,72,72,72])
    elif name=='agree38':
        table([['Digits','A','B','C','B − A'],
               ['1122','0','1','1','1'],['1212','1','0','−1','−1'],
               ['1221','−1','−1','0','0']],[102,78,78,78,94])
    elif name=='alternate38':
        table([['Exchange','New A','New B','Effect on A B − B A'],
               ['1 and 2','−A','B − A','Reverses sign'],
               ['2 and 3','B','A','Reverses sign'],
               ['3 and 4','−A','B − A','Reverses sign']],[102,77,77,174])
    elif name=='order38':
        table([['Pair list','Digits','A','B'],
               ['First positions','1122','0','1'],['Second positions','1212','1','0']],[159,107,82,82])
    elif name=='count38':
        table([['Rows in order','Column orders','Signed sum'],
               ['11, 12, 21, 22','24','D'],['12, 11, 21, 22','24','D'],
               ['All 24 orders','24 each','24D']],[167,139,124])
    elif name=='fade38':
        table([['Address','After squeeze','Extra factor','Final score'],
               ['1111','√2','1','√2'],['1112','√2','s²','√2 s²'],
               ['1212','1','1','1'],['2121','1','1','1'],['2222','√2','1','√2']],[98,122,110,100])
    elif name=='end38':
        table([['s','Extra weight','Squared length'],
               ['1','2','8'],['1/2','1/8','6.125'],['1/4','1/128','6.0078125'],
               ['1/8','1/2048','6.00048828125']],[86,152,192])
