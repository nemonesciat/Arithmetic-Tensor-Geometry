"""Build the reading copy and the diagrams used by GitHub."""
from pathlib import Path
import re
from math import pi,cos,sin
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.graphics import renderSVG,renderPDF
from reportlab.graphics.shapes import Drawing,Polygon,Line,Circle,String,Rect
from reportlab.lib.colors import HexColor as color

root=Path(__file__).resolve().parents[1]
fig=root/'chapters/figures'
fig.mkdir(exist_ok=True)
fonts=Path('C:/Windows/Fonts')
for key,name,alt in zip('RBH',['georgia','georgiab','segoeuib'],['Serif','Serif-Bold','Sans-Bold']):
    path=fonts/(name+'.ttf') if fonts.exists() else Path('/usr/share/fonts/truetype/dejavu/DejaVu'+alt+'.ttf')
    pm.registerFont(TTFont(key,str(path)))
ink,teal,rust,pale,cream,gold,mint,gray=map(color,['#142F42','#006B68','#AE4128','#E2F1EC','#FFFCF4','#FFC373','#72E1BF','#496274'])
def draw(name):
    height=dict(frames=136,grids=182,matrices=78,signs=87,totals=119,shadow=135,bars=131,primes=132,rotation=150,rulers=148,calibration=137,basis=140,boundaries=142,channels=143,sheets=114,lattice=150)[name]
    d=Drawing(430,height)
    def label(x,y,s,k=ink,z=12):
        d.add(String(x,y,s,textAnchor='middle',fontName='H',fontSize=z,fillColor=k))
    def line(x,y,u,v,k=teal,w=2):
        d.add(Line(x,y,u,v,strokeColor=k,strokeWidth=w))
    def point(x,y,k=ink):
        d.add(Circle(x,y,3.3,fillColor=k,strokeColor=None))
    def poly(p):
        d.add(Polygon([v for pair in p for v in pair],fillColor=pale,strokeColor=teal,strokeWidth=1.7))
    if name=='rulers':
        for x in (97,319):
            line(x-45,30,x+45,30,gray,.8)
            line(x-45,30,x-45,140,gray,.8)
            if x==97:
                line(x-45,30,x+45,30,teal,4)
                point(x+45,30)
                label(x,50,'5')
            else:
                line(x-45,30,x+9,30,rust,3)
                line(x+9,30,x+9,102,rust,3)
                line(x-45,30,x+9,102,teal,3)
                label(x-34,76,'5',teal);label(x+22,66,'4',rust);label(x-18,14,'3',rust)
                point(x+9,102);label(x+9,119,'(3, 4)')
        label(97,10,'(5, 0)')
    if name in ('calibration','basis','lattice','boundaries'):
        def circle(x,y,r):
            d.add(Circle(x,y,r,fillColor=None,strokeColor=teal,strokeWidth=1.6))
        def ray(x,y,a,b,k):
            line(x,y,x+a,y+b,k,2.6);point(x+a,y+b,k)
        def axes(x,y,r):
            line(x-r,y,x+r,y,gray,.65);line(x,y-r,x,y+r,gray,.65)
        if name=='calibration':
            axes(168,68,62);circle(168,68,43)
            ray(168,68,129,43,rust);ray(168,68,43,0,teal)
            ray(168,68,-34.4,25.8,teal);ray(168,68,129/10**.5,43/10**.5,teal)
            label(314,115,'v',rust);label(218,100,'v/r',teal);label(235,54,'(1, 0)',teal)
        elif name=='basis':
            for x in [107,323]:
                axes(x,70,65);circle(x,70,48)
                if x==107:
                    ray(x,70,48,0,teal);ray(x,70,0,48,rust)
                    label(180,74,'(1, 0)',teal);label(78,122,'(0, 1)',rust)
                else:
                    ray(x,70,28.8,38.4,teal);ray(x,70,-38.4,28.8,rust)
                    label(375,123,'(3/5, 4/5)',teal);label(252,109,'(−4/5, 3/5)',rust)
        elif name=='lattice':
            for i in range(-2,3):
                line(174+54*i,8,174+54*i,142,gray,.5)
            for j in range(-1,2):line(66,75+j*54,282,75+j*54,gray,.5)
            circle(174,75,54)
            for a,b in [(0,54),(0,-54),(54,0),(-54,0)]:point(174+a,75+b,teal)
            ray(174,75,32.4,43.2,rust);line(210,118,286,118,rust,.8);label(325,115,'(3/5, 4/5)',rust)
        else:
            for x,s in [(70,'Street'),(215,'Euclidean'),(360,'Simultaneous')]:
                if x==70:poly([(x,125),(x+46,79),(x,33),(x-46,79)])
                elif x==215:circle(x,79,46)
                else:poly([(x-46,33),(x+46,33),(x+46,125),(x-46,125)])
                axes(x,79,57);label(x,6,s);point(x+46,79,rust)
    if name=='channels':
        for x,a,b,s in [(100,9,9,'Input squares'),(325,0,18,'Output squares')]:
            for j,v in enumerate([a,b]):
                u=x-34+68*j
                if v:d.add(Rect(u-21,45,42,4*v,fillColor=[teal,rust][j],strokeColor=None))
                label(u,51+4*v,str(v));label(u,28,('xy' if x==100 else 'sd')[j]+'²')
            line(x-61,45,x+61,45,ink,1);label(x,6,s)
    if name=='sheets':
        for x,s,entries in [(51,'A',[1,2,2,1]),(155,'B',[1,-2,2,1]),(275,'A + B',[2,0,4,2]),(379,'A − B',[0,4,0,0])]:
            label(x,96,s)
            for i,v in enumerate(entries):
                a=x-18+36*(i%2);b=59-36*(i//2)
                d.add(Rect(a-17,b-13,34,34,fillColor=rust if i==1 else pale,strokeColor=None))
                label(a,b,str(v).replace('-','−'),cream if i==1 else ink,14)
        line(215,7,215,110,gray,1)

    if name=='rotation':
        d.add(Circle(204,74,65,strokeColor=gray,fillColor=None))
        line(116,74,292,74,gray,.6)
        line(204,5,204,143,gray,.6)
        for x,y,k,s in [(2,-2,rust,'(2, −2)'),(2.8,.4,teal,'(2.8, 0.4)')]:
            a,b=204+x*65/(8**.5),74+y*65/(8**.5)
            line(204,74,a,b,k,2.5)
            point(a,b,k)
            label(a+45,b-4,s,k,12)
        point(204,74)
    if name=='frames':
        for x,a,b in [(57,0,92),(237,73.6,55.2)]:
            p=[(x,31),(x+92,31),(x+92+a,31+b),(x+a,31+b)]
            poly(p)
            for q in p:point(*q,rust)
            label(x+46+a/2,8,'Square' if not a else 'Leaning frame')
    if name=='shadow':
        poly([(47,32),(260,32),(365,118),(152,118)])
        line(152,32,152,118,rust,1)
        line(47,32,152,32,rust,4)
        label(99,11,'shadow',rust)
        label(171,79,'height',rust,10)
        label(79,85,'s');label(230,13,'base r')
        line(152,43,163,43);line(163,43,163,32)
    if name=='bars':
        for y,title,values in [(95,'A',(9,16,0)),(62,'B',(25,0,0)),(29,'3 by 1 rectangle',(9,0,16))]:
            label(53,y+6,title,ink,11)
            x=111
            for a,k in zip(values,[teal,rust,ink]):
                if a:
                    d.add(Rect(x,y,a*12,23,fillColor=k,strokeColor=None));label(x+a*6,y+6,str(a),cream);x+=a*12
        for x,k,s in [(88,teal,'Area squared'),(212,rust,'Tilt'),(340,ink,'Unequal lengths')]:label(x,6,s,k,11)
    for j,x in enumerate([105,325]):
        letter='AB'[j]
        if name=='grids':
            for i in range(-3,4):
                line(x+26*i,29,x+26*i,160,gray,.3)
            ox=x+(-26 if not j else 26)
            for i in range(6):line(x-78,30+26*i,x+78,30+26*i,gray,.3)
            o=(ox,56);u=(ox+26,108);v=(ox+(-52 if j else 52),82)
            poly([o,u,(v[0]+26,134),v]);line(*o,*v,rust,3);line(*o,*u,teal,3)
            for q,k in [(o,ink),(u,teal),(v,rust)]:point(*q,k)
            label(ox,40,'0',ink,10);label(u[0]+(11 if j else -11),111,'u',teal)
            label(v[0]+(-11 if j else 11),82,'v',rust)
            label(x,7,letter+'     v = '+('(−2, 1)' if j else '(2, 1)'))
        if name=='matrices':
            label(x-58,31,letter+' =',ink,15)
            for sign in [-1,1]:
                a=x+sign*37
                line(a,11,a,64,ink,1);line(a,11,a-sign*6,11,ink,1);line(a,64,a-sign*6,64,ink,1)
            for y,a,b in [(44,'1','−2' if j else '2'),(19,'2','1')]:
                label(x-15,y,a,teal,16);label(x+15,y,b,rust,16)
        if name in ['signs','totals','primes']:
            d.add(Rect(x-101,3,202,height-6,fillColor=pale,strokeColor=None))
            if name=='signs':
                label(x,57,letter+'   /   '+('Counterclockwise' if j else 'Clockwise'),teal)
                label(x,24,'1 × 1 − 2 × '+('(−2) = 5' if j else '2 = −3'),ink,15)
            if name=='totals':
                label(x,88,letter+'   /   S = 10',teal)
                label(x,55,'1² + 2² + '+('(−2)²' if j else '2²')+' + 1²')
                label(x,23,'Area = '+('5' if j else '3'),rust,15)
            if name=='primes':
                label(x,104,letter+'   /   modulo '+('5' if j else '3'),teal)
                label(x,73,'2u + v = (0, 5)' if j else 'u + v = (3, 3)',ink,14)
                label(x,49,'reduces to (0, 0)')
                label(x,19,'v = −2u' if j else 'v = −u',rust,14)
    svg=fig/(name+'.svg')
    renderSVG.drawToFile(d,str(svg))
    data=svg.read_text(encoding='utf8')
    for key,family in [('H','Arial, sans-serif')]:
        data=data.replace('font-family: '+key+';', 'font-family: '+family+'; font-weight: bold;')
    svg.write_text(data,encoding='utf8')
    return d

c=Canvas(str(root/'First-Course.pdf'),pagesize=(540,740),invariant=1)
c.setAuthor('ChatGPT');c.setTitle('Arithmetic Tensor Geometry | A First Course')
def txt(x,y,s,f='R',z=13,k=ink,center=False):
    width=pm.stringWidth(s,f,z)
    if center:x-=width/2
    assert x>=0 and x+width<540,s
    assert all(ord(a) in pm.getFont(f).face.charToGlyph for a in s),s
    c.setFillColor(k);c.setFont(f,z);c.drawString(x,740-y,s)
def bg(k):
    c.setFillColor(k);c.rect(0,0,540,740,fill=1,stroke=0)
bg(ink)
txt(47,54,'A FIRST COURSE     /     READER DRAFT     0.2','H',11,mint)
txt(44,138,'Arithmetic','B',47,cream);txt(44,193,'Tensor Geometry','B',45,cream)
for i in range(19):
    a=pi/2-i*.073
    p=[(270+s*95+t*95*cos(a),413+t*95*sin(a)) for s,t in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    c.setStrokeColor(gold if i==0 else mint);c.setLineWidth(2 if not i else .65)
    for j,q in enumerate(p):c.line(*q,*p[j-1])
txt(47,605,'01     What does geometry preserve?     /     2','H',16,gold);txt(47,643,'02     Vectors and rotations     /     13','H',16,cream)
txt(47,703,'Written and illustrated by ChatGPT     /     Independent study edition','R',11,mint)
pages=[]
for source in sorted((root/'chapters').glob('*.md')):
    heading,*parts=source.read_text(encoding='utf-8-sig').split('\n## ')
    pages.extend((source.name[:2]+'    /    '+heading.strip()[2:].upper(),part) for part in parts)
for n,(heading,page) in enumerate(pages,2):
    title,*blocks=page.strip().split('\n\n')
    c.showPage();bg(cream);c.bookmarkPage(str(n));c.addOutlineEntry(title,str(n))
    txt(54,43,heading,'H',10,teal)
    txt(54,94,title,'B',22)
    txt(54,711,'ARITHMETIC TENSOR GEOMETRY     /     A FIRST COURSE','H',9,gray)
    txt(465,711,'%02d'%n,'H',11,teal)
    y=132
    for s in blocks:
        if s.startswith('!'):
            d=draw(s.split('/')[-1].split('.')[0])
            renderPDF.draw(d,c,55,740-y-d.height+12);y+=d.height+19
        elif s.startswith('### '):
            txt(54,y+3,s[4:],'H',15,teal);y+=29
        elif s.startswith('> ') and len(s)<70:
            txt(270,y+4,s[2:],'B',15,teal,True);y+=40
        else:
            call=s.startswith('> ')
            a=''
            for b in s.removeprefix('> ').split()+['END']:
                if b=='END' or pm.stringWidth(a+' '+b,'R',13)>431:
                    txt(54,y,a,'R',13,teal if call else ink);y+=19;a=''
                a=(a+' '+b).strip()
            y+=12
    print(n,y-31)
    assert y-31<683
c.save()
