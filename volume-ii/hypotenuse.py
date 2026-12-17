"""Vector drawings for the first chapter of Part VI."""
tables52={
'read52':('Arrow|Squares|Sum|Zero arrow?;(1, 2) in integers|1 and 4|5|No;(1, 2) at five|1 and 4|0|No',[141,100,75,114]),
'primes52':('Prime|3|5|7|11|13|17;Slopes|None|2, 3|None|None|5, 8|4, 13',[78,56,56,56,56,64,64]),
'pencil52':('I|J|xI + yJ;(1, 0)|(0, -1)|(x, -y);(0, 1)|(1, 0)|(y, x)',[128,128,174]),
'three52':('Product|Use in s|Use in t;xa|+1|-1;yb|-1|-1;(x + y)(a + b)|0|+1',[180,125,125]),
'rank52':('Field|Singular directions|Products;Real numbers|0|3;At three|0|3;At five|2|2;At seven|0|3',[139,176,115]),
'window52':('Prime|Reading of -4|Nonzero?|Square?;3|2|Yes|No;5|1|Yes|Yes',[86,124,110,110]),
'count52':('Discriminant|Distinct directions|Multiplicity;Nonzero square|2|One each;Nonsquare|0|None here;Zero|1|Two',[154,156,120]),
'last52':('Setting|First column|Second column|Rank;(1, 0)|(1, 0)|(0, 1)|2;(0, 1)|(0, 1)|(1, 0)|2;(1, 1)|(1, 1)|(1, 1)|1',[100,116,138,76])
}
sizes52={k:32*(s.count(';')+1) for k,(s,w) in tables52.items()}
sizes52.update(tilt52=192,legs52=157,cycle52=167,zeros52=164,pair52=129,products52=122,two52=123,one52=122,directions52=121)
def draw52(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    if name in tables52:
        s,w=tables52[name]
        table([r.split('|') for r in s.split(';')],w)
        return
    def path(points,color=teal,weight=2):
        for a,b in zip(points,points[1:]):line(*a,*b,color,weight)
    def tile(x,y,w,t,c=pale):
        box(x-w/2,y-14,w,28,c)
        label(x,y+4,t,ink if c==pale else cream)
    if name=='tilt52':
        for i in range(4):
            line(136+43*i,32,136+43*i,161,gray,.6)
            line(136,32+43*i,265,32+43*i,gray,.6)
        pts=[(222,161),(265,75),(179,32),(136,118),(222,161)]
        path(pts,teal,2.6)
        path([(222,161),(265,161),(265,75)],rust,2)
        for p in pts:dot(*p,ink,3)
        label(221,179,'O');label(294,76,'(1, 2)');label(273,122,'2',rust);label(246,176,'1',rust)
        label(179,20,'(-1, 3)');label(106,121,'(-2, 1)')
    elif name=='legs52':
        path([(181,130),(235,130),(235,22)],teal,2.5)
        path([(224,130),(224,119),(235,119)],gray,1)
        line(181,130,235,22,rust,2.5)
        for p in [(181,130),(235,130),(235,22)]:dot(*p,ink,3)
        label(170,145,'O');label(254,146,'(1, 0)');label(261,25,'(1, 2)')
        label(178,73,'w',rust,13);label(250,81,'v',teal,13);label(210,146,'u',teal,13)
    elif name in ('zeros52','cycle52'):
        def grid(x,p):
            for i in range(p):
                label(x+i*24,142,i,gray)
                label(x-21,118-i*24,i,gray)
                for j in range(p):
                    k=gold if i==j==0 else teal if (j-2*i)%p==0 and p==5 else rust if (j+2*i)%p==0 and p==5 and name=='zeros52' else None
                    dot(x+i*24,114-j*24,k or gray,5 if k else 1.5)
            label(x+p*24,119,'x');label(x-20,114-(p-1)*24-10,'y')
        if name=='zeros52':
            grid(71,3);grid(258,5);label(95,24,'At three');label(306,161,'At five')
        else:
            grid(76,5)
            for i,t in enumerate(['(1, 2)','(3, 1)','(4, 3)','(2, 4)','(1, 2)']):
                label(271,23+30*i,str(i)+' turns' if i!=1 else '1 turn',gray)
                label(344,23+30*i,t,teal)
    elif name=='pair52':
        for i in range(6):
            x=53+65*i
            tile(x,24,48,str(i+1));tile(x,96,48,str(12-i))
            line(x,38,x,82,teal,1.5)
        label(215,125,'Each column adds to thirteen.',gray)
    elif name=='products52':
        for i,(a,b,c) in enumerate([('xa','- yb','s'),('xb','+ ya','t')]):
            y=33+55*i
            tile(77,y,82,a);tile(190,y,82,b)
            line(118,y,149,y);line(231,y,312,y)
            tile(347,y,70,c,teal)
    elif name=='two52':
        for y,title,op,out in [(30,'P + R','multiply by 3','s'),(91,'P - R','multiply by 4','t')]:
            tile(73,y,104,title);line(125,y,154,y)
            tile(218,y,128,op);line(282,y,315,y)
            tile(353,y,76,out,teal)
    elif name=='one52':
        tile(77,60,108,'One product',teal)
        for y,c in [(26,'a'),(94,'b')]:
            path([(131,60),(160,60),(197,y)])
            tile(259,y,124,'fixed multiple')
            line(321,y,350,y);tile(378,y,56,'First' if y==26 else 'Second')
    elif name=='directions52':
        for i in range(6):
            x=37+70*i
            label(x,16,'(1, '+str(i)+')' if i<5 else '(0, 1)',teal if i<5 else rust)
            for a in range(5):
                for b in range(5):
                    ok=(b-i*a)%5==0 if i<5 else a==0
                    col=(teal if i<5 else rust) if ok else gray
                    dot(x+(a-2)*11,84-b*11,gold if a==b==0 else col,3.6 if ok else 1)
        label(215,113,'Origin at lower left.   x increases rightwards, y upwards.',gray)
    else:raise ValueError(name)
