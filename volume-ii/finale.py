from math import pi,sin,cos
data={
'fingers45':('Start|Finish|Wire signs|Product;11|22|+   +|1;22|11|-   -|1',[95,95,140,100]),
'collect45':('Start|Finish|Scores|Signed term;11|22|a, d|ad;12|21|b, c|-bc;21|12|c, b|-bc;22|11|d, a|ad',[95,95,105,135]),
'content45':('Test|Value|Factors of two;Wire reading|24|3;Content|2|1;Determinant|12|2',[170,110,150]),
'field45':('Input|Square less input|Mod 2|Mod 3;0|0|0|0;1|0|0|0;2|2|0|2',[85,165,90,90]),
'erase45':('Polynomial|At y = 0|Original content;12x + y|12x|1;12x + 6y|12x|6',[145,130,155]),
'congruent45':('Diagonal|Modulo three|Determinant;(1, 1)|(1, 1)|1;(-1, -1)|(2, 2)|1',[140,145,145]),
'supply46':('Label|Column at A|Column at B|Output position;1|(1, 0)|(1, 0)|(1, 1);2|(0, 1)|(0, 1)|(2, 2);3|(1, 0)|(0, 1)|(1, 2)',[72,110,110,138]),
'sum46':('Terms|Extra allowance|Total bound;1|0|B;2|1.5|B + 1.5;4|3|B + 3;8|4.5|B + 4.5',[100,170,160]),
'cuts46':('Site held at 1|Label 2|Label 3;A|122|133;B|212|313;C|221|331',[170,130,130]),
'price46':('Settings|Cube|27 times square of d - 1|Gap;24|13,824|14,283|-459;25|15,625|15,552|73;26|17,576|16,875|701',[80,95,180,75]),
'two47':('Extra threes|Residual squares|Length|Relative;1|1|1|0.707...;2|1 + 1|1.414...|1',[108,135,90,97]),
'denom47':('First term|Second term|Output|Least b;1/8|7/8|1|0;1/8|3/8|1/2|1;1/8|2/8|3/8|3',[105,120,110,95]),
'lit47':('Copies|All entries|Lit entries|Squared length;1|8|2|2;2|64|4|4;3|512|8|8;10|1,073,741,824|1,024|1,024',[70,125,100,135]),
'bounds47':('Copies|Target price|Guaranteed at least|Per copy at least;10|15|7.81|0.781;20|30|27.35|1.367;40|60|57.62|1.440',[66,95,145,124]),
'loss47':('Start|Deduction|Lower bound for;Target price|Stability loss|Output price;Output price|Menu charge|Largest input price',[130,135,165]),
'fail47':('Changed condition|What persists;Equal b and q, both positive|A fraction of one half;Unit error at every lit entry|Relative error one;One term per lit entry|1.5 per copy in menu cost',[220,210]),
'meters47':('Ruler|Target|Residual|Relative;Sum|1024|1|1/1024;Euclidean|32|1|1/32;Maximum|1|1|1',[120,100,105,105]),
'why48':('Readings|Sum|Euclidean|Maximum;3 and 4|7|5|4;6 and 8|14|10|8',[110,90,115,115]),
'average48':('List|First|Second|Third;Original|3|4|5;Turn one sign|3|-4|5;Average|3|0|5',[135,95,100,100]),
'groups48':('Fours|Product|Copies|Group reading;0|81|1|81;1|108|4|216;2|144|6|144 times root six;3|192|4|384;4|256|1|256',[80,100,90,160]),
'gain48':('Input|Output|Sum gain|Maximum gain;(1, 0)|(1, 1)|2|1;(1, 1)|(2, 0)|1|2',[100,110,95,125]),
'last48':('Starting lamps|After one pass|After two passes;(3, 4)|(7, -1)|(6, 8);(4, -3)|(1, 7)|(8, -6)',[140,140,150])}
sizesEnd={s:len(v[0].split(';'))*29+14 for s,v in data.items()}
sizesEnd.update(mirror45=162,tables46=134,fork46=154,triangle46=164,lift46=149,product46=158,hull46=149,ledger47=126,mixer48=114,bracket48=124,trap48=133,circle48=160,primes48=117)
data.update(sign48=('Pair|Raw mix|Exchange|Raw mix again;(a, b)|(a + b, a - b)|(a - b, a + b)|(2a, -2b);(3, 4)|(7, -1)|(-1, 7)|(6, -8)',[77,115,116,122]),odd48=('Step|0|1|2|3|4|5;Numerator|2|-3|1|9|-31|57;Denominator|1|2|4|8|16|32',[106]+[54]*6),aim48=('Position|2|3|4|5|6|7|8;First signs|+|+|+|+|+|+|+;Next signs|+|+|-|+|+|+|+',[108]+[46]*7))
sizesEnd.update(sign48=107,odd48=112,aim48=110,spread48=158,oct48=152,turn48=170,near48=161)
def drawEnd(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    if name in data:
        s,w=data[name]
        table([t.split('|') for t in s.split(';')],w)
        return
    def path(ps,k=teal,r=2):
        for a,b in zip(ps,ps[1:]):line(*a,*b,k,r)
    def poly(ps):
        path(ps+[ps[0]])
        for p in ps:dot(*p,ink,4)
    if name=='spread48':
        for j in range(4):
            label(51,26+j*36,['Start','Round 1','Round 2','Round 3'][j])
            for i in range(8):
                dot(111+41*i,22+j*36,gold if i<2**j else pale,12)
    elif name in ('oct48','turn48','near48'):
        from math import acos
        X,Y=126, d.height/2
        def point(t,r=67):return X+r*cos(t),Y-r*sin(t)
        path([point(i*pi/80) for i in range(161)],gray,1)
        if name=='oct48':
            path([point(i*pi/4) for i in range(9)],teal,2)
            for i in range(8):dot(*point(i*pi/4),rust,3)
            label(306,59,'Eight points of agreement',teal,12)
            label(306,89,'What happens in between?')
        elif name=='turn48':
            th=acos(-.75)
            for t,k in [(0,teal),(th,rust)]:
                line(X,Y,*point(t),k,2)
                dot(*point(t),k,4)
            label(210,Y+4,'e',teal,13)
            label(51,28,'SR(e)',rust)
            label(311,69,'Horizontal   -3/4')
            label(311,97,'Vertical   root seven / 4')
        else:
            t=acos(-.75)
            for i in range(14):dot(*point(i*t),rust if i in (0,13) else teal,.8 if i in (0,13) else 3)
            label(309,20,'After thirteen turns',teal,12)
            path([(285+1340*(cos(a/1340)-1),95-1340*sin(a/1340)) for a in range(-14,56)],gray,1)
            dot(285,95,rust,3.5)
            dot(285+1340*(cos(13*t)-1),95-1340*sin(13*t),rust,3.5)
            label(341,59,'Step 13')
            label(341,99,'Start')
            label(310,137,'Detail at 20 times scale',teal)
    elif name=='mirror45':
        pts=[(135+72*cos(pi*i/3),81+72*sin(pi*i/3)) for i in range(6)]
        for i,p in enumerate(pts):
            line(*p,*pts[(i+1)%6],teal if i%2==0 else rust,3)
            dot(*p,ink)
        line(135,4,135,158,gray,1)
        label(312,63,'The pins exchange places.',teal)
        label(312,88,'The two edge types stay put.')
    elif name=='tables46':
        for j,title in enumerate(['Equality','Signed wire']):
            x=110+210*j
            for i,val in enumerate([[1,0,0,1],[0,1,-1,0]][j]):
                a=x-28+56*(i%2)
                b=30+44*(i//2)
                box(a-26,b-20,52,40,pale if not val else gold)
                label(a,b+5,val,ink,14)
            label(x,119,title,teal,13)
    elif name in ('fork46','product46'):
        a,b,c=(215,32),(97,123),(333,123)
        line(*a,*b,teal,2)
        line(*a,*c,rust,2)
        if name=='product46':line(*b,*c,ink,2)
        for p in (a,b,c):dot(*p,ink,5)
        for x,y,s in [(215,17,'A'),(76,128,'B'),(354,128,'C')]:label(x,y,s)
        if name=='fork46':
            label(134,67,'i',teal,14);label(296,67,'j',rust,14)
        else:
            label(134,67,'j',teal,14);label(296,67,'i',rust,14);label(215,145,'k',ink,14)
    elif name=='triangle46':
        poly([(101,133),(181,133),(101,27)])
        label(73,143,'A   1');label(206,143,'B   2');label(76,23,'C   3')
        label(140,156,'3');label(81,82,'4');label(167,76,'5')
        label(322,67,'Edge length',teal,13);label(322,92,'Sum of its two weights')
    elif name=='lift46':
        poly([(64,115),(366,115),(215,30)])
        line(215,30,215,115,rust)
        label(231,78,'h',rust,14);label(215,17,'C')
        for x,s in [(64,'A'),(139,'1/2'),(291,'1/2'),(366,'B')]:label(x,137,s)
    elif name=='hull46':
        for j,x in enumerate((104,326)):
            pts=[(x-60,54),(x+60,54),(x+60,144),(x-60,144)]
            if j:pts.insert(1,(x,24))
            poly(pts)
            if j:line(x-60,54,x+60,54,gray,1)
            dot(x,24 if j else 99,rust,5)
    elif name=='ledger47':
        line(54,70,376,70,gray)
        for i in range(5):
            x=55+80*i
            dot(x,70,ink);label(x,90,i-1)
        line(375,36,55,36,teal,2);line(55,36,63,31);line(55,36,63,41)
        line(55,55,135,55,rust,2);line(135,55,127,51,rust);line(135,55,127,59,rust)
        label(215,22,'Grid step   -4',teal);label(95,113,'Residual   +1',rust)
    elif name=='mixer48':
        for x,s in [(61,'(a, b)'),(215,'(a + b, a - b)'),(369,'(2a, 2b)')]:
            box(x-55,30,110,48,gold if x==215 else pale);label(x,59,s,ink,13)
        for x in [116,270]:line(x,54,x+44,54,teal,2)
        label(215,103,'Two passes',teal)
    elif name in ('bracket48','trap48'):
        line(51,65,374,65,teal,2)
        for x in (51,374):dot(x,65,teal,5)
        if name=='bracket48':
            dot(310,65,rust,5)
            for x,y,s in [(51,90,'32,768'),(310,42,'59,049'),(374,90,'65,536')]:label(x,y,s)
        else:
            label(51,90,'M');label(374,90,'5M')
            label(215,36,'Both readings must fall in this interval.',teal,13)
    elif name=='circle48':
        x=215
        path([(x-65,10),(x+65,10),(x+65,140),(x-65,140),(x-65,10)],gray)
        path([(x-65,75),(x,10),(x+65,75),(x,140),(x-65,75)],rust)
        path([(x+65*cos(pi*i/48),75+65*sin(pi*i/48)) for i in range(97)])
        label(78,55,'Sum',rust,13);label(78,78,'Euclidean',teal,13);label(78,101,'Maximum',gray,13)
    elif name=='primes48':
        for x,s,t in [(104,'At most 100','Column lengths'),(326,'At least 105','If nonzero')]:
            box(x-90,15,180,53,pale if x==104 else gold)
            label(x,47,s,ink,15);label(x,93,t)
