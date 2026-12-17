"""Exact boards, dial selections and slice spaces for Chapter 12."""
pattern_sizes=dict(layers12=108,dials12=109,single12=107,probes12=165,
                   line12=103,two12=102,slices12=109,cross12=128,scale12=72,
                   sensors12=106,address12=135,orders12=117,switch12=111,
                   plane12=145,mod12=87,budget12=81,near12=99)

def draw_pattern(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    def board(cx,y,rows,w=31,title='',focus=()):
        left=cx-len(rows[0])*w/2
        if title:label(cx,y-10,title,teal,12)
        for i,row in enumerate(rows):
            for j,v in enumerate(row):
                x=left+j*w
                b=y+i*w
                color=gold if (i,j) in focus else pale if v in ('',0) else teal
                box(x+1,b+1,w-2,w-2,color)
                if v!='':label(x+w/2,b+.5*w+4,v,cream if color==teal else ink,12)
    if name=='layers12':
        for k in range(5):
            cx=47+84*k
            label(cx,13,'k = '+str(k+1),teal)
            for i in range(5):
                for j in range(5):
                    x=cx+14*(j-2)
                    y=31+14*i
                    dot(x,y,ink if i==j==k else pale,6)
                    if i==j==k:dot(x,y,gold,4)
    elif name in ('dials12','single12'):
        for i,(axis,values,idx) in enumerate(zip('abc',[[1,2,0,4,5],[2,1,0,-3,4],[1,0,1,3,4]],[1,3,2])):
            if name=='single12':values,idx=[0,0,1,0,0],2
            y=6+34*i
            label(45,y+18,axis,teal,14)
            for j,v in enumerate(values):
                box(72+j*42,y,40,28,gold if j==idx else pale)
                label(92+j*42,y+18,v,ink,13)
            line(289,y+14,334,54,gray,1)
        dot(352,54,ink,20)
        label(352,59,'1' if name=='single12' else '-6',cream,14)
    elif name=='probes12':
        board(215,31,[[int(i==j) for j in range(5)] for i in range(5)],26)
        for i in range(5):
            label(163+26*i,22,str(i+1)*2,teal)
            label(136,48+26*i,i+1,gray)
        label(92,95,'first dial',gray)
        label(307,22,'pair',teal)
    elif name=='line12':
        table([['Fixed pair','Weight','Reply for a = (1,2,0,0,1)'],['(1,1)','2','(2,4,0,0,2)'],['(2,1)','-1','(-1,-2,0,0,-1)'],['(3,1)','0','(0,0,0,0,0)']],[100,92,238])
    elif name=='two12':
        for x,m,t in [(69,[[1,1],[0,0]],'first'),(215,[[0,-1],[0,1]],'second'),(361,[[1,0],[0,1]],'sum')]:
            board(x,26,m,35,t,[(0,1)])
        label(142,67,'+',ink,17)
        label(288,67,'=',ink,17)
    elif name=='slices12':
        for x,r in zip([78,215,352],[1,0,-1]):
            board(x,26,[[r,2*r],[2*r,4*r]],36,'weight '+str(r))
    elif name=='cross12':
        board(215,3,[['']*5 for _ in range(5)],24,focus=[(1,1),(3,3)])
        for x,y in [(191,87),(239,39)]:dot(x,y,rust,5)
        for i in [2,4]:label(140,15+24*(i-1)+4,i)
        label(343,90,'chosen',teal)
        line(239,87,311,87,teal,1)
        label(343,42,'forced',rust)
        line(239,39,311,39,rust,1)
    elif name=='scale12':
        for i,v in enumerate(['2','-3','-1/6','1']):
            box(24+103*i,11,72,47,pale if i<3 else gold)
            label(60+103*i,40,v,ink,15)
            if i<3:label(112+103*i,40,'x' if i<2 else '=',teal,14)
    elif name in ('sensors12','switch12'):
        if name=='sensors12':a,b=[[2,1],[2,1]],[[1,3],[-1,-3]]
        else:a,b=[[0,1],[1,0]],[[1,0],[0,0]]
        board(125,25,a,38,'k = 1')
        board(305,25,b,38,'k = 2')
    elif name=='address12':
        board(273,26,[['']*5 for _ in range(5)],21,focus=[(1,3)])
        for i in range(5):
            label(231+21*i,18,i+1,rust)
            label(207,40+21*i,i+1,teal)
        label(130,40,'first round',teal)
        label(379,18,'second round',rust)
        label(130,77,'(2,4)',ink,15)
        line(156,72,294,57,ink,1)
        dot(294,57,ink,3)
    elif name=='orders12':
        table([['Rounds','Addresses per player','Exact rank'],['1','5','5'],['2','25','25'],['3','125','125']],[95,200,135])
    elif name=='plane12':
        board(101,47,[['y','x'],['x',0]],40,'xA + yB')
        line(219,77,398,77,gray,1)
        line(308,20,308,136,teal,3)
        label(411,81,'x')
        label(308,13,'y')
        dot(308,77,ink)
        dot(308,40,rust)
        label(330,44,'B',rust)
        dot(366,77,rust)
        label(366,97,'A',rust)
        label(345,130,'x = 0',teal)
    elif name=='mod12':
        table([['x','x squared','negative square'],['0','0','0'],['1','1','1']],[90,150,190])
    elif name=='budget12':
        for i in range(5):
            box(35+i*72,8,70,24,pale)
            label(70+i*72,24,'< 1/5',teal)
        box(35,43,358,26,ink)
        label(214,60,'absolute weight 1',cream)
    elif name=='near12':
        table([['Players on','0','1','2','3'],['Target','0','1','0','0'],['Two pieces','0','1','t','t squared']],[125,66,66,66,107])
