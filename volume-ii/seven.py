"""Coefficient boards and substitutions for the two-by-two product."""
seven_sizes=dict(six17=114,letters17=112,routes17=138,share17=115,seven17=191,
                 probe17=133,twice17=153,silence17=111,shear17=99,ledger17=116,
                 audit17=132,recur17=122,leak17=139,layers17=121)
products17=[('1','(a + d)(e + h)','P, S'),('2','(c + d)e','R, -S'),
            ('3','a(f - h)','Q, S'),('4','d(g - e)','P, R'),
            ('5','(a + b)h','-P, Q'),('6','(c - a)(e + f)','S'),
            ('7','(b - d)(g + h)','P')]
def draw_seven(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    def tile(x,y,w,h,t,col=pale,z=12):
        box(x,y,w,h,col)
        label(x+w/2,y+h/2+z*.34,t,cream if col in (ink,teal,rust) else ink,z)
    def grid(x,y,w,vals,title,axes=None,hot=(),bad=()):
        n=int(len(vals)**.5)
        label(x,y-(29 if axes else 11),title,teal,12)
        x-=n*w/2
        for i,v in enumerate(vals):
            a,b=divmod(i,n)
            col=rust if i in bad else gold if i in hot else pale if str(v) in ('0','') else teal
            tile(x+b*w,y+a*w,w-1,w-1,v,col,11 if w<30 else 14)
        if axes:
            for j in range(n):
                label(x-12,y+(j+.5)*w+3,axes[0][j],gray,10)
                label(x+(j+.5)*w,y-8,axes[1][j],gray,10)
    if name in ('six17','letters17'):
        for j,x in enumerate([65,215,365]):
            grid(x,30,36,(['0200','0030','6000'] if name=='six17' else ['abcd','efgh','PQRS'])[j],['X','Y','XY'][j],hot=[[1],[2],[0]][j] if name=='six17' else ())
        label(140,71,'x',ink,15)
        label(290,71,'=',ink,15)
    elif name in ('routes17','leak17'):
        boards=[[0,6],[1,7],[8,14],[9,15]]
        def board(x,w,i,extra=False):
            grid(x,47,w,[1 if j in boards[i] or (extra and j==6) else '' for j in range(16)],'PQRS'[i],('abcd','efgh'),bad=[6] if extra else ())
        if name=='routes17':
            for j in range(4):board(60+105*j,20,j)
        else:
            board(110,22,0)
            board(320,22,1,True)
            label(215,95,'bg',rust)
            line(201,91,132,91,gray,1)
            line(229,91,322,91,gray,1)
    elif name=='share17':
        for y,first,last in [(10,'a + d','P'),(67,'e + h','S')]:
            tile(19,y,85,34,first)
            line(104,y+17,160,55,teal)
            line(270,55,326,y+17,teal)
            tile(326,y,85,34,last,gold)
        tile(160,36,110,38,'one product',ink)
    elif name=='seven17':
        table([['Row','Scalar product','Destinations'],*products17],[65,211,154])
    elif name=='probe17':
        grid(216,42,22,[int(i%5==0) for i in range(16)],'selected tests',('PQRS',['ae','af','ce','cf']))
    elif name=='twice17':
        grid(88,52,33,'1236','H')
        grid(303,41,26,'1200360000120036','coefficient board',('acbd','efgh'))
    elif name=='silence17':
        table([['Question','First weight','Subtract','Result'],['P - 2Q','2','2 x 1','0'],['R - 3Q','3','3 x 1','0'],['S + Q','-1','-1 x 1','0']],[120,120,105,85])
    elif name=='shear17':
        table([['Column','Original','Supplied'],['First','e, g','e + \u03bbf,  g + \u03bbh'],['Second','f, h','f, h']],[116,115,199])
    elif name=='ledger17':
        table([['Action','Removed','At most left'],['Combine outputs','1','r - 1'],['Solve for f and h','2','r - 3'],['Solve for c and d','2','r - 5']],[204,103,123])
    elif name=='audit17':
        table([['Stage','Temporary test','Permanent choice'],['Outputs','Find a term at Q','Eliminate it'],['Y lists','a = b = e = g = 0','Solve for f, h'],['X lists','a = b = 0','Solve for c, d'],['Final','Check ae + bg','Keep a, b, e, g']],[90,167,173])
    elif name=='recur17':
        table([['Side','Ordinary','Seven per block'],['2','8','7'],['4','64','49'],['8','512','343']],[99,144,187])
    elif name=='layers17':
        table([['Inner label','P','Q','R','S'],['1','ae','af','ce','cf'],['2','bg','bh','dg','dh']],[130,75,75,75,75])
