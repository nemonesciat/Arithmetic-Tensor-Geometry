"""Part VIII. Vector illustrations and accessible tables from the chapter sources."""
from pathlib import Path
import re, math
from reportlab.pdfbase.pdfmetrics import stringWidth
tables={}
for f in (Path(__file__).parent/'chapters').glob('*.md'):
    for name,block in re.findall(r'\]\(figures/(ledger\w+)\.svg\)\n\n((?:\| .+ \|\n)+)',f.read_text('utf8')):
        tables[name]=[[v.strip() for v in row.strip('|').split('|')] for i,row in enumerate(block.splitlines()) if i!=1]
sizes8={name:27*len(t) for name,t in tables.items()}
sizes8.update(dict.fromkeys('center66 lines66 relation66 cells66 normal67 factor67 shear67 tickets68 shares68 strip68 tangent68 squares68 account68 drawers68 bend68 cube69 equal69 dual69 signs70 fold70 split70 escape70 packet71 restore71 steps72 assist72 half73 rank73 corner73 treads74 pairs74 product75 charges75'.split(),126))

def draw8(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    if name in tables:
        rows=tables[name]
        widths=[max(stringWidth(s,'H',11) for s in col)+10 for col in zip(*rows)]
        assert sum(widths)<=430,(name,widths)
        return table(rows,[w+(430-sum(widths))/len(widths) for w in widths])
    def arrow(x,y,X,Y,k=teal):
        a=math.atan2(Y-y,X-x)
        line(x,y,X,Y,k,2)
        for u in (a+.48,a-.48):line(X,Y,X-7*math.cos(u),Y-7*math.sin(u),k,2)
    def card(x,y,w,t,k=pale):
        box(x-w/2,y-12,w,24,k)
        label(x,y+4,t,cream if k in (ink,teal,rust) else ink)
    def grid(x,y,vs,n=2,s=23):
        for i,v in enumerate(vs):
            a=x+(i%n)*s;b=y+(i//n)*s
            box(a,b,s-1,s-1,gold if str(v).startswith('−') else pale if v else cream)
            label(a+s/2,b+s/2+3,v,ink if v else gray)
    def path(pts,k=teal,t=1.6):
        for a,b in zip(pts,pts[1:]):line(*a,*b,k,t)
    def bars(y,vals,title,desc=''):
        label(58,y+4,title)
        x=121
        for i,v in enumerate(vals):
            w=221*v/sum(vals)
            box(x,y-10,w-1,20,teal if i%2==0 else gold)
            if w>=24:label(x+w/2,y+4,str(v),cream if i%2==0 else ink)
            x+=w
        if desc:label(385,y+4,desc,rust)
    def flow(words,sub):
        for i,(t,u) in enumerate(zip(words,sub)):
            x=63+152*i
            card(x,50,122,t,teal if i==1 else pale);label(x,92,u)
            if i<2:arrow(x+64,50,x+86,50,rust)
    if name in ('center66','lines66'):
        for x,r in [(104,0),(320,1)]:
            pts=[(x-34,86),(x+34,86),(x+34,18),(x-34,18)] if not r else [(x,94),(x+42,52),(x,10),(x-42,52)]
            path(pts+[pts[0]])
            if name=='center66':
                for i in (0,1):line(*pts[i],*pts[i+2],gray,1)
                dot(x,52,rust,5)
            elif r:
                line(x-76,52,x+76,52,rust);line(x,2,x,101,rust);dot(x+21,73,rust,5)
            else:dot(x,86,rust,5)
            for p in pts:dot(*p,ink)
            label(x,119,(['E = (1, 1)','E = (0, 2)'] if name=='center66' else ['E = (1, 0)','E = (1, 1)'])[r])
        arrow(187,52,236,52)
    elif name=='relation66':
        for j,t in enumerate('ABCDE'):label(105+j*70,17,t)
        for i,vals in enumerate([[1,1,0,0,'−2'],[1,'−1','−1',1,0]]):
            y=49+43*i;label(32,y+4,['Before','After'][i])
            for j,v in enumerate(vals):card(105+70*j,y,61,v,teal if v else pale)
    elif name in ('cells66','packet71'):
        a,b=(2,4) if name=='cells66' else (3,1)
        for i in range(9):
            for j in range(5):dot(35+i*26,16+j*23,rust if i%a==j%b==0 else gray,4 if i%a==j%b==0 else 2)
        arrow(35,108,35+26*a,108);arrow(35,108,35,108-23*b)
        card(340,48,132,f'{a} × {b} = {a*b}',teal);label(340,87,'residue classes')
    elif name=='normal67':
        for i,t in enumerate(['(1, 1, 0)    (1, 7, 12)','(1, 1, 0)    (0, 1, 2)']):
            y=30+i*62
            card(91,y,170,t)
            arrow(184,y,245,60,rust)
        card(339,60,157,'(2, −2, 1)',teal)
        label(339,100,'length 3')
    elif name in ('shear67','equal69','dual69'):
        examples={'normal67':([[(60,0),(35,-32)],[(60,0),(0,-51)]],['a, b   ·   area 18','a, (b − a)/6   ·   area 3']),
        'shear67':([[(32,0)],[(32,-64)]],['(1, 0)','(1, 2)']),
        'equal69':([[(78,0),(22,-32)],[(50,0),(0,-50)]],['area fixed','equal lengths']),
        'dual69':([[(36,-36),(36,36)],[(72,-18),(18,72)]],['(1, 1)  and  (1, −1)','(2, 1/2)  and  (1/2, −2)'])}
        vs,titles=examples[name]
        for i,v in enumerate(vs):
            x=63+i*221;y=(45 if not i else 27) if name=='dual69' else 86
            if name=='shear67':line(x-19,y,x+86,y,gray,.7);line(x,y-80,x,y+9,gray,.7)
            for j,(a,b) in enumerate(v):arrow(x,y,x+a,y+b,[teal,rust][j])
            if name=='normal67':arrow(x,y,x-27,y+14,ink)
            label(x+33,120,titles[i])
        arrow(186,50,228,50,gray)
    elif name=='factor67':flow(['Transpose of W','A','U'],['Read r scores','Change the steps','Place in C'])
    elif name=='tickets68':
        for i,vals in enumerate([(3,1),(2,2)]):
            for j,v in enumerate(vals):
                for h in range(v):card(59+77*j+i*227,83-26*h,58,'A' if not j else 'B',teal if not j else gold)
            label(98+227*i,118,['3 and 1','2 and 2'][i])
        arrow(179,63,244,63)
    elif name=='shares68':bars(40,[1,1],'Count','1/2 each');bars(86,[3,1],'Size','3/4, 1/4')
    elif name=='strip68':
        for i,(t,w) in enumerate([('Matched',27/256),('Equal',1/16)]):
            y=32+59*i;label(54,y+4,t);box(118,y-10,216,20,pale);box(118,y-10,216*w,20,teal);label(384,y+4,['27/256','1/16'][i])
    elif name in ('tangent68','bend68','half73'):
        if name=='tangent68':
            pts=[(96+x*120,68-46*math.log(x)) for x in [i/100 for i in range(30,231)]]
            line(132,100.2,372,8.2,rust,2);path(pts);dot(216,68,ink)
            label(81,34,'log x',teal);label(384,49,'x − 1',rust);label(216,109,'x = 1')
        elif name=='bend68':
            for f,k in [(lambda x:-math.log(1-4*x*x)/2,teal),(lambda x:2*x*x,rust)]:
                path([(215+x*290,95-159*f(x)) for x in [i/100 for i in range(-41,42)]],k,2)
            label(44,32,'K',teal);label(384,54,'2t²',rust);label(215,119,'t = 0')
        else:
            line(70,96,360,96,gray);path([(90,96),(340,16)],teal);path([(90,16),(340,96)],rust)
            for x,t in [(90,'0'),(215,'1/2'),(340,'1')]:label(x,116,t)
            for x,y in [(90,96),(215,56),(340,96)]:dot(x,y,ink)
            label(54,17,'1 − s',rust);label(370,18,'s',teal)
    elif name=='squares68':
        for x,a,v in [(99,56,2),(305,56*math.sqrt(2),4)]:
            box(x-a/2,92-a,a,a,pale);line(x-a/2,92,x+a/2,92,teal,3);label(x,95-a/2,v);label(x,118,'share 1/3' if v==2 else 'share 2/3')
    elif name=='account68':
        for i,t in enumerate(['prime loss','log index / r','log volume / r','allowance']):
            x=45+113*i;dot(x,60,ink);label(x,92,t)
            if i<3:arrow(x+7,60,x+106,60);label(x+56,37,['local K','height','real K / 2'][i],rust)
    elif name=='drawers68':
        for i,(t,vs) in enumerate([('Demand',[3,1,2,2]),('Before',[1,1,3,3]),('After',[2,2,2,2])]):bars(22+40*i,vs,t,'out of 8')
    elif name in ('cube69','corner73'):
        for j,x in enumerate((66,298)):
            pts=[(x+i*68+k*30,37+h*58-k*27) for k in range(2) for h in range(2) for i in range(2)]
            for i,p in enumerate(pts):
                for b in (1,2,4):
                    if not i&b:line(*p,*pts[i+b],gray,1)
            for i,p in enumerate(pts):
                on=((i in (0,7))==bool(j)) if name=='cube69' else (i==0 if j==0 else i in (1,2,4))
                dot(*p,rust if on and j else teal if on else gray,6 if on else 2)
            label(x+49,118,(['Six singletons','One signed pair'] if name=='cube69' else ['Corner   ·   t³','Neighbors   ·   t'])[j])
    elif name=='signs70':
        for i in range(2):
            label(56,35+58*i,['Minus','Plus'][i])
            for j in range(3):grid(123+j*105,8+58*i,[int(h==j) for h in range(3)]+['−1' if not i else 1])
    elif name in ('fold70','split70','rank73'):
        for j,x in enumerate([73,295]):
            grid(x,16,([1,0,0,0] if not j else [0,0,0,1]) if name=='rank73' else [1,1,1,1 if not j else '−1'],2,32)
            label(x+32,109,{'fold70':['det = 0','det = −2'],'split70':['equal rows','perpendicular rows'],'rank73':['First slice','Second slice']}[name][j])
    elif name=='escape70':
        for i,w in enumerate([16,128]):
            y=29+53*i;label(54,y+3,['t = 1/2','t = 1/4'][i]);box(120,y-6,w*1.66,12,rust);label(376,y+3,w,rust)
            box(120,y+10,88/(2**i),6,teal)
        label(216,120,'Corner magnitude (ochre) and first score (green), separate scales')
    elif name=='restore71':flow(['New columns','B','Old columns'],['One address','Integer mixing','Same address'])
    elif name=='steps72':
        for i,t in enumerate([(0,3),(1,2),(2,1)]):
            x=68+144*i
            for j,m in enumerate(t):
                for l in range(m):box(x-30+33*j,73-l*22,27,19,teal if not j else gold)
            label(x,118,f'{t[0]}  and  {t[1]}')
    elif name=='assist72':flow(['U','M','W'],['Legal row move','Input board','Size preserved'])
    elif name=='treads74':
        for j,t in enumerate(['White','Ochre']):
            label(42,32+44*j,t)
            for i in range(9):dot(108+36*i,28+44*j,teal if not j else rust,5) if i%2==j else dot(108+36*i,28+44*j,gray,1.3)
        for i in range(9):label(108+36*i,110,str(i-4))
    elif name=='pairs74':flow(['All pairs','New pairs','Same values'],['Start','Bijection','Determinants'])
    elif name=='product75':flow(['√3','1','1 / √3'],['Real','At two','At three'])
    elif name=='charges75':
        for i,vs in enumerate([['Shares','Local K','Height','Real K / 2'],['Steps','Remainder','Missed steps']]):
            label(45,39+51*i,vs[0])
            for j,t in enumerate(vs[1:]):card(150+108*j,35+51*i,100,t,teal if not i else gold)
    else:raise KeyError(name)
