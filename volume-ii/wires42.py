from math import sin,cos,pi
sizes42=dict(ends42=140,aac42=184,visitors42=130,bills42=142,routes42=126,erase42=136,move42=124,room42=145,five42=224,reflect42=160,first42=122,names42=108,grid42=129,cut42=143,return42=103)
def draw42(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    def arc(x,X,y,h):
        def pt(i):
            t=pi*i/24
            return (X+x)/2-(X-x)/2*cos(t),y-h*sin(t)
        for i in range(24):line(*pt(i),*pt(i+1),teal,1.7)
    def row(y,word,dx=45,x=150):
        stack=[]
        for i,ch in enumerate(word):
            a=x+i*dx
            if ch=='1':stack.append(a)
            else:
                b=stack.pop()
                arc(b,a,y,10+4*(a-b)/dx)
            dot(a,y,ink,3.5)
    def seats(x,y,S):
        for i in range(1,7):
            box(x+i*22-9,y-10,19,21,gold if i in S else pale)
            label(x+i*22,y+4,i)
    if name=='ends42':
        for j in range(2):
            for i in range(3):
                y=16+18*i+j*71
                line(124,y,300,y)
                for t in [-4,4]:line(300,y,293,y+t)
                label(106,y+4,1+j)
                label(317,y+4,2-j)
            label(54,38+j*71,'111' if not j else '222',teal,14)
            label(373,38+j*71,'+1' if not j else '-1',rust,14)
    elif name=='aac42':
        for i,ch in enumerate('AAC'):
            y=35+55*i
            label(56,y+3,ch,rust,14)
            row(y,'1212' if ch=='A' else '1122',85,100)
            for j in range(4):label(100+85*j,y+17,1+j%2)
    elif name=='visitors42':
        for i in range(4):
            x=83+i*88
            label(x,19,'Column '+str(i+1))
            for j in range(2):
                box(x-29,32+42*j,58,37,gold if i%2==j else pale)
                label(x,55+42*j,'xy'[j]+str(i+1),ink,14)
    elif name=='bills42':
        table([['Left standing','First','Second','Third'],['1222','1122','1212','1221'],['2122','1122','2112','2121'],['2212','1212','2112','2211'],['2221','1221','2121','2211']],[130,100,100,100])
    elif name=='routes42':
        table([['Route','Pairs','1122','1212'],['A','12   34','0','1'],['B','13   24','1','0'],['C','14   23','1','-1']],[90,140,100,100])
    elif name=='erase42':
        seats(138,18,[1,3,5])
        for i,S in enumerate([[3,5],[1,5],[1,3]]):
            line(215,39,75+140*i,88)
            seats(-2+140*i,108,S)
    elif name=='move42':
        for i,S in enumerate(([2],[2,4],[],[4])):
            x,y=[(0,61),(138,20),(138,102),(276,61)][i]
            seats(x,y,S)
        for y in (25,97):
            line(146,61,177,53 if y==25 else 69)
            line(177,53 if y==25 else 69,204,39 if y==25 else 83)
            line(229,39 if y==25 else 83,284,61)
    elif name=='room42':
        table([['Visitors','Words','Bills','Room'],['2','2','1','1'],['4','6','4','2'],['6','20','15','5'],['8','70','56','14']],[106,108,108,108])
    elif name=='five42':
        for i,w in enumerate(['111222','112122','112212','121122','121212']):
            label(62,41+i*43,w,ink,13)
            row(38+i*43,w)
    elif name=='reflect42':
        for j,w in enumerate(['122112','211112']):
            x=19+212*j
            label(x+90,16,w,ink,13)
            line(x,102,x+180,102,gray,1)
            y=102
            for i,ch in enumerate(w):
                z=y+(-32 if ch=='1' else 32)
                line(x,y,x+30,z,rust if i<3 else teal,2)
                x+=30
                y=z
                dot(x,y,rust if i<3 else teal,3)
    elif name=='first42':
        table([['Drawing','First word','Reading at 2121'],['A','1212','1'],['C','1122','-1']],[115,125,190])
    elif name=='names42':
        for i,w in enumerate(['rst','rts','srt','str','trs','tsr']):
            for j,ch in enumerate(w):
                x=20+136*(i%3)+j*39
                y=11+48*(i//3)
                box(x,y,35,35,dict(r=gold,s=pale,t=ink)[ch])
                label(x+17,y+22,ch,cream if ch=='t' else ink,15)
    elif name=='grid42':
        table([['Slot','Copy 1','Copy 2','Copy 3','Copy 4','Word'],['1','1','2','1','2','1212'],['2','1','2','1','2','1212'],['3','1','2','1','2','1212']],[55,70,70,70,70,95])
    elif name=='cut42':
        for i in range(2):
            y=33+75*i
            label(53,y+4,'Copy '+str(1+2*i))
            label(377,y+4,'Copy '+str(2+2*i))
            for j in range(3):
                a=y+12*(j-1)
                b=a if j<2 else 165-a
                k=teal if j<2 else rust
                line(102,a,328,b,k,1.7)
                dot(102,a,k,3)
                dot(328,b,k,3)
    elif name=='return42':
        table([['Lamps','Rows of M','Twice det M'],['111  and  222','(0, 1)    (1, 0)','-2']],[140,160,130])
