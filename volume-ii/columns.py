"""Two copies of a map, their determinants and active products."""
from math import sin,cos,atan2
column_sizes = dict(lost22=151,routes22=141,blocks22=175,signs22=125,
    flip22=167,repeat22=137,touch22=162,loss22=142,count22=120,wire22=130,
    active22=199,avoid22=155,binary22=142)

def draw_columns(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    def cell(x,y,t,k=pale,w=34,z=12):
        box(x-w/2,y-14,w,28,k)
        label(x,y+4,t,cream if k in (teal,ink,rust) else ink,z)
    def arrow(x,y,u,v,k=teal):
        line(x,y,u,v,k,2)
        a=atan2(v-y,u-x)
        for b in (a-.45,a+.45):line(u,v,u-7*cos(b),v-7*sin(b),k,2)
    if name=='lost22':
        for x in (30,272):
            line(x,114,x+136,114,gray);line(x,114,x,12,gray)
            dot(x,114,ink,3);label(x-9,128,'0',gray,10)
        arrow(30,114,69,75)
        arrow(30,114,147,114,rust)
        line(69,75,147,114,gray)
        label(73,60,'(1, 1)',teal)
        label(147,131,'(3, 0)',rust)
        arrow(272,114,386,57)
        label(380,42,'(6, 3)',teal)
        arrow(184,76,238,76,ink);label(211,65,'X',ink,13)
        label(96,148,'Two inputs',ink);label(340,148,'One image',ink)
    elif name=='routes22':
        for i,(x,t) in enumerate([(100,'First column'),(330,'Second column')]):
            label(x,16,t,ink,13)
            for j in range(2):
                cell(x-67,53+32*j,'egfh'[2*i+j],teal if not i else ink)
                cell(x+67,53+32*j,'PRQS'[2*i+j],teal if not i else ink)
            arrow(x-39,69,x+39,69)
            label(x,57,'X',teal,14)
            label(x,125,['P = ae + bg','Q = af + bh'][i],gray)
        line(215,22,215,122,pale,2)
    elif name=='blocks22':
        for i in range(4):
            x=143+i*48
            label(x,15,'egfh'[i],ink,13)
            label(98,42+33*i,'PRQS'[i],ink,13)
            for j in range(4):
                active=i//2==j//2
                cell(x,38+33*j,'abcd'[2*(j%2)+i%2] if active else '0',
                     (teal if i<2 else ink) if active else pale,44)
        label(213,173,'Input columns grouped in pairs',gray)
    elif name=='signs22':
        table([['Upper block','Lower block','Signed product'],
               ['ad','ad','a squared times d squared'],['ad','-bc','-abcd'],
               ['-bc','ad','-abcd'],['-bc','-bc','b squared times c squared']],[115,115,200])
    elif name=='flip22':
        for x,w in ((57,76),(254,148)):
            y=111
            box(x,y-74,w,74,pale)
            line(x,y-74,x+w,y-74,gray);line(x+w,y-74,x+w,y,gray)
            dot(x,y,ink,3);label(x-10,y+12,'0',gray,10)
            arrow(x,y,x+w,y,teal if x==57 else rust)
            arrow(x,y,x,y-74,rust if x==57 else teal)
            label(x,24,'(0, 1)',rust if x==57 else teal)
            label(x+w,y+18,'(1, 0)' if x==57 else '(2, 0)',teal if x==57 else rust)
            label(x+w/2,155,'Signed area 1' if x==57 else 'Signed area -2',ink,12)
        arrow(157,72,216,72,ink);label(187,60,'X',ink)
    elif name=='repeat22':
        for n,x in enumerate([65,200,355],1):
            width=36*n
            box(x-width/2,59-width/2,width,width,pale)
            for i in range(n):
                a=x-width/2+i*36;b=59-width/2+i*36
                box(a+1,b+1,34,34,teal)
                label(a+18,b+22,'X',cream,13)
            label(x,133,['-2','4','-8'][n-1],ink,13)
    elif name=='touch22':
        for j,x in enumerate((105,325)):
            line(x-88,91,x+88,91,gray)
            line(x,18,x,143,gray)
            label(x+93,95,'t',gray)
            label(x+42,15,'t' if not j else 't squared',teal)
            def pt(t):return x+76*t,91-(48*t if not j else 62*t*t)
            for i in range(-30,30):
                line(*pt(i/30),*pt((i+1)/30),teal,2)
            dot(x,91,rust,4)
            label(x-10,105,'0',ink,10)
            label(x,158,'One column' if not j else 'Two columns',ink)
    elif name=='loss22':
        for x,t,entries in [(109,'Diagonal (1, 0)','ef00'),(321,'Diagonal (0, 0)','0000')]:
            label(x,19,t,ink,12)
            for i,v in enumerate(entries):
                cell(x-22+44*(i%2),51+32*(i//2),v,teal if v!='0' else pale,41)
            label(x,124,'Rank 2' if x==109 else 'Rank 0',teal,13)
    elif name=='count22':
        table([['Diagonal','Modulus','Choices per column','Total outputs'],
               ['(1, 9)','3','3 times 1','9'],['(3, 3)','3','1 times 1','1'],
               ['(1, 9)','9','9 times 1','81'],['(3, 3)','9','3 times 3','81']],[90,81,142,117])
    elif name=='wire22':
        for j,t in enumerate('egfh'):
            y=18+j*31
            line(55,y,164,64,gray)
            cell(42,y,t)
        cell(164,64,'b(Y)',teal,62)
        arrow(198,64,263,64);label(230,50,'times c',gray)
        line(277,110,400,18,ink,2)
        for i in range(-2,3):dot(338+23*i,64-17.25*i,rust if i==0 else teal,4)
        label(325,87,'0',rust);label(377,108,'Line of w',ink)
    elif name=='active22':
        table([['Product','Left factor','Value','Contribution before routing'],
               ['1','a + d','1','e + h'],['2','c + d','1','e'],['3','a','1','f - h'],
               ['4','d','0','0'],['5','a + b','0','0'],['6','c - a','0','0'],
               ['7','b - d','-1','-(g + h)']],[77,100,68,185])
    elif name=='avoid22':
        line(39,39,389,132,gray,1.6)
        line(39,119,389,119,teal,2)
        dot(144,67,ink,3);label(132,56,'0',gray)
        arrow(144,67,238,92,rust);label(246,84,'u',rust,13)
        arrow(144,67,81,119,teal);label(72,110,'v',teal,13)
        label(135,140,'G(v) = -1',teal)
        label(313,91,'Multiples of u',gray)
        dot(340,119,rust,3)
    elif name=='binary22':
        line(155,32,155,108,rust,2)
        line(155,32,276,32,teal,2)
        for i in range(2):
            for j in range(2):
                x=155+121*i;y=108-76*j
                dot(x,y,teal if j else ink,5)
                label(x+(-30 if i==0 else 30),y+4,'(%d, %d)'%(i,j),ink)
        label(215,15,'Second coordinate 1',teal)
        label(215,138,'Here u = (0, 1)',rust)
