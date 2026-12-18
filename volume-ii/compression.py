"""Part IX vector illustrations in the Volume II drawing system."""
from math import cos,sin,pi,comb,atan2
sizes9=dict.fromkeys('slips76 tiles76 first77 peak77 band78 pack78 last79 hundred79 turn80 arc80 sign80 pair81 svd81 needle82 slant82 lights83 three84 box84 joint84 tree85 wires85 groups85 rate85'.split(),135)
def draw9(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    def vec(x,y,X,Y,k=teal):
        line(x,y,X,Y,k,2)
        a=atan2(Y-y,X-x)
        for b in (a-.52,a+.52):line(X,Y,X-8*cos(b),Y-8*sin(b),k,2)
    def path(P,k=teal,t=1.4):
        for a,b in zip(P,P[1:]):line(*a,*b,k,t)
    def tile(x,y,w,s,k=pale):
        box(x,y,w-2,22,k);label(x+(w-2)/2,y+15,s,cream if k in (teal,rust,ink) else ink)
    def caps(a,b):
        label(106,128,a,teal);label(324,128,b,rust)
    def chart(x,base,ww,hh,vals,choose):
        dx=ww/len(vals)
        for i,v in enumerate(vals):
            h=hh*v/max(vals)
            box(x+i*dx,base-h,dx*.92,h,choose(i))
        line(x,base,x+ww,base,gray,.7)
    if name in ('slips76','lights83'):
        for j,vals in enumerate([[1,1,0,0,'−2'],[1,'−1','−1',1,0] if name=='slips76' else [1,1,0,0,'−1']]):
            y=31+48*j
            label(43,y+15,(['Before','After'] if name=='slips76' else ['Six units','Three units'])[j])
            for i,v in enumerate(vals):
                x=94+65*i
                if not j:label(x+28,17,'ABCDE'[i])
                on=i in ([0,4] if not j else [0,1,2])
                color=teal if on else gold if v else pale
                if name=='lights83':color=rust if v=='−2' else teal if v else pale
                tile(x,y,58,v,color)
        label(215,126,'Green drawers are kept' if name=='slips76' else 'Three nonzero positions in each column')
    elif name=='tiles76':
        for j,x in enumerate([61,279]):
            for i in range(16):
                on=i//4<3 and (j or i%4<3)
                box(x+i%4*23,6+i//4*23,21,21,teal if on else pale)
        caps('9 of 16','12 of 16')
    elif name=='first77':
        for i in range(6):
            x=37+61*i;tile(x,6,54,'E',teal)
            for j in range(2):
                line(x+26,30,x+12+28*j,63,rust)
                tile(x+28*j,65,26,'AB'[j],gold)
        label(215,118,'Choose one position, then either letter')
    elif name=='peak77':
        for j,x in enumerate([12,230]):
            chart(x,91,188,81,[comb(6,i)*(2**i if not j else .5**i) for i in range(7)],lambda i:rust if i==[4,2][j] else teal)
            for i in range(7):label(x+13+27*i,107,i)
        caps('Number of addresses','Total squared weight')
    elif name=='band78':
        for j,w in enumerate([108,66,36]):
            y=18+34*j;box(70,y-9,290,18,pale);box(215-w,y-9,w*2,18,teal)
            line(215,y-9,215,y+9,cream);label(32,y+4,['n','4n','16n'][j])
        label(215,125,'Mean charge H   ·   narrowing tolerances')
    elif name in ('last79','pack78','groups85'):
        if name=='pack78':
            for i,ws in enumerate([[72,116,112,94],[49,49,49,49,49,49,49,51]]):
                x=18
                for j,w in enumerate(ws):
                    tile(x,15+i*46,w,str(j+1),teal if j%2==0 else gold);x+=w
            label(215,119,'At least 1/8 per piece   ·   at most eight pieces')
        elif name=='last79':
            for i,(t,n,k) in enumerate([('Earlier',9,9),('Last tie',12,7),('Later',14,0)]):
                y=10+32*i;label(45,y+15,t)
                for j in range(n):box(95+j*23,y,21,21,teal if j<k else pale)
            label(215,126,'One price throughout the last tie')
        else:
            for i,n in enumerate((11,8,5)):
                y=5+33*i;label(43,y+15,'Type '+'ABC'[i])
                for j in range(n):box(92+25*j+10*(j//4),y,23,21,gold if j%4==0 else teal)
            label(215,124,'Groups of at most four   ·   keep the gold roots')
    elif name=='hundred79':
        vals=[comb(100,h)*3**(100-h) for h in range(51)]
        chart(11,98,408,90,vals,lambda i:teal if i<35 else gold if i==35 else rust)
        for h in [0,10,20,25,30,35,40,50]:label(15+8*h,115,h)
        label(343,24,'Last layer kept',rust);vec(326,32,295,76,rust)
    elif name in ('turn80','arc80','sign80','svd81','needle82'):
        for j,x in enumerate([80,298]):
            y=59 if name in ('sign80','needle82') else 98
            if name=='needle82':
                a,b=(42,42) if not j else (74,18)
                path([(x+14+a*cos(t*pi/60),y+b*sin(t*pi/60)) for t in range(121)])
                vec(x+14,y,x+14+a,y,ink);vec(x+14,y,x+14,y-b,rust)
            else:
                line(x-46,y,x+92,y,gray,.7);line(x,y+8 if y>80 else y+49,x,6,gray,.7)
                if name=='turn80':vs=[(30 if not j else 0,82)]
                if name=='arc80':vs=[(30,82),(60,82)] if j else [(30,82)]
                if name=='sign80':vs=[(45,61),(-45,61)] if not j else [(45,61)]
                if name=='svd81':vs=[(0,52),(90,52)] if not j else [(0,86),(90,29)]
                if name in ('arc80','turn80'):path([(x+82*cos(t*pi/180),y-82*sin(t*pi/180)) for t in range(91)],pale,3)
                for i,(angle,r) in enumerate(vs):vec(x,y,x+r*cos(angle*pi/180),y-r*sin(angle*pi/180),rust if i else teal)
        caps(*{'turn80':['Original axes','After the turn'],'arc80':['First desk','Both desks'],'sign80':['Signed scores','Positive square roots'],'svd81':['Input directions','Stretches 3 to 1'],'needle82':['Unit inputs','Stretched outputs']}[name])
    elif name=='pair81':
        for j,x in enumerate([61,279]):
            for i,v in enumerate([[1,0,0,1],[1,1,1,1]][j]):
                a=x+i%2*44;b=7+i//2*44
                box(a,b,42,42,teal if v and i in (0,3) else gold if v else pale)
                label(a+21,b+25,['1','0'][1-v] if not j else '1/2',cream if v and i in (0,3) else ink)
        caps('Target board','A product of two unit arrows')
    elif name=='slant82':
        vec(81,100,346,100,teal);vec(346,100,81,12,rust);vec(81,100,81,12,ink)
        label(46,58,'(0, 1)');label(216,122,'(m, 0)',teal);label(262,35,'(−m, 1)',rust)
    elif name in ('three84','box84'):
        for j,x in enumerate([69,288]):
            for i in range(4):
                y=11+43*(i//2);a=x+i%2*43
                if name=='three84':
                    v=int(i//2+i%2+j==1)
                    box(a,y,41,41,teal if v else pale);label(a+20,y+25,v,cream if v else ink)
                else:
                    k=teal if i==0 and j==0 else gold if i+j in (1,2) and j==0 or i==0 else rust
                    box(a,y,41,41,k);label(a+20,y+25,i%2+i//2+j,ink if k==gold else cream)
        caps('First slice','Second slice')
        if name=='box84':label(215,53,'Charges')
    elif name=='joint84':
        for i in range(3):
            label(42,27+34*i,'Desk '+str(i+1))
            for j,t in enumerate([1,0,2,2,1,0]):tile(93+54*j,12+34*i,49,2 if t==i else 1,teal if t==i else pale)
        label(215,129,'One second setting per visit')
    elif name=='tree85':
        pts=[(215,16),(115,60),(315,60),(63,105),(167,105),(263,105),(367,105)]
        for i in range(1,7):
            x,y=pts[(i-1)//2];a,b=pts[i]
            length=((a-x)**2+(b-y)**2)**.5
            u,v=14*(a-x)/length,14*(b-y)/length
            line(x+u,y+v,a-u,b-v,teal,2)
        for i,(x,y) in enumerate(pts):box(x-13,y-12,26,24,gold if not i else pale);label(x,y+4,i+1)
    elif name=='wires85':
        for j in range(2):
            pts=[(105,20)]+[(27+i*31,92) for i in range(6)] if not j else [(244+i*27,58) for i in range(7)]
            for i in range(1,7):line(*pts[0 if not j else i-1],*pts[i])
            for i,p in enumerate(pts):dot(*p,rust if not i else teal,5)
        caps('One busy parent','One long path')
    elif name=='rate85':
        line(61,9,61,102,gray);line(61,102,407,102,gray)
        path([(61,17),(278,102),(406,102)],teal,3)
        for x,y in [(61,17),(278,102)]:dot(x,y,rust)
        label(37,21,'H');label(60,123,'0');label(278,123,'H/2');label(382,123,'budget')
        label(266,34,'coefficient rate',teal)
    else:raise ValueError(name)
