"""Vector diagrams and reading tables for Chapters 49 to 51."""
import math
rows={
'count51':'Squared length|20|21|22;Survivors passing all three tests|0|0|128',
'steps49':'Pin|Try +w|Try -w|Conclusion;Left end|Yes|No|Nonnegative;Inside|Yes|Yes|Zero',
'shear49':'Step|First row|Row cost|Total;-1|(2, 0)|4|6;-2|(1, -1)|2|4;-3|(0, -2)|4|6',
'gram49':'Stage|a|b|c|ac - bb;Before|10|4|2|4;After|2|0|2|4',
'tangent49':'First change|Second change|Slope;1|-1/2|-1/2;1/2|-1/3|-2/3;1/9|-1/10|-9/10;1/99|-1/100|-99/100',
'fourth49':'Step|Point|Sum of squares|Fourth powers;-0.1|(2.1, 0.8)|5.05|19.8577;0|(2, 1)|5|17;0.1|(1.9, 1.2)|5.05|15.1057',
'loss49':'Steps|Loss per step at most|Total loss at most;10|A² / 200|A² / 20;20|A² / 800|A² / 40;40|A² / 3200|A² / 80',
'touch50':'Budget|Area at most|First multiple;200|100|105;209|104.5|105;210|105|105',
'mod50':'a  /  b|0|1|2;0|0|1|1;1|1|2|2;2|1|2|2',
'turns50':'Turn of (a, c)|Second column|Difference;( -c, a )|(b, d)|(b + c, d - a);( c, -a )|(b, d)|(b - c, d + a)',
'unmix50':'Given|First entry|Second entry;x and u|a = (u + x) / 2|d = (u - x) / 2;y and v|b = (y + v) / 2|c = (y - v) / 2',
'swap50':'List|First place|Second place;Short|1 odd|0 even;Long before|14 even|15 odd;Long after|15 odd|14 even',
'look50':'Excess|0|1|2|3|4|5;Short pair|Yes|Yes|Yes|No|Yes|Yes;Long pair|No|No|No|No|No|Yes',
'trial50':'r|92 + r|Two squares?;0|92|No;1|93|No;2|94|No;4|96|No;5|97|Yes',
'reduce50':'Operation|Top row|Bottom row;Start|(5, 3)|(-1, 4);Row addition|(0, 23)|(-1, 4);Column addition|(0, 23)|(-1, 0);Signed exchange|(23, 0)|(0, 1)',
'odd50':'First row|Second row|Area|Cost;(2, 0)|(0, 2)|4|8;(1, 2)|(-2, 0)|4|9',
'round50':'First side|Second side|Area;On the axes|Side length √5|5;(2, 0)|(0, 2)|4;(2, 1)|(-1, 2)|5',
'windows51':'At 3|At 5|At 7|Squared length;0|0|0|?',
'pencil51':'First slice U|Second slice V|Mixture;(1, 0)|(0, 0)|(x, 0);(0, 0)|(0, 1)|(0, y)',
'equal51':'First slice|Second slice|Product;13|8|104;13r²|8 / r²|104;√104|√104|104',
'split51':'One face|Opposite face|Product;10|11|110;9|12|108;8|13|104;7|14|98',
'pairs51':'First board|Second board|Contribution;a at 111|h at 222|+ah;b at 121|g at 212|-bg;c at 211|f at 122|-cf;d at 221|e at 112|+de',
'lists51':'Threes|Twos|Ones|Zeros|Cost;1|2|4|1|21;2|0|3|3|21',
'expand51':'Product|Reason to check|Value;adeh|de is zero|0;-adfg|d, f, g chosen?|0 or ±3;-bceh|b, c, e chosen?|0 or ±3;bcfg|bg is zero|0',
'winner51':'U|V|Mixture;(3, 0)|(0, 2)|(3x, 2y);(0, 2)|(2, 1)|(2y, 2x + y)',
'dial51':'t|Cost|Reading|At 3|At 5|At 7;0|21|96|0|1|5;1|22|105|0|0|0;2|25|132|0|2|6',
'degrees51':'Reading|Degree|Lower bound on S;Determinant|2|2Q;Discriminant|4|2√Q',
'three51':'U|V|Mixture;(1, 0)|(0, -1)|(x, -y);(0, 1)|(1, 1)|(y, x + y)'
}
sizesEnd={k:30*(v.count(';')+1) for k,v in rows.items()}
sizesEnd.update(edge49=150,walk49=182,curve49=169,pins49=172,ray49=165,arcs49=148,miss50=188,squares50=180,cost51=104,remaining51=168,levels51=110,foot51=164,last51=98)
def drawEnd(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    if name in rows:
        data=[q.split('|') for q in rows[name].split(';')]
        widths={'look50':[100]+[55]*6,'fourth49':[60,110,125,135],'steps49':[100,90,90,150]}.get(name,[430/len(data[0])]*len(data[0]))
        table(data,[223,69,69,69] if name=='count51' else widths)
        return
    def path(points,k=teal,t=2):
        for a,b in zip(points,points[1:]):line(*a,*b,k,t)
    def frame(x,y,u,v,s):
        a,b=u;c,e=v
        points=[(x,y),(x+a*s,y-b*s),(x+(a+c)*s,y-(b+e)*s),(x+c*s,y-e*s)]
        path(points+points[:1])
        for p in points:dot(*p,ink,3)
    if name=='edge49':
        for x,j in [(95,30),(300,-52)]:
            box(x+j,46,124,14,pale);line(x+j,60,x+j+124,60,ink)
            line(x,124,x+max(j,0),60,rust,2);dot(x,124);dot(x+max(j,0),60,rust)
            label(x,143,'O');label(x+max(j,0),34,'End' if j>0 else 'Foot')
    elif name=='walk49':
        p=[(204,153),(246,132),(183,6)]
        path(p);line(*p[0],*p[2],rust,2)
        path([(238,136),(234,128),(242,124)],gray,1)
        for v in p:dot(*v,ink,3)
        label(203,173,'O');label(280,139,'(2, 1)');label(144,16,'(-1, 7)')
    elif name=='curve49':
        line(74,144,270,144,gray);line(74,144,74,8,gray)
        f=lambda r:(74+60*r,144-60/r)
        path([f(j/100) for j in range(46,246)])
        line(*f(1),*f(2),rust,2)
        for r in [1,2]:dot(*f(r),ink)
        label(60,156,'O');label(282,148,'r');label(54,16,'1/r');label(171,66,'(1, 1)');label(229,99,'(2, 1/2)')
    elif name=='pins49':
        t=(5/(2*2**(1/3)+1)-1)/2
        def p(s):return (206+72*(2-s),128-72*(1+2*s))
        line(206,128,*p(0));line(206,128,*p(t),rust)
        line(*p(-.36),*p(.33),ink,2)
        for s,k in [(0,teal),(t,rust)]:dot(*p(s),k,3)
        label(190,132,'O');label(377,51,'(2, 1)');label(281,19,'New pin',rust)
        line(46,148,388,148,gray)
        for x,k,w in [(78,teal,'t = 0'),(78+1500*t,rust,'t near 0.21')]:dot(x,148,k);label(x,166,w,k)
    elif name=='ray49':
        o=(90,137);a=(274,137);b=(274,32);v=(90+184**2/math.hypot(184,105),137-184*105/math.hypot(184,105))
        path([o,a,b,o]);line(*v,*b,rust,3)
        path([(263,137),(263,126),(274,126)],gray,1)
        for p in [o,a,b,v]:dot(*p,ink,3)
        label(79,153,'O');label(274,155,'u');label(236,30,'v');label(317,33,'v / cos t')
    elif name=='arcs49':
        for x,n in [(21,2),(169,4),(312,8)]:
            pts=[(x+96*math.cos(j*math.pi/(2*n)),112-96*math.sin(j*math.pi/(2*n))) for j in range(n+1)]
            for p in pts:line(x,112,*p,gray,1)
            path(pts)
            for p in pts:dot(*p,rust,2.6)
            label(x+46,137,str(n)+' steps')
    elif name=='miss50':
        o=(206,96)
        for x,y,k in [(286,166,teal),(276,16,teal),(276,26,rust)]:line(*o,x,y,k,2);dot(x,y,k,3)
        line(276,16,276,26,ink,1);dot(*o,ink,3)
        label(190,100,'O');label(321,169,'(8, -7)');label(312,14,'(7, 8)');label(314,39,'(7, 7)',rust)
    elif name=='squares50':
        for x in [76,264]:
            for i in range(-4,9):
                for j in range(9):dot(x+i*15,140-j*15,gray,0.8)
        frame(76,140,(5,0),(0,5),15);frame(264,140,(3,4),(-4,3),15)
        label(110,166,'Area 25');label(256,166,'Area 25')
    elif name in ('cost51','levels51','last51'):
        line(28,51,402,51,gray)
        data={'cost51':[(51,'400'),(211,'420'),(379,'441')],'levels51':[(51,'2√105'),(159,'21'),(375,'22')],'last51':[(53,'-1'),(305,'-2/9'),(377,'0')]}[name]
        for j,(x,s) in enumerate(data):dot(x,51,rust if j==1 else teal,4);label(x,74,s)
        label(215,23,{'cost51':'Squared budgets','levels51':'Squared lengths','last51':'Steps of the shear'}[name])
    elif name=='remaining51':
        def point(i):return (125+117*(i&1)+54*((i>>1)&1),139-93*((i>>2)&1)-31*((i>>1)&1))
        for i in range(8):
            for j in [1,2,4]:
                if not i&j:line(*point(i),*point(i+j),gray)
        for i in range(8):
            x,y=point(i);dot(x,y,rust if i in (0,7) else teal)
            label(x+(-15 if i in (0,2,4,5,6) else 15),y+(16 if i in (0,1,5) else -7),['a','e','b','f','c','g','d','h'][i])
    elif name=='foot51':
        f=lambda t:(255+180*t,134-10*(4*t+9*t*t))
        line(34,134,389,134,gray);path([f(i/100) for i in range(-120,76)])
        for t in [-1,-2/9,0]:dot(*f(t),rust,3)
        label(38,106,'t = -1');label(199,159,'-2/9');label(267,150,'0');label(207,25,'Squared length against step t')
    else:raise ValueError(name)
