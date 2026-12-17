from math import cos,sin,pi
sizes43=dict(chairs43=174,pack43=112,line43=138,rulers43=152,counts43=107,blocks43=174,signs43=123,ring43=188,opposite43=138,matrix43=181,square43=155,axes43=136,grow43=170,light43=130,double43=107,final43=98)
def draw43(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    def ring(x,y,r,seq,sz):
        pts=[(x+r*cos(i*pi/3),y+r*sin(i*pi/3)) for i in range(6)]
        for i,(a,b) in enumerate(pts):
            X,Y=pts[(i+1)%6]
            dx,dy=(X-a)*sz/r,(Y-b)*sz/r
            line(a+dx,b+dy,X-dx,Y-dy,teal if i%2==0 else rust,2.8)
        for i,(a,b) in enumerate(pts):
            box(a-sz,b-sz,2*sz,2*sz,gold if seq[i]=='P' else pale)
            label(a,b+4,seq[i],ink,12)
    if name=='chairs43':
        table([['Lamp','Address','Score']]+[[v,s,'1'] for v,s in zip('PABCD',['1111','1222','2122','2212','2221'])],[120,190,120])
    elif name=='pack43':
        for i in range(2):
            label(51,32+50*i,str(6+6*i)+' copies')
            for j,v in enumerate('PPABCD'*(i+1)):
                x=108+26*j+7*(j//6)
                box(x-12,13+50*i,24,30,gold if v=='P' else pale)
                label(x,32+50*i,v)
    elif name=='line43':
        line(56,65,374,65,ink,1.5)
        for x,s,t in [(56,'Q','2/3'),(162,'O',''),(374,'P','1/3')]:
            dot(x,65,rust if s=='O' else teal,5)
            label(x,43,s,ink,14)
            if t:label(x,103,'mass  '+t,teal,12)
        label(109,85,'1 part')
        label(268,85,'2 parts')
    elif name=='rulers43':
        for k in (1,2):
            x=95+52*k
            box(x-4,29,8,103,pale)
            label(x,20,['','1/6','1/3'][k],rust,12)
        for y,n in [(53,4),(112,6)]:
            label(43,y+4,str(n)+' pieces')
            line(95,y,407,y,ink)
            for i in range(n+1):
                x=95+312*i/n
                line(x,y-9,x,y+9,ink)
                if n==6 and i in (1,2):dot(x,y,rust,4)
            label(95,y+23,'0')
            label(407,y+23,'1')
    elif name=='counts43':
        table([['Lamps','Copies','One term','Whole sum'],['111, 222','2','+1','0'],['111, 222','4','-1','-2  (AAC)']],[110,90,110,120])
    elif name=='blocks43':
        table([['Lamp','First two','Last two']]+[[v,s[:2],s[2:]] for v,s in zip('PABCD',['1111','1222','2122','2212','2221'])],[120,155,155])
    elif name=='signs43':
        table([['Switches','Positive','Positive','Negative'],['1 and 2','P with C','P with D','A with B'],['3 and 4','P with A','P with B','C with D']],[106,108,108,108])
    elif name=='ring43':
        ring(126,94,81,'PCDPAB',14)
        for i,s in enumerate(['Switches 1 and 2','Switches 3 and 4']):
            line(244,70+i*46,275,70+i*46,[teal,rust][i],3)
            label(354,74+i*46,s)
    elif name=='opposite43':
        for i in range(3):
            ring(73+142*i,66,53,['P' if j%3==i else str(j+1) for j in range(6)],11)
    elif name=='matrix43':
        table([['Row','A','B','C','D','P','Target']]+[[str(i+1)]+[str(int(i==j)) for j in range(4)]+['1','1/2'] for i in range(4)]+[['Total']+['1']*6],[71,54,54,54,54,54,89])
    elif name=='square43':
        for i,x in enumerate((110,320)):
            for j,(a,b) in enumerate([(x-49,34),(x+49,34),(x-49,119),(x+49,119)]):
                if j%2==0:line(a+14,b,a+84,b)
                if j<2:line(a,b+14,a,b+71)
                box(a-14,b-14,28,28,gold if j==3 else pale)
                label(a,b+4,'-1' if i and j==3 else '1')
            label(x,80,'O',rust)
    elif name=='axes43':
        for i,x in enumerate((110,320)):
            for j in range(4):
                a=x-30+60*(j%2)
                b=32+45*(j//2)
                box(a-28,b-20,56,40,pale if i==0 or j<2 else cream)
                label(a,b+5,int(not i or j<2),ink,14)
            label(x,122,['Before','After'][i],teal,12)
    elif name=='grow43':
        table([['Switches','Lamps','Copies of P','First term']]+[[str(n),str(n+1),str(n-2),str(2*n-2)] for n in range(3,8)],[100,100,120,110])
    elif name=='light43':
        for i,seq in enumerate(['PPPA','BCDE']):
            label(56,39+55*i,'Slice '+str(i+1))
            for j,v in enumerate(seq):
                x=107+56*j
                box(x,15+i*55,53,39,gold if v=='P' else pale)
                label(x+26,39+i*55,v)
            label(380,39+55*i,'Total  4')
    elif name=='double43':
        table([['Scores','First term','First reading','Capacity'],['Original','6','6','6'],['Doubled','6','6','24']],[100,104,122,104])
    elif name=='final43':
        table([['First term','First reading','Capacity'],['6 copies','6 copies','6 / cube root of 2']],[124,130,176])
