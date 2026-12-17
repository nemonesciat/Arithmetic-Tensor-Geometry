"""Vector figures for the real 2 by 2 by 2 action in Chapter 32."""
sizes32=dict(press32=178,moves32=137,det32=121,weights32=151,ray32=118,
             three32=117,half32=125,law32=122,bill32=127,choose32=139,
             corner32=125,star32=162,turn32=126,rotate32=115,balance32=140,shares32=138)

def draw32(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    from math import hypot,cos,pi
    def arrow(x,y,X,Y,k=teal):
        r=hypot(X-x,Y-y)
        a,b=(X-x)/r,(Y-y)/r
        line(x,y,X,Y,k,1.7)
        for s in (-3,3):line(X,Y,X-6*a+s*b,Y-6*b-s*a,k,1.7)
    def board(x,y,entries,w=34):
        for i,t in enumerate(entries):
            a=x+(i%2-.5)*w;b=y+32*(i//2)
            k=pale if t=='0' else rust if t in ('h','v','b/2','−1') else teal
            box(a-w/2+1,b-15,w-2,30,k)
            label(a,b+4,t,ink if k==pale else cream,12)
    if name=='press32':
        line(15,142,415,142,gray,.7)
        for j,t in enumerate((1,2,4)):
            x=70+145*j;w=32/t;h=32*t
            box(x-w/2,142-h,w,h,pale)
            for s in [-1,1]:line(x+s*w/2,142-h,x+s*w/2,142,teal,1.8)
            for y in [142-h,142]:line(x-w/2,y,x+w/2,y,rust,2)
            label(x+30,145-h/2,t,teal)
            label(x,164,['1','1/2','1/4'][j],rust)
    elif name=='moves32':
        for j,(a,b,c,e) in enumerate([(44,0,32,-44),(22,0,0,-88),(0,-44,-44,0)]):
            x=72+143*j-(a+c)/2;y=100
            for i in (0,1):
                line(x+i*c,y+i*e,x+i*c+a,y+i*e+b,teal,2)
                line(x+i*a,y+i*b,x+i*a+c,y+i*b+e,rust,2)
            dot(x,y,ink,3)
            dot(x+a,y+b,teal,2.6)
            dot(x+c,y+e,rust,2.6)
            matrix='ABC'[j]
            label(x+a+19,y+b+4,matrix+'e',teal)
            label(x+c-18,y+e+4,matrix+'f',rust)
            label(72+143*j,125,['A   /   Shear','B   /   Stretch','C   /   Turn'][j])
    elif name=='det32':
        for j,s in enumerate(['1001','1101','2001']):
            x=72+j*143
            board(x,29,s);label(x,103,'det = '+s[0])
    elif name=='weights32':
        table([['Copies of f','Addresses','Multiplier','As t shrinks'],
               ['0','111','t³','Shrinks'],['1','211, 121, 112','t','Shrinks'],
               ['2','122, 212, 221','1/t','Grows'],['3','222','1/t³','Grows']],[88,144,88,110])
    elif name=='ray32':
        line(32,58,405,58,gray,1)
        for j,x in enumerate((32,76,120,208,384)):
            dot(x,58,rust if not j else teal,5)
            label(x,83 if j%2==0 else 40,['0','W/8','W/4','W/2','W'][j])
        arrow(374,23,228,23);label(300,14,'toward zero',teal)
    elif name=='three32':
        for i,(s,t) in enumerate([('det U','a'),('det V','c'),('det(U + V)','a + b + c')]):
            x=72+143*i
            box(x-61,9,122,28,teal);label(x,28,s,cream,12)
            arrow(x,40,x,72)
            label(x,95,t,ink,13)
    elif name=='half32':
        board(95,44,('a','b/2','b/2','c'),50)
        for j in (0,1):
            y=44 if not j else 104
            if j:line(70,95,70,y,rust,1.2)
            line(151 if not j else 70,y,195,y,rust,1.2)
            label(231,y+4,'bxy / 2',rust,12)
            line(267,y,320,61,teal,1.4)
        label(352,65,'bxy',teal,14)
    elif name=='law32':
        table([['Move','Effect on F','Factor on Δ'],['First plane','Scale by det A','(det A)²'],
               ['Second plane','Scale by det B','(det B)²'],['Third plane','Change variables','(det C)²']],[118,181,131])
    elif name=='bill32':
        table([['t','det A','det B','det C','Product','Δ'],
               ['1','1/2','−2','−2','2','4'],['1/2','1','−1','−1','1','1'],['1/4','2','−1/2','−1/2','1/2','1/4']],[58,75,75,75,83,64])
    elif name=='choose32':
        line(42,69,202,69,gray,.7);line(120,5,120,132,gray,.7)
        arrow(120,69,165,9,rust);arrow(120,69,180,114)
        line(126,61,134,67,gray);line(134,67,128,75,gray)
        dot(120,69,ink,3)
        label(198,19,'(x, y)',rust);label(208,129,'(y, −x)',teal)
        board(325,49,('y','−x','x','y'),47)
        label(325,120,'det = 1')
    elif name=='corner32':
        for x,s,t in [(111,'rsuv','U'),(319,'h000','V')]:
            board(x,34,s,44)
            label(x,108,t,ink,13)
    elif name=='star32':
        def pos(i,j,k):return (68+87*i+41*k,130-87*j-31*k)
        from itertools import product
        for p in product((0,1),repeat=3):
            for i in range(3):
                if p[i]:continue
                q=list(p);q[i]=1
                line(*pos(*p),*pos(*q),gray if sum(p) else teal,.8 if sum(p) else 3)
        for p in product((0,1),repeat=3):
            dot(*pos(*p),rust if sum(p)==0 else teal if sum(p)==1 else pale,5)
        for x,y,s in [(68,150,'111'),(155,150,'211'),(43,47,'121'),(128,94,'112')]:label(x,y,s)
        for j,(s,t) in enumerate([('111','t³'),('211','t'),('121','t'),('112','t')]):
            y=30+29*j
            label(275,y,s);arrow(303,y-4,343,y-4);label(371,y,t,rust if not j else teal,13)
    elif name=='turn32':
        for x,s,t in [(51,'0110','U'),(143,'0001','V'),(287,('0','−1','−1','0'),'New U'),(379,'1000','New V')]:
            board(x,32,s)
            label(x,109,t)
        arrow(187,48,243,48,rust)
    elif name=='rotate32':
        line(40,57,400,57,gray,.9)
        for j in range(60):
            line(50+5.5*j,57-36*cos(pi*j/60),50+5.5*(j+1),57-36*cos(pi*(j+1)/60),teal,2)
        for x,y,s in [(50,21,'b'),(215,57,'0'),(380,93,'−b')]:
            dot(x,y,rust);label(x,y+19 if y>57 else y-10,s)
        label(217,104,'One possible path',gray,10)
    elif name=='balance32':
        for i in range(50):
            def p(j):return 64+6*j,104-80*j*(50-j)/625
            line(*p(i),*p(i+1),teal,2)
        line(64,104,364,104,gray,.9);line(214,24,214,104,rust,.8)
        for i,s in [(0,'0 + 2'),(25,'1 + 1'),(50,'2 + 0')]:
            dot(*p(i),rust);label(p(i)[0],126,s)
        label(214,14,'Product = 1',rust)
    elif name=='shares32':
        for j,(s,m,n) in enumerate([('D',1,1),('W',2,1),('W after squeeze',1.5,4/3)]):
            y=9+43*j
            label(66,y+16,s);box(137,y,91*m,26,teal);box(138+91*m,y,91*n,26,ink)
            label(137+45.5*m,y+17,['1','2','3/2'][j],cream)
            label(138+91*m+45.5*n,y+17,['1','1','4/3'][j],cream)
