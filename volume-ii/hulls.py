"""Chapter 39. Oblique projections of the address cube and the five-lamp hull."""
from itertools import product
from reportlab.graphics.shapes import Polygon

sizes39=dict(cube39=199, weights39=144, scales39=139, bary39=157,
             nearest39=170, outside39=146, segment39=145, pyramid39=196,
             edge39=156, share39=148, bowl39=153, slopes39=138,
             reduce39=148, copies39=150, basis39=150, summary39=147)


def draw39(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    def fill(points):
        coords=[v for x,y in points for v in (x,d.height-y)]
        d.add(Polygon(coords,fillColor=pale,strokeColor=None))
    def outline(points,color=teal):
        for a,b in zip(points,points[1:]+points[:1]):line(*a,*b,color,1.65)
    def hull(points):
        fill(points)
        outline(points)
        for a in points:dot(*a,teal,3.5)
    def dash(a,b,color=gray):
        x,y=a
        u,v=b
        for j in range(0,18,2):
            line(x+(u-x)*j/18,y+(v-y)*j/18,x+(u-x)*(j+1)/18,y+(v-y)*(j+1)/18,color,.8)
    if name=='cube39':
        def project(t):
            x,y,z=t
            return (204+75*x+34*y,100-23*y-56*z)
        points=[project(t) for t in ((-1,1,1),(1,-1,1),(1,1,-1))]
        fill(points)
        for t in product((-1,1),repeat=3):
            for j in range(3):
                if t[j]==-1:
                    v=list(t)
                    v[j]=1
                    line(*project(t),*project(v),gray,.7)
        outline(points)
        for a in points:dot(*a,teal,4)
        for x,y,s in [(142,16,'211'),(279,68,'121'),(339,137,'112')]:label(x,y,s,teal)
        dot(204,100,rust,4)
        label(180,105,'O',rust,12)
    elif name=='weights39':
        table([['Address','x','y','z','Sum'],['211','−1','1','1','1'],
               ['121','1','−1','1','1'],['112','1','1','−1','1']],[122,75,75,75,83])
    elif name=='scales39':
        table([['Digit','Position 1','Position 2','Position 3'],
               ['1','t²','1/t','t³'],['2','1/t²','t','1/t³']],[77,117,117,119])
    elif name=='bary39':
        a,b,c=(50,128),(175,128),(103,21)
        hull([a,b,c])
        mid=(112.5,128)
        line(*c,*mid,gray,1)
        dot(*mid,ink,3)
        dot((a[0]+b[0]+c[0])/3,(a[1]+b[1]+c[1])/3,rust,4)
        for x,y,v in [(32,132,'A'),(193,132,'B'),(103,11,'C'),(112,147,'M')]:label(x,y,v)
        label(318,46,'M = (A + B)/2')
        label(318,82,'(2M + C)/3',rust,13)
        label(318,116,'Equal shares',rust)
    elif name=='nearest39':
        hull([(218,17),(365,52),(333,131),(218,149)])
        line(218,7,218,161,gray,1)
        line(48,98,218,98,rust,2)
        line(218,98,315,62,teal,1.6)
        line(207,98,207,87,gray,1)
        line(207,87,218,87,gray,1)
        for x,y in [(48,98),(218,98),(315,62)]:dot(x,y,ink,3.5)
        label(47,118,'O')
        label(202,119,'p')
        label(330,65,'v')
        label(128,80,'Shortest length',rust)
    elif name=='outside39':
        table([['Point','Dot with (1, 1, 1)','Score factor'],
               ['211','1','t'],['121','1','t'],['112','1','t']],[102,185,143])
    elif name=='segment39':
        line(62,68,368,68,teal,2)
        for x,t in [(62,'222'),(215,'O'),(368,'111')]:
            dot(x,68,rust if x==215 else teal,4)
            label(x,47,t,rust if x==215 else ink)
        label(139,98,'Half')
        label(292,98,'Half')
        label(215,130,'The line containing the hull',gray)
    elif name=='pyramid39':
        # On x1=x3, use coordinates u=x1, v=(x2+x4)/2, z=(x2-x4)/2.
        def P(u,v,z):return (212+98*u+36*v-48*z,138-32*v-108*z)
        base=[P(1,1,0),P(-1,1,0),P(-1,-1,0),P(1,-1,0)]
        apex=P(1,0,1)
        fill(base)
        for a in base:line(*apex,*a,gray,1)
        outline(base)
        for a in base:dot(*a,teal,3.5)
        for x,y,t in [(372,110,'1111'),(126,99,'2121'),(48,175,'2222'),(299,184,'1212')]:label(x,y,t,teal)
        dot(*apex,rust,4)
        label(262,17,'1112',rust)
        dot(212,138,ink,4)
        label(194,142,'O')
    elif name=='edge39':
        hull([(205,18),(347,55),(325,136),(205,136)])
        line(205,6,205,147,gray,1)
        line(74,94,205,94,rust,1.8)
        dot(74,94,rust,4)
        dot(205,94,ink,4)
        dot(205,118,ink,3)
        label(74,78,'z',rust)
        label(224,98,'p')
        label(224,123,'O')
        label(128,116,'Outside',rust)
    elif name=='share39':
        hull([(94,123),(136,24),(305,24),(367,123)])
        line(136,24,262,123,gray,1)
        dot(199,73.5,ink,4)
        dot(262,123,rust,3)
        label(120,16,'v')
        label(219,74,'O')
        label(263,141,'w',rust)
    elif name=='bowl39':
        # S(u)=exp(2u)+exp(-2u), symmetric about zero.
        from math import exp
        def p(x):return (215+143*x,119-14*(exp(2*x)+exp(-2*x)-2))
        for i in range(-60,60):line(*p(i/60),*p((i+1)/60),teal,2)
        line(39,126,391,126,gray,.7)
        dot(215,119,rust,3)
        label(215,96,'Minimum 2',rust)
        for x,v in [(72,'−1'),(215,'0'),(358,'1')]:label(x,143,v)
        label(215,23,'Two opposite unit lamps')
    elif name=='slopes39':
        table([['Digit','Weight','Rate at zero'],
               ['1','P','2P'],['2','Q','−2Q'],['Both','S','2(P − Q)']],[110,140,180])
    elif name=='reduce39':
        table([['Address','Share','Copies out of 6'],
               ['1111','1/3','2'],['1212','1/6','1'],['2121','1/6','1'],
               ['2222','1/3','2'],['1112','0','0']],[136,115,179])
    elif name=='copies39':
        words=['1111','1111','1212','2121','2222','2222']
        for i,w in enumerate(words):
            x=90+51*i
            label(x,14,i+1)
            for j,digit in enumerate(w):
                y=24+j*30
                box(x-22,y,44,27,teal if digit=='1' else ink)
                label(x,y+17,digit,cream)
        for j in range(4):label(34,41+30*j,'Slot '+str(j+1))
        label(393,14,'Counts')
        for j in range(4):label(393,41+30*j,'3 + 3',teal)
    elif name=='basis39':
        for j,vals in enumerate([('1','1','1','1'),('2','0','0','0')]):
            x=103+224*j
            for i,v in enumerate(vals):
                a=x-45+46*(i%2)
                b=8+43*(i//2)
                box(a,b,44,41,teal if v!='0' else pale)
                label(a+22,b+25,v,cream if v!='0' else ink,13)
            label(x,120,('Four corners','One corner')[j])
        line(170,51,260,51,rust,1.6)
        for i in (-1,1):line(260,51,253,51+i*4,rust,1.6)
    elif name=='summary39':
        table([['Origin','Diagonal infimum','Attained?'],
               ['Outside','Zero','No'],['Relative boundary','Positive','No'],
               ['Relative interior','Positive','Yes']],[165,162,103])
