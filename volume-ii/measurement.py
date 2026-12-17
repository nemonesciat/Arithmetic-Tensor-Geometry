"""Vector illustrations for the geometry of measurement."""
from math import cos,sin,pi,sqrt
tables={
'dark58':'Address|0|5|10;Square|0|25|100;At 25|0|0|0',
'send58':'Address|First|Second|Third|Report;0|2|0|0|2;5|2|15|25|42;10|2|30|100|132',
'stairs58':'Step|First|Second|Third;0 to h|0|bh|ch²;h to 2h|0|bh|3ch²;Change|0|0|2ch²',
'digits58':'Four digits sent|a|b|c;Kept|4|3|2;Spent|0|1|2',
'board58':'Visitor|Original row|After differences;0|1     0     0|1     0     0;5|1     5     25|0     5     25;10|1     10     100|0     0     50',
'move58':'Middle|Gaps|Product|Factors of 5;5|5, 5, 10|250|3;1|1, 9, 10|90|1',
'bill58':'Ruler|Old size|New size|Ratio;Ordinary|250|90|9 / 25;At three|1|1 / 9|1 / 9;At five|1 / 125|1 / 5|25',
'hide59':'Visitor|0|1|3|2;Cube|0|1|27|8;Hidden sum|0|0|0|−2',
'tri59':'Visitor|Lamp 1|Lamp 2|Lamp 3|Lamp 4;0|1|0|0|0;1|1|1|0|0;3|1|3|6|0;2|1|2|2|−2',
'solve59':'Site|Report|Prediction|Residual|Price;0|2|0|2|1;1|4|2|2|1;3|26|8|18|6;2|10|12|−2|−2',
'order59':'Order|Payments|Scores;0, 1, 3, 2|1, 1, 6, −2|2, 2, 3, 1;0, 1, 2, 3|1, 1, 2, 6|2, 2, 2, 1',
'twelve59':'Address|0|1|2|3;At two|0|1|0|1;At three|0|1|2|0',
'mom60':'Power|0|1|2|3|4;Total|3|4|10|28|82',
'gram60':'Columns|Ones|Addresses|Squares;Ones|3|4|10;Addresses|4|10|28;Squares|10|28|82',
'rec60':'Power|Four times|Subtract|Result;3|4 × 10|3 × 4|28;4|4 × 28|3 × 10|82',
'omit60':'Omit|Keep|Volume|Square;0|1, 2, 3|2|4;1|0, 2, 3|6|36;2|0, 1, 3|6|36;3|0, 1, 2|2|4',
'perm60':'Column one|Column two|Sign|Product;Row one|Row two|+|ad;Row two|Row one|−|bc',
'weights62':'Address|−1|−s|s|1;Sign|−|+|−|+;Relative size|1|1 / s|1 / s|1',
'choice62':'Inner position|Volume|Worst error;One third|1.0535|4.5000;Volume winner|1.1449|4.0451;One half|1.1250|4.0000',
'runs63':'Modulus|Box populations|Meetings;3|4, 4, 3|15;4|3, 3, 3, 2|10;5|3, 2, 2, 2, 2|7',
'loss63':'Address|0|1|2|3|4;Absolute bill|24|6|4|6|24;Twos|3|1|2|1|3',
'trade63':'Addresses|Even gap|Odd gap|Worst loss;0, 4, 1, 5|4|4|2;0, 8, 1, 3|8|2|3',
'step64':'Step|Change|Quotient;1|b|b;1 / 2|b / 2|b;1 / 4|b / 4|b',
'local64':'Origin|Constant|Linear|Quadratic;0|1|3|2;2|15|11|2',
'two64':'At one, modulo two|Order 0|Order 1|Order 2;Local coefficients|1|0|1;Ordinary derivatives|1|0|0',
'twice64':'Report|1|x − a|(x − a)²;Value at a|1|0|0;Slope at a|0|1|0;Value at b|1|d|d²',
'ends64':'Report|1|x|x²|x²(x − 1);Value at 0|1|0|0|0;Slope at 0|0|1|0|0;Value at 1|1|1|1|0;Slope at 1|0|1|2|1',
'queue64':'Visitor|a|b|a|b|b;Local order|0|0|1|1|2;New crossings|0|1|1|2|2',
'lost64':'Message|At 0|At 5|Step quotient;0|0|0|0;x²|0|25|5;5x|0|25|5',
'limit64':'For d = 2|h = 1|h = 1/2|h = 1/4|Limit;Raw volume|2|1.5|0.875|0;Divided volume|2|3|3.5|4',
'rectangle65':'Reading|First|Second|Third|Mixed;Corner|1|0|0|0;Bottom change|0|h|0|0;Left change|0|0|k|0;Mixed change|0|0|0|hk'}
def rows(name):
    return [r.split('|') for r in tables[name].split(';')]
sizes7={k:len(rows(k))*27 for k in tables}
sizes7.update(dict.fromkeys('kernel58 edges59 arc59 roots60 feet60 shelf61 end61 pair61 peak61 pull61 journey61 listen61 five61 pencils62 card62 wave62 balls62 drop62 extra62 three62 bins63 levels63 crowd63 single63 path63 diag65 corners65 combs65 cross65 lift65 curve65 turn65'.split(),148))
def draw7(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    if name in tables:
        a=rows(name)
        widths=[max(len(x) for x in col)*7+19 for col in zip(*a)]
        extra=(430-sum(widths))/len(widths)
        table(a,[w+extra for w in widths])
        return
    def path(points,k=teal,w=1.8):
        for u,v in zip(points,points[1:]):line(*u,*v,k,w)
    def pins(points,k=teal):
        for x,y in points:dot(x,y,k,4.4)
    def rail(y,xs,tags,accent=()):
        line(37,y,393,y,gray)
        for i,(x,t) in enumerate(zip(xs,tags)):
            a=215+175*x
            dot(a,y,rust if i in accent else teal,4.7)
            label(a,y+19,t)
    if name=='kernel58':
        for i in range(5):
            label(43,21+26*i,'b = '+str(i*5),gray)
            for j in range(25):dot(90+j*13,17+i*26,rust if j%5==0 else teal,3.1)
        label(246,143,'c runs from 0 to 24',teal)
    elif name=='edges59':
        for i in range(3):
            x=77+138*i
            a=[(x-43,33),(x+43,33),(x+43,111),(x-43,111)][:i+2]
            for j,item in enumerate(a):
                for old in a[:j]:line(*item,*old,rust if j==i+1 else gray)
            pins(a);label(x,138,['One gap','Two new gaps','Three new gaps'][i])
    elif name=='arc59':
        path([(215-111*cos(j*pi/100),127-111*sin(j*pi/100)) for j in range(101)])
        path([(104,127),(326,127),(148.4,38.2),(104,127)],ink)
        line(148.4,38.2,148.4,127,rust,2)
        path([(148.4,117),(158.4,117),(158.4,127)],rust)
        label(136,89,'h',rust)
        for x,t in zip((104,148.4,326),'atb'):label(x,143,t)
    elif name=='roots60':
        rail(112,[-1,-1/3,1],['0','1','3'])
        for a,b,y,t in [(40,156.67,74,'1'),(156.67,390,74,'2'),(40,390,30,'3')]:
            path([(a,y+9),(a,y),(b,y),(b,y+9)],rust)
            label((a+b)/2,y-6,t)
    elif name in ('feet60','drop62','extra62'):
        isextra=name=='extra62'
        box(46,119,338,5,pale)
        path([(97,118),(97,25),(310,25)] if isextra else [(97,118),(310,118),(310,25)],teal,2)
        line(97,118,310,25,rust,2.2)
        pins([(97,118),(310,25)],ink)
        if isextra:
            label(80,70,'w',teal);label(200,16,'z',teal);label(237,86,'w + z',rust)
        else:
            label(329,77,'e',teal);label(175,63,'D' if name=='drop62' else 'column',rust)
            label(203,140,'Projection',gray)
    elif name in ('shelf61','five61','pair61','end61'):
        if name=='five61':
            for j,(s,t) in enumerate([(0,'0'),(1/sqrt(5),'0.447'),(sqrt(3/7),'0.655')]):
                v=[-1,0,1] if j==0 else [-1,-s]+([0] if j==2 else [])+[s,1]
                rail(19+48*j,v,[str(x) if abs(x) in (0,1) else ('−' if x<0 else '')+t for x in v],range(1,len(v)-1))
        else:
            data={'shelf61':[[-1,-1/3,1/3,1],[-1,-.5,.5,1]],'pair61':[[-1,-.25,.75,1],[-1,-.5,.5,1]],'end61':[[-.7,-.2,.35,.8],[-1,-.2,.35,.8]]}[name]
            for j,v in enumerate(data):
                label(215,17+j*69,{'shelf61':['Equal spacing','Half positions'],'pair61':['Off center','Centered'],'end61':['Before','After']}[name][j],teal)
                rail(39+j*69,v,[str(round(x,3)) for x in v],(0,) if name=='end61' else (1,2))
    elif name in ('peak61','wave62','card62','listen61','curve65'):
        lo,hi,fn,p,desc={
        'peak61':(0,1,lambda x:4*x*(1-x*x)**2,[0,1/sqrt(5),1],'Volume against the inner position'),
        'wave62':(-1,1,lambda x:4*x**3-3*x,[-1,-.5,.5,1],'Four contacts with the two edges'),
        'card62':(-1,1,lambda x:(x+1)*(x*x-.25)/1.5,[-1,-.5,.5,1],'Only the right wall receives one'),
        'listen61':(-1,1,lambda x:(x*x-1)*(x*x-.2),[-1,-1/sqrt(5),1/sqrt(5),1],'Interior zeros are inflection points'),
        'curve65':(1,4,lambda x:1/x,[1,2,3,4],'Every product is one')}[name]
        xs=[lo+(hi-lo)*j/200 for j in range(201)]
        low=min(0,min(map(fn,xs)));high=max(map(fn,xs))
        X=lambda x:39+352*(x-lo)/(hi-lo)
        Y=lambda y:113-96*(y-low)/(high-low)
        box(39,17,352,96,pale)
        line(39,Y(0),391,Y(0),gray,.9)
        if lo<0:line(215,17,215,113,gray,.9)
        path([(X(x),Y(fn(x))) for x in xs])
        pins([(X(x),Y(fn(x))) for x in p],rust)
        label(215,137,desc)
    elif name=='pull61':
        rail(110,[-1,-.447,.447,1],['−1','−s','s','1'],(2,))
        for y,w,t in [(22,49,'From −1'),(48,79,'From −s'),(74,-128,'From 1')]:
            label(67,y+4,t);line(250,y,250+w,y,rust,2.5)
            for dy in (-5,5):line(250+w,y,250+w-(7 if w>0 else -7),y+dy,rust,2)
    elif name=='journey61':
        for y in [26,115]:line(45,y,385,y,gray)
        for a,b in [(45,45),(96,175),(215,331),(385,385)]:
            line(a,26,b,115,rust if a!=b else teal,2);pins([(a,26),(b,115)])
        label(215,14,'Start');label(215,138,'Finish')
    elif name=='pencils62':
        for j in range(2):
            x=34+213*j;line(x,73,x+149,73,gray)
            for i in range(4):
                a=x+17+i*38;y=31 if not j or i%2 else 115
                line(a,73,a,y,teal if y<73 else rust,3);dot(a,y,ink)
            label(x+74,138,['Together','Alternating'][j])
    elif name=='balls62':
        for x in [110,320]:
            line(x-62,70,x+62,70,gray);line(x,10,x,129,gray)
            if x==110:path([(x+i,70+j) for i,j in [(-49,-49),(49,-49),(49,49),(-49,49),(-49,-49)]])
            else:path([(x+49*cos(i*pi/50),70+49*sin(i*pi/50)) for i in range(101)])
            dot(x+(49 if x==110 else 39.2),70-(49 if x==110 else 29.4),rust,5)
            label(x,143,'Each' if x==110 else 'Together')
    elif name=='three62':
        line(25,75,405,75,gray)
        for i,(s,t) in enumerate([(1/sqrt(5),'Volume'),(.5,'Separate'),(sqrt((sqrt(17)-3)/4),'Shared')]):
            x=30+3200*(s-.44);dot(x,75,rust,5);label(x,54,t);label(x,100,'%.4f'%s,teal)
    elif name in ('bins63','levels63','crowd63','path63'):
        groups={'bins63':[[2,1,1]],'levels63':[[3,2],[2,1,1,1],[1,1,1,1,1,0,0,0]],'crowd63':[[5,2],[4,3]],'path63':[[5],[3,2],[2,1,1,1],[1,1,1,1,1,0,0,0]]}[name]
        for j,row in enumerate(groups):
            y=74+(j-(len(groups)-1)/2)*35;w=378/len(row)
            for i,q in enumerate(row):
                x=26+i*w
                box(x+1,y-14,w-3,28,pale)
                for k in range(q):dot(x+w/2+14*(k-(q-1)/2),y,rust if not i else teal,4)
    elif name=='single63':
        rail(102,[-1,-.5,0,.5,1],['0','1','2','3','4'])
        line(40,102,40,29,rust,2);dot(40,29,rust);label(104,33,'24 before scaling')
    elif name in ('diag65','lift65','turn65'):
        def grid(cx,pts):
            for j in range(4):
                line(cx-54,19+j*34,cx+54,19+j*34,pale)
                line(cx-51+j*34,16,cx-51+j*34,124,pale)
            pins([(cx+x,121-y) for x,y in pts],rust)
        if name=='turn65':
            for cx,v in [(108,[(-36,6),(36,6),(36,78),(-36,78)]),(319,[(0,0),(51,51),(0,102),(-51,51)])]:
                pts=[(cx+x,121-y) for x,y in v];path(pts+pts[:1]);pins(pts,rust)
            label(108,140,'Full rank');label(319,140,'Rank drops')
        else:
            line(164,121,266,19,gray)
            grid(215,[(-51,0),(-17,34),(17,68),(51,102 if name=='diag65' else 74)])
            if name=='lift65':line(266,19,266,47,rust,2);label(282,38,'u',rust)
            label(215,141,'y = x' if name=='diag65' else 'One pin off the line')
    elif name=='corners65':
        path([(85,36),(345,36),(345,109),(85,109),(85,36)])
        for x,y,v in [(85,36,'a + c'),(345,36,'a + b + c + d'),(85,109,'a'),(345,109,'a + b')]:
            dot(x,y,rust);label(x,18 if y==36 else 134,v)
        label(215,57,'Change   b + d',teal);label(215,95,'Change   b',teal)
    elif name in ('combs65','cross65'):
        for j in range(3):
            x=33+145*j
            for r in range(3):
                for c in range(4):
                    active=(c==1 if j==0 else r==1 if j==1 else c==1 and r==1)
                    box(x+22*c,32+24*r,20,22,rust if active else pale)
            label(x+43,127,['Column','Row','Crossing'][j])
    else:raise KeyError(name)
