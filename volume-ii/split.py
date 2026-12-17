"""Signed steps, residue boards and grouped products for Part II."""
from math import sin,cos,pi
split_sizes=dict(walk15=94,miss15=180,nearest15=98,board15=119,period15=102,
                 omit15=134,minor15=146,compare15=91,balls15=139,product15=94,
                 extra16=111,boards16=146,powers16=95,count16=125,relative16=111,
                 wire16=104,labels16=134,rank16=110,block16=161)

def draw_split(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    def tile(x,y,w,h,t,col=pale,z=12):
        box(x,y,w,h,col)
        label(x+w/2,y+h/2+z*.33,t,cream if col in (ink,teal,rust) else ink,z)
    def circle(x,y,r,k):
        for i in range(80):
            a,b=2*pi*i/80,2*pi*(i+1)/80
            line(x+r*cos(a),y+r*sin(a),x+r*cos(b),y+r*sin(b),k,1.5)
    def grid(cx,y,rows,s,title,mark=None,axes=None):
        left=cx-len(rows)*s/2
        label(cx,y-(29 if axes else 10),title,teal,12)
        for i,row in enumerate(rows):
            if axes:
                label(left-13,y+(i+.5)*s+4,axes[i],gray,10)
                label(left+(i+.5)*s,y-7,axes[i],gray,10)
            for j,v in enumerate(row):
                col=mark(i,j) if mark else teal if v else pale
                tile(left+s*j,y+s*i,s-2,s-2,v,col,11)
    def arrow(x,y,u,v,k):
        line(x,y,u,v,k,2)
        h=6 if u>x else -6
        for dy in (-4,4):line(u,v,u-h,v+dy,k,2)
    if name in ('walk15','nearest15'):
        start=0 if name=='walk15' else 8
        line(40,51,390,51,gray)
        for j in range(5):
            x=55+j*80
            dot(x,51,rust if j==3 else teal if j%4==0 else gray,5 if j in (0,3,4) else 2)
            label(x,73,start+j)
        if not start:
            arrow(55,17,375,17,teal)
            label(215,12,'+4',teal)
        else:
            arrow(55,33,290,33,teal)
            label(175,23,'+3',teal)
        arrow(375,33,301,33,rust)
        label(336,28,'-1',rust)
    elif name=='miss15':
        for j in range(6):
            x=134+27*j
            y=152-27*j
            line(x,17,x,152,pale)
            line(134,y,269,y,pale)
            label(x,169,j,gray,10)
            label(117,y+3,j,gray,10)
        for x in (134,242):
            for y in (152,44):dot(x,y,teal,4)
        circle(215,71,27,rust)
        line(215,71,242,44,ink,2)
        dot(215,71,rust)
        label(159,88,'(3,3)',rust)
        line(175,84,210,73,rust,1)
        label(297,39,'(4,4)',teal)
        line(246,44,276,38,teal,1)
        label(313,116,'radius 1',rust)
        line(234,91,283,111,rust,1)
        label(285,156,'x',ink)
        label(134,10,'y',ink)
    elif name=='board15':
        for x,t,r in [(68,'E',[[3,6],[-5,2]]),(215,'V',[[4,4],[-4,0]]),(362,'U',[[-1,2],[-1,2]])]:
            grid(x,32,r,37,t,lambda i,j:gold if j else pale)
        label(141,74,'=',ink,17)
        label(288,74,'+',ink,17)
    elif name=='period15':
        for j in range(13):
            x=35+30*j
            y=70-25*min(j%4,4-j%4)
            if j:line(x-30,prev,x,y,teal,1.6)
            dot(x,y,teal,3)
            label(x,89,j,gray,10)
            prev=y
        for j in range(3):label(13,74-25*j,j)
    elif name in ('omit15','minor15'):
        eye=[[int(i==j) for j in range(5)] for i in range(5)]
        if name=='omit15':
            grid(110,25,eye,21,'target')
            eye[4][4]=0
            grid(320,25,eye,21,'four terms',lambda i,j:gold if i==j==4 else teal if i==j else pale)
        else:
            eye[1][3]=1
            grid(110,28,eye,22,'parities',lambda i,j:rust if (i,j)==(1,3) else gold if i==3 or j==3 else teal if i==j else pale)
            arrow(185,81,236,81,gray)
            grid(334,52,[[int(i==j) for j in range(4)] for i in range(4)],22,'retained',axes='1235')
    elif name=='compare15':
        table([['Steps','Sum','Euclidean','Maximum'],['1, 1, 1, 1','4','2','1']],[112,90,117,111])
    elif name=='balls15':
        for j,x in enumerate((69,215,361)):
            y=62
            for t in (-42,42):
                line(x+t,y-42,x+t,y+42,pale)
                line(x-42,y+t,x+42,y+t,pale)
            line(x-55,y,x+55,y,gray,1)
            line(x,y-55,x,y+55,gray,1)
            if j==1:circle(x,y,42,teal)
            else:
                pts=[(-42,0),(0,-42),(42,0),(0,42)] if j==0 else [(-42,-42),(42,-42),(42,42),(-42,42)]
                for (a,b),(u,v) in zip(pts,pts[1:]+pts[:1]):line(x+a,y+b,x+u,y+v,teal,1.8)
            dot(x+42,y-42,rust,4)
            label(x,133,['sum','Euclidean','maximum'][j])
    elif name=='product15':
        grid(212,32,[[3,4],[6,8]],30,'')
        for j in range(2):
            label(197+30*j,24,3+j,gray)
            label(168,51+30*j,1+j,gray)
    elif name=='extra16':
        table([['Address','A','B','X','Other five'],['Target','1','1','0','0'],['Device','1','1','3','0']],[105,67,67,67,124])
    elif name=='boards16':
        grid(117,40,[[1,1,3],[1,1,3],[3,3,9]],32,'device',lambda i,j:gold if max(i,j)==2 else pale,'ABX')
        grid(329,40,[[0,0,-1],[0,0,-1],[-1,-1,1]],32,'ordinary steps',lambda i,j:teal if i==j==2 else rust if max(i,j)==2 else pale,'ABX')
    elif name=='powers16':
        table([['Faults','1','2','3','4','5'],['Score','3','9','27','81','243'],['Step','-1','1','-1','1','-1']],[110,64,64,64,64,64])
    elif name in ('count16','wire16'):
        for i in range(27):
            k=sum(int(c=='2') for c in [str(i//9),str((i//3)%3),str(i%3)])
            x=42+(i//9)*141+(i%3)*21
            y=21+(i//3%3)*21
            if name=='count16':dot(x,y,[teal,gold,rust,ink][k],8)
            else:dot(x,y,teal if k==1 else pale,8)
        for j in range(3):label(63+141*j,91,'first '+ 'ABX'[j])
        if name=='count16':
            for j,k in enumerate([teal,gold,rust,ink]):
                dot(48+98*j,113,k,5)
                label(87+98*j,117,str(j)+(' fault' if j==1 else ' faults'),gray,10)
    elif name=='relative16':
        table([['Rounds','1','2','3','4'],['Wrong','1','5','19','65'],['Correct lights','2','4','8','16'],['Squared ratio','1/2','5/4','19/8','65/16']],[130,75,75,75,75])
    elif name=='labels16':
        grid(216,38,[[int(i==j) for j in range(4)] for i in range(4)],23,'matching questions',axes=['11','12','21','22'])
    elif name=='rank16':
        table([['Rounds','1','2','3','4'],['Labels','2','4','8','16'],['May omit','0','1','2','4'],['Terms','2','3','6','12']],[130,75,75,75,75])
    elif name=='block16':
        for k,x in enumerate([107,323]):
            grid(x,27,[['']*4 for _ in range(4)],26,['repeated block','fresh design'][k],lambda i,j:gold if i==3 or (not k and j==3) else teal)
            label(x,148,['9 kept, 7 omitted','12 kept, 4 omitted'][k])
