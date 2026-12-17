"""Tables and vector figures for the conclusion of Part VI."""
import math

data={
'desks53':'Desk|First room|Second room|Total;Stay home| | |3;Travel|2|2|4',
'same53':'First answer|-32|-15|2|19|36;At seventeen|2|2|2|2|2',
'inverse53':'Steps|Distance|Full turns|Remainder;1|17|0|17;40|680|7|1;61|1037|10|67',
'keys53':'Prime|Root m|1 / 2|1 / (2m);17|4|9|15;97|22|49|86',
'inside53':'Scale inputs|Pair sums|Products|Recover|Total;2|4|2|2 + 2|12',
'home53':'Difference|Scale k|Form z|Center|Total;1|1|2|3|7',
'divide53':'Dividend|At 17|Quotient|Quotient at 17;34|0|2|2;51|0|3|3',
'ticket54':'Position|0|1|2|3|4|5|6|7;Weight|1|w|w²|w³|w⁴|w⁵|w⁶|w⁷',
'wrap54':'First light|Second light|Together|Destination;7|2|9|1;w to power 7|w squared|w to power 9|w',
'cancel54':'Before|1|2|4|8|16|15|13|9;After|2|4|8|16|15|13|9|1',
'call54':'Address|0|1|2|3|4|5|6|7;Corrected sum|0|0|0|8|0|0|0|0',
'bill54':'Visitor|0|1|2|3|4|5|6|7;First|2|13|13|2|0|6|6|0;Second|2|4|14|7|4|8|5|6;Product|4|1|12|14|0|14|13|0',
'reverse54':'Visitor|0|1|2|3|4|5|6|7;Partner|0|7|6|5|4|3|2|1',
'roots55':'Exponent|At 12,289|At 40,961;1|49|40;2|2401|1600;4|1260|20418;256|10810|26420;512|12288|40960',
'home55':'Positions|Products|Additions;16|256|240;32|1024|992;64|4096|4032',
'lane55':'Table|Reduce|Meetings|Pair products|Scale;n - 2|2n|9nk / 2|n|n',
'stitch55':'At p|At q|Steps|Answer;813|9085|114|1,401,759',
'marks55':'Positions|Home|Away;16|496|844;32|2,016|1,980;64|8,128|4,540;128|32,640|10,236;1,024|2,096,128|109,564',
'time55':'Positions|Home (ms)|Away (ms);16|0.035|0.118;32|0.125|0.256;64|0.470|0.558;128|1.826|1.269;256|7.218|2.776;512|30.063|5.853;1,024|121.298|12.179',
'fake55':'Inputs at zero|Home|At 12,289;123 and 100|12,300|11;11 and 1|11|11',
'blind55':'Address|0|1|All others;Added error|1|-1|0;Weighted error|1|-z|0',
'dial56':'First slice|Second slice|Mixture;(1, 0)|(0, c)|(x, cy);(0, 1)|(1, 0)|(y, x)',
'listen56':'h|P|R|Difference;1|21|-1|22;1/2|12.5|1.5|11;1/4|9|3.5|5.5;1/10|7.14|4.94|2.2',
'dual56':'Multiply|1|e;1|1|e;e|e|0',
'noise56':'h|Tensor error|Worst slope error;1/2|1/4|2d;1/4|1/16|4d;1/8|1/64|8d',
'shadows56':'Family|At x = 0, y = 1|Board rank;Moving dial|(0, 0) and (1, 0)|1;Scalar identity|(0, 0) and (0, 0)|0',
'slopes57':'Slope|3|8|13|18|23;At 5|16|16|16|16|16;At -5|11|11|11|11|11',
'compare57':'Slope|P at 125|R at 125|Difference;3|16|111|30;8|41|86|80',
'lift57':'m|2|7|12|17|22;1 + m² at 25|5|0|20|15|10',
'next57':'j|0|1|2|3|4;New slope|7|32|57|82|107;2 + 4j at 5|2|1|0|4|3',
'branch57':'Candidate|0|5|10|15|20;Square at 25|0|0|0|0|0;Less five at 25|20|20|20|20|20',
'ten57':'At 25|Five lifts at 125;5|5, 30, 55, 80, 105;20|20, 45, 70, 95, 120',
'law57':'Dial at p|Directions at p|Products at every depth;Nonzero square|2|2;Zero|1|3;Nonsquare|0|3'
}
data['waves54']='k|0|1|2|3|4|5|6|7;'+';'.join('|'.join(map(str,[i]+[pow(2,i*j,17) for j in range(8)])) for i in range(8))
sizesTrip={n:(24 if n=='waves54' else 29)*(t.count(';')+1) for n,t in data.items()}
sizesTrip.update(period53=98,interval53=115,stay53=126,wheel53=175,roots54=165,replies54=125,fork54=129,levels54=156,race55=130,cover55=105,window56=159,chord56=168,line56=129,addresses56=150,cross56=171,contact56=145,fiber57=139,down57=136,digit57=117,shift57=109)
def drawTrip(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    if name in data:
        rows=[r.split('|') for r in data[name].split(';')]
        n=len(rows[0])
        first={6:100,9:102}.get(n,430/n)
        if name=='law57':table(rows,[131,120,179])
        elif name=='ten57':table(rows,[88,342])
        elif name=='shadows56':table(rows,[133,179,118])
        else:table(rows,[first]+[(430-first)/(n-1)]*(n-1))
        return
    def path(pts,k=teal,t=2):
        for a,b in zip(pts,pts[1:]):line(*a,*b,k,t)
    def card(x,y,w,v,color=pale):
        box(x-w/2,y-14,w,28,color)
        label(x,y+4,v,ink if color==pale else cream)
    if name in ('wheel53','roots54'):
        pts=[(215+57*math.sin(j*math.pi/4),86-57*math.cos(j*math.pi/4)) for j in range(8)]
        path(pts+[pts[0]],gray,1.2)
        if name=='wheel53':path([pts[7],pts[0],pts[1]],rust,3)
        for j,(x,y) in enumerate(pts):
            dot(x,y,rust if name=='wheel53' and j==1 else teal,4)
            label(215+1.28*(x-215),89+1.28*(y-86),j if name=='wheel53' else pow(2,j,17))
        label(215,90,'+ 2' if name=='wheel53' else 'times 2',teal)
    elif name=='period53':
        line(27,48,403,48,gray)
        for j in range(3):
            x=55+160*j
            dot(x,48,rust if j==1 else teal);label(x,70,[-2259,-610,1039][j])
            if j<2:label(x+80,33,'+ 1649',gray)
    elif name in ('interval53','cover55'):
        h=name=='interval53'
        for y,w,title in [(28,189,'One complete period'),(78,183 if h else 123,'Possible answers')]:
            box(215-w,y-10,2*w,20,pale)
            label(215,y+4,title,teal)
            for side in [-1,1]:line(215+w*side,y-11,215+w*side,y+11,rust,2)
        for j,x in enumerate([215-w,215+w]):label(x,104,('-' if j==0 else '')+('800' if h else '163,840,000'))
    elif name in ('stay53','race55'):
        a=name=='stay53'
        for y,title in [(30,'At 17' if a else 'Direct sum'),(95,'At 97' if a else 'Two rooms')]:
            path([(107,62),(132,y),(143,y)],gray,1.4)
            path([(285,y),(293,y),(321,62)],gray,1.4)
            card(214,y,142,title)
        card(56,62,103,'100 pairs' if a else 'Two lists',teal)
        card(373,62,104,'One return' if a else 'One list',teal)
    elif name=='replies54':
        for j in range(8):
            x=46+48*j
            for i in range(8):dot(x,13+11*i,teal if j==i else gray,4 if i==j else 1)
            label(x,114,j)
    elif name=='fork54':
        for y,a,b in [(28,'E','E + zO'),(100,'zO','E - zO')]:
            line(127,y,303,y);line(127,y,303,128-y,rust,1.5)
            card(80,y,94,a);card(350,y,94,b)
    elif name=='levels54':
        for row in range(4):
            y=16+37*row
            if row<3:
                for i in range(8):
                    x=110+40*i
                    line(x,y,x,y+37,gray,0.7)
                    line(x,y,110+40*(i^(1<<row)),y+37,teal,1.1)
            for j in range(8):dot(110+40*j,y,ink,3)
            label(49,y+4,['Single lamps','Pairs','Fours','Eight'][row])
    elif name=='window56':
        for j,x in enumerate((75,215,355)):
            w=[46,23,0][j]
            line(x-60,30,x+60,30,gray)
            for sign in (-1,1):
                line(x,118,x+sign*w,30,teal,2);dot(x+sign*w,30,rust,3)
            dot(x,118,ink,3);label(x,144,['h = 1','h = 1/2','h = 0'][j])
    elif name=='line56':
        for x,a in [(107,40),(323,0)]:
            for s in (-1,1):line(x+s*a,12,x-s*a,94,teal,2)
            dot(x,53,ink);label(x,119,'Two kernels' if a else 'One singular line')
    elif name=='chord56':
        def pt(z,f):return 210+137*z,112-7*f
        line(26,112,398,112,gray);line(210,9,210,149,gray)
        path([pt(i/100,6+11*i/100+4*(i/100)**2) for i in range(-123,70)],teal,2.7)
        for v,k in [(6,rust),(7,ink)]:line(*pt(-.95,v-11*.95),*pt(.65,v+11*.65),k,1.3)
        for z in [-.5,.5]:dot(*pt(z,7+11*z),ink,3)
        label(407,116,'z');label(184,15,'F(z)');label(216,164,'Chord and tangent have the same slope.',gray)
    elif name=='addresses56':
        for x,swap in [(40,0),(258,1)]:
            def pt(i):return (x+81*(i&1)+38*((i>>1)&1),115-69*((i>>2)&1)-27*((i>>1)&1))
            for i in range(8):
                for j in [1,2,4]:
                    if not i&j:line(*pt(i),*pt(i+j),gray,1)
            for i in range(8):dot(*pt(i),rust if (i^swap) in (0,3,5) else gray,5 if (i^swap) in (0,3,5) else 2)
            label(x+59,141,'After exchange' if swap else 'Before exchange')
    elif name=='cross56':
        def pt(i,v):return 58+3*(i-50),144-5400*v
        line(58,9,58,144,gray);line(58,144,358,144,gray)
        path([pt(i,(i/1000)**2+.001) for i in range(50,151)])
        path([pt(i,1/i) for i in range(50,151)],rust)
        for j in (50,100,150):label(pt(j,0)[0],161,str(j/1000))
        label(392,24,'h² + d',teal);label(386,110,'d / h',rust);label(30,14,'Error');label(381,148,'h')
    elif name=='contact56':
        for x,t in [(73,'Crossing'),(215,'Contact'),(357,'Zero board')]:
            line(x-59,66,x+59,66,gray);line(x,12,x,116,gray)
            if x==73:line(x-43,23,x+43,109,rust,2)
            else:path([(x+i,66-i*i/40) for i in range(-44,45)],teal if x==215 else rust)
            dot(x,66,ink,3);label(x,136,t)
    elif name=='fiber57':
        for i in range(5):
            x=51+82*i
            line(215,35,x,92,gray)
            card(x,106,60,str(5*i),teal if i in (1,4) else pale)
        card(215,23,110,'0 at five',teal)
    elif name=='down57':
        for y,a,b in [(26,'Inputs at 25','Outputs at 25'),(103,'Inputs at 5','Outputs at 5')]:
            line(145,y,285,y,teal);card(85,y,120,a);card(345,y,120,b)
            label(215,y-8,'Two products',teal)
        for x in (85,345):line(x,40,x,89,rust,2);label(x+37,68,'Reduce',rust)
    elif name in ('digit57','shift57'):
        for j in range(3):
            card(102+113*j,26,104,['High digit','Next digit','Zero'][j] if name=='digit57' else ['k digits','r zeros','Base p'][j],teal if j<2 else pale)
        if name=='digit57':
            for j in range(2):
                line(102+113*j,40,215+113*j,70,gray);card(215+113*j,84,104,['High digit','Next digit'][j])
            label(68,86,'Divide by 5',rust)
        else:
            line(102,40,215,70,gray);card(215,84,104,'k digits',teal);label(75,86,'Remove zeros',rust)
    else:raise ValueError(name)
