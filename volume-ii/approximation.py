"""Vector artwork for the W tensor and polynomial reconstruction."""
approx_sizes=dict(dark13=110,groups13=113,errors13=120,race13=86,minor13=106,
                  tangent13=153,normalize13=80,nested13=129,center13=119,
                  weights13=90,mixed13=120,three13=113,lagrange13=151,
                  bill13=130,words13=121,prices13=99,places13=72)

def draw_approx(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    def tile(x,y,w,h,t,color=pale,z=12):
        box(x,y,w,h,color)
        label(x+w/2,y+h/2+z*.34,t,cream if color in (ink,teal,rust) else ink,z)
    def pair(x,heading,values,emphasis):
        label(x,15,heading,teal,12)
        for k,v in enumerate(values):
            tile(x-38+39*(k%2),25+39*(k//2),37,37,v,gold if k in emphasis else pale,14)
    def curve(fn,a,b,x,y,k):
        for j in range(90):
            u=a+(b-a)*j/90
            v=a+(b-a)*(j+1)/90
            line(x(u),y(fn(u)),x(v),y(fn(v)),k,2)
    if name=='dark13':
        for i,(which,v) in enumerate([('first piece','100'),('second piece','-100'),('score','0')]):
            x=18+i*145
            label(x+51,20,which,teal)
            tile(x,32,102,61,v,[teal,rust,ink][i],20)
            if i<2:label(x+123,69,'+' if i==0 else '=',ink,17)
    elif name=='groups13':
        table([['On','Addresses','P(t)','Q(t)'],['0','111','1','0'],['1','211   121   112','t','1'],['2','221   212   122','t squared','t'],['3','222','t cubed','t squared']],[55,165,105,105])
    elif name=='errors13':
        pair(122,'third off',[0,1,1,'t'],[3])
        pair(308,'third on',[1,'t','t','t\u00b2'],[1,2,3])
    elif name=='race13':
        line(45,42,397,42,gray)
        for i in range(6):dot(45+332/2**i,42,teal,3.6)
        dot(45,42,rust,5)
        dot(45,42,cream,3.5)
        for x,t in [(45,'0'),(128,'d / 4'),(211,'d / 2'),(377,'d')]:label(x,68,t)
        label(207,20,'distance to the target',teal)
    elif name=='minor13':
        pair(116,'target     det = -1',[0,1,1,0],[1,2])
        pair(314,'example     det = 0',[1,2,2,4],[])
    elif name=='tangent13':
        x=lambda t:125+186*t
        y=lambda v:125-95*v
        line(43,125,377,125,ink,1.8)
        line(125,10,125,138,gray,1)
        for t in (1,.5):
            line(125,125,x(t),y(t*t),rust,1.5)
        curve(lambda t:t*t,-.42,1.1,x,y,teal)
        for t in [0,.5,1]:dot(x(t),y(t*t),ink,3.5)
        label(113,143,'0')
        line(221,102,241,110,gray,1)
        label(272,115,'(1/2, 1/4)',rust)
        label(348,34,'(1, 1)',rust)
        label(336,141,'tangent',ink)
        label(70,22,'(2,2,1)',gray)
        label(401,129,'(2,1,1)',gray)
    elif name=='normalize13':
        table([['First length','Second','Third','Product'],['3','4','2','24'],['300','1/25','2','24']],[115,105,105,105])
    elif name=='nested13':
        for j in range(3):
            x=29+142*j
            y=9
            w=98
            box(x,y,w,w,pale)
            for depth in range(j+1):
                w/=2
                line(x+w,y,x+w,y+2*w,cream,2)
                line(x,y+w,x+2*w,y+w,cream,2)
                if depth!=1:x+=w
                if depth==1:y+=w
                box(x,y,w,w,[gold,teal,ink][depth])
            label(78+142*j,124,['1/2','1/4','1/8'][j])
    elif name=='center13':
        table([['On','P(t)','P(-t)','Difference','C(t)'],['0','1','1','0','0'],['1','t','-t','2t','1'],['2','t squared','t squared','0','0'],['3','t cubed','-t cubed','2t cubed','t squared']],[48,92,92,106,92])
    elif name=='weights13':
        table([['Part','4C(1)','-C(2)','Sum','Divide by 3'],['W','4','-1','3','1'],['Z','4','-4','0','0']],[68,80,80,82,120])
    elif name=='mixed13':
        table([['First round','Second round','Coefficient'],['W','W','1'],['W','Z','u'],['Z','W','u'],['Z','Z','u squared']],[137,142,151])
    elif name=='three13':
        table([['Rule','15 f(1)','-6 f(4)','f(9)','Total / 10'],['1','15','-6','1','1'],['u','15','-24','9','0'],['u squared','15','-96','81','0']],[94,80,80,76,100])
    elif name=='lagrange13':
        x=lambda u:57+33*u
        y=lambda v:100-52*v
        f=lambda u:(u-4)*(u-9)/24
        line(57,7,57,134,gray,1)
        line(38,100,398,100,gray,1)
        curve(f,0,10,x,y,teal)
        for u in (0,1,4,9):
            dot(x(u),y(f(u)),rust if u==0 else ink)
            label(x(u),146,u)
        label(31,25,'3/2',rust)
        label(125,49,'(1, 1)')
        label(409,104,'u')
    elif name=='bill13':
        table([['Rounds','Samples','Per sample','Combined','Separate']]+[[str(n),str(n+1),str(2**n),str((n+1)*2**n),str(3**n)] for n in range(1,5)],[73,82,94,95,86])
    elif name=='words13':
        table([['Round one pair','Round two pair','Word selected'],['(1,2)','(1,2)','(1,1)'],['(1,2)','(1,1)','(1,2)'],['(1,1)','(1,2)','(2,1)'],['(1,1)','(1,1)','(2,2)']],[145,145,140])
    elif name=='prices13':
        for j,t in enumerate(['Exact rank','Border rank','Asymptotic rank']):
            tile(5+j*142,4,136,33,t,teal)
            tile(5+j*142,39,136,53,[3,2,2][j],gold if j==0 else pale,21)
    elif name=='places13':
        for j,t in enumerate(['Ordinary','At 2','At 3']):
            tile(5+j*142,1,136,29,t,ink)
            tile(5+j*142,32,136,37,['(4/9) to power m','(1/4) to power m','9 to power m'][j],gold if j==2 else pale)
