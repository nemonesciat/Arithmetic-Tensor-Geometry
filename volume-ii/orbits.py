"""Binary coordinates for Chapter 29. Matrices here run across rows."""
from itertools import product, permutations
from recipe import terms

I=(1,0,0,1)
S=(0,1,1,0)
T=(1,1,0,1)
def transpose(M):
    a,b,c,d=M
    return a,c,b,d
def mul(M,N):
    a,b,c,d=M
    e,f,g,h=N
    return tuple(v%2 for v in (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h))
def inv(M):
    a,b,c,d=M
    assert (a*d-b*c)%2
    return d,b,c,a
GL=[M for M in product((0,1),repeat=4) if (M[0]*M[3]-M[1]*M[2])%2]
base=tuple(tuple(tuple(x%2 for x in row) for row in (transpose(l),r,transpose(w))) for l,r,w in terms)
def act(g,rows=base):
    A,B,C=g
    return tuple((mul(mul(B,D),inv(A)),mul(mul(C,E),inv(B)),mul(mul(A,W),inv(C))) for D,E,W in rows)
def cost(rows):
    return tuple(sum(sum(row[j]) for row in rows)-k for j,k in enumerate((7,7,4)))
def matrix_text(m):
    a,b,c,d=m
    return f'{a}{b} / {c}{d}'
def tag(m):
    def value(v):
        a,b,c,d=m
        x,y=v
        return ((a*x+b*y)%2,(c*x+d*y)%2)
    pts=dict(u=(1,0),v=(0,1),w=(1,1))
    return ''.join(next(k for k,v in pts.items() if value(v)==(v if flag else (0,0))) for flag in (True,False))

orbit_sizes=dict(corners29=115,order29=156,fix29=132,routes29=113,classes29=135,
    rulers29=121,arrows29=121,choices29=101,trace29=122,action29=118,ranks29=98,
    project29=133,cycles29=173,orbit29=146,labels29=106,recognize29=103,
    cost29=108,weight29=116,heavy29=135,triad29=130)

def draw_orbit(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    def arrow(a,b,c,e,k=teal):
        from math import hypot
        u=hypot(c-a,e-b);x=(c-a)/u;y=(e-b)/u
        line(a,b,c,e,k,1.7)
        for s in [-1,1]:line(c,e,c-6*x+s*3*y,e-6*y-s*3*x,k,1.7)
    def square(x,y,r,marks,diag=False):
        p=[(x-r,y-r),(x+r,y-r),(x+r,y+r),(x-r,y+r)]
        box(x-r,y-r,2*r,2*r,pale)
        for j in range(4):line(*p[j],*p[(j+1)%4])
        if diag:line(*p[0],*p[2],rust)
        if len(marks)==2:line(*p[marks[0]],*p[marks[1]],rust,2)
        for j in marks:dot(*p[j],rust,4.5)
    def tile(x,y,t,w=87,k=pale):
        box(x-w/2,y-12,w,24,k);label(x,y+4,t,cream if k in (ink,teal) else ink,11)
    def board(x,y,m,w=26):
        for j,t in enumerate(m):
            a=x+(j%2-.5)*w;b=y+26*(j//2)
            box(a-w/2+1,b,w-2,24,teal if t else pale);label(a,b+16,t,cream if t else gray)
    if name=='corners29':
        for j in range(4):
            x=55+106*j;square(x,47,29,[j]);label(x,101,'Position '+str(j+1))
    elif name=='order29':
        for y,marks,moves in [(40,[0,1,2],'sr'),(116,[0,1,0],'rs')]:
            for j,t in enumerate(marks):square(52+159*j,y,23,[t])
            for i,v in enumerate(moves):
                x=131+i*159;arrow(x-38,y,x+38,y);label(x,y-10,v)
    elif name=='fix29':
        square(75,58,36,[0,1,2,3]);square(211,58,36,[0]);square(349,58,36,[0],True)
        for x,t in [(75,'Orbit'),(211,'Identity'),(349,'Reflection')]:label(x,119,t)
    elif name=='routes29':
        tile(50,54,'Start x');tile(380,54,'Finish y')
        for y,t in [(22,'g'),(86,'s then g')]:
            arrow(98,54,158,y);tile(215,y,t,98,teal);arrow(269,y,331,54)
    elif name=='classes29':
        for j,p in enumerate([(0,1),(1,2),(2,3),(3,0),(0,2),(1,3)]):
            square(35+67*j+(21 if j>=4 else 0),55,21,p)
        line(275,12,275,116,gray);label(133,105,'Neighbors');label(352,105,'Opposites')
    elif name=='rulers29':
        table([['Setting','Allowed moves','What survives'],['Plane','Rotations about zero','Length'],['Rational direction','Nonzero rescaling','Projective height'],['Integer matrix','Unimodular changes','Smith steps']],[123,178,129])
    elif name=='arrows29':
        for j,t in enumerate(['u','v','w']):
            x=78+137*j
            tile(x,18,'u goes to '+t,111,teal)
            for i,b in enumerate(k for k in 'uvw' if k!=t):
                a=x-31+62*i;line(x,30,a,65);tile(a,78,'v to '+b,56)
        label(215,112,'Two possibilities for each first choice',ink)
    elif name=='choices29':
        for j,t in enumerate(['C','B','A']):
            x=66+149*j;tile(x,26,t,92,teal);label(x,62,'6 choices')
        for x in [141,290]:label(x,33,'x',ink,15)
        label(215,91,'216 triples',teal,12)
    elif name=='trace29':
        for x,t,v in [(72,'Coefficients','pqrs'),(215,'Board D','prqs'),(358,'Input X','abcd')]:
            label(x,15,t);board(x,26,v)
        arrow(113,51,173,51);label(142,40,'Flip',gray,10)
        label(285,55,'x',ink,14);label(215,106,'Trace = pa + qb + rc + sd',ink,12)
    elif name=='action29':
        table([['Board','On the left','On the right','Result'],['D','B','inverse(A)','B D inverse(A)'],['E','C','inverse(B)','C E inverse(B)'],['W','A','inverse(C)','A W inverse(C)']],[74,100,112,144])
    elif name=='ranks29':
        table([['Term','Left rank','Right rank','Output rank'],['1','2','2','2'],['2 through 7','1','1','1']],[107,102,106,115])
    elif name=='project29':
        for j,(x,y) in enumerate([('w','w'),('u','0'),('v','w')]):
            a=76+139*j
            tile(a,21,x,62);arrow(a,37,a,76)
            tile(a,93,y,62,teal if y!='0' else gold)
        label(215,126,'Action of P(w, u)',ink)
    elif name=='cycles29':
        table([['Product','D','E','W','Order']]+[[str(n),*map(tag,z),''.join(tag(m)[0] for m in z)]
             for n,z in enumerate(base[1:],2)],[88,74,74,74,120])
    elif name=='orbit29':
        for j in range(36):
            x=21+33*(j%12);y=12+33*(j//12)
            box(x,y,28,28,pale)
            for k in range(6):dot(x+6+8*(k%3),y+10+8*(k//3),teal if j else rust,2.7)
        label(215,130,'One box per collection, one dot per change',ink,11)
    elif name=='labels29':
        table([['Observer keeps','Group size','Stabilizer','Orbit'],['Collection','216','6','36'],['Numbered terms','216','1','216']],[149,94,100,87])
    elif name=='recognize29':
        for j,t in enumerate(['A = I','B = D','C = ED']):
            x=73+j*142;tile(x,29,t,117,teal)
            line(x,42,215,68,gray)
        tile(215,82,'Compare all seven terms',234)
    elif name=='cost29':
        table([['Recipe','Left','Right','Outputs','Total'],['Original','5','5','8','18'],['Middle shear','7','7','8','22']],[125,70,75,90,70])
    elif name=='weight29':
        for j,(m,t) in enumerate([([1,0,0,0],'1 x 1'),([1,1,0,0],'1 x 2'),([1,0,1,0],'2 x 1'),([1,1,1,1],'2 x 2')]):
            x=56+106*j;board(x,12,m);label(x,90,t+' = '+str(sum(m)))
    elif name=='heavy29':
        for j,weights in enumerate(((1,1,2),(1,2,1))):
            x=43+215*j;label(x+58,13,['Same label','Different labels'][j])
            for a,wa in enumerate((1,1,2)):
                for b,wb in enumerate(weights):
                    tile(x+18+b*40,34+a*26,wa*wb,38,gold if a==b else pale)
            label(x+58,121,['Remove 6','Remove 5'][j],teal)
    elif name=='triad29':
        for j,s in enumerate(['uuu','uuv','uvw']):
            x=74+j*141;pts=[(x,20),(x-42,83),(x+42,83)]
            for i,p in enumerate(pts):line(*p,*pts[i-1],rust if s[i]!=s[i-1] else gray,2)
            for v,p in zip(s,pts):
                dot(*p,teal,11);label(p[0],p[1]+4,v,cream)
            label(x,116,str([18,22,24][j])+' additions',ink)
