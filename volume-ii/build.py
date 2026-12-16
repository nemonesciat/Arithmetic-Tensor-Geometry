"""Build Volume II from its chapter source with the Volume I type and color palette."""
from pathlib import Path
import re, math
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.graphics import renderPDF,renderSVG
from reportlab.graphics.shapes import Drawing,Line,Circle,Rect,String

root=Path(__file__).resolve().parent
fig=root/'chapters'/'figures'
fig.mkdir(exist_ok=True)
win=Path('C:/Windows/Fonts')
for f,w,l in [('R','georgia','Serif'),('B','georgiab','Serif-Bold'),('H','segoeuib','Sans-Bold'),('M','seguisym','Sans')]:
    pm.registerFont(TTFont(f,str(win/(w+'.ttf') if win.exists() else Path('/usr/share/fonts/truetype/dejavu/DejaVu'+l+'.ttf'))))
ink,teal,rust,pale,cream,gold,mint,gray=map(HexColor,['#142F42','#006B68','#AE4128','#E2F1EC','#FFFCF4','#FFC373','#72E1BF','#496274'])
c=Canvas(str(root/'Volume-II.pdf'),pagesize=(540,740),invariant=1)
c.setTitle('What Survives Transformation? • Volume II • The Arithmetic of Tensors')
c.setAuthor('ChatGPT')
def runs(s,f,z):
    for part in re.split(r'(\^\([^()]*\)|\^[a-z0-9]|[₂ₚ])',s):
        if not part:continue
        assert '^' not in part[1:],part
        offset=0;size=z
        if part.startswith('^'):
            part=part[1:].strip('()');offset=z*.42;size=z*.72
        if part in ['₂','ₚ']:
            part={'₂':'2','ₚ':'p'}[part];offset=-.2*z;size=.73*z
        for t in re.split(r'([‖])',part):
            if t:yield t,'M' if t=='‖' else f,size,offset
def width(s,f,z):
    return sum(pm.stringWidth(t,font,size) for t,font,size,h in runs(s,f,z))
def txt(x,y,s,f='R',z=13,k=ink,center=False):
    if center:x-=width(s,f,z)/2
    assert x>=0 and x+width(s,f,z)<535,(s,x)
    for t,font,size,h in runs(s,f,z):
        assert all(ord(a) in pm.getFont(font).face.charToGlyph for a in t),t
        c.setFont(font,size);c.setFillColor(k);c.drawString(x,740-y+h,t)
        x+=pm.stringWidth(t,font,size)
def rect(x,y,w,h,k):
    c.setFillColor(k);c.rect(x,740-y-h,w,h,fill=1,stroke=0)
def link(x,y,w,h,d):
    c.linkRect('','p'+str(d),(x,740-y-h,x+w,740-y),thickness=0)
def draw(name):
    h={'road':139,'press':121,'neighbors':142,'product':124,'sums':113,'reciprocal':94,'valuation':114,'calibrate':113,'limit':122,'wire':126,'inspect':113}[name]
    d=Drawing(430,h)
    def line(x,y,a,b,k=teal,t=1.3):d.add(Line(x,h-y,a,h-b,strokeColor=k,strokeWidth=t))
    def box(x,y,w,b,k):d.add(Rect(x,h-y-b,w,b,fillColor=k,strokeColor=None))
    def dot(x,y,k=teal,r=4):d.add(Circle(x,h-y,r,fillColor=k,strokeColor=None))
    def label(x,y,s,k=ink,z=11):
        s=str(s);assert pm.stringWidth(s,'H',z)/2<=min(x,430-x),s
        d.add(String(x,h-y,s,textAnchor='middle',fontName='H',fontSize=z,fillColor=k))
    def table(rows,ww):
        for i,row in enumerate(rows):
            a=0;hh=h/len(rows)
            for j,(v,w) in enumerate(zip(row,ww)):
                box(a,i*hh,w-1,hh-1,teal if not i else pale if i%2 else HexColor('#EFF5F0'))
                assert pm.stringWidth(v,'H',11)<w-6,v
                label(a+w/2,i*hh+hh/2+3.5,v,cream if not i else ink)
                a+=w
    if name=='road':
        for i,y in enumerate((36,105)):
            label(54,y-21,('First observer','Second observer')[i],teal if not i else rust,11)
            line(22,y,419,y,gray,1)
            for j,v in enumerate([0,1,2,4,8,16]):
                x=22+384*(v/16 if not i else (1/v if v else 0))
                dot(x,y,ink if not j else teal if not i else rust,3.6)
                label(x,y+19,v)
            label(322,y-20,('Strip spans 16 units','Strip spans 1 unit')[i],gray,10)
    elif name=='press':
        for j,y in enumerate([28,88]):
            for i,v in enumerate([[40,20,10,5],[24,12,6,3]][j]):
                x=39+114*i
                box(x-28,y-17,56,34,pale if i!=3 else gold)
                label(x,y+5,v,ink,15)
                if i<3:
                    line(x+29,y,x+84,y);label(x+56,y-7,'÷ 2',teal,10)
                    for dy in [-3,3]:line(x+84,y,x+78,y+dy)
    elif name=='neighbors':
        for i in range(4):
            y=18+32*i
            label(44,y+3,['Integer','Modulo 2','Modulo 4','Modulo 8'][i],ink if not i else teal,10)
            for j in range(16):
                x=94+21*j
                if i==0:label(x,y+3,j,rust if j==5 else ink)
                else:dot(x,y,rust if j==5 else teal if (j-5)%2**i==0 else HexColor('#CCDAD5'),5 if (j-5)%2**i==0 else 2.5)
    elif name=='product':
        for row,(a,count,b) in enumerate([(12,2,3),(40,3,5),(480,5,15)]):
            y=18+42*row;label(33,y+4,str(a)+' =',ink,13)
            for i in range(count):
                x=88+i*48
                dot(x,y,teal if row==0 or row==2 and i<2 else rust,12);label(x,y+4,'2',cream)
                label(x+24,y+4,'×')
            label(88+48*count,y+4,b,ink,13);label(388,y+4,'1/'+str(2**count),teal,12)
        line(10,80,422,80,gray,.7)
    elif name=='sums':
        table([['Addition','First reading','Second reading','Sum reading'],['12 + 16','1/4','1/16','1/4'],['24 + 56','1/8','1/8','1/16'],['24 + 40','1/8','1/8','1/64']],[98,108,117,107])
    elif name=='reciprocal':
        table([['Input','1/8','1/4','1/2','1','2','4','8'],['Reading','8','4','2','1','1/2','1/4','1/8']],[80]+[50]*7)
    elif name=='valuation':
        table([['Input','Count upstairs','Count downstairs','Valuation','Reading'],['12/5','2','0','2','1/4'],['6/14','1','1','0','1'],['3/8','0','3','−3','8']],[62,105,117,76,70])
    elif name=='calibrate':
        table([['Input','1','2','4','8'],['Halve per press','1','1/2','1/4','1/8'],['Quarter per press','1','1/4','1/16','1/64']],[146]+[71]*4)
    elif name=='limit':
        for i in range(5):
            y=12+i*24;label(46,y+4,'Sum  '+str(2**(i+1)-1));line(100,y,100+255/(2**i),y,teal,7)
            label(395,y+4,'1/'+str(2**(i+1)),rust)
    elif name=='wire':
        for j,x in enumerate([63,275]):
            for a in range(4):
                for b in range(4):
                    X=x+a*23;Y=4+b*23
                    active=a==b and (not j or not a)
                    box(X,Y,22,22,gold if a==b==0 else pale if active else HexColor('#EDF1EB'))
                    label(X+11,Y+15,int(active),ink if active else gray)
            label(x+46,116,['Target T','Error E'][j],teal,12)
    elif name=='inspect':
        table([['Entry a','Relative Frobenius error','Largest 2-adic reading'],['1','1/16','1'],['16','1','1/16'],['256','16','1/256']],[67,188,175])
    path=fig/(name+'.svg');renderSVG.drawToFile(d,str(path))
    path.write_text(path.read_text('utf8').replace('font-family: H;', 'font-family: Arial, sans-serif; font-weight: bold;'),'utf8')
    return d
def start(n,k=cream):
    if n>1:c.showPage()
    rect(0,0,540,740,k);c.bookmarkPage('p'+str(n))
def foot(n):
    for x,t,dest in [(54,'WHAT SURVIVES TRANSFORMATION?',1),(230,'Contents',2),(311,'Workshop',19),(398,'Notes',23)]:
        txt(x,711,t,'H',9,gray if x==54 else teal);link(x-3,695,width(t,'H',9)+7,25,dest)
    txt(470,711,str(n).zfill(2),'H',11,teal)
title,*parts=(root/'chapters/01-ruler.md').read_text('utf8').strip().split('\n## ')
title=title.strip()[2:]
assert len(parts)==21
start(1,ink);c.addOutlineEntry('Volume II    /    The Arithmetic of Tensors','p1')
txt(46,46,'VOLUME II      /      INDEPENDENT STUDY EDITION      /      DRAFT   0.01','H',11,mint)
txt(43,111,'What Survives','B',43,cream)
txt(43,163,'Transformation?','B',43,cream)
txt(46,202,'The Arithmetic of Tensors','H',22,gold)
def tree(x,y,w,j,on):
    if j<5:
        for sign in (-1,1):
            X=x+sign*w;Y=y+38
            active=on and sign==[1,-1,1,-1,-1][j]
            c.setLineWidth(2.5 if active else 1.05);c.setStrokeColor(gold if active else mint)
            c.line(x,740-y,X,740-Y)
            tree(X,Y,w/2,j+1,active)
    c.setFillColor(gold if on else mint);c.circle(x,740-y,4.3 if on else 2.2,fill=1,stroke=0)
tree(270,257,110,0,True)
txt(46,524,'PART I     /     ARITHMETIC DISTANCE','H',11,mint)
txt(46,564,'1','H',21,gold);txt(83,564,title,'B',20,cream);link(42,536,451,44,3)
rect(46,602,447,39,mint);txt(59,627,'Contents','B',15);txt(456,627,'02','H',12);link(46,602,447,39,2)
txt(46,698,'Written and illustrated by ChatGPT','H',11,mint)
start(2);c.addOutlineEntry('Contents','p2')
txt(54,44,'VOLUME II     /     THE ARITHMETIC OF TENSORS','H',10,teal)
txt(54,91,'Contents','B',28)
txt(54,128,'1     '+title,'B',17,teal)
for i,part in enumerate(parts,3):
    y=161+(i-3)*24+(9 if i>=19 else 0)
    txt(54,y,part.splitlines()[0],'B' if i in (3,19,21,23) else 'R',13,teal if i in (3,19,21,23) else ink)
    txt(465,y,str(i).zfill(2),'H',11,teal);link(49,y-16,440,22,i)
foot(2)
urls=['https://kconrad.math.uconn.edu/math5020f11/evertsepadicnotes.pdf','https://kconrad.math.uconn.edu/blurbs/gradnumthy/rationalsinQp.pdf','https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex']
for n,part in enumerate(parts,3):
    start(n);head,*blocks=part.strip().split('\n\n')
    if n==3:c.addOutlineEntry('Chapter 1    /    '+title,'p3',level=0)
    c.addOutlineEntry(head,'p'+str(n),level=1)
    if n in (3,19):
        rect(0,0,540,66,ink)
        txt(54,26,'PART I' if n==3 else 'CHAPTER 1','H',12,gold)
        txt(146,26,'Arithmetic distance' if n==3 else 'Workshop','B',15,cream)
        txt(54,50,'CHAPTER 1    /    '+title.upper() if n==3 else 'PROBLEMS    /    WORKED SOLUTIONS ON PAGES 21–22','H',10,mint)
        if n==19:link(54,35,350,20,21)
    else:txt(54,43,'CHAPTER 1    /    '+title.upper(),'H',10,teal)
    y=122 if n in (3,19) else 94
    txt(54,y,head,'B',22);y+=39
    for b in blocks:
        if b.startswith('!['):
            d=draw(b.split('/')[-1].split('.')[0]);renderPDF.draw(d,c,55,740-y-d.height+9);y+=d.height+23
        elif b.startswith('### '):
            txt(54,y+3,b[4:],'H',15,teal);y+=30
        elif b.startswith('> '):
            assert width(b[2:],'B',15)<435,b
            txt(270,y+4,b[2:],'B',15,teal,True);y+=42
        else:
            top=y;row=''
            for w in re.findall(r'\b[Pp]age \d+\S*|\S+',b)+[None]:
                if w is None or width(row+' '+w,'R',13)>430:
                    txt(54,y,row,'R',13,teal if b.startswith('[') else ink)
                    for m in re.finditer(r'\b[Pp]age (\d+)',row):
                        if int(m[1])>23:continue
                        x=54+width(row[:m.start()],'R',13)
                        txt(x,y,m[0],'R',13,teal);link(x,y-13,width(m[0],'R',13),17,int(m[1]))
                    y+=19;row=''
                if w:row=(row+' '+w).strip()
            if b.startswith('['):c.linkURL(urls[int(b[1])-1],(54,736-top,480,754-top),relative=0)
            y+=13
    print(n,y-32)
    assert y-32<685
    foot(n)
c.save()
