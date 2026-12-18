"""Build Volume II from its chapter source with the Volume I type and color palette."""
from pathlib import Path
import re, math
from finale import sizesEnd as prior_sizes,drawEnd as prior_draw
from closing import sizesEnd as new_sizes,drawEnd as new_draw
from hypotenuse import sizes52,draw52
from return_trip import sizesTrip,drawTrip
from measurement import sizes7, draw7
from survival8 import sizes8,draw8
from compression import sizes9,draw9
from interference import sizes10,draw10
from editorial import sizes_edit,draw_edit
sizesEnd={**sizes_edit,**sizes10,**sizes9,**sizes8,**sizes7,**prior_sizes,**new_sizes,**sizes52,**sizesTrip}
def drawEnd(name,*args):
    if name in sizes_edit:return draw_edit(name,*args)
    if name in sizes10:return draw10(name,*args)
    if name in sizes9:return draw9(name,*args)
    if name in sizes8:return draw8(name,*args)
    if name in sizes7:return draw7(name,*args)
    if name in sizesTrip:return drawTrip(name,*args)
    if name in sizes52:return draw52(name,*args)
    (new_draw if name in new_sizes else prior_draw)(name,*args)
from rulers44 import sizes44,draw44
from chairs43 import sizes43,draw43
from wires42 import sizes42,draw42
from survival import sizes41,draw41
from speed import sizes40, draw40
from hulls import sizes39, draw39
from pairings import sizes38, draw38
from certificates import sizes37, draw37
from capacity import sizes36, draw36
from imbalance import sizes35, draw35
from motions import motion_sizes, draw_motion
from scaling import sizes34, draw34
from balance import sizes33, draw33
from polynomials import sizes32, draw32
from measurements import sizes31, draw31
from boundary import sizes30, draw30
from geometries import geo_sizes, draw_geo
from orbits import orbit_sizes, draw_orbit
from bases import basis_sizes, draw_basis
from recipe import recipe_sizes, draw_recipe
from lifting import lift_sizes, draw_lift
from smith import smith_sizes, draw_smith
from areas import area_sizes, draw_area
from dial import dial_sizes, draw_dial
from columns import column_sizes, draw_columns
from global_height import global_sizes, draw_global
from price import price_sizes, draw_price
from collision import collision_sizes, draw_collision
from reduction import reduction_sizes, draw_reduction
from seven import seven_sizes, draw_seven
from split import split_sizes, draw_split
from error_cost import error_sizes, draw_error
from approximation import approx_sizes, draw_approx
from patterns import pattern_sizes, draw_pattern
from repetition import repeat_sizes, draw_repeat
from cancellation import tensor_sizes, draw_tensor
from minima import minima_sizes, draw_minima
from complements import dimensions, draw_complement
from short_arrows import sizes, draw_short
from planes import heights, draw_plane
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
# Keep the 540-point drawing grid. Narrow the side margins symmetrically.
# Body pages spend the extra height on leading and illustration clearances.
PAGE = (500, 780)
SIDE = (540 - PAGE[0]) / 2
EXTRA = PAGE[1] - 740
FOOT = 711 + EXTRA
c=Canvas(str(root/'Volume-II.pdf'),pagesize=PAGE,invariant=1)
c._doc.Catalog.setPageLayout('SinglePage')
c.setTitle('What Survives Transformation? • Volume II • The Arithmetic of Tensors')
c.setAuthor('ChatGPT')
def runs(s,f,z):
    for part in re.split(r'(_[vrwpinktjabdhqmoNs]|_\([^()]*\)|\^\([^()]*\)|\^[a-zA-Z0-9]|[₁₂₃₄₅ₚ∞ᵥ])',s):
        if not part:continue
        assert '^' not in part[1:],part
        offset=0;size=z
        if part.startswith('^'):
            part=part[1:].strip('()');offset=z*.42;size=z*.72
        if part.startswith('_') and len(part)>2:
            part=part[2:-1];offset=-.2*z;size=.73*z
        if part.startswith('_') and len(part)==2:
            part=part[1:];offset=-.2*z;size=.73*z
        if len(part)==1 and part in '₁₂₃₄₅ₚ∞ᵥ':
            part={'₁':'1','₄':'4','₂':'2','ₚ':'p','₃':'3','₅':'5','∞':'∞','ᵥ':'v'}[part];offset=-.2*z;size=.73*z
        for t in re.split(r'([‖″∞⊗√∧⊥≡′⊕])',part):
            if t:yield t,'M' if t in ('‖','″','∞','⊗','√','∧','≡','′','⊥','⊕') else f,size,offset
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
    h={**sizesEnd,**sizes44,**sizes43,**sizes42,**sizes41,**sizes40,**sizes39,**sizes38,**sizes37,**sizes36,**sizes35,**motion_sizes,**sizes34,**sizes33,**sizes32,**sizes31,**sizes30,**geo_sizes,**orbit_sizes,**basis_sizes,**recipe_sizes,**lift_sizes,**smith_sizes,**area_sizes,**dial_sizes,**column_sizes,**global_sizes,**price_sizes,**collision_sizes,**reduction_sizes,**seven_sizes,**split_sizes,**error_sizes,**approx_sizes,**pattern_sizes,**repeat_sizes,**tensor_sizes,**minima_sizes,**dimensions,**sizes,**heights,'line5':160,'box5':171,'reduce5':86,'inspect5':117,'fraction5':130,'winner5':115,'finite5':167,'normal5':131,
       'agree5':98,'circle5':156,'outer5':126,'sum5':133,'shadows5':97,'switch4':114,'board4':136,'hidden4':113,'pair4':110,'columns4':88,'equal4':129,'relabel4':86,'delay4':118,
       'area4':134,'multi4':83,'balance4':82,'shear4':105,'tensor4':118,'lamps2':105,'sides2':92,'fork2':108,'recenter2':104,'nest2':119,'heat2':170,'blocks2':140,'average2':90,'branch2':120,
       'reply3':75,'settle3':141,'sparse3':78,'lists3':133,'carry3':103,'split3':95,'inverse3':96,'shift3':98,'lift3':140,'road':139,'press':121,'neighbors':142,'product':124,'sums':113,'reciprocal':94,'valuation':114,'calibrate':113,'limit':122,'wire':126,'inspect':113}[name]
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
    def node(x,y,v,k=pale):
        box(x-20,y-12,40,24,k);label(x,y+4,v)
    def board(x,y,n,step,points,focus=None):
        for i in range(n):
            label(x+i*step,y+19,i,gray,10)
            label(x-20,y-i*step+3,i,gray,10)
            for j in range(n):
                dot(x+i*step,y-j*step,gold if (i,j)==focus else teal if (i,j) in points else HexColor('#D5E2DC'),step*.32)
    def shape(x,y,u,v,scale):
        for dx,dy in (u,v):
            a,b=v if (dx,dy)==u else u
            for i in range(2):
                line(x+i*a*scale,y-i*b*scale,x+(i*a+dx)*scale,y-(i*b+dy)*scale,teal if (dx,dy)==u else rust,2)
        dot(x,y,ink,3)
    if name in sizesEnd:drawEnd(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in sizes44:draw44(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in sizes43:draw43(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in sizes42:draw42(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in sizes41:draw41(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in sizes40:draw40(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in sizes39:draw39(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in sizes38:draw38(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in sizes37:draw37(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in sizes36:draw36(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in sizes35:draw35(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in motion_sizes:draw_motion(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in sizes34:draw34(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in sizes33:draw33(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in sizes32:draw32(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in sizes31:draw31(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in sizes30:draw30(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in geo_sizes:draw_geo(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in orbit_sizes:draw_orbit(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in basis_sizes:draw_basis(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in recipe_sizes:draw_recipe(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in lift_sizes:draw_lift(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in smith_sizes:draw_smith(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in area_sizes:draw_area(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in dial_sizes:draw_dial(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in column_sizes:draw_columns(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in global_sizes:draw_global(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in price_sizes:draw_price(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in collision_sizes:draw_collision(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in reduction_sizes:draw_reduction(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in seven_sizes:draw_seven(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in split_sizes:draw_split(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in error_sizes:draw_error(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in approx_sizes:draw_approx(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in pattern_sizes:draw_pattern(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in repeat_sizes:draw_repeat(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in tensor_sizes:draw_tensor(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in minima_sizes:draw_minima(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in dimensions:draw_complement(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in sizes:draw_short(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name in heights:draw_plane(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray)
    elif name=='line5':
        line(65,124,365,124,gray,.7);line(180,1,180,159,gray,.7)
        line(158,157,261,2,teal,1.8)
        for a,b,t,dx,dy in [(-2,-3,'(−2, −3)',-45,4),(1,1.5,'(1, 3/2)',46,4),(2,3,'(2, 3)',-42,-5),(10,15,'(10, 15)',45,4)]:
            x=180+7.5*a;y=124-7.5*b
            dot(x,y,rust if a==2 else teal,3.5);label(x+dx,y+dy,t)
        dot(180,124,ink,2.4)
    elif name in ('box5','finite5'):
        n=3 if name=='box5' else 2
        x=117;y=84;z=24 if n==3 else 33
        for r in range(1,n+1):
            d.add(Rect(x-r*z,h-y-r*z,2*r*z,2*r*z,strokeColor=teal if r==n else gray,strokeWidth=1.4 if r==n else .55,fillColor=None))
        for i in range(-n,n+1):
            for j in range(-n,n+1):
                on=math.gcd(i,j)==1 if n==2 else (i,j) in [(2,3),(-2,-3)]
                dot(x+i*z,y-j*z,rust if on else ink if not i and not j else HexColor('#AFC7C2'),4.2 if on else 2.2)
        if n==3:line(x-55,y+82.5,x+55,y-82.5,teal,1.4)
        for i,t in enumerate(['Half-width 1   /   none','Half-width 2   /   none','Half-width 3   /   two'] if n==3 else ['16 primitive points','8 nonprimitive points','1 origin']):
            dot(248,56+i*29,([gray,gray,rust] if n==3 else [rust,HexColor('#AFC7C2'),ink])[i],4)
            label(332,60+i*29,t)
    elif name=='reduce5':
        line(56,48,374,48)
        for x,t in [(61,'(−6/5, 9/10)'),(215,'(−12, 9)'),(369,'(−4, 3)')]:
            box(x-51,31,102,34,gold if x==369 else pale);label(x,52,t)
        for x,t in [(138,'× 10'),(292,'÷ 3')]:
            label(x,36,t,teal)
            for b in [-4,4]:line(x+24,48,x+18,48+b)
    elif name=='inspect5':
        table([['Ruler','−12','9','Maximum'],['Ordinary','12','9','12'],['At 2','1/4','1','1'],['At 3','1/3','1/9','1/3']],[116,93,93,128])
    elif name=='fraction5':
        table([['Ruler','−6/5','9/10','Maximum'],['Ordinary','6/5','9/10','6/5'],['At 2','1/2','2','2'],['At 3','1/3','1/9','1/3'],['At 5','5','5','5']],[116,93,93,128])
    elif name=='winner5':
        table([['Entry','Ordinary','At 2','At 3','Product'],['2','2','1/2','1','1'],['3','3','1','1/3','1'],['Maximum','3','1','1','3']],[100,100,73,73,84])
        for i,j in [(1,2),(2,2),(3,1)]:dot([0,115,215,288][i],(j+.5)*h/4,rust,3)
    elif name=='normal5':
        for i,x in enumerate([46,237]):
            shape(x,80,(2*(1+i),0),(1,2),29)
            label(x+29*(3+2*i)/2,103,['Area 4','Area 8'][i],teal)
            label(x+29*(3+2*i)/2,123,['4 / (2 × 2) = 1','8 / (4 × 2) = 1'][i])
    elif name=='agree5':
        table([['Modulus','2','4','8','16','32'],['3','1','3','3','3','3'],['−1/5','1','3','3','3','19']],[100]+[66]*5)
    elif name=='circle5':
        d.add(Circle(130,h-78,72,strokeColor=rust,strokeWidth=1.6,fillColor=None))
        d.add(Rect(72.4,h-135.6,115.2,115.2,strokeColor=teal,strokeWidth=1.6,fillColor=None))
        line(130,78,173.2,20.4,ink,2);dot(173.2,20.4,ink);dot(130,78,ink,3)
        label(229,18,'(3, 4)')
        for i,t in enumerate(['Half-width 4','Radius 5']):
            line(254,65+31*i,284,65+31*i,[teal,rust][i],2);label(341,69+i*31,t)
    elif name=='outer5':
        for i,a in enumerate([2,3]):
            label(108,54+i*43,a,teal,14)
            for j,b in enumerate([3,-1]):
                x=172+j*90;y=48+i*43
                if not i:label(x,17,b,teal,14)
                box(x-44,y-19,87,40,gold if a*b==9 else pale);label(x,y+6,a*b,ink,15)
        label(361,75,'Max = 9',teal)
    elif name=='sum5':
        for i,x in enumerate([98,307]):
            y=48;z=7
            line(x-35,y,x+47,y,gray,.6)
            shape(x,y,(3,5),(3*(i+1),-5*(i+1)),z)
            line(x,y,x+(6+3*i)*z,y+5*i*z,ink,2.6)
            dot(x+(6+3*i)*z,y+5*i*z,ink,3.5)
            label(x+(6+3*i)*z+26,y+5*i*z+5,['(6, 0)','(9, −5)'][i])
            label(x-7,20,'X',teal);label(x-7,82+25*i,['Y','2Y'][i],rust)
    elif name=='shadows5':
        table([['Rows','1 and 2','1 and 3','2 and 3'],['U, V','1','3','−2'],['U + V, U − V','−2','−6','4']],[121,103,103,103])
    elif name=='switch4':
        for offset,title,ends in [(0,'A',[0,1,2,3]),(212,'B',[0,3,3,0])]:
            label(offset+110,11,title,teal,13)
            for i,j in enumerate(ends):
                line(offset+57,29+24*i,offset+163,29+24*j,teal if i in (0,3) else rust)
            for i in range(4):
                y=29+24*i
                for x in (39,181):
                    box(offset+x-17,y-10,34,20,pale if x==39 else gold if i in ends else HexColor('#E1E5E5'))
                    label(offset+x,y+4,format(i,'02b'))
    elif name=='board4':
        board(111,98,4,27,{(i,j) for i in range(4) for j in range(4) if (i-j)%2==0},(3,1))
        for i,v in enumerate(['a across, b upward','Matching parity','Target (3, 1)']):
            label(319,37+i*29,v,ink if not i else teal)
            if i:dot(249,33+i*29,gold if i==2 else teal,6)
    elif name=='hidden4':
        table([['Modulus','Possible y','Binary, high bit first'],['4','1 or 3','01   /   11'],['8','3 or 7','011   /   111'],['16','7 or 15','0111   /   1111']],[96,122,212])
    elif name=='pair4':
        for j,v in enumerate([24,40,12]):
            y=40+27*j;label(37,y+4,v)
            for i in range(6):
                x=97+i*59
                if not j:label(x,14,'bit '+str(i),teal)
                box(x-28,y-11,56,23,gold if v&-v==2**i else pale)
                label(x,y+4,(v>>i)&1)
    elif name=='columns4':
        for j in range(4):
            x=59+104*j
            for i in range(2):
                box(x-18,6+i*25,36,24,teal if j else pale);label(x,22+i*25,(j>>(1-i))&1,cream if j else ink,13)
            label(x,77,'Zero' if not j else 'Column '+str(j))
    elif name=='equal4':
        for i in range(4):
            n=2 if i<2 else 4
            x=53+i*105
            label(x,15,('C' if i%2==0 else 'E')+'   mod '+str(n))
            board(x-15 if n==2 else x-23,99,n,22 if n==2 else 17,{(a*i1%n,b*i2%n) for i1 in range(n) for i2 in range(n) for a,b in ([(1,4)] if i%2==0 else [(2,2)])})
    elif name=='relabel4':
        line(12,36,416,36)
        for x,t,w in [(81,'Rename inputs',114),(215,'M',65),(349,'Rename outputs',114)]:
            box(x-w/2,18,w,36,teal if x==215 else pale);label(x,40,t,cream if x==215 else ink)
        for x in (163,274,416):
            for b in (-4,4):line(x,36,x-6,36+b)
        label(215,78,'Same number of reachable outputs',teal)
    elif name=='delay4':
        table([['Digits shown','1','2','3','4','5'],['Forced on first wire','1','1','1','1','1'],['Forced on second','1','2','3','3','3'],['Fraction lit','1/4','1/8','1/16','1/16','1/16']],[145]+[57]*5)
    elif name=='area4':
        for i in range(4):
            line(61,103-i*29,148,103-i*29,gray,.4);line(61+i*29,16,61+i*29,103,gray,.4)
        shape(61,103,(1,2),(2,1),29)
        board(301,86,3,29,{(0,0),(1,2),(2,1)})
        label(105,130,'Ordinary plane');label(329,130,'Modulo 3')
    elif name=='multi4':
        table([['Diagonal','Real area factor','At 2','At 3','Other primes'],['8 and 9','72','1/8','1/9','1']],[85,119,60,60,106])
    elif name=='balance4':
        table([['Number','Ordinary','At 2','At 3','At 5','Product'],['−12/5','12/5','1/4','1/3','5','1']],[80,80,60,60,60,90])
    elif name=='shear4':
        for x,n in [(38,0),(148,1),(268,3)]:
            shape(x,64,(1,0),(n,1),35);label(x+(n+1)*17.5,93,'N = '+str(n))
    elif name=='tensor4':
        for j,t in enumerate(['Multipliers','Delays']):
            x=105+217*j;label(x,14,t,teal,12)
            for a in range(2):
                for b in range(2):
                    box(x-56+57*a,27+43*b,55,41,[pale,gold,teal][a+b])
                    label(x-28+57*a,53+43*b,a+b if j else 2**(a+b),cream if a+b==2 else ink,15)
    elif name=='lamps2':
        for a,b,v in [(70,215,'1/8'),(360,215,'1/16')]:
            line(a,81,b,16);label((a+b)/2,37,v,teal,14)
        line(70,81,360,81,gray);node(215,81,'?',gold)
        for x,y,v in [(70,81,13),(215,16,5),(360,81,21)]:node(x,y,v)
    elif name=='sides2':
        for i,vs in enumerate([[1,2,3],[1,2,2],[2,2,2]]):
            x=75+i*140
            for j,v in enumerate(vs):
                box(x-50,9+j*18,v*33,10,rust if not i and j==2 else teal)
            label(x,80,['Forbidden','Two longest','All equal'][i])
    elif name=='fork2':
        for x,vs in [(104,['6','5, 13']),(319,[0,1,2])]:
            for i,v in enumerate(vs):
                a=x+62*(i-(len(vs)-1)/2)
                line(x,33,a,74);node(a,74,v);label(a,102,'class '+str(i),gray,10)
            dot(x,33);label(x,15,'Modulo '+str(len(vs)))
    elif name=='recenter2':
        for i,a in enumerate([None,5,21,1]):
            y=12+25*i;label(47,y+4,'Address' if not i else 'Center '+str(a))
            for j,v in enumerate(range(1,22,4)):
                x=124+53*j
                if not i:label(x,y+4,v)
                else:dot(x,y,rust if a==v else teal if (v-a)%8==0 else pale,6)
    elif name=='nest2':
        for x,r,k in [(83,39,teal),(126,39,rust),(318,42,teal),(330,21,rust)]:
            d.add(Circle(x,h-46,r,strokeWidth=2,strokeColor=k,fillColor=None))
        for x,v in [(104,'Ordinary disks'),(318,'Nested sets')]:
            dot(x,46,ink);label(x,110,v)
    elif name=='heat2':
        for x,vs in [(47,range(8)),(261,[0,4,2,6,1,5,3,7])]:
            for i,a in enumerate(vs):
                label(x+i*16+8,13,a);label(x-13,31+i*16,a)
                for j,b in enumerate(vs):
                    box(x+16*j,19+16*i,15,15,gold if a==b else teal if (a-b)%4==0 else HexColor('#7FBFB6') if (a-b)%2==0 else pale)
            label(x+64,165,'Counting order' if x==47 else 'Remainder order')
    elif name=='blocks2':
        for x,n,t in [(23,8,'Agreement'),(228,4,'Identity'),(365,2,'All ones')]:
            for i in range(n):
                for j in range(n):
                    a=x+j*14;b=60+(i-n/2)*14
                    ok=n==2 or (i//2==j//2 if n==8 else i==j)
                    box(a,b,13,13,teal if ok else pale);label(a+6.5,b+10,int(ok),cream if ok else gray,9)
            label(x+n*7,135,t)
        label(179,66,'=',ink,19);d.add(Circle(325,h-60,7,strokeColor=ink,fillColor=None));line(320,55,330,65,ink);line(330,55,320,65,ink)
    elif name=='average2':
        for x,t,vs in [(67,'Pair',[7,1]),(212,'Mean',[4,4]),(361,'Deviation',['+3','−3'])]:
            label(x,20,t,teal)
            for j,v in enumerate(vs):node(x+45*j-22,54,v,gold if x==361 else pale)
        label(140,59,'=',ink,16);label(286,59,'+',ink,16)
    elif name=='branch2':
        for x,y,w,a in [(215,16,103,5),(112,59,51,5),(318,59,51,13)]:
            for j in range(2):
                b=x+w*(2*j-1);line(x,y,b,y+43);node(b,y+43,a+j*(8 if y==16 else 16),gold if a==5 and not j else pale)
            node(x,y,a,gold if a==5 else pale)
    elif name in ('reply3','lists3','carry3','split3','inverse3','shift3'):
        nums=list(range(1,8))
        rows=[['Modulus']+[str(2**k) for k in nums]]
        for title,v in {'reply3':[('Reply',-1/3)],'lists3':[('5',5),('-1',-1),('-1/3',-1/3),('Squares',531)],'carry3':[('-1',-1),('Add 1',1),('Result',0)],'inverse3':[('Inverse',1/3),('Triple',3.0)],'split3':[('5',5),('21',21)],'shift3':[]}[name]:
            def rem(m):
                if v==3.0:return 3*pow(3,-1,m)
                if isinstance(v,float):return (1 if v>0 else -1)*pow(3,-1,m)%m
                return v%m
            rows.append([title]+[str(rem(2**k)) for k in nums])
        if name=='shift3':rows=[['Position']+list('0123456')]+[[str(a)]+list(format(a,'07b')[::-1]) for a in [13,26]]
        table(rows,[80]+[50]*7)
    elif name=='settle3':
        for j,v in enumerate(['Sum',2,4,8,16,32,64]):
            x=5+j*60;label(x+29,14,v)
            for i,a in enumerate([1,5,21,85,341]):
                y=22+i*23;box(x,y,58,22,pale if j and 2*i+2>=j else cream)
                label(x+29,y+15,a%v if j else a)
    elif name=='sparse3':
        line(15,31,415,31,gray)
        for i in range(26):
            on=math.isqrt(i)**2==i
            dot(15+i*16,31,teal if on else gray,6 if on else 1.8)
            if on:label(15+i*16,56,i)
    elif name=='lift3':
        rows=[['New modulus','Old trial','Add','New trial','Square']];a=1
        for k in range(3,8):
            m=2**(k+1);b=a if (a*a-17)%m==0 else a+2**(k-1)
            rows.append(list(map(str,[m,a,b-a,b,b*b])));a=b
        table(rows,[106,80,64,90,90])
    elif name=='road':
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
    if name in sizes32 or name in sizes33 or name in sizes34 or name in motion_sizes or name in sizes35 or name in sizes36 or name in sizes37 or name in sizes38 or name in sizes39 or name in sizes40 or name in sizes41 or name in sizes42 or name in sizes43 or name in sizes44 or name in sizesEnd:
        from figure_checks import check_labels
        check_labels(name,d)
    path=fig/(name+'.svg');renderSVG.drawToFile(d,str(path))
    path.write_text(path.read_text('utf8').replace('font-family: H;', 'font-family: Arial, sans-serif; font-weight: bold;'),'utf8')
    return d
def start(n,k=cream):
    if n>1:c.showPage()
    c.translate(-SIDE,EXTRA)
    rect(0,0,540,PAGE[1],k)
    if n==1:c.translate(0,-EXTRA/2)
    c.bookmarkPage('p'+str(n))
def foot(n):
    chapter=max(t for t in titles if t<=n)
    workshop,notes=next((w,a) for first,w,a in reversed(navigation) if first<=n)
    extra=interludes[29]<=n<=624
    for x,t,dest in [(54,'WHAT SURVIVES TRANSFORMATION?',1),(230,'Contents',contents_leaf(chapter)),(311,'Problems' if extra else 'Exercises' if interludes[81]<=n<list(titles)[81] else 'Workshop',workshop),(398,'Solutions' if extra else 'Notes',notes)]:
        size=9 if x==54 else 10
        txt(x,FOOT,t,'H',size,gray if x==54 else teal)
        link(x-4,FOOT-17,width(t,'H',size)+8,32,dest)
    txt(461 if n>=1000 else 470,FOOT,str(n).zfill(2),'H',11,teal)
parts=[];titles={};interludes={}
# A part starts at its first chapter. The printed contents are generated from the same records.
part_ids=(1,11,17,31,45,52,58,66,76,86)
part_names=('Arithmetic distance','Tensor powers and limits','Matrix multiplication','Measuring tensors','Geometry and arithmetic','The arithmetic of singularity','The geometry of measurement','The height of what survives','The geometry of compression','The arithmetic of interference')
roman_ids=('I','II','III','IV','V','VI','VII','VIII','IX','X')
for file in sorted((root/'chapters').glob('*.md')):
    # Markdown readers have inline chapter links and text copies of the SVG tables.
    # The PDF already links printed page numbers and draws the tables as vectors.
    manuscript = file.read_text('utf8')
    manuscript = re.sub(r'(?m)^\| .+ \|\n(?:\| .+ \|\n)+\n', '', manuscript)
    manuscript = re.sub(r'\[([Pp]ages? [0-9–-]+) \((?:interlude after )?Chapter [0-9]+\)\]\([^)]+\.md\)', r'\1', manuscript)
    title,*pages=manuscript.strip().split('\n## ')
    first=len(parts)+5
    if title.strip()=='# Interlude':
        interludes[len(titles)]=first
    else:
        titles[first]=title[2:].strip()
    parts.extend(pages)
navigation=[
    (5, 21, 25),
    (26, 38, 42),
    (43, 58, 62),
    (63, 79, 83),
    (84, 101, 105),
    (106, 131, 135),
    (136, 157, 161),
    (162, 180, 184),
    (185, 202, 206),
    (207, 226, 230),
    (231, 248, 252),
    (253, 269, 273),
    (274, 292, 296),
    (297, 312, 316),
    (317, 327, 331),
    (332, 327, 336),
    (337, 347, 351),
    (352, 370, 374),
    (375, 385, 389),
    (390, 401, 405),
    (406, 418, 422),
    (423, 436, 440),
    (441, 454, 458),
    (459, 474, 478),
    (479, 492, 496),
    (497, 512, 518),
    (519, 536, 540),
    (541, 558, 564),
    (565, 581, 585),
    (586, 606, 610),
    (611, 622, 623),
    (625, 643, 647),
    (648, 670, 674),
    (675, 691, 695),
    (696, 713, 717),
    (718, 730, 734),
    (735, 745, 747),
    (748, 761, 766),
    (767, 782, 786),
    (787, 802, 806),
    (807, 822, 826),
    (827, 843, 847),
    (848, 863, 867),
    (868, 883, 887),
    (888, 904, 908),
    (909, 925, 929),
    (930, 948, 952),
    (953, 962, 966),
    (967, 978, 982),
    (983, 994, 998),
    (999, 1014, 1018),
    (1019, 1032, 1036),
    (1037, 1049, 1053),
    (1054, 1068, 1075),
    (1076, 1093, 1097),
    (1098, 1109, 1113),
    (1114, 1125, 1129),
    (1130, 1141, 1145),
    (1146, 1157, 1161),
    (1162, 1173, 1177),
    (1178, 1186, 1190),
    (1191, 1199, 1203),
    (1204, 1212, 1216),
    (1217, 1225, 1229),
    (1230, 1238, 1242),
    (1243, 1251, 1255),
    (1256, 1251, 1259),
    (1260, 1268, 1272),
    (1273, 1281, 1285),
    (1286, 1294, 1299),
    (1300, 1308, 1312),
    (1313, 1323, 1327),
    (1328, 1323, 1330),
    (1331, 1339, 1343),
    (1344, 1352, 1356),
    (1357, 1365, 1369),
    (1370, 1378, 1382),
    (1383, 1391, 1395),
    (1396, 1404, 1408),
    (1409, 1417, 1422),
    (1423, 1430, 1434),
    (1435, 1441, 1446),
    (1447, 1454, 1458),
    (1459, 1466, 1470),
    (1471, 1478, 1482),
    (1483, 1490, 1494),
    (1495, 1502, 1502),
    (1503, 1510, 1514),
    (1515, 1522, 1526),
    (1527, 1534, 1538),
    (1539, 1550, 1554),
    (1555, 1561, 1565),
    (1566, 1571, 1575),
    (1576, 1581, 1585),
    (1586, 1591, 1595),
    (1596, 1601, 1605),
    (1606, 1611, 1617),
    (1618, 1623, 1627),
    (1628, 1634, 1638),
    (1639, 1644, 1648),
    (1649, 1654, 1658),
    (1659, 1665, 1669),
    (1670, 1678, 1682),
]
workshops=[21, 38, 58, 79, 101, 131, 157, 180, 202, 226, 248, 269, 292, 312, 327, 347, 370, 385, 401, 418, 436, 454, 474, 492, 512, 536, 558, 581, 606, 643, 670, 691, 713, 730, 761, 782, 802, 822, 843, 863, 883, 904, 925, 948, 962, 978, 994, 1014, 1032, 1049, 1068, 1093, 1109, 1125, 1141, 1157, 1173, 1186, 1199, 1212, 1225, 1238, 1251, 1268, 1281, 1294, 1308, 1323, 1339, 1352, 1365, 1378, 1391, 1404, 1417, 1430, 1441, 1454, 1466, 1478, 1490, 1510, 1522, 1534, 1550, 1561, 1571, 1581, 1591, 1601, 1611, 1623, 1634, 1644, 1654, 1665, 1678]
part_rows={list(titles)[i-1]:(tag,name) for i,tag,name in zip(part_ids,roman_ids,part_names)}
def contents_leaf(n):
    return 2 if n<list(part_rows)[3] else 3 if n<list(part_rows)[7] else 4
start(1,ink);c.addOutlineEntry('Volume II    /    The Arithmetic of Tensors','p1')
txt(46,43,'VOLUME II      /      INDEPENDENT STUDY EDITION      /      DRAFT   0.99','H',11,mint)
txt(43,103,'What Survives','B',43,cream)
txt(43,155,'Transformation?','B',43,cream)
txt(46,191,'The Arithmetic of Tensors','H',18,gold)
def tree(x,y,w,j,on):
    if j<5:
        for sign in (-1,1):
            X=x+sign*w;Y=y+32
            active=on and sign==[1,-1,1,-1,-1][j]
            c.setLineWidth(2.5 if active else 1.05);c.setStrokeColor(gold if active else mint)
            c.line(x,740-y,X,740-Y)
            tree(X,Y,w/2,j+1,active)
    c.setFillColor(gold if on else mint);c.circle(x,740-y,4.3 if on else 2.2,fill=1,stroke=0)
tree(270,227,110,0,True)
ranges=[f'{a}–{b-1}' for a,b in zip(part_ids,part_ids[1:]+(len(titles)+1,))]
txt(47,425,'PARTS','H',11,mint)
txt(371,425,'CHAPTERS','H',10,mint)
txt(465,425,'PAGE','H',10,mint)
for i,(first,(roman,heading)) in enumerate(part_rows.items()):
    y=442+16.5*i
    txt(47,y,roman,'H',12,mint)
    txt(85,y,heading,'B',14,cream)
    txt(399,y,ranges[i],'H',11,mint,True)
    txt(491-width(str(first),'H',12),y,str(first),'H',12,gold)
    link(43,y-13,455,16,first)
rect(46,600,450,38,mint)
txt(59,624,'Contents by chapter','B',16,ink)
txt(419,624,'2–4','H',13,ink)
link(46,600,450,38,2)
spans={leaf:str(min(ids))+'–'+str(max(ids)) for leaf in (2,3,4) for ids in [[i for i,n in enumerate(titles,1) if contents_leaf(n)==leaf]]}
for x,leaf in zip((47,204,360),(2,3,4)):
    txt(x,663,'Chapters '+spans[leaf]+'   /   '+str(leaf),'H',11,gold)
    link(x-3,645,141,28,leaf)
txt(47,708,'Acknowledgements and rights    /    1683','H',11,mint)
c.linkRect('','publication',(44,26,329,47),thickness=0)
txt(362,708,'CC BY 4.0','H',10,mint)
txt(440,708,'Source','H',10,mint)
c.linkURL('https://creativecommons.org/licenses/by/4.0/',(356,26,425,47),relative=1,thickness=0)
c.linkURL('https://github.com/nemonesciat/Arithmetic-Tensor-Geometry',(434,26,494,47),relative=1,thickness=0)

# Match the front matter of Volume I (tools/build.py).
def toc_line(y,label,dest,tag='',major=False):
    color=teal if major else ink
    face,size=('B',15) if major else ('R',13)
    x=54 if major else 92
    if tag:txt(55,y,tag,'H',11,teal)
    txt(x,y,label,face,size,color)
    num=str(dest)
    right=486-pm.stringWidth(num,'H',12)
    end=x+pm.stringWidth(label,face,size)
    assert end+8<right,label
    if end+24<right:
        c.setStrokeColor(gray);c.setLineWidth(.35);c.setDash(1,3)
        c.line(end+9,744-y,right-9,744-y);c.setDash()
    txt(right,y,num,'H',12,teal)
    c.linkRect('','p'+num,(51,737-y,491,752-y),thickness=0)
interlude_numbers=dict(zip(interludes,roman_ids,strict=False))
for leaf in (2,3,4):
    start(leaf)
    span=spans[leaf]
    c.addOutlineEntry('Contents   /   Chapters '+span,'p'+str(leaf),level=0)
    txt(54,37,'WHAT SURVIVES TRANSFORMATION?     /     CHAPTERS '+span,'H',10,teal)
    txt(54,76,'Contents' if leaf==2 else 'Contents, continued','B',26)
    txt(458,76,'PAGE','H',10,teal)
    y=100
    entries=[(i,n,label) for i,(n,label) in enumerate(titles.items(),1) if contents_leaf(n)==leaf]
    count=len(entries)+sum(i in interludes for i,_,_ in entries)
    gap=19 if leaf==3 else 21
    step=min(20,(715-y-gap*(sum(n in part_rows for _,n,_ in entries)-1))/count)
    assert step>=15
    for i,n,label in entries:
        if n in part_rows:
            if n!=entries[0][1]:y+=gap
            toc_line(y,'   '.join(part_rows[n]),n,major=True)
        y+=step
        toc_line(y,label,n,str(i))
        if i in interludes:
            y+=step
            dest=interludes[i]
            label=parts[dest-5].splitlines()[0]
            toc_line(y,'Interlude '+interlude_numbers[i]+'   ·   '+label,dest)
    assert y<=717
    for x,key in zip((54,132,244,356),(1,2,3,4)):
        label='Cover' if key==1 else 'Chapters '+spans[key]
        txt(x,FOOT,label,'H',10,teal)
        link(x-3,FOOT-17,width(label,'H',10)+6,32,key)
    txt(478,FOOT,str(leaf),'H',11,teal)
urls=['https://kconrad.math.uconn.edu/math5020f11/evertsepadicnotes.pdf','https://kconrad.math.uconn.edu/blurbs/gradnumthy/rationalsinQp.pdf','https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex']
urls.append('https://math.mit.edu/classes/18.785/2021fa/LectureNotes8.pdf')
urls.extend(['https://math.mit.edu/classes/18.785/2015fa/LectureNotes1.pdf','https://www3.nd.edu/~sevens/smithform.pdf'])
urls.extend(['https://ziyangjeremygao.github.io/LectureNotes/DiophantineGeometry.pdf','https://gubler.app.uni-regensburg.de/Publikationen/habi%2B.pdf'])
urls.extend(['https://kconrad.math.uconn.edu/blurbs/linmultialg/extmod.pdf','https://people.math.umass.edu/~ahmorales/18.318lecs/lectures.pdf'])
urls.extend(['https://arxiv.org/pdf/2109.14141#page=5','https://cs-www.cs.yale.edu/homes/kannan/Papers/annualreviews.pdf#page=12'])
urls.extend(['https://people.math.wisc.edu/~blawrence7/Hodge_Final.pdf#page=3','https://scholarship.claremont.edu/cmc_fac_pub/15/'])
urls.extend(['https://mathweb.ucsd.edu/~jverstra/minkowski.pdf#page=3','https://oulurepo.oulu.fi/bitstream/handle/10024/40808/nbnfioulu-201512012187.pdf?isAllowed=y&sequence=1#page=62'])
urls.extend(['https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B5B5EEFD991730C92FFEF4C243FD5AAE/S0027763000022595a.pdf/div-class-title-scalar-extension-of-quadratic-lattices-ii-div.pdf','https://real.mtak.hu/202233/1/1211.1356v1.pdf#page=2'])
urls.extend(['https://web.math.princeton.edu/~js129/PDFs/teaching/MAT520_fall_2025/MAT520_Lecture_Notes.pdf#page=53',None])  # Retired [20] duplicates [3]. Keep later numbers stable.

urls.extend(['https://www.math.ucdavis.edu/~saito/data/tensor/kolda-bader_tensor-decomp-siamrev.pdf',
             'https://arxiv.org/abs/math/0607647'])

urls.extend(['https://arxiv.org/pdf/math/0607647#page=19','https://arxiv.org/pdf/1705.09379#page=5'])

urls.extend(['https://arxiv.org/abs/1102.2618','https://doi.org/10.2307/1968653'])
urls.extend(['https://doi.org/10.1007/BF02165411','https://doi.org/10.1016/0024-3795(71)90009-7','https://arxiv.org/abs/1705.09652'])
urls.append('https://www3.nd.edu/~andyp/notes/CauchyBinet.pdf')
urls.extend(['https://kconrad.math.uconn.edu/blurbs/gradnumthy/hensel.pdf','https://kconrad.math.uconn.edu/blurbs/gradnumthy/multivarhensel.pdf'])
urls.append('https://lirias.kuleuven.be/retrieve/a5e77aaa-c639-4f2a-a87e-144df5457236#page=104')
urls.append('https://arxiv.org/abs/1408.6273')
urls.append('https://arxiv.org/abs/1610.08364')
urls.append('https://arxiv.org/abs/0910.0986')
urls.extend(['https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L609',
             'https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L327-L423',
             'https://medium.com/@rantnrave31/taking-arithmetic-tensor-geometry-apart-3122f2d92d75'])
urls.extend(['https://arxiv.org/abs/1301.0472','https://arxiv.org/abs/1711.08039'])
urls.append('https://doi.org/10.1112/jlms/s2-42.3.409')
urls.append('https://arxiv.org/abs/quant-ph/0212069')
urls.append('https://arxiv.org/abs/2102.07727')
urls.append('https://arxiv.org/abs/1807.02890')
urls.append('https://arxiv.org/abs/1711.08039')
urls.append('https://www.cambridge.org/core/services/aop-cambridge-core/content/view/0B73F34B82335C51BF7253E0104CA7CF/S2050509419000227a.pdf/polytabloid_basis_expands_positively_into_the_web_basis.pdf')
urls.append('https://people.seas.harvard.edu/~madhusudan/MIT/FT05/scribe/lect18.pdf')
for n,part in enumerate(parts,5):
    start(n);head,*blocks=part.strip().split('\n\n')
    if n in titles:
        chapter=list(titles).index(n)+1
        banner='CHAPTER '+str(chapter)+'    /    '+titles[n].upper()
        c.addOutlineEntry('Chapter '+str(chapter)+'    /    '+titles[n],'p'+str(n),level=0)
    tag,part_name=part_rows[max(p for p in part_rows if p<=n)]
    if n in interludes.values():
        banner='INTERLUDE    /    '+head.upper()
        c.addOutlineEntry('Interlude    /    '+head,'p'+str(n),level=0)
    else:
        c.addOutlineEntry(head,'p'+str(n),level=1)
    y=94
    if n in interludes.values() or n in titles or n in workshops:
        rect(0,0,540,66,ink)
        y=122
        txt(54,26,'CHAPTER '+str(chapter) if n in workshops else 'PART '+tag,'H',12,gold)
        txt(146,26,'Workshop' if n in workshops else part_name,'B',15,cream)
        if n in workshops:
            caption=f'PROBLEMS    /    SOLUTIONS 1–6 ON PAGES {n+2}–{n+3}' if n>=1178 else f'PROBLEMS    /    WORKED SOLUTIONS ON PAGES {n+2}-{n+3}'
            link(54,35,350,20,n+2)
        else:caption='INTERLUDE' if n in interludes.values() else banner
        txt(54,50,caption,'H',10,mint)
    else:txt(54,43,banner,'H',10,teal)
    txt(54,y,head,'B',min(22,432/width(head,'B',1)));y+=39
    for b in blocks:
        if b.startswith('!['):
            d=draw(b.split('/')[-1].split('.')[0]);renderPDF.draw(d,c,55,740-y-d.height+9);y+=d.height+26
        elif b.startswith('### '):
            txt(54,y+3,b[4:],'H',15,teal);y+=30
        elif b.startswith('> '):
            display_size=min(15,432/width(b[2:],'B',1))
            assert display_size>=13,b
            txt(270,y+4,b[2:],'B',display_size,teal,True);y+=42
        else:
            top=y;row=''
            for w in re.findall(r'\b[Pp]age \d+\S*|\S+',b)+[None]:
                if w is None or width(row+' '+w,'R',13)>430:
                    txt(54,y,row,'R',13,teal if b.startswith('[') else ink)
                    for m in re.finditer(r'\b[Pp]age (\d+)',row):
                        if int(m[1])>len(parts)+4 or 'Volume I' in b:continue
                        x=54+width(row[:m.start()],'R',13)
                        txt(x,y,m[0],'R',13,teal);link(x,y-13,width(m[0],'R',13),17,int(m[1]))
                    y+=20;row=''
                if w:row=(row+' '+w).strip()
            if b.startswith('['):c.linkURL(urls[int(b[1:b.index(']')])-1],(54,736-top,480,754-top),relative=1)
            y+=13
    print(n,y-32)
    assert y-32<685+EXTRA,(n,y-32)
    foot(n)
import sys
sys.path.insert(0, str(root.parent/'tools'))
from publication import publication_page
publication_page(c, 'II', '0.99', 1683, 'p2')
c.save()
