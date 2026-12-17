"""Chapter 33 figures. Indices on cube drawings are in switch order."""
sizes33=dict(lamps33=125,grams33=114,mix33=116,faces33=143,hidden33=114,
    squeeze33=131,area33=151,orthogonal33=124,ripple33=106,detour33=137,
    axes33=146,stages33=139,fair33=142,logs33=124,gap33=143,still33=104,four33=127)

def draw33(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    from itertools import product
    from math import hypot, log
    def arrow(x,y,X,Y,k=teal):
        n=hypot(X-x,Y-y)
        a,b=(X-x)/n,(Y-y)/n
        line(x,y,X,Y,k,1.7)
        for s in (-3,3):line(X,Y,X-6*a+s*b,Y-6*b-s*a,k,1.7)
    def board(x,y,values,gram=False):
        for i,t in enumerate(values):
            X=x+(i%2-.5)*30
            Y=y+30*(i//2)
            k=pale if t=='0' else rust if gram and i in (1,2) else teal
            box(X-14,Y-14,28,28,k)
            label(X,Y+4,t,ink if k==pale else cream,11)
    def cube(x,axis=None,lit=None):
        def pt(i,j,k):return x-47+64*i+30*k,101-64*j-24*k
        for a in product((0,1),repeat=3):
            for j in range(3):
                if a[j]:continue
                b=list(a);b[j]=1
                k=gray if axis is None or j==axis else (teal,rust)[a[axis]]
                line(*pt(*a),*pt(*b),k,.9 if k==gray else 2.3)
        for a in product((0,1),repeat=3):
            if axis is not None:dot(*pt(*a),(teal,rust)[a[axis]],3)
            elif a in lit:dot(*pt(*a),teal,6)
            else:dot(*pt(*a),gray,1.8)
    if name=='lamps33':
        for j,x in enumerate((63,148,282,367)):
            board(x,38,'0001' if j==3 else '1000')
            label(x,105,'UV'[j%2])
        line(215,12,215,112,gray,.7)
    elif name=='grams33':
        for x,t,s in [(106,'1111','Repeated position'),(324,'1001','Separate positions')]:
            board(x,27,t,True);label(x,96,s)
    elif name=='mix33':
        table([['Direction','Repeated','Separate'],['0 degrees','1','1'],['45 degrees','2','1'],['90 degrees','1','1']],[140,145,145])
    elif name=='faces33':
        for i in range(3):
            cube(72+i*143,i)
            label(72+i*143,129,'Switch '+str(i+1))
    elif name=='hidden33':
        for i,(t,s) in enumerate([('1111','Original'),('2000','After turn'),(('1/2','0','0','0'),'After t = 1/2')]):
            x=60+155*i
            board(x,24,t,True);label(x,99,s)
            if i!=2:arrow(x+44,39,x+110,39)
    elif name=='squeeze33':
        for i,(s,m,n) in enumerate([('t = 1',4,1),('t = 1/√2',2,2),('t = 1/2',1,4)]):
            y=8+42*i
            label(51,y+17,s);box(105,y,54*m,27,teal);box(106+54*m,y,54*n,27,ink)
            label(105+27*m,y+17,m,cream);label(106+54*m+27*n,y+17,n,cream)
            label(400,y+17,m+n,rust)
    elif name=='area33':
        for x,a,b,h in [(17,126,51,72),(294,95.247,0,95.247)]:
            line(x+b,116-h,x+b+a,116-h,gray)
            line(x+a,116,x+b+a,116-h,gray)
            arrow(x,116,x+a,116);arrow(x,116,x+b,116-h,rust)
            if b:
                for j in range(9):line(x+b,116-8*j,x+b,112-8*j,gray,1)
                label(x+60,135,'U',teal)
                label(x+13,70,'V',rust)
                label(x+b+28,83,'Height')
            else:label(x+47,136,'Equal area')
        arrow(213,77,265,77,ink)
    elif name=='orthogonal33':
        table([['Step','a','b','c','Trace','Area²'],['Start','5','3','5','10','16'],['Turn','8','0','2','10','16'],['Squeeze','4','0','4','8','16']],[92,61,61,61,75,80])
    elif name=='ripple33':
        for i in range(3):
            x=72+i*143
            board(x,20,('4','0','0','1/4'),True);label(x,92,'Switch '+str(i+1))
    elif name=='detour33':
        line(24,73,409,73,gray,.8)
        for x,y in [(62,73),(209,24),(365,112)]:dot(x,y,teal if x!=365 else rust,4)
        arrow(70,70,201,27)
        for j in range(10):line(216+14*j,28+8*j,223+14*j,32+8*j,rust,1.5)
        label(59,94,'Start');label(209,13,'First move');label(365,131,'Below start?',rust)
        label(313,56,'?',rust,16)
    elif name=='axes33':
        for x,a,b in [(85,57,57),(284,114,28.5)]:
            arrow(x,109,x+a*.8,109-a*.6)
            arrow(x,109,x-b*.6,109-b*.8,rust)
            line(x+6.4,104.2,x+1.6,97.8,gray)
            line(x+1.6,97.8,x-4.8,102.6,gray)
            label(x+a*.8+14,113-a*.6,'u' if x==85 else 'Au',teal)
            label(x-b*.6-16,113-b*.8,'v' if x==85 else 'Av',rust)
            label(x+16,135,'Unit pair' if x==85 else 'Lengths t and 1/t')
        arrow(165,75,224,75,ink)
    elif name=='stages33':
        for j,s in enumerate(['Rotate','Squeeze','Rotate']):
            x=100+j*134
            label(x,15,s)
            for i in range(3):
                y=29+i*36
                if not j:label(24,y+16,'ABC'[i])
                box(x-43,y,86,25,teal if j==1 else pale)
                label(x,y+17,['r, 1/r','s, 1/s','t, 1/t'][i] if j==1 else 'Turn',cream if j==1 else ink)
                if j<2:arrow(x+49,y+13,x+84,y+13)
    elif name=='fair33':
        cube(109,lit=[(0,0,0),(1,1,1)])
        cube(321,lit=[a for a in product((0,1),repeat=3) if sum(a)%2==0])
        label(109,129,'Two shares of 1/2');label(321,129,'Four shares of 1/4')
    elif name=='logs33':
        table([['Switch','Position 1','Position 2','Mean'],['First','log r','−log r','0'],['Second','log s','−log s','0'],['Third','log t','−log t','0']],[94,118,118,100])
    elif name=='gap33':
        def p(z):return 42+115*z,112-76*(z-1-log(z))
        line(42,6,42,112,gray,1)
        line(42,112,408,112,gray,1)
        for i in range(12,301):
            line(*p(i/100),*p((i+1)/100),teal,2)
        for j in range(4):label(42+j*115,131,j)
        label(410,131,'z');dot(157,112,rust,4)
        label(213,25,'z − 1 − log z',teal)
    elif name=='still33':
        table([['Address','First','Second','Third','Total'],['111','2','1/2','1','1'],['222','1/2','2','1','1']],[94,83,87,83,83])
    elif name=='four33':
        table([['Address','Before','Multiplier','After'],['111','4','t³','√2'],['122','1','1/t','√2'],['212','1','1/t','√2'],['221','1','1/t','√2']],[98,94,140,98])
