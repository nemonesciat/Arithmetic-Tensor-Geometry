"""Placed tensors and the comparison theorem, Chapter 31."""
sizes31=dict(cut31=142,blocks31=133,restrict31=95,shared31=118,errors31=86,
             sites31=131,width31=145,tripod31=146,rank31=113,soft31=110,
             smith31=112,minor31=92,places31=96,scales31=106,twelve31=104)

def draw31(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    def tag(x,y,s,w=100,k=pale):
        box(x-w/2,y-12,w,24,k)
        label(x,y+4,s,cream if k in (ink,rust,teal) else ink)
    def matrix(x,y,rows,w=26):
        for i,row in enumerate(rows):
            for j,s in enumerate(row):
                tag(x+w*j,y+26*i,s,w-1,teal if s!='0' else pale)
    def wire(x,y,u,v):
        line(x,y,u,v,teal,2)
        dot(x,y,ink,5);dot(u,v,ink,5)
    if name=='cut31':
        for j,rows in enumerate([['1000','0001'],['0110','1000']]):
            x=55+218*j
            label(x+48,16,'DW'[j],teal,14)
            for i,s in enumerate(['11','12','21','22']):label(x+i*32,43,s)
            for i in [1,2]:label(x-32,41+26*i,i)
            matrix(x,63,rows,32)
            label(x+48,128,'Rank 2',rust)
    elif name=='blocks31':
        for j,n in enumerate((5,6)):
            x=107+215*j
            for i in range(n):
                for h in range(n):
                    box(x-8*n+16*h,5+16*i,15,15,teal if h==i and i<2+j else rust if h==i else pale)
            label(x,122,['2 + 3 = 5','2 × 3 = 6'][j])
    elif name=='restrict31':
        for i,t in enumerate(['Left maps','Cut board','Right maps']):
            tag(76+139*i,42,t,115,teal if i==1 else pale)
        for x in (145,284):label(x,46,'×')
        label(215,84,'Rank cannot increase',teal)
    elif name=='shared31':
        for i in range(3):
            x=72+143*i
            for j in range(3):
                y=62+22*j
                line(x,24,x-40+40*j,66,teal)
                tag(x-40+40*j,78,'ABC'[j]+str(i+1),36)
            dot(x,24,rust,6)
            label(x,112,'Choice '+str(i+1))
    elif name=='errors31':
        table([['Restricted output','High error','Low error'],['Mapped copies','Multiple of 2 to cn','Magnitude ≤ 2 to −cn']],[139,125,166])
    elif name=='sites31':
        wire(49,50,161,50)
        for x in (49,161):tag(x,22,'1, 2',53)
        label(105,92,'Two points')
        label(105,115,'Separate maps',teal)
        for i,t in enumerate(['11','12','21','22']):
            x=262+i*37
            line(x,33,318,65);tag(x,21,t,33)
        dot(318,65,rust,6);label(318,92,'One point');label(318,115,'Joint map',teal)
    elif name=='width31':
        for x in (55,277):
            wire(x,14,x,104);wire(x,104,x+120,104);wire(x,14,x+120,104)
            label(x+68,47,'5',teal)
        for x in (55,175):line(x,109,x,123,gray,1)
        line(55,123,175,123,rust,3);label(115,141,'Width 4',rust)
        for y in (14,104):line(259,y,272,y,gray,1)
        line(259,14,259,104,rust,3);label(337,141,'Width 3',rust)
    elif name=='tripod31':
        for i,x in enumerate([106,325]):
            pts=[(x,9),(x-59,111),(x+59,111)]
            for j,p in enumerate(pts):wire(*p,*((x,77) if i else pts[(j+1)%3]))
            label(x,138,['Straight segments','Paths along arms'][i])
            if i:label(x+16,46,'1',rust);label(x+40,89,'1',rust);label(x-40,89,'1',rust)
            else:label(x,102,'2',rust);label(x+45,59,'2',rust);label(x-45,59,'2',rust)
    elif name=='rank31':
        matrix(32,22,['100','010','001'])
        for i in (1,2):
            y=33*i-8
            wire(158,y,158+72*i,y)
            label(358,y+4,['d log 3','2d log 3'][i-1],teal)
        label(215,103,'Same three choices')
    elif name=='soft31':
        for i,t in enumerate(['0','log 2','2 log 2']):
            x=71+144*i
            for dx in (-27,27):
                line(x+dx,24,x,51)
                label(x+dx,18,'0')
            tag(x,62,t,111,teal)
            label(x,99,'Scale '+str(i))
    elif name=='smith31':
        for i,rows in enumerate([[['1','1'],['1','1+p']],['10',['0','p']]]):
            x=57+272*i
            matrix(x,28,rows,44)
            label(x+22,94,['Original','Smith form'][i])
        line(137,42,295,42,teal,2)
        label(215,30,'Row subtraction')
        label(215,64,'Column subtraction')
    elif name=='minor31':
        for i,s in enumerate(['Smith product','Minor magnitude','Row length product']):tag(69+146*i,41,s,119,teal if i==1 else pale)
        for x in (142,288):label(x,45,'≤')
    elif name=='places31':
        for j,s in enumerate(['v1','v2','v3']):
            x=84+131*j
            line(x,60,215,24)
            tag(x,61,s)
        tag(215,16,'One rational place',157,teal)
        label(215,91,'Example with three places above it')
    elif name=='scales31':
        table([['Reading','Direct sum scale'],['Geometric','W(S)'],['Finite place','W(S)'],['Infinite place','W(S) + λ/2']],[205,225])
    elif name=='twelve31':
        for i,(s,t,w) in enumerate([('Infinity','log 12',156),('At 2','−2 log 2',87),('At 3','−log 3',69)]):
            y=15+34*i
            label(45,y+4,s)
            box(229 if i==0 else 229-w,y-10,w,20,teal if i==0 else rust)
            label(229+w/2 if i==0 else 229-w/2,y+4,t,cream,10)
        line(229,2,229,99,ink,1)
