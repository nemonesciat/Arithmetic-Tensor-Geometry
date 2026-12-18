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
pm.registerFont(TTFont('Math',str(Path('C:/Windows/Fonts/seguisym.ttf') if Path('C:/Windows/Fonts').exists() else Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))))
fig=root/'chapters/figures'
fig.mkdir(exist_ok=True)
fonts=Path('C:/Windows/Fonts')
for key,name,alt in zip('RBH',['georgia','georgiab','segoeuib'],['Serif','Serif-Bold','Sans-Bold']):
    path=fonts/(name+'.ttf') if fonts.exists() else Path('/usr/share/fonts/truetype/dejavu/DejaVu'+alt+'.ttf')
    pm.registerFont(TTFont(key,str(path)))
ink,teal,rust,pale,cream,gold,mint,gray=map(color,['#142F42','#006B68','#AE4128','#E2F1EC','#FFFCF4','#FFC373','#72E1BF','#496274'])
def draw(name):
    height=dict(clock40=138,tail40=138,ends40=138,region40=138,crowd41=138,arc41=138,steps41=138,orders41=138,mirror42=138,spacing42=138,weight42=138,cross42=138,orbit43=138,box43=138,positive43=138,three43=138,strip43=138,dials44=138,array44=138,torus44=138,track44=138,frame45=138,dual45=138,rotate45=138,return46=138,slit39=134,first39=127,route39=143,precision39=120,rings39=147,radial39=148,modes39=112,hole39=148,triangles39=142,primitive39=147,frames38=147,disk38=140,matrix38=103,mirror38=130,errors38=112,routes38=143,partials38=106,diagonal38=129,parabola38=141,legs38=144,line38=125,domain37=111,fold37=111,gap37=132,window37=110,signs37=115,band37=124,tent37=116,plane37=158,turn37=106,double36=138,log36=144,map36=132,pulse36=126,ends36=92,gamma36=147,steps36=93,lamps36=95,cuts36=113,sandwich36=144,crowd35=142,knobs35=112,undo35=110,paired35=141,cells35=146,mirror35=103,pairs35=110,roots35=133,history35=127,lamps34=149,stick34=126,grids34=124,bills34=150,slide34=134,rect34=149,shear34=149,tails34=133,shortcut34=159,gap33=144,hands33=139,diff33=145,peaks33=172,shift33=112,chord33=162,cost33=114,wrap33=132,mean33=147,tests33=122,cut32=152,stack32=154,distance32=123,seam32=114,bridge32=133,fit32=127,unfold32=123,notes32=126,listen31=136,mirror31=133,leverage31=130,tail31=170,window31=110,fixed31=145,width31=145,scales31=112,frames=136,grids=182,matrices=78,signs=87,totals=119,shadow=135,bars=131,primes=132,rotation=150,rulers=148,calibration=137,basis=140,boundaries=142,channels=143,sheets=114,lattice=150,strips=100,twins=128,foot=181,agree=91,balls=122,hull=124,testbars=135,failure=104,midpoint=111,ellipse=125,waves=135,lamps=130,copies=118,patterns=140,digits=110,grouping=136,filter=132,counts=135,diagonal=120,flat=118,blocks=166,select=166,cut=180,pricetri=185,switches=118,recipes=117,firstgram=110,sametrace=126,gramheight=178,rowgram=117,isotropic=106,batchtriangle=163,threeviews=163,manyblocks=143,impostor=120,goodrows=146,cartons=146,batchbill=93,steps=114,chord=147,crowded=163,multsites=175,booklets=153,inffloor=121,remainder=90,pairgrid=136,rankdirections=122,bilinear=129,seven=187,pairedaddress=166,mixedgate=144,exponentline=122,paritytest=82,curvecheck=142,rootlist=82,powergrid=82,gather=82,cubegroups=130,sixterms=106,evaluation=106,differences=106,gapbound=79,decimalplaces=82,testtenths=58,clearsquare=82,onefactor=67,amplify=106,papercuts=106,exceptioncuts=100,twoboxes=72,linezeros=136,dealdigits=82,turncuts=130,mixedslots=106,mixedwalk=65,onlyzero=82,fourslots=58,dropdegree=58,diffweights=58,twozeros=80,sixthdot=154,sixreadings=176,evalkey=130,rankfreedom=76,fiveroots=64,lastcolumn=58,fallingtable=154,residuefive=82,localread=82,tangentgap=106,jacrows=85,areashear=142,twolines=98,curveandline=150,pencilline=149,tiltedfit=149,widekernel=119,sameanswer=106,labelgrid=140,rowspan=82,extrachoices=82,sixwidths=58,searchcount=82,powercollect=82,fivegap=82,threepairs=106,clearrow=82,allowedpairs=176,reachpair=150,realandinteger=91,cellneighbors=133,celladdress=82,fiveresidues=126,equaltiles=147,shortestfour=166,liftbasis=82,foldarea=120,differencebox=140,differentneighbors=146,tipoutside=164,promises=114,midpointtrick=176,twopromises=82,fivesquare=163,openclosed=130,halves=106,onlythirteen=72,thirteenrows=140,cutthirteen=166,octscale=106,inversepairs=82,oppositepairs=82,squareresidues=82,oldsquare=166,twowalks=148,turnorbit=178,gramturn=86,unimodinverse=89,twothirteens=161,page3again=137,normalizedray=151,fouraddresses=145,eightcircle=178,squareproduct=95,splitfactors=82,nearmark=86,divisorgrid=180,nearestcorner=142,quotientcell=169,triphome=175,fourquotients=82,divisortest=82,fallingnorms=82,turngcd=154,dividesboth=82,factortree=156,matchfactor=82,regroup65=120,twocircles17=168,scaleboth17=156,splitfive17=145,primeclasses17=106,buildnorm17=106,two1170=162,twelve25=165,threechoices17=106,six325=106,divisorvotes17=58,powervotes17=106,idealcell17=160,zetacount17=86,walk18=108,levels18=132,cells18=109,stretch18=133,pairing18=128,fifths18=82,correction18=82,equalread18=109,clocks19=95,units19=98,height19=92,alias19=173,even19=82,grid19=128,sums19=108,pentagon19=130,roots19=133,cycles19=136,filter19=130,half19=124,missing20=122,rotmatrix20=88,chord20=118,partial20=95,lists20=80,gap20=65,ceiling20=122,blocks20=106,light20=132,ratio20=54,border20=132,extremes20=132,count20=80,nesting20=145,powers21=111,layers21=92,list21=55,box21=111,holes21=82,gap21=103,product21=159,loss21=105,local21=107,diag21=132,quotient21=107,divisors21=154,corner21=171,nine22=144,outer22=108,exponents22=128,minor22=118,shear22=130,line22=98,tail22=83,contain22=152,rings22=114,twentyfive22=133,orbit22=120,weights22=133,bells22=163,signbell22=98,lamps23=151,hands23=180,readings23=159,column23=113,align23=180,turn23=81,recover23=159,error23=141,checks23=81,conjugate23=132,gram23=133,mean23=107,grid23=133,alias23=164,chooser23=108,angles23=105,slots23=110,walks23=140,pairs23=123,strip23=111,dials27=92,cut27=91,roof24=137,ramp24=129,gaps24=132,floors24=157,refine24=105,trapezoid24=135,signed24=135,arc24=147,circles24=122,alias24=122,sign24=55,lampwave24=136,classes24=55,models24=105,octIV=151,pricesIV=80,pairsIV=115,budgetIV=121,savingIV=147,walk30=159,drift30=112,radian30=147,sector30=146,retreat30=145,turn30=148,replace30=117,clocks30=142,bells30=154,arrows29=144,speed29=125,depart29=137,inward29=120,rulers29=159,trip29=148,lists29=109,passes29=109,octagon29=146,signs29=108,powers29=112,groups29=110,routes29=119,snapshot28=116,strips28=133,split28=100,gate28=113,path28=113,slots28=110,four28=113,tables28=94,merge28=114,third28=88,addresses28=115,slices28=108,costs28=114,checksVII=125,peakVII=130,nestVII=122,rolleVII=118,tiltVII=137,cubicVII=123,gapVII=118,liftVII=134,areaVII=135,matrixVII=120,spikes26=133,meter26=133,level26=134,sides26=108,band26=142,pair26=146,price26=108,jump26=135,order26=136,noise26=108,corner26=141,cutsIII=109,powersIII=106,mixIII=120,shareIII=103,rampIII=124,errorIII=119,pointIII=117,limitIII=117,turnIII=139,minorIII=104,stepsbell25=127,dropsbell25=119,tinybell25=106,outerbell25=115,tilebell25=149,radii25=155,boundbell25=152,unroll25=138,fitbell25=138,ebell25=125,normalbell25=132,samplebell25=133)[name]
    d=Drawing(430,height)
    def label(x,y,s,k=ink,z=12):
        d.add(String(x,y,s,textAnchor='middle',fontName='H',fontSize=z,fillColor=k))
    def line(x,y,u,v,k=teal,w=2):
        d.add(Line(x,y,u,v,strokeColor=k,strokeWidth=w))
    def point(x,y,k=ink):
        d.add(Circle(x,y,3.3,fillColor=k,strokeColor=None))
    def poly(p):
        d.add(Polygon([v for pair in p for v in pair],fillColor=pale,strokeColor=teal,strokeWidth=1.7))
    def mat(cx,cy,rows,step=27):
        w=len(rows[0])*step/2
        h=len(rows)*11+2
        for side in [-1,1]:
            xx=cx+side*w
            line(xx,cy-h,xx,cy+h,teal,1.3)
            for yy in (cy-h,cy+h):line(xx,yy,xx-side*5,yy,teal,1.3)
        for i,row in enumerate(rows):
            for j,v in enumerate(row):
                label(cx-w+step*(j+.5),cy+(len(rows)-1-2*i)*11-4,str(v).replace('-','−'),ink,12)
    tables={
        'paritytest':[['Product','First','Second','Third','Fourth'],['+1','000','011','101','110'],['−1','001','010','100','111']],
        'rootlist':[['Constant','Number','Square'],['1','√2','2'],['× (−2)','× 0','× 1']],
        'powergrid':[['×','1','x'],['1','1','x'],['x','x','x²']],
        'gather':[['Power','1','x','x²'],['Weights','0','1 + (−1)','0'],['Collected','0','0','0']],
        'cubegroups':[['Power','Addresses','Copies'],['1','000','1'],['x','001   010   100','3'],['x²','011   101   110','3'],['x³','111','1']],
        'sixterms':[['×','1','x','y'],['1','1','x','y'],['x','x','x²','xy'],['y','y','xy','y²']],
        'evaluation':[['Input','1','x','x²','Reading'],['0','1','0','0','1'],['1','1','1','1','2'],['2','1','2','4','5']],
        'differences':[['Row','Constant','Linear','Quadratic'],['First','1','a','a²'],['Second − first','0','b − a','b² − a²'],['Third − first','0','c − a','c² − a²']]}
    if name.endswith(('IV','30','31','32','33','34','35','36','37','38','39','40','41','42','43','44','45','46')):
        from math import exp
        def box(x,y,w,h,k=pale):
            d.add(Rect(x,y,w,h,fillColor=k,strokeColor=cream,strokeWidth=.75))
        def arr(x,y,u,v,k=teal):
            a,b=u-x,v-y
            h=(a*a+b*b)**.5
            line(x,y,u,v,k,1.8)
            for t in (-.42,.42):line(u,v,u-6*(a+t*b)/h,v-6*(b-t*a)/h,k,1.6)
        def tab(data,widths,h):
            for i,row in enumerate(data):
                x=0;y=height-(i+1)*h
                for w,t in zip(widths,row):
                    box(x,y,w,h,teal if not i else gold if name=='budgetIV' and i==2 else pale)
                    label(x+w/2,y+h/2-4,str(t),cream if not i else ink,11);x+=w
        def coord(x,y,r,t):return x+r*cos(t),y+r*sin(t)
        def arc(x,y,r,t,k=teal,w=2):
            for j in range(80):line(*coord(x,y,r,t*j/80),*coord(x,y,r,t*(j+1)/80),k,w)
        def circle(x,y,r):d.add(Circle(x,y,r,fillColor=None,strokeColor=gray,strokeWidth=.7))
        def kernel33(n,u):
            return n if abs(sin(pi*u))<1e-10 else (sin(n*pi*u)/sin(pi*u))**2/n
        def graph33(x,w,f,k=teal,weight=1.6):
            for j in range(2*w):
                t=x+j/2
                line(t,f(t),t+.5,f(t+.5),k,weight)
        if name in ('clock40','dials44'):
            for j in range(3):
                x=73+142*j
                a=([-pi/2,-pi,-3*pi/2] if name=='clock40' else [pi/2,pi/3,5*pi/6])[j]
                circle(x,78,41)
                line(x-47,78,x+47,78,gray,.6);line(x,32,x,124,gray,.6)
                arc(x,78,32,a,rust,1.2);arr(x,78,*coord(x,78,41,a));point(x,78,ink)
                label(x,8,(['2','4','8'] if name=='clock40' else ['2','3','6'])[j])
        elif name=='tail40':
            tab([['Real part','N = 100','N = 10,000'],['2','0.01','0.0001'],['3/2','0.20','0.02'],['5/4','1.265 or less','0.4']],[140,140,150],30)
        elif name=='ends40':
            line(30,53,406,53,gray,1)
            for x,tag in [(30,'0'),(163,'1'),(296,'2')]:
                point(x,53,ink);label(x,32,tag)
            arr(152,74,35,74,rust);arr(175,74,403,74)
            label(92,91,'Power near zero',rust,11);label(287,91,'Exponential decay',teal,11)
        elif name=='region40':
            for x,w,col in [(158,261,pale),(242,177,mint)]:box(x,22,w,106,col)
            for x,t in [(158,'0'),(242,'1'),(326,'2')]:
                line(x,22,x,128 if x!=326 else 67,gray,.8);label(x,5,t)
            line(16,63,418,63,ink,1);line(326,63,356,63,rust,4)
            label(199,98,'Gamma',ink,10);label(364,98,'Both factors',teal,12)
            label(337,36,'Real interval',rust,10)
        elif name=='crowd41':
            for j,b in enumerate([4,16,64]):
                y=111-36*j
                label(50,y-4,'b = '+str(b));line(120,y,414,y,gray,.8)
                line(267-144/(2**j),y,267+144/(2**j),y,teal,5);point(267,y,rust)
            for x,t in [(123,'0.5'),(267,'1'),(411,'1.5')]:label(x,8,t)
        elif name=='arc41':
            circle(124,69,56);a=2*pi/3
            arr(124,69,180,69);arr(124,69,*coord(124,69,56,a));arc(124,69,56,a,rust)
            line(180,69,*coord(124,69,56,a),ink,1.5)
            label(309,91,'Arc length = angle in radians',rust,11)
            label(309,55,'Chord length = distance',ink,11)
        elif name=='steps41':
            line(15,58,415,58,ink,1)
            for j in range(5):
                x=30+92*j;point(x,58);label(x,32,['-2.5','-1.5','-0.5','0.5','1.5'][j])
                if j<3:arr(x,81,x+89,81)
            line(260,14,260,114,rust,1);label(342,100,'Integral valid',teal,11)
        elif name=='orders41':
            tab([['Order above','Order below','After cancellation'],['2','1','Simple zero'],['2','2','Nonzero value'],['2','3','Simple pole']],[126,126,178],30)
        elif name=='mirror42':
            line(20,53,410,53,gray,1);line(215,29,215,125,rust,1)
            for x,t in [(56,'-1'),(215,'1/2'),(374,'2')]:point(x,53);label(x,10,t)
            arr(210,86,56,86);arr(220,86,374,86);label(134,103,'3/2');label(296,103,'3/2')
        elif name=='spacing42':
            for y,spacing,t in [(98,116,'2'),(36,29,'1/2')]:
                label(45,y-4,t);line(84,y,414,y,gray,1)
                for j in range(-5,6):
                    if abs(j*spacing)<160:point(249+j*spacing,y)
                line(249,y+15,249+spacing,y+15,rust,2)
        elif name=='weight42':
            for x,t,k in [(65,'s / 2',ink),(215,'(s - 1) / 2',rust),(365,'(1 - s) / 2',teal)]:
                box(x-59,39,118,46);label(x,56,t,k,15)
            arr(127,62,152,62);arr(278,62,303,62)
            for x,t in [(65,'Original weight'),(215,'Cell factor'),(365,'Invert scale')]:label(x,100,t)
        elif name in ('cross42','orbit43','strip43'):
            if name=='strip43':box(268,12,136,119,pale)
            mid=336 if name=='strip43' else 215
            line(16,67,416,67,gray,1);line(mid,5,mid,88 if name=='strip43' else 131,teal,1.4)
            for j in [-1,1]:line(mid+j*68,14,mid+j*68,126,gray,.7)
            if name=='strip43':
                for x,t in [(268,'0'),(404,'1'),(132,'-1')]:label(x-9 if x!=132 else x,46,t)
                point(16,67,rust);label(23,46,'-2',rust);label(335,105,'Open strip',teal,11);label(131,105,'No zeros of xi',ink,11)
            else:
                for j in [-1,1]:
                    for k in ([-1,1] if name=='orbit43' else [0]):point(mid+k*34,67+j*43,rust)
                label(128,46,'0');label(302,46,'1');label(239,47,'1/2',teal,10)
                if name=='cross42':
                    arc(215,67,43,pi/2,rust,1);arc(215,67,43,-pi/2,rust,1)
                    label(96,105,'Same real part',teal,11);label(346,19,'Same endpoint',rust,11)
        elif name=='box43':
            tab([['3 down, 2 across','0','1','2','3'],['0','1','2','4','8'],['1','3','6','12','24'],['2','9','18','36','72']],[130,75,75,75,75],30)
        elif name=='positive43':
            line(38,27,397,27,gray,1);line(38,27,38,124,gray,1)
            graph33(38,356,lambda x:27+11*(3+4*cos(2*pi*(x-38)/356)+cos(4*pi*(x-38)/356)))
            for x,t in [(38,'0'),(216,'1/2 turn'),(394,'1 turn')]:label(x,6,t)
            point(216,27,rust);label(20,110,'8');label(216,102,'Twice a square',teal,12)
        elif name=='three43':
            line(115,8,115,134,gray,1);line(280,8,280,134,teal,1)
            for j in range(3):
                y=22+45*j;label(65,y-4,['1','1 + iy','1 + 2iy'][j]);point(115,y,rust)
                arr(272,y,127,y);point(280,y);label(353,y-4,['Weight 3','Weight 4','Weight 1'][j])
        elif name=='array44':
            tab([['Row / column','1','z','z squared'],['1','1','2','1'],['w','1','0','-1']],[130,100,100,100],37)
        elif name in ('torus44','track44'):
            x,y,spacing=154,10,118
            for X in [x,x+spacing]:arr(X,y,X,y+spacing)
            for Y in [y,y+spacing]:arr(x,Y,x+spacing,Y)
            label(77,65,'Turn of 3');label(348,65,'Turn of 2')
            if name=='torus44':
                for X in [x,x+spacing]:point(X,y+47,rust)
                for Y in [y,y+spacing]:point(x+39,Y,ink)
            else:
                for j in range(1000):
                    t=-j/500;u=t-.002
                    if abs(t%1-u%1)<.01 and abs((t*1.58496)%1-(u*1.58496)%1)<.01:line(x+spacing*(t%1),y+spacing*((t*1.58496)%1),x+spacing*(u%1),y+spacing*((u*1.58496)%1),rust,1.6)
        elif name in ('frame45','return46','dual45','rotate45'):
            for j in (0,1):
                a,b=([(5,0),(0,5)] if j==0 and name not in ('dual45','rotate45') else [(5,0),(3,4)])
                X,Y,k=42+210*j,26,19
                if j and name=='dual45':a,b=(4,-3),(0,5);X,Y,k=285,62,13
                if j and name=='rotate45':a,b=(0,5),(-4,3);X,Y,k=354,20,14
                if not j and name=='rotate45':k=14;X=51;Y=39
                def loc(i,l):return X+k*(a[0]*i+b[0]*l),Y+k*(a[1]*i+b[1]*l)
                for i,l,h,g in [(0,0,1,0),(1,0,1,1),(1,1,0,1),(0,1,0,0)]:line(*loc(i,l),*loc(h,g));point(*loc(i,l),rust)
                if name=='return46':line(*loc(0,0),*loc(1,1),rust,1)
                label(112+210*j,4,({'dual45':['Original','Reading arrows'],'rotate45':['Unit area','Quarter turn']}.get(name,['Square','Leaning frame']))[j],ink,11)
        elif name=='slit39':
            line(22,100,401,100,gray,.9);line(89,76,89,129,gray,.9)
            for x,t in [(89,'0'),(190,'1'),(291,'2'),(392,'3')]:
                point(x,100,teal if x!=291 else rust);label(x,115,t,ink,10)
            line(289,96,62,40,gray,.65);line(293,96,368,40,gray,.65)
            line(62,36,368,36,teal,2)
            for i in range(7):
                for sign in [-1,1]:d.add(Circle(215+sign*153/(2**i),36,2.7,fillColor=rust,strokeColor=None))
            for x,t in [(62,'2'),(215,'2.0005'),(368,'2.001')]:label(x,15,t,ink,10)
        elif name=='first39':
            data=[['Degree','0','1','2','3','4'],['First','3','5','1','7','2'],['Second','3','5','1','2','4'],['Difference','0','0','0','5','−2'],['After division','5','−2','…','…','…']]
            for i,row in enumerate(data):
                for j,t in enumerate(row):
                    x=0 if j==0 else 110+64*(j-1);w=110 if j==0 else 64;y=height-(i+1)*25
                    box(x,y,w,25,teal if not i else gold if (i<4 and j==4 or i==4 and j==1) else pale)
                    label(x+w/2,y+9,t,cream if not i else ink,11)
        elif name=='route39':
            for x,y in [(45,50),(88,71),(129,89),(173,98),(215,102),(257,94),(301,87),(345,65),(387,52)]:
                circle(x,y,35)
                d.add(Circle(x,y,2.2,fillColor=teal,strokeColor=None))
            line(30,50,62,50,teal,3);point(387,52)
            for a in [-1,1]:line(210,39-5*a,220,39+5*a,rust,2)
            label(215,17,'Missing point',rust,11)
        elif name=='precision39':
            tab([['Input','Zero function','Twentieth power'],['0','0','0'],['1/2','0','1 / 1,048,576'],['1','0','1'],['2','0','1,048,576']],[104,142,184],23)
        elif name=='rings39':
            for x,r,t in [(106,33,'Radius r'),(320,56,'Radius b')]:
                circle(x,82,r);point(x,82)
                for j in range(8):
                    a=pi*j/4
                    u,v=coord(x,82,r,a)
                    line(x,82,u,v,gray,.45)
                    d.add(Circle(u,v,2.3,fillColor=rust if j==1 else teal,strokeColor=None))
                label(x,5,t,ink,11)
        elif name=='radial39':
            circle(154,68,55)
            x,y=coord(154,68,55,pi/6)
            line(154,68,x,y,gray,1);point(154,68);point(x,y)
            arr(x,y,*coord(x,y,63,pi/6),teal)
            arr(x,y,*coord(x,y,52,2*pi/3),rust)
            label(138,133,'Angular',rust,11);label(284,122,'Radial',teal,11)
            label(329,55,'Directions only',gray,10)
        elif name=='modes39':
            tab([['Index k','Radius 1','Radius 1/2','Radius 1/4'],['−2','1','4','16'],['0','1','1','1'],['2','1','1/4','1/16']],[97,111,111,111],27)
        elif name=='hole39':
            line(56,75,375,75,gray,.9)
            for x,r,k in [(230,32,rust),(198,64,teal)]:
                arc(x,75,r,2*pi,k,1.7)
            for x,t in [(166,'−2'),(198,'−1'),(230,'0'),(262,'1')]:
                if x!=262:point(x,75,ink)
                else:d.add(Circle(x,75,4,fillColor=cream,strokeColor=rust,strokeWidth=1.8))
                label(x,56,t,ink,10)
            label(96,121,'Center −1',teal,11);line(125,118,151,118,teal,1)
            label(319,106,'Center 0',rust,11);line(285,104,245,104,rust,1)
            label(323,33,'Missing point',rust,11);line(289,39,265,69,rust,.8)
        elif name=='triangles39':
            def subdivide39(x,y,w):
                p=[(x,y),(x+w,y),(x+w/2,y+.8*w)]
                for i in range(3):line(*p[i],*p[(i+1)%3],teal,1.5)
                poly([(x+w/4,y+.4*w),(x+.75*w,y+.4*w),(x+.5*w,y)])
            for x in (30,258):
                subdivide39(x,14,138)
            subdivide39(292.5,69.2,69)
            arr(188,69,241,69,ink)
            for y,sgn in [(65,1),(74,-1)]:
                arr(99-17*sgn,y,99+17*sgn,y,rust)
        elif name=='primitive39':
            circle(192,74,68)
            a=(192,74);b=(240,45);v=(245,99)
            arr(*a,*b);arr(*a,*v);arr(*b,*v,rust)
            for u,t in [(a,'c'),(b,'z'),(v,'z + h')]:
                point(*u);label(u[0]+(34 if u!=a else -13),u[1]-4,t,ink,11)
            label(319,69,'Short edge',rust,11);line(283,73,249,73,rust,.8)
        elif name=='frames38':
            for x,v,tag in [(58,2,'A'),(337,-2,'B')]:
                a=(x,25);b=(x+32,89);u=(x+32*v,57);d1=(x+32+32*v,121)
                poly([a,b,d1,u]);arr(*a,*b,teal);arr(*a,*u,rust)
                point(*a)
                label(x+16+16*v,6,tag,ink,11)
                label(x+(15 if v>0 else 49),104,'(1,2)',teal,10)
                label(u[0]+(21 if v>0 else -23),54,'(2,1)' if v>0 else '(−2,1)',rust,10)
        elif name=='disk38':
            circle(200,70,61)
            line(96,70,318,70,gray,.6);line(200,3,200,136,gray,.6)
            for a in [0,pi/2,5*pi/4]:
                arr(*coord(200,70,56,a),*coord(200,70,9,a),teal)
            graph33(149,50,lambda x:70+(x-200)**2/90,rust)
            point(200,70);label(337,113,'One radius',ink,11)
            line(288,109,253,100,ink,.7)
        elif name=='matrix38':
            for x,title in [(113,'Multiplier a + ib'),(320,'Frame B')]:
                label(x,83,title,ink,11)
                mat(x,43,[['a','−b'],['b','a']] if x==113 else [['1','−2'],['2','1']],40)
        elif name=='mirror38':
            for x,sgn,tag in [(80,1,'Input'),(293,-1,'Reflected output')]:
                line(x-35,65,x+96,65,gray,.7);line(x,12,x,120,gray,.7)
                arr(x,65,x+47,65,teal);arr(x,65,x,65+sgn*47,rust)
                point(x,65)
                label(x+61,61,'1',teal,12);label(x-15,61+sgn*47,'i' if sgn>0 else '−i',rust,12)
                label(x+39,2,tag,ink,11)
        elif name=='errors38':
            tab([['Step length','Error length','Relative error'],['1/2','1/4','1/2'],['1/10','1/100','1/10'],['1/100','1/10,000','1/100']],[130,150,150],27)
        elif name=='routes38':
            for x,y,t in [(78,115,'h'),(340,115,'Jh'),(78,24,'Lh'),(340,24,'J(Lh)')]:label(x,y-4,t,ink,13)
            arr(97,115,320,115);arr(98,24,311,24);arr(78,100,78,39,rust);arr(340,100,340,39,rust)
            label(206,127,'Quarter turn',teal,11);label(206,36,'Quarter turn',teal,11)
            label(42,66,'Apply L',rust,11);label(382,66,'Apply L',rust,11)
            label(211,68,'Same end?',ink,11)
        elif name=='partials38':
            label(106,87,'Coordinate rates',ink,11);label(321,87,'One multiplier',ink,11)
            mat(106,45,[['',''],['','']],40)
            for i,t in enumerate(['u','v']):
                for j,r in enumerate(['x','y']):
                    label(82+j*40,52-22*i,t,ink,14);label(90+j*40,48-22*i,r,teal,10)
            mat(321,45,[['a','−b'],['b','a']],40)
            label(214,40,'=',ink,18)
        elif name=='diagonal38':
            x,y=147,28
            arr(x,y,x+127,y,teal);arr(x,y,x,y+84,teal)
            arr(x,y,x+80,y+80,rust);point(x,y)
            label(x+98,y-16,'Quotient 0',teal,11)
            label(x-48,y+56,'Quotient 0',teal,11)
            label(x+158,y+74,'Length 1/2',rust,11)
        elif name=='parabola38':
            line(53,25,377,25,gray,.9);line(215,8,215,132,gray,.9)
            for k in [-1,1]:
                line(215-140*k,25,215,25,teal,1.3)
                line(215+142*k,78,215,25,teal,.9);line(215+60*k,125,215,25,teal,.9)
            graph33(83,264,lambda x:25+((x-215)/13)**2,rust,2)
            label(384,114,'y = x²',rust,11);point(215,25)
        elif name=='legs38':
            circle(199,71,65)
            line(199,71,251,110,gray,1)
            arr(199,71,251,71,teal);arr(251,71,251,110,rust)
            label(226,55,'r',teal);label(266,88,'t',rust)
            point(199,71);point(251,110)
            label(183,67,'z');label(287,117,'z + h')
        elif name=='line38':
            line(49,60,163,60,gray,.8);line(107,7,107,116,rust,1.1)
            for y,t in [(105,'s'),(15,'1 − s')]:
                point(107,y,teal);label(79,y-3,t,ink,10)
                arr(125,y,338,60,teal)
            label(125,44,'1/2',rust,10)
            line(277,60,415,60,gray,1.2);point(342,60,rust)
            label(354,87,'Common value',ink,11);label(342,34,'Real axis',ink,10)
        elif name=='domain37':
            line(28,30,406,30,gray,1)
            line(269,30,406,30,teal,3)
            line(215,26,215,103,rust,.9)
            graph33(53,324,lambda v:30+57*max(0,1-((v-215)/162)**2)**.5,ink,1.2)
            arr(57,43,53,30,ink)
            for x,t in [(53,'−1'),(161,'0'),(215,'1/2'),(269,'1'),(377,'2')]:
                label(x,10,t,ink,10)
                if x in (53,377):point(x,30,ink)
            d.add(Circle(269,30,3,fillColor=cream,strokeColor=teal,strokeWidth=1.5))
            label(322,44,'Converges',teal,10)
        elif name=='fold37':
            line(22,30,408,30,gray,.8)
            for j in (1,2,3):
                r=60*j
                graph33(215-r,2*r,lambda v:30+23*j*max(0,1-((v-215)/r)**2)**.5,teal if j!=2 else rust,1.3)
                arr(215+r-3,41,215+r,30,teal if j!=2 else rust)
            for j,t in enumerate(['1/8','1/4','1/2','1','2','4','8']):
                x=35+j*60;point(x,30);label(x,10,t,ink,11)
        elif name=='gap37':
            def upper(x):return 25+83*exp((x-389)/90)
            def lower(x):return 25+83*exp((x-389)/45)
            for x in range(29,389):line(x,lower(x),x,upper(x),gold,1.2)
            graph33(29,360,upper,teal);graph33(29,360,lower,rust)
            line(29,25,389,25,gray,.8);line(389,25,389,115,gray,.8)
            for x,t in [(29,'−4'),(119,'−3'),(209,'−2'),(299,'−1'),(389,'0')]:label(x,9,t,gray,10)
            label(182,85,'Square root of t',teal,11);line(238,83,289,upper(289),teal,.9)
            label(407,56,'t',rust,11);line(396,54,342,lower(342),rust,.9)
            label(66,112,'u = log t',ink,11)
        elif name=='window37':
            tab([['Cutoff d','Upper endpoint','Retained correction'],['1/4','4','1/8'],['1/16','16','9/32'],['1/64','64','49/128']],[110,145,175],27)
        elif name=='signs37':
            tab([['Approach','Leading term','From left','From right'],['s near 0','−1/s','Positive','Negative'],['s near 1','1/(s − 1)','Negative','Positive']],[110,120,100,100],35)
        elif name=='band37':
            box(86,29,313,66)
            for y,t in [(29,'39/80'),(95,'1/2')]:
                line(86,y,399,y,gray,.8);label(49,y-4,t,ink,11)
            for x,t in [(86,'0'),(242,'1/2'),(399,'1')]:
                line(x,26,x,98,gray,.6);label(x,8,t,ink,11)
                if x!=242:point(x,95,rust)
        elif name=='tent37':
            line(16,25,414,25,gray,.8)
            for x in (97,333):
                line(x,25,215,95,teal,2);point(x,25)
            line(16,25,97,25,teal,2);line(333,25,414,25,teal,2)
            for x,t in [(97,'0'),(215,'1/2'),(333,'1')]:label(x,6,t,ink,11)
            point(215,95,rust);label(215,103,'1',ink,10)
        elif name=='plane37':
            line(21,78,406,78,gray,.8);line(215,12,215,147,rust,.9)
            line(130,31,300,125,gray,.9);line(130,125,300,31,gray,.9)
            for x,t in [(130,'1/4'),(300,'3/4')]:
                line(x,31,x,125,teal,1.3);label(x-18,66,t,ink,10)
                for y in (31,125):point(x,y,ink)
            for y in (31,125):line(130,y,300,y,teal,1.3)
            label(130,138,'s',ink,11);label(300,138,'1 − conjugate of s',ink,10)
            label(130,10,'Conjugate of s',ink,10);label(300,10,'1 − s',ink,11)
            label(231,46,'1/2',rust,10)
        elif name=='turn37':
            for j in range(5):
                x=51+j*82
                circle(x,62,27);arr(x,62,*coord(x,62,27,pi*(j-2)/2),teal)
                label(x,14,str(j-2).replace('-','−'),ink,11)
        elif name=='double36':
            for j in range(3):
                for y,xs in [(100,[68,116,212,404]),(35,[68,180,292,404])]:
                    line(xs[j],y,xs[j+1],y,teal if j!=1 else rust,3)
                    for x in [xs[j],xs[j+1]]:point(x,y,ink)
                    label(xs[j],y+13,str(2**j),ink,10)
                    if j==2:label(404,y+13,'8',ink,10)
            label(28,96,'Length',ink,10);label(28,31,'Ratio',ink,10)
            for x in [124,236,348]:label(x,10,'× 2',teal,11)
        elif name=='log36':
            def f(v):return 26+102*52/(v+22)
            for j in range(3):
                a=52*2**j-22;b=2*a+22
                for u in range(a,b):line(u,26,u,f(u),pale if j!=1 else gold,1.1)
                label((a+b)/2,31,'log 2',ink,9)
            graph33(30,364,f,teal,1.9)
            line(30,26,394,26,ink,.8)
            for j in range(4):
                x=52*2**j-22;line(x,24,x,f(x),ink,.7);label(x,8,str(2**j),ink,10)
        elif name=='map36':
            for j in range(5):
                x=70+80*j;v=70+20*j*j
                line(x,31,v,96,gray,1)
                point(x,31,teal);point(v,96,rust)
                label(x,10,str(j),ink,10);label(v,109,str(j*j),ink,10)
            line(70,31,390,31,teal,1.2);line(70,96,390,96,rust,1.2)
            label(29,27,'u',teal);label(29,92,'u²',rust)
        elif name=='pulse36':
            for u,v,k in [(1,2,teal),(1/3,2/3,rust)]:
                x=32+u*178;y=32+v*178
                box(x,32,y-x,69,pale if k==teal else gold)
                line(x,32,x,101,k);line(x,101,y,101,k);line(y,101,y,32,k)
            line(32,32,410,32,ink,.8)
            for u,t in [(0,'0'),(1/3,'1/3'),(2/3,'2/3'),(1,'1'),(2,'2')]:label(32+178*u,13,t,ink,11)
            label(120,110,'f(3t)',rust,11);label(299,110,'f(t)',teal,11)
        elif name=='ends36':
            tab([['Interval','Finite exactly when','Area'],['0 to 1','p > 0','1/p'],['1 to infinity','p < 0','−1/p']],[133,184,113],29)
        elif name=='gamma36':
            for j,tag in enumerate(['p = 1/2','p = 1','p = 2']):
                x=11+143*j
                line(x,25,x+118,25,gray,.8);line(x,25,x,124,gray,.8)
                def f(v):
                    t=(v-x)/29
                    return 25+76*exp(-t)*t**((j-1)/2 if j!=2 else 1)
                start=10 if not j else 0
                graph33(x+start,116-start,f,teal if j==1 else rust,1.9)
                if not j:arr(x+10,f(x+10),x+7,137,rust)
                label(x+56,5,tag,ink,11)
        elif name=='steps36':
            for j in range(5):
                x=40+j*87
                box(x-33,20,66,43)
                label(x,46,'Γ('+str(j+1)+')',ink,11)
                label(x,28,['1','1','2','6','24'][j],teal,12)
                if j<4:
                    arr(x+33,42,x+53,42,rust);label(x+44,72,'× '+str(j+1),rust,11)
        elif name=='lamps36':
            tab([['Exponent','n = 1','n = 2','n = 3'],['s = 1','1','1/2','1/3'],['s = 2','1/π','1/(4π)','1/(9π)']],[115,105,105,105],30)
        elif name=='cuts36':
            for x,w,t in [(5,105,'Lower tail'),(110,210,'Fixed middle'),(320,105,'Upper tail')]:
                box(x,40,w,48,teal if x==110 else pale)
                label(x+w/2,60,t,cream if x==110 else ink,11)
            for x,t in [(110,'log d'),(215,'0'),(320,'log T')]:
                line(x,35,x,42,gray,1);label(x,18,t,ink,11)
        elif name=='sandwich36':
            for x,side,tag in [(18,0,'Left endpoints'),(238,1,'Right endpoints')]:
                def f(v):return 29+93*((v-x)/35+1)**(-1.4)
                for j in range(5):
                    u=x+35*j;v=f(u+35*side)
                    box(u,29,35,v-29,pale if side else gold)
                    line(u,v,u+35,v,teal if side else rust,1.2)
                    line(u,29,u,v,gray,.6)
                graph33(x,175,f,ink,1.7)
                line(x,29,x+175,29,gray,.8)
                label(x+87,6,tag,ink,11)
        elif name=='crowd35':
            for cx,w,tag in [(106,2,'Wide bell'),(324,1,'Standard bell')]:
                line(cx-101,28,cx+101,28,gray,.8)
                def bell(v):return 28+83*exp(-pi*((v-cx)/(24*w))**2)
                graph33(cx-100,200,bell,teal)
                for j in range(-4,5):
                    x=cx+12*w*j
                    line(x,28,x,bell(x),rust,1.2)
                    d.add(Circle(x,bell(x),2.2,fillColor=rust,strokeColor=None))
                    if j%2==0:label(x,12,str(int(j*w/2)).replace('-','−'),gray,10)
                label(cx,125,tag,ink,11)
        elif name=='knobs35':
            tab([['Parameter t','Spacing','Dual spacing'],['1/4','1/2','2'],['1','1','1'],['4','2','1/2']],[145,140,145],27)
        elif name=='undo35':
            tab([['Multiplier','At 4','At 1/4','Product'],['1','1','1','1'],['1/√t','1/2','2','1'],['1/t','1/4','4','1']],[124,100,100,106],26)
        elif name=='paired35':
            for cx,t,tag,k in [(106,4,'t = 4',teal),(324,.25,'t = 1/4',rust)]:
                line(cx-98,27,cx+98,27,gray,.7)
                for j in range(-4,5):
                    x=cx+21*j
                    d.add(Rect(x-6,27,12,90*exp(-pi*t*j*j),strokeColor=None,fillColor=k))
                    label(x,11,str(j).replace('-','−'),gray,9)
                label(cx,131,tag,k,12)
        elif name=='cells35':
            for x,w,t in [(103,94,'Grid at t = 4'),(317,23.5,'Dual grid')]:
                y=76-w/2
                poly([(x-w/2,y),(x+w/2,y),(x+w/2,y+w),(x-w/2,y+w)])
                for sign in [-1,1]:
                    for v in (y,y+w):point(x+sign*w/2,v,ink)
                label(x,6,t,ink,11)
                label(x,y+w+10,'2' if w==94 else '1/2',rust,11)
                label(x+w/2+17,73,'2' if w==94 else '1/2',rust,11)
        elif name=='mirror35':
            line(56,52,393,52,gray,1)
            for j,t in enumerate(['1/e²','1/e','1','e','e²']):
                x=69+j*78;point(x,52,rust if j==2 else teal)
                label(x,70,t,ink,12)
                label(x,27,str(j-2).replace('-','−'),ink,11)
            label(19,70,'t',rust,12);label(19,27,'u',rust,12)
        elif name=='pairs35':
            line(22,27,408,27,gray,.8);line(215,23,215,105,rust,.9)
            for j,t in enumerate(['−1/4','0','1/4','1/2','3/4','1','5/4']):
                x=215+58*(j-3)
                label(x,8,t,ink,11);point(x,27,rust if j==3 else teal)
            for j in range(1,4):
                graph33(215-58*j,116*j,lambda v:27+24*j*max(0,1-((v-215)/(58*j))**2)**.5,teal,1.2)
        elif name=='roots35':
            line(39,49,391,49,gray,.8);line(215,6,215,120,gray,.8)
            graph33(47,336,lambda v:49+352*(((v-215)/336)**2-.0625),teal,2)
            for x,t in [(131,'1/4'),(299,'3/4')]:
                point(x,49,rust);label(x-10 if x<215 else x+10,30,t,ink,11)
            label(233,62,'1/2',rust,11)
        elif name=='history35':
            line(20,19,272,19,gray,.8);line(20,19,20,117,gray,.8)
            for j,k,tag in [(1,teal,'1/π'),(2,rust,'1/(4π)'),(3,ink,'1/(9π)')]:
                graph33(20,250,lambda v:19+91*exp(-pi*j*j*(v-20)/200),k,1.8)
                y=140-j*34
                line(281,y,302,y,k,2)
                label(360,y-4,'n = '+str(j)+'      '+tag,ink,11)
            for x,t in [(20,'0'),(120,'1/2'),(220,'1')]:label(x,4,t,gray,9)
            label(267,4,'t',rust,11)
        elif name in ('lamps34','shortcut34'):
            for cx,step,tag in [(106,1,'Unit grid'),(324,2,'Even grid')] if name=='lamps34' else [(106,.1,'Spacing 1/10'),(324,10,'Spacing 10')]:
                def bell(v):return 30+94*exp(-pi*((v-cx)/45)**2)
                line(cx-100,30,cx+100,30,gray,.8)
                graph33(cx-100,200,bell,teal)
                for j in range(-22,23):
                    x=cx+45*j*step
                    if abs(x-cx)>100:continue
                    line(x,30,x,bell(x),rust,1)
                    d.add(Circle(x,bell(x),1.5 if step==.1 else 3,fillColor=rust,strokeColor=None))
                for j in (-2,0,2):label(cx+45*j,16,str(j).replace('-','−'),gray,9)
                label(cx,136,tag,ink,11)
        elif name=='stick34':
            for y,w,ts in [(89,170,['0','x','a','x + a','2a']),(27,94,['0','x/a','1','x/a + 1','2'])]:
                line(36,y,36+2*w,y,gray,1)
                for j,t in enumerate(ts):
                    xx=36+w*[0,.38,1,1.38,2][j]
                    point(xx,y,rust if j%2 else teal)
                    label(xx,y+12,t,ink,10)
            for xx in (.38,1.38):line(36+170*xx,84,36+94*xx,53,rust,.9)
        elif name=='grids34':
            for y,a,tag in [(90,2,'Grid'),(29,.5,'Dual')]:
                label(26,y-4,tag,ink,11)
                line(55,y,417,y,gray,.8)
                for j in range(-8,9):
                    if abs(a*j)>4:continue
                    x=236+a*j*43
                    point(x,y,teal if a==2 else rust)
                    if a*j==int(a*j):label(x,y+12,str(int(a*j)).replace('-','−'),ink,10)
        elif name=='bills34':
            data=[['Address size','Even grid','Weighted half grid']]
            for j in range(5):
                l=(2 if j else 1)*exp(-pi*4*j*j)
                r=(1 if j else .5)*exp(-pi*j*j/4)
                data.append([str(j),f'{l:.9f}' if j<2 else 'Below 0.000000001',f'{r:.9f}'])
            tab(data,[112,166,152],25)
        elif name=='slide34':
            for r,t in enumerate(['Index','Even grid','Odd grid','Odd shift phase']):
                y=103-29*r
                label(60,y+5,t,ink,10)
                for j in range(-3,4):
                    x=275+j*41
                    if r==0:label(x,y+5,str(j).replace('-','−'),gray,10)
                    elif r<3:
                        if (j+r)%2:point(x,y+9,teal if r==1 else rust)
                    else:label(x,y+5,'−1' if j%2 else '+1',rust if j%2 else teal,11)
        elif name=='rect34':
            for x,w,t in [(103,60,'Original cell'),(321,15,'Dual cell')]:
                box(x,67,w,30)
                for j in range(-6,7):
                    if abs(j*w)>90:continue
                    for m in range(-1,3):
                        d.add(Circle(x+w*j,67+30*m,2,fillColor=ink,strokeColor=None))
                for u,v,a,b in [(0,0,w,0),(w,0,w,30),(w,30,0,30),(0,30,0,0)]:
                    line(x+u,67+v,x+a,67+b,teal,1.7)
                label(x,8,t,ink,11)
        elif name=='shear34':
            poly([(142,36),(230,36),(265,80),(177,80)])
            for m in range(3):
                y=36+m*44
                line(34,y,402,y,gray,.7)
                for n in range(-2,4):
                    x=142+88*n+35*m
                    if 34<x<402:point(x,y,rust if n==0 else ink)
                label(15,y-4,['0','b','2b'][m],ink,10)
                label(142+m*35,y+10,['0','s','2s'][m],rust,10)
            label(186,13,'a',ink,11)
        elif name=='tails34':
            for m in range(-3,4):
                for n in range(-5,6):
                    x=167+23*n;y=66+17*m
                    box(x-11,y-8,22,16,gold if abs(n)>3 and abs(m)>1 else pale if abs(n)>3 or abs(m)>1 else teal)
            for i,(t,k) in enumerate([('Kept',teal),('Outside',pale),('Counted twice',gold)]):
                box(319,92-i*34,17,16,k);label(382,96-i*34,t,ink,10)
        elif name=='gap33':
            box(183,24,64,108)
            line(20,24,410,24,gray,.9)
            for j,k in [(1,teal),(-1,rust)]:
                def fn(v):return 79+17*sin(2*pi*(v-20)/390)+j*25*cos(4*pi*(v-215)/390)
                graph33(20,390,fn,k)
                point(215,fn(215),k)
            line(215,58,215,100,ink,1.4)
            label(215,8,'a');label(20,8,'0');label(410,8,'1')
        elif name=='hands33':
            for x,y,u,tag in [(13,75,0,'u = 0'),(184,40,.125,'u = 1/8'),(344,59,.25,'u = 1/4')]:
                start=x
                for j in range(4):
                    a,b=coord(x,y,30,2*pi*u*j)
                    arr(x,y,a,b,teal if not j%2 else rust)
                    x,y=a,b
                label({13:73,184:202,344:359}[start],10,tag,ink,11)
        elif name=='diff33':
            for r in range(5):
                for j in range(5):
                    x=70+j*58;y=height-28*(r+1);head=not j or not r
                    box(x,y,58,28,teal if head else gold if j==r else pale)
                    t='j − k' if not j+r else 'k = '+str(j-1) if not r else 'j = '+str(r-1) if not j else str(r-j).replace('-','−')
                    label(x+29,y+10,t,cream if head else ink,11)
        elif name=='peaks33':
            for j,n in enumerate((4,8,16)):
                x=14+j*143
                for v in (0,8,16):
                    line(x,30+v*7,x+116,30+v*7,gray,.45)
                    if not j:label(x-7,27+v*7,str(v),gray,8)
                for v in (-1,1):line(x+58+14.5*v,30,x+58+14.5*v,142,rust,.7)
                graph33(x,116,lambda t:30+7*kernel33(n,(t-x-58)/116))
                label(x+58,155,'N = '+str(n),ink,11)
                for v,t in [(0,'−1/2'),(58,'0'),(116,'1/2')]:label(x+v,12,t,gray,9)
        elif name=='shift33':
            for j in range(2):
                y=62-49*j
                label(26,y+12,'zS' if j else 'S')
                for i,t in enumerate(['1','z','z²','…','z^(N−1)','z^N']):
                    if i<j or i>4+j:continue
                    x=50+62*i
                    box(x,y,62,34,gold if i in (0,5) else pale)
                    if i>=4:
                        label(x+20,y+11,'z',ink,12);label(x+33 if i==4 else x+27,y+18,'N−1' if i==4 else 'N',ink,9)
                    else:label(x+31,y+12,t,ink,11)
        elif name=='chord33':
            x,y,r=157,81,66
            arc(x,y,r,2*pi,rust,2.1)
            for sign in (-1,1):
                arc(x,y,r,sign*pi/3,teal,3)
                a,b=coord(x,y,r,sign*pi/3)
                line(x+r,y,a,b,ink,1.3);point(a,b,ink)
            point(x+r,y,ink);label(x+r+12,y-4,'1')
            label(x+29,109,'D',ink,11)
            label(208,144,'E(r)',ink,11);label(209,11,'E(−r)',ink,11)
            for yy,t,k in [(99,'Near arc',teal),(64,'Outside arc',rust)]:
                line(273,yy,303,yy,k,2.5);label(355,yy-4,t,k,11)
        elif name=='cost33':
            tab([['Radius r','Squared chord','Sufficient N'],['1/4','2','200'],['1/6','1','400'],['1/12','2 − √3','1,493']],[124,155,151],28)
        elif name=='wrap33':
            line(27,26,403,26,gray,1)
            for u in range(27,404,2):
                v=26+8*kernel33(12,(u-27)/376-.963)
                line(u,26,u,v,pale,2)
            graph33(27,376,lambda u:26+8*kernel33(12,(u-27)/376-.963))
            line(389,26,389,122,rust,.8)
            for x,t in [(27,'0'),(389,'a'),(403,'1')]:label(x,7,t,ink,10)
        elif name=='mean33':
            for r in range(6):
                y=height-24*(r+1)
                label(41,y+8,'Index' if not r else 'Weight' if r==5 else 'Row '+str(r-1),ink,10)
                for j in range(-3,4):
                    x=76+50*(j+3)
                    box(x,y,50,24,teal if not r else gold if r==5 else pale if abs(j)<r else cream)
                    t=str(j).replace('-','−') if not r else ['1','3/4','1/2','1/4'][abs(j)] if r==5 else '1' if abs(j)<r else ''
                    label(x+25,y+8,t,cream if not r else ink,10)
        elif name=='tests33':
            for j,tag in enumerate(['1','cos(2πx)','sin(2πx)']):
                x=12+143*j
                line(x,60,x+116,60,gray,.6)
                graph33(x,116,lambda u:18+5*kernel33(18,(u-x)/116-.25),gray,1)
                def f(v):return 60+33*(1 if not j else (cos if j==1 else sin)(2*pi*(v-x)/116))
                graph33(x,116,f,teal)
                point(x+29,f(x+29),rust)
                label(x+58,2,tag+'   →   '+str([1,0,1][j]),ink,11)
        elif name=='cut32':
            for j in range(5):
                x=24+76*j;k=rust if j==2 else teal
                line(x,73,x,145,gray,.6);line(x,73,x+76,73,gray,.9)
                line(x+19,69,x+19,77,k,2.2)
                label(x+38,55,'n = '+str(j-2).replace('-','−'),k,10)
                arr(x+19,46,185,17,k)
                for u in range(x,x+76):
                    def f(v):return 73+64*exp(-pi*((v-176)/76)**2)
                    line(u,f(u),u+1,f(u+1),k,2)
            line(404,73,404,145,gray,.6);line(166,11,242,11,ink,1.6);line(185,6,185,16,rust,2)
        elif name=='stack32':
            line(14,27,416,27,gray,.8)
            for n in range(-2,3):
                x=215+85*n
                line(x,23,x,133,gray,.45);label(x,6,str(n).replace('-','−'),ink,10)
            def bell(v,n):return exp(-2*pi*((v-215)/85-n)**2)
            for u in range(15,415):
                for j in range(-2,3):
                    if bell(u,j)>.002:line(u,27+99*bell(u,j),u+1,27+99*bell(u+1,j),teal,1.1)
                def f(v):return 27+99*sum(bell(v,j) for j in range(-4,5))
                line(u,f(u),u+1,f(u+1),rust,2)
            label(111,140,'Individual bells',teal,11);label(321,140,'Sum',rust,11)
        elif name=='distance32':
            box(215,27,60,60)
            line(12,35,417,35,ink,1)
            for u,t in [(35,'−j'),(215,'0'),(275,'1'),(395,'j')]:
                point(u,35);label(u,12,t,ink,11)
            point(250,35,rust);label(250,50,'x',rust,12)
            for x,y,t in [(35,215,'j'),(275,395,'j − 1')]:
                line(x,78,y,78,teal,1.6)
                for u in (x,y):line(u,72,u,84,teal,1.6)
                label((x+y)/2,91,t,ink,12)
        elif name=='seam32':
            for j in (0,1):
                y=65-47*j;label(40,y+13,'x + 1' if j else 'x',ink)
                for u,t in enumerate(['−N','−N + 1','…','N − 1','N','N + 1']):
                    if u<j or u>4+j:continue
                    x=77+57*u;box(x,y,57,35,gold if u in (0,5) else pale)
                    label(x+28,y+13,t,ink,11)
        elif name=='bridge32':
            for x,t in [(93,'a'),(337,'x')]:
                label(x,115,'P('+t+')',ink,13)
                label(x,8,'S(N,'+t+')',ink,13)
                line(x,34,x,100,teal,1.7)
                label(x+49 if x>200 else x-49,65,'Tail',teal,11)
                point(x,100);point(x,34)
            line(96,34,334,34,rust,2);label(215,47,'Finite change',rust,11)
        elif name=='fit32':
            for y,m in [(94,1),(36,.5)]:
                label(40,y-4,'m = 1' if m==1 else 'm = 1/2',ink,11)
                for j in range(5):
                    x=110+72*j
                    circle(x,y,19);arr(x,y,x+19*cos(2*pi*j*m),y,teal if cos(2*pi*j*m)>0 else rust)
                    if m==.5:label(x,2,str(j),ink,10)
        elif name=='unfold32':
            for j in range(3):
                x=26+126*j
                if j==1:box(x,28,126,83)
                line(x,67,x+126,67,gray,.7)
                for u in range(126):
                    def f(v):return 67+33*cos(2*pi*v/126)
                    line(x+u,f(u),x+u+1,f(u+1),teal,1.8)
                point(x,100,rust)
            for j in range(4):
                x=26+j*126;line(x,25,x,96,gray,.6);label(x,8,str(j-2).replace('-','−'),ink,10)
            point(404,100,rust)
        elif name=='notes32':
            tab([['Index k','Coefficient','Size'],['0','1','1'],['±1','exp(−π)','0.0432139…'],['±2','exp(−4π)','0.00000348…'],['±3','exp(−9π)','Below 0.000000000001']],[95,129,206],25)
        elif name=='listen31':
            for y,m in [(100,0),(38,1)]:
                label(35,y-4,'m = '+str(m),ink,11)
                for j in range(-4,5):
                    x=231+40*j
                    r=30*exp(-pi*(j/4)**2)
                    a=-pi*m*j/2
                    line(x,y,x+r*cos(a),y+r*sin(a),teal,2)
                    if r>4:arr(x,y,x+r*cos(a),y+r*sin(a),teal)
                    d.add(Circle(x,y,1.6,fillColor=ink,strokeColor=None))
                    if not m and j%2==0:label(x,63,'%g'%(j/4),gray,10)
        elif name=='mirror31':
            for x,w,tag in [(60,65,'Positive sum'),(370,-65,'Negative sum')]:
                line(x-36 if w>0 else x-155,74,x+155 if w>0 else x+36,74,gray,.7)
                for v in (-47,47):
                    arr(x,74,x+w,74+v)
                    line(x+w,74+v,x+2*w,74,gray,.8)
                arr(x,74,x+2*w,74,rust)
                label(x+w,3,tag,ink,11)
        elif name=='leverage31':
            for x,k in zip([72,215,358],[1,2,4]):
                circle(x,76,45);arr(x,76,x+45,76,gray)
                arc(x,76,45,-pi*k/4,teal,2.5)
                arr(x,76,*coord(x,76,45,-pi*k/4),rust)
                label(x,6,'x = '+str(k),ink,11)
        elif name in ('fixed31','width31','tail31'):
            for j,x in enumerate((108,322)):
                a=(2 if not j else .5) if name=='width31' else 1
                b=.5 if j and name=='width31' else 1
                k=rust if j else teal
                def f(u):
                    t=(u-x)/50
                    return 31+94*b*exp(-pi*(a*t)**2)*(2*pi*abs(t) if j and name=='tail31' else 1)
                if name=='tail31':
                    if j:
                        for u in range(x+25,x+96,2):line(u,31,u,f(u),gold,1.8)
                    else:line(x+25,31,x+25,f(x+25),rust,2)
                    label(x,5,'Weighted height' if j else 'Height',ink,11)
                    label(x+25,18,'R',ink,10)
                else:
                    for u in range(-3,4):
                        line(x+25*u,28,x+25*u,34,gray,.8)
                        if u%2==0:label(x+25*u,17,'%g'%(u/2),gray,9)
                    label(x,3,'Frequency' if j else 'Position',ink,11)
                line(x-97,31,x+97,31,gray,.8);line(x,31,x,137,gray,.8)
                for u in range(x-95,x+95):line(u,f(u),u+1,f(u+1),k,1.9)
        elif name=='window31':
            for x,w,t in [(2,101,'2g(R)'),(103,224,'8π²R² |h|'),(327,101,'2g(R)')]:
                box(x,41,w,50,teal if x==103 else pale)
                label(x+w/2,60,t,cream if x==103 else ink,14)
            for x,t in [(103,'−R'),(215,'0'),(327,'R')]:
                line(x,36,x,43,gray,1);label(x,20,t,ink,11)
        elif name=='scales31':
            tab([['Parameter t','Input width factor','Output height at 0'],['1/4','2','2'],['1','1','1'],['4','1/2','1/2']],[110,160,160],27)
        elif name=='octIV':
            x,y,r=162,75,64
            circle(x,y,r)
            for j in range(8):line(*coord(x,y,r,j*pi/4),*coord(x,y,r,(j+1)*pi/4),rust if not j else teal,2.5)
            line(162,75,226,75,gray,1);line(162,75,207.25,120.25,gray,1)
            point(226,75);point(207.25,120.25)
            label(259,69,'(1, 0)',ink,11);label(273,123,'(1/√2, 1/√2)',ink,11)
        elif name=='pricesIV':
            tab([['Magnitude','p','q','r','s'],['Weight','1','c','c','c²']],[130,75,75,75,75],35)
        elif name=='pairsIV':
            tab([['Products','6','4','3','2'],['Prices','1','c','c','c²'],['Contributions','6','4c','3c','2c²']],[130,75,75,75,75],34)
        elif name=='budgetIV':
            tab([['Terms','Price per term','Group price'],['aaa','1','1'],['baa, aba, aab','√2','3√2'],['bba, bab, abb','2','6'],['bbb','2√2','2√2']],[166,132,132],24)
        elif name=='savingIV':
            for j,(t,seq) in enumerate([('Address',''),('baa','10001000'),('aba','10100000'),('aab','11000000'),('U','20000000'),('V','11101000')]):
                y=124-22*j-(10 if j>=4 else 0)
                box(0,y,86,22,teal if not j else pale)
                label(43,y+7,t,cream if not j else ink,10)
                for i in range(8):
                    x=86+43*i;v=format(i,'03b') if not j else seq[i]
                    box(x,y,43,22,teal if not j else gold if v!='0' else pale)
                    label(x+21.5,y+7,v,cream if not j else ink,10)
            line(0,53,430,53,gray,.7)
        elif name=='walk30':
            for x,n in [(121,4),(327,16)]:
                y=49;r=63;h=2/n
                arc(x,y,r,2.25,gray,.8)
                u,v=1,0
                for j in range(n):
                    a,b=u-h*v,v+h*u
                    line(x+r*u,y+r*v,x+r*a,y+r*b,teal,1.6)
                    d.add(Circle(x+r*u,y+r*v,1.8,fillColor=ink,strokeColor=None));u,v=a,b
                point(x+r*u,y+r*v,rust);label(x,14,str(n)+' ticks',teal,11)
        elif name=='drift30':
            tab([['Ticks','Step','Squared length']] + [[n,'1/'+str(n) if n>1 else '1',format((1+1/n**2)**n,'.5f')] for n in [1,2,10,100]],[101,100,229],22)
        elif name=='radian30':
            for x,t,tag in [(66,1,'1 radian'),(274,pi/2,'π/2 radians')]:
                arc(x,32,91,pi/2,gray,.8);arc(x,32,91,t,teal,2.6)
                line(x,32,x+91,32,ink,1);line(x,32,*coord(x,32,91,t),rust,1.6)
                label(x+42,9,tag,teal,11)
        elif name in ('sector30','retreat30'):
            x,y,r=141,22,141
            t=.64 if name=='sector30' else .52
            u,v=coord(x,y,r,t);z=y+r*sin(t)/cos(t)
            if name=='sector30':
                d.add(Polygon([x,y,x+r,y,x+r,z],fillColor=gold,strokeColor=None))
                d.add(Polygon([x,y,x+r,y,u,v],fillColor=pale,strokeColor=None))
                line(x,y,x+r,z,ink,1.2);line(x+r,y,x+r,z,rust,1.6);line(x+r,y,u,v,gray,1)
                label(x+r+12,z,'T');label(u-6,v+10,'B')
            else:
                line(x,y,u,v,ink,1);line(u,y,u,v,teal,2);line(u,y,x+r,y,rust,3)
                label(u-32,44,'sin h',teal,11);label(x+r+41,y-4,'1 − cos h',rust,10)
                label(u,v+12,'C(h)')
            line(x,y,u if name=='retreat30' else x+r,y,ink,1);arc(x,y,r,t)
            label(x-12,y-4,'O');label(x+r,5,'A');label(x+43,y+9,'h',ink,10)
        elif name=='turn30':
            for x,t in [(104,0),(326,.84)]:
                y=65;r=52;u,v=coord(x,y,r,t)
                circle(x,y,r);line(x,y,u,v,ink,1.4);point(x,y)
                arr(u,v,u-48*sin(t),v+48*cos(t),rust)
                label(x,1,'At departure' if not t else 'After a turn',teal,10)
        elif name=='replace30':
            for j in range(4):
                for i in range(5):
                    x=95+48*i;y=89-23*j
                    box(x,y,48,23,teal if i<j else pale)
                    label(x+24,y+7,'R' if i<j else 'P',cream if i<j else ink,11)
                    if i==j and j<3:line(x+4,y+2,x+44,y+2,rust,1.9)
            label(215,3,'R   True turn             P   Pencil step',gray,10)
        elif name=='clocks30':
            for x,tag in [(36,'1 + h'),(263,'1 + ih')]:
                line(x,40,x+77,40,ink,1.6);point(x,40);point(x+77,40)
                arr(x+77,40,x+133 if x==36 else x+77,40 if x==36 else 96,rust)
                label(x+62,12,tag,teal,12)
                if x==263:line(x,40,x+77,96,teal,1.1)
                label(x+41,109,'Growth' if x==36 else 'Turn',ink,11)
        elif name=='bells30':
            for x,tag in [(108,'Height'),(319,'Slope')]:
                line(x-96,80,x+96,80,gray,.7);line(x,21,x,144,gray,.7)
                def value(u):
                    a=(u-x)/64
                    return 80+50*exp(-pi*a*a)*(1 if x==108 else -2*pi*a)
                for u in range(x-95,x+95):line(u,value(u),u+1,value(u+1),teal if x==108 else rust,1.8)
                label(x,4,tag,ink,11)
    elif name.endswith('29'):
        def circ(x,y,r):
            d.add(Circle(x,y,r,strokeColor=gray,strokeWidth=1,fillColor=None))
        def arrow(x,y,u,v,k=teal):
            a,b=u-x,v-y
            h=(a*a+b*b)**.5
            line(x,y,u,v,k,2)
            for t in (-.45,.45):line(u,v,u-7*(a+t*b)/h,v-7*(b-t*a)/h,k,1.8)
        def box(x,y,w,h,k=pale):
            d.add(Rect(x,y,w,h,fillColor=k,strokeColor=cream,strokeWidth=1))
        if name=='arrows29':
            for x,a,b,t,k in [(108,-48,36,'(−4, 3)',teal),(321,-36,48,'(−3, 4)',rust)]:
                circ(x,58,41);point(x,58);line(x,58,x+24.6,90.8,ink,1.6)
                arrow(x+24.6,90.8,x+24.6+a,90.8+b,k);point(x+24.6,90.8)
                label(x,3,t,k,11)
        elif name=='speed29':
            for x,w,t in [(72,30,'Forward'),(215,56,'Faster'),(358,-44,'Reverse')]:
                circ(x,62,40);line(x,62,x,102,ink,1.5)
                arrow(x,102,x-w,102,rust if w<0 else teal);point(x,102);label(x,4,t,gray,10)
        elif name=='depart29':
            circ(187,65,57);line(187,65,244,65,ink,1.5)
            line(244,18,244,129,gray,.7);line(187,65,244,116,rust,2)
            arrow(244,65,244,116);point(187,65);point(244,65)
            label(215,46,'1');label(258,88,'h',teal);label(281,113,'(1, h)',rust)
        elif name=='inward29':
            circ(201,57,51);point(201,57)
            line(201,108,201,43,rust,2);line(201,43,140,43,teal,2)
            arrow(201,108,140,43,ink);point(201,108)
            label(289,76,'Inward',rust,10);label(101,24,'Tangential',teal,10);label(91,82,'Acceleration',ink,10)
        elif name=='rulers29':
            x,y,r=176,79,31
            circ(x,y,r*5**.5)
            def pt(t):
                a,b=cos(t),sin(t)
                h=r*(17/(a**4+b**4))**.25
                return x+h*a,y+h*b
            for j in range(240):line(*pt(j*pi/120),*pt((j+1)*pi/120),teal,1.3)
            u,v=x+r,y+2*r
            line(u-24,v+12,u+55,v-27.5,gray,1.7)
            line(u-49,v+49/8,u+64,v-8,rust,1.6);point(u,v)
            label(327,91,'Circle',gray,11);label(327,64,'Fourth power',teal,11)
            line(260,95,277,95,gray,2);line(260,68,277,68,teal,2)
        elif name=='trip29':
            circ(208,73,63);point(208,73)
            line(145,73,271,73,gray,1);line(208,73,245.8,123.4,teal,2)
            line(245.8,73,245.8,123.4,rust,1.4)
            for x,y,t in [(126,70,'−v'),(287,70,'v'),(264,123,'z'),(227,56,'a'),(258,92,'b')]:label(x,y,t,ink,11)
            point(245.8,123.4,rust)
        elif name=='lists29':
            for j,t in enumerate(['3','4']):label(167+93*j,92,t,teal)
            for j,t in enumerate(['1','2']):label(95,61-36*j,t,teal)
            for j,t in enumerate(['3','4','6','8']):
                x=121+93*(j%2);y=49-36*(j//2)
                box(x,y,93,36,gold if j>=2 else pale);label(x+46,y+13,t)
        elif name=='passes29':
            for x,t,a in [(60,'(1, 0)','1'),(215,'(1, 1)','√2'),(370,'(2, 0)','2')]:
                box(x-43,48,86,38,gold if x==215 else pale)
                label(x,62,t);label(x,19,'Size '+a,teal,11)
            for x in [110,265]:
                arrow(x,67,x+54,67);label(x+26,81,'H',rust,11)
        elif name=='octagon29':
            circ(158,73,60)
            r=60
            pts=[(158+r*cos(j*pi/4),73+r*sin(j*pi/4)) for j in range(8)]
            for a,b in zip(pts,pts[1:]+pts[:1]):line(*a,*b,teal,2)
            label(310,86,'M(x) = 1',teal,12);label(310,56,'Circle',gray,12)
            line(248,90,267,90,teal,2);line(248,60,267,60,gray,1.3)
        elif name=='signs29':
            for y,sign in [(61,1),(12,-1)]:
                label(54,y+13,'(3, '+('4' if sign==1 else '−4')+')')
                arrow(102,y+17,147,y+17)
                for j,t in enumerate([3,-3,4*sign,-4*sign]):
                    box(164+59*j,y,59,35,pale if j<2 else gold)
                    label(193+59*j,y+13,str(t))
        elif name=='powers29':
            for i,row in enumerate([['Copies','Lower','Ones','Upper'],[1,2,3,4],[2,8,9,16],[3,16,27,32],[4,64,81,128]]):
                for j,t in enumerate(row):
                    x=j*107.5;y=90-22*i
                    box(x,y,107.5,22,teal if i==0 else gold if j==2 else pale)
                    label(x+53,y+7,str(t),cream if not i else ink,10)
        elif name=='groups29':
            for j,(t,ls) in enumerate([('1',['111']),('2',['211','121','112']),('4',['221','212','122']),('8',['222'])]):
                x=59+104*j;label(x,97,'Value '+t,teal,10)
                for i,a in enumerate(ls):
                    y=64-28*i;cellx=x-41;box(cellx,y,82,27,gold if j==2 else pale);label(x,y+9,a)
        elif name=='routes29':
            for y,t in [(86,'Classify all p'),(32,'Group equal entries')]:
                box(146,y-16,139,32);label(215,y-4,t,ink,11)
                arrow(83,59,143,y);arrow(287,y,346,59)
            label(40,55,'Two lamps',ink,11);label(390,55,'All lists',ink,11)
    elif name.endswith('28'):
        def cell(x,y,w,h,k):
            d.add(Rect(x,y,w,h,fillColor=k,strokeColor=cream,strokeWidth=1))
        def grid(x,tag,a,w=41,marked=(),y=12):
            for j,t in enumerate(a):
                u=x-w+(j%2)*w;v=y+32*(1-j//2)
                cell(u,v,w,32,gold if j in marked else pale)
                label(u+w/2,v+12,t,ink,12)
            label(x,y+77,tag,teal,11)
        def tab(rows,ws):
            for i,r in enumerate(rows):
                x=0;y=height-22*(i+1)
                for t,w in zip(r,ws):
                    cell(x,y,w,22,teal if i==0 else pale)
                    label(x+w/2,y+7,t,cream if not i else ink,11);x+=w
        A=['0','1','1','0'];B=['1','0','0','0']
        if name=='snapshot28':
            grid(63,'M(0)',B);grid(208,'M(h)',['1','h','h','h²'],marked=(1,2))
            grid(362,'Change / h',['0','1','1','h'],marked=(1,2))
        elif name=='strips28':
            for x,y,w,h,t,k in [(98,21,164,73,'uv',pale),(262,21,65,73,'pv',gold),(98,94,164,32,'uq',gold),(262,94,65,32,'pq',rust)]:
                cell(x,y,w,h,k);label(x+w/2,y+h/2-4,t,cream if k==rust else ink,12)
            for x,y,t in [(180,5,'u'),(295,5,'p'),(83,53,'v'),(83,107,'q')]:label(x,y,t,gray,11)
        elif name=='split28':
            grid(67,'Column moves',['0','0','1','0'],marked=(2,),y=6)
            grid(215,'Row moves',['0','1','0','0'],marked=(1,),y=6)
            grid(362,'Velocity',A,marked=(1,2),y=6)
            label(141,33,'+',rust,17);label(289,33,'=',rust,17)
        elif name=='gate28':
            grid(126,'Position',['a','b','c','d'],53,(3,))
            grid(303,'Velocity at P',['r','s','t','0'],53,(3,))
        elif name=='path28':
            grid(215,'Outer product along the path',['1 + hr','hs + h²rs','ht','h²ts'],105,(3,))
        elif name=='slots28':
            for j,t in enumerate(['a','bε']):label(108,60-j*37,t,teal)
            for j,t in enumerate(['c','dε']):label(182+j*92,94,t,teal)
            for j,t in enumerate(['ac','adε','bcε','0']):
                x=136+(j%2)*92;y=48-(j//2)*37
                cell(x,y,92,37,gold if j in (1,2) else pale);label(x+46,y+14,t)
        elif name=='four28':
            tab([['Input','Square','Second slot'],['0','0','0'],['1','1','0'],['ε','0','0'],['1 + ε','1','0']],[140,140,150])
        elif name=='tables28':
            tab([['Polynomial','Value at 0','Value at 1','Formal derivative'],['x','0','1','1'],['x²','0','1','0']],[110,90,90,140])
        elif name=='merge28':
            grid(83,'Ordered cells',A,44,(1,2))
            line(132,58,199,79,teal,1.6);line(132,35,199,21,teal,1.6)
            for y,t in [(79,'XY'),(21,'YX')]:
                cell(199,y-15,58,30,gold);label(228,y-4,t);line(257,y,316,50,rust,1.6)
            label(357,46,'0',rust,17);label(354,90,'Sum in F₂',teal,11)
        elif name=='third28':
            tab([['Determinant','Constant','Linear','Quadratic'],['Straight path','0','0','−1'],['Curved path','0','0','0']],[141,93,93,103])
        elif name=='addresses28':
            for j,(t,ls) in enumerate([('1',['eee']),('h',['fee','efe','eef']),('h²',['ffe','fef','eff']),('h³',['fff'])]):
                x=59+104*j;label(x,100,t,teal)
                for i,a in enumerate(ls):
                    y=65-28*i;cell(x-41,y,82,27,gold if j==1 else pale);label(x,y+9,a)
        elif name=='slices28':
            grid(65,'A',A,43,(1,2));grid(210,'B',B,43,(0,));grid(357,'xA + yB',['y','x','x','0'],43,(1,2))
        elif name=='costs28':
            for j,(t,n) in enumerate([('Snapshot',1),('Velocity',3),('Approximation',2)]):
                x=72+143*j;label(x,96,t,teal)
                for i in range(n):cell(x-18*n+36*i,36,36,43,gold if j==1 else pale)
                label(x,13,str(n)+(' term' if n==1 else ' terms'),ink,11)
    elif name.endswith('VII'):
        def graph(f,a,b,k=teal):
            for u in range(a,b):line(u,f(u),u+1,f(u+1),k,1.7)
        if name=='checksVII':
            line(53,24,377,24,gray,1.6)
            for j in range(4):
                a=53+108*j
                if j<3:
                    def rise(u):
                        t=(u-a)/108
                        return 24+28*(j+3*t*t-2*t**3)
                    graph(rise,a,a+108)
                line(a-15,24+j*28,a+15,24+j*28,rust,1.6)
                point(a,24+j*28);label(a,5,str(j)+' min',gray,10)
        elif name=='peakVII':
            f=lambda u:101-79*((u-215)/168)**2
            graph(f,47,383)
            for u in [98,332]:
                line(u,f(u),215,101,rust,1.4);point(u,f(u),rust)
            line(146,101,284,101,ink,1.6);point(215,101)
            label(215,114,'Slope 0',teal,11)
            label(136,18,'Positive',rust,11);label(294,18,'Negative',rust,11)
        elif name=='nestVII':
            a,b=41,389
            for j in range(5):
                y=110-21*j
                line(a,y,b,y,teal,3);point(a,y);point(b,y)
                if j in (0,3):a=(a+b)/2
                else:b=(a+b)/2
            line(247,16,247,118,rust,1);label(247,3,'c',rust,11)
        elif name=='rolleVII':
            for a,sg in [(30,1),(237,-1)]:
                y=59-31*sg
                line(a,y,a+163,y,gray,.8)
                graph(lambda u:y+sg*64*(1-((u-a-81.5)/81.5)**2),a,a+163)
                line(a+40,y+sg*64,a+123,y+sg*64,rust,1.5)
                for u in (a,a+163):point(u,y)
                point(a+81.5,y+sg*64,rust)
        elif name=='tiltVII':
            graph(lambda u:27+88*((u-28)/154)**2,28,182)
            line(28,27,182,115,rust,1.3);line(70,29,175,89,rust,1.3);point(105,49)
            line(244,115,398,115,gray,1)
            graph(lambda u:115+88*(((u-244)/154)**2-(u-244)/154),244,398)
            line(268,93,374,93,rust,1.5);point(321,93)
            label(105,6,'Curve and chord',teal,11);label(321,6,'Curve minus chord',teal,11)
        elif name=='cubicVII':
            c=1/3**.5
            line(87,23,343,23,gray,1);line(87,23,343,114,gray,1.5)
            graph(lambda u:23+91*((u-87)/256)**3,87,343)
            line(87+256*(c-c**3),23,343,23+91*(1-c+c**3),rust,1.7)
            point(87+256*c,23+91*c**3)
            label(87,6,'0');label(343,6,'1');label(87+256*c,6,'1/√3',rust,11)
        elif name=='gapVII':
            for x,y,t in [(38,47,'4'),(274,96,'9')]:
                line(x,y,x+118,y,teal,3);point(x,y);point(x+118,y)
                label(x+59,y+10,t)
            for j in range(4):label(38+j*118,6,str(j),gray,11)
            line(38,24,392,24,gray,1);label(215,46,'Gap',rust,11)
        elif name=='liftVII':
            for offset,k in [(0,teal),(55,rust)]:
                graph(lambda u:21+offset+45*((u-65)/296)**2,65,361,k)
                label(43,17+offset,str(3 if offset else 0),k);point(65,21+offset,k)
            line(213,32.25,213,87.25,ink,1)
            label(232,56,'3')
        elif name=='areaVII':
            f=lambda u:25+23*((u-51)/152)**2
            d.add(Rect(203,25,152,92,fillColor=pale,strokeColor=None))
            d.add(Polygon([203,25]+[v for u in range(203,356) for v in (u,f(u))]+[355,25],fillColor=gold,strokeColor=None))
            line(51,25,377,25,gray,1);line(203,48,355,48,rust,1);graph(f,51,355)
            for j in range(3):label(51+152*j,7,str(j),gray,11)
            label(372,44,'1',rust);label(372,113,'4')
        elif name=='matrixVII':
            def array(cx,cy,rows):
                w=len(rows[0])*34;h=len(rows)*29
                for v in (-1,1):
                    x=cx+v*w/2
                    line(x,cy-h/2,x,cy+h/2,ink,1)
                    for y in (cy-h/2,cy+h/2):line(x,y,x-6*v,y,ink,1)
                for j,row in enumerate(rows):
                    for i,t in enumerate(row):label(cx-w/2+17+34*i,cy+h/2-19-29*j,t,teal if t!='0' else gray,14)
            array(113,61,[['0','1','0'],['0','0','2']])
            array(205,61,[['a'],['b'],['c']]);label(259,55,'=',ink,16)
            array(320,61,[['b'],['2c']])
    elif name.endswith('26'):
        def box(x,y,w,h,k=pale):
            d.add(Rect(x,y,w,h,fillColor=k,strokeColor=None))
        def fill(points,k=pale):
            d.add(Polygon([v for pair in points for v in pair],fillColor=k,strokeColor=None))
        def graph(f,a,b,k=teal):
            for x in range(a,b):line(x,f(x),x+1,f(x+1),k,1.6)
        def axes(x,y,w,h):
            line(x,y,x+w,y,gray,.85);line(x,y,x,y+h,gray,.85)
        if name=='spikes26':
            for j,cx in enumerate([75,215,355]):
                r=60/2**j
                fill([(cx-r,31),(cx,116),(cx+r,31)])
                line(cx-r,31,cx,116);line(cx,116,cx+r,31)
                line(cx-61,31,cx+61,31,ink,.9);point(cx,116,rust)
                label(cx,8,'Area 1/'+str(2**(j+1)),teal,11)
        elif name=='meter26':
            for x in (26,244):
                f=lambda t:81+23*sin((t-x)*.043)+.09*(t-x)
                for a,b,k in [(x,x+83,pale),(x+83,x+121,gold)]:
                    if k==gold and x==26:continue
                    fill([(a,28)]+[(t,f(t)) for t in range(a,b+1)]+[(b,28)],k)
                    line(b,28,b,f(b),rust,1)
                axes(x,28,165,98);graph(f,x,x+160)
                label(x+83,9,'x',ink,11);label(x+40,46,'A(x)',teal,11)
                if x>30:label(x+126,9,'x + h',rust,11)
        elif name=='level26':
            box(62,24,300,50)
            fill([(62,47),(62,74),(212,74)],gold)
            fill([(212,74),(362,74),(362,101)],gold)
            axes(62,24,300,90);line(362,24,362,101,gray,1)
            line(62,47,362,101);line(62,74,362,74,rust,1.5)
            label(62,6,'x');label(362,6,'x + h');label(212,114,'Equal areas',rust,11)
        elif name in ('sides26','price26','noise26'):
            data={'sides26':[['Step size','Left average','Right average'],['1/10','0.45','0.55'],['1/100','0.495','0.505'],['1/1000','0.4995','0.5005']],
                  'price26':[['Step','Reading error','Slope error'],['1/2','1/8','1/4'],['1/4','1/32','1/8'],['1/8','1/128','1/16']],
                  'noise26':[['Width','Profile','Rounding','Total bound'],['0.04','0.020','0.005','0.025'],['0.02','0.010','0.010','0.020'],['0.01','0.005','0.020','0.025']]}[name]
            for i,row in enumerate(data):
                y=81-i*26;box(0,y,430,25,teal if i==0 else gold if name=='noise26' and i==2 else pale)
                for j,v in enumerate(row):label((j+.5)*430/len(row),y+8,v,cream if not i else ink,11)
        elif name=='band26':
            f=lambda x:75+.28*(x-221)+9*sin((x-221)/52)
            box(46,44,346,62,pale);box(171,44,100,62,gold)
            for x in (171,271):line(x,24,x,109,rust,.7)
            for y in (44,106):line(46,y,392,y,teal,.6)
            axes(46,24,346,111);graph(f,63,384)
            point(221,75);label(221,7,'x');label(171,7,'x − δ',rust,10);label(271,7,'x + δ',rust,10)
            label(21,102,'f(x) + ε',teal,9);label(21,40,'f(x) − ε',teal,9)
        elif name in ('pair26','jump26'):
            jump=name=='jump26'
            for x,t in [(32,'Height'),(245,'Meter reading')]:
                axes(x,25,154,90);label(x+75,124,t,teal)
                label(x+75,6,'1/2',gray,10)
                line(x+75,25,x+75,108,gray,.55)
            if jump:
                line(32,45,107,45);line(107,85,182,85)
                for y in (45,85):d.add(Circle(107,y,3,fillColor=cream,strokeColor=teal))
                point(107,65,rust)
                line(245,25,320,45);line(320,45,395,105,rust);point(320,45)
                label(17,41,'1');label(17,81,'3')
            else:
                line(32,25,182,105);point(107,65,rust)
                graph(lambda x:25+80*((x-245)/150)**2,245,395)
                line(287,45-33*80/150,394,45+74*80/150,rust,1.5)
                point(320,45,rust);label(13,61,'1/2',rust,10);label(224,41,'1/8',rust,10)
        elif name=='order26':
            for x,r,w,t in [(112,83,12,'Fixed spike, narrow strip'),(319,14,75,'Narrow spike, fixed strip')]:
                box(x,31,w,91,pale);fill([(x,31),(x,119),(x+min(w,r),119-88*min(w,r)/r),(x+min(w,r),31)],gold)
                line(x-88,31,x+88,31,ink,1);line(x-r,31,x,119);line(x,119,x+r,31)
                line(x+w,31,x+w,122,rust,1);label(x,9,t,ink,10)
        elif name=='corner26':
            box(129,25,144,96,pale);box(129,121,144,16,gold);box(273,25,16,96,gold);box(273,121,16,16,rust)
            label(201,68,'6');label(201,125,'3h',ink,10);label(281,68,'2h',ink,10)
            line(289,129,314,129,rust,1);label(328,125,'h²',rust,11)
            label(201,7,'3');label(115,69,'2');label(281,7,'h',rust);label(115,125,'h',rust)
    elif name.endswith('III'):
        def box(x,y,w,h,k=pale):
            d.add(Rect(x,y,w,h,fillColor=k,strokeColor=cream,strokeWidth=1))
        if name=='cutsIII':
            for y,m in [(65,1),(13,3)]:
                box(31,y,92,31,gold);label(77,y+11,'2')
                for j in range(m):
                    box(123+j*276/m,y,276/m,31)
                    label(123+(j+.5)*276/m,y+11,'4')
        elif name=='powersIII':
            for i,row in enumerate([['Power','Two pieces','Four pieces'],[1,'7 / 2','7 / 2'],[2,13,13],[4,196,196]]):
                box(0,80-26*i,430,26,teal if not i else pale)
                for x,t in zip([57,202,350],row):label(x,88-26*i,str(t),cream if not i else ink,11)
        elif name=='mixIII':
            for x,a,b in [(64,76,0),(282,76/2**.5,76/2**.5)]:
                line(x-9,27,x+90,27,gray,1);line(x,22,x,112,gray,1)
                line(x,27,x+a,27+b,teal,3);point(x+a,27+b,rust)
                label(x+38,6,'(1, 0)' if not b else '(1/√2, 1/√2)',ink,11)
                if b:line(x+a,27,x+a,27+b,rust,1);line(x,27+b,x+a,27+b,rust,1)
            label(211,55,'Mix',teal)
        elif name=='shareIII':
            for i,(a,b) in enumerate([('6','3'),('8','4')]):
                y=62-45*i
                box(42,y,57,34,pale);label(70,y+12,a)
                label(145,y+12,'× 1/2',rust);box(191,y,57,34,gold);label(219,y+12,b)
                line(248,y+17,290,50,gray,1)
            label(351,46,'3 × 4 = 12',teal,13)
        elif name=='rampIII':
            for pts,k in [([60,24,60,65,215,65],pale),([215,65,370,65,370,106],gold)]:
                d.add(Polygon(pts,fillColor=k,strokeColor=None))
            line(60,24,370,24,gray,1);line(60,24,60,106,gray,1)
            line(60,24,370,106);line(60,65,370,65,rust,1.4)
            label(33,61,'1/2',rust,11);label(60,7,'0');label(370,7,'1')
        elif name=='errorIII':
            f=lambda x:41+68*((x-215)/151)**2
            line(55,23,375,23,gray,1);line(215,23,215,41,rust,1)
            for x in range(64,366):line(x,f(x),x+1,f(x+1),teal,2)
            point(215,41,rust);label(215,57,'1/12',rust,11)
            for x,t in [(64,'0'),(215,'1/2'),(366,'1')]:label(x,6,t,ink,11)
        elif name=='pointIII':
            box(295,30,26,76,gold)
            for x in [115,308]:
                line(x-80,30,x+80,30);label(x,9,'1/2',gray,10)
            point(308,102,rust);label(335,98,'5',rust)
            d.add(Circle(308,30,3.2,fillColor=cream,strokeColor=teal))
            label(115,72,'Zero everywhere',teal,11)
        elif name=='limitIII':
            for x,n in [(76,2),(215,4),(354,12)]:
                a=56/n
                box(x-a,28,2*a,76,pale)
                line(x-56,28,x-a,28);line(x-a,28,x+a,104,rust);line(x+a,104,x+56,104)
                label(x,6,'n = '+str(n),ink,11)
        elif name=='turnIII':
            line(115,18,115,131,gray,1);line(115,18,245,18,gray,1)
            for j in range(90):
                a=j*pi/180;b=(j+1)*pi/180
                line(115+102*cos(a),18+102*sin(a),115+102*cos(b),18+102*sin(b),teal,1.5)
            line(115,18,176.2,99.6,rust);line(115,18,217,18,rust)
            point(176.2,99.6);point(217,18);label(213,104,'(3, 4)');label(245,4,'(5, 0)')
            label(327,61,'F(3) F(4) = F(5)',teal)
        elif name=='minorIII':
            for x,t,v in [(49,'Circular','1/3'),(259,'Separated','1/4')]:
                label(x+60,86,t,teal)
                for j,a in enumerate(['1','1/2','1/2',v]):
                    u=x+60*(j%2);y=44-32*(j//2)
                    box(u,y,60,32,gold if j==3 else pale);label(u+30,y+12,a)
    elif name=='dials27':
        for a in range(3):
            x=70+145*a
            label(x,78,'a = '+str(a),teal,11)
            for b in range(3):
                for col in range(3):
                    X,Y=x+21*(col-1),44-18*b
                    d.add(Rect(X-10,Y-8,20,16,fillColor=gold if a==1 and (a+b)%3==col else pale,strokeColor=None))
                    if b==0:label(X,60,str(col),gray,9)
                    if col==0:label(x-43,Y-3,str(b),gray,9)
        # b labels rows, c labels columns.
    elif name=='cut27':
        for b in range(3):
            for col in range(3):
                X=60+37*(3*b+col)+b*8
                label(X,72,str((b,col)).replace(' ',''),gray,9)
                for a in range(3):
                    Y=53-20*a
                    d.add(Rect(X-17,Y-9,35,18,fillColor=gold if not b else pale,strokeColor=None))
                    label(X,Y-4,str(int((a+b)%3==col)),ink,11)
                    if b==col==0:label(18,Y-4,str(a),teal,11)
    elif name in ('radii25','unroll25') or name.endswith('bell25'):
        from math import exp
        def box(x,y,w,h,k=pale):
            d.add(Rect(x,y,w,h,fillColor=k,strokeColor=cream,strokeWidth=.65))
        def disk(x,y,r,k=pale):
            d.add(Circle(x,y,r,strokeColor=teal,strokeWidth=1,fillColor=k))
        def trace(f,a,b,k=teal):
            for j in range(a,b):line(j,f(j),j+1,f(j+1),k,1.55)
        if name=='stepsbell25':
            f=lambda x:23+96*.5**(((x-32)/92)**2)
            for j in range(4):
                x=32+92*j
                if j:box(x,23,92,f(x)-23,pale);line(x,f(x),x+92,f(x),rust,1.5)
                label(x,6,str(j),gray,10)
            line(32,23,408,23,ink,1);trace(f,32,405)
            label(291,90,'Left endpoints',rust)
        elif name=='dropsbell25':
            f=lambda x:17+94*.5**(((x-32)/113)**2)
            for j in range(5):
                x=32+55*j
                line(x,f(x),x+55,f(x),gray,1)
                for u in [x+55,375]:
                    line(u,f(x),u,f(x+55),teal if j%2 else rust,3)
            trace(f,32,307);label(375,3,'Total drop',ink,10)
        elif name=='tinybell25':
            for j,row in enumerate([['Position','Squared position','Ceiling'],[3,9,'1 / 512'],[4,16,'1 / 65 536'],[5,25,'1 / 33 554 432']]):
                box(0,80-26*j,430,26,pale if j else teal)
                for x,t in zip([54,204,355],row):label(x,89-26*j,str(t),ink if j else cream,11)
        elif name=='outerbell25':
            for i,a in enumerate([1,2,1]):
                label(140,60-27*i,str(a),teal)
                label(186+i*47,100,str(a),teal)
                for j,b in enumerate([1,2,1]):
                    box(163+47*j,57-i*27,47,27,gold if a*b==4 else pale)
                    label(186+47*j,65-27*i,str(a*b))
        elif name=='tilebell25':
            for i in range(6):
                for j in range(6):box(163+20*i,24+20*j,20,20,gold if (i,j)==(4,3) else pale)
            line(243,19,263,19,rust,3);label(253,4,'u',rust,10)
            line(157,84,157,104,rust,3);label(143,90,'v',rust)
        elif name=='radii25':
            for x,t in [(110,'Equal steps in squared radius'),(321,'Equal steps in radius')]:
                for j in [4,3,2,1]:disk(x,89,60*((j/4)**(.5 if x==110 else 1)),pale if j%2 else cream)
                label(x,6,t,ink,11)
        elif name=='boundbell25':
            for x,n in [(109,8),(322,24)]:
                w=112/n
                for i in range(-1,n+1):
                    for j in range(-1,n+1):
                        a,b=i-n/2,j-n/2
                        rs=[(a+u)**2+(b+v)**2 for u in [0,1] for v in [0,1]]
                        if min(rs)<=(n/2)**2:box(x+a*w,76+b*w,w,w,pale if max(rs)<=(n/2)**2 else gold)
                disk(x,76,56,None)
        elif name=='unroll25':
            for j,k in [(3,pale),(2,gold),(1,pale)]:disk(89,71,58*(j/3)**.5,k)
            f=lambda x:25+100*.5**((x-216)/60)
            for j in range(3):
                x=216+j*60;box(x,25,60,f(x+60)-25,gold if j==1 else pale)
                line(x,f(x),x+60,f(x),rust,1)
                label(x,8,str(j),gray,10)
            label(396,8,'3',gray,10);trace(f,216,396);line(216,25,396,25,ink,1)
        elif name=='fitbell25':
            disk(215,69,45*2**.5,cream);box(170,24,90,90,gold)
            d.add(Rect(170,24,90,90,strokeColor=rust,strokeWidth=1,fillColor=None))
            disk(215,69,45);line(215,69,260,114,ink,1);point(215,69)
        elif name=='ebell25':
            f=lambda x:25+93*exp(-(x-32)/99)
            box(32,25,100,93,gold);box(32,25,100,f(132)-25,pale)
            trace(f,32,405);line(32,25,405,25,ink,1)
            label(32,7,'0');label(132,7,'h');label(281,79,'Tail begins at h',teal)
        else:
            sample=name=='samplebell25'
            for a,k in [(1,teal),(2,rust)]:
                f=lambda x:23+(50*a if sample else 94)*exp(-(pi*a*a if sample else (1 if a==1 else pi))*((x-215)/89)**2)
                trace(f,30,400,k)
                if sample:
                    for j in range(-2,3):point(215+89*j,f(215+89*j),k)
            line(29,22,401,22,ink,.7)
            label(76,100,'Peak 1' if sample else 'Area √π',teal,11)
            label(348,100,'Peak 2' if sample else 'Area 1',rust,11)
            for j in range(-2,3):label(215+89*j,5,str(j),gray,10)
    elif name.endswith(('20','21','22','23','24')):
        def arr(x,y,a,b,k=teal):
            h=(a*a+b*b)**.5
            line(x,y,x+a,y+b,k,2)
            for e in (-.53,.53):line(x+a,y+b,x+a-6*(a+e*b)/h,y+b-6*(b-e*a)/h,k,1.8)
        def table(rows,weights):
            for i,row in enumerate(rows):
                y=height-26*(i+1)
                d.add(Rect(0,y,430,25,fillColor=teal if not i else pale,strokeColor=None))
                x=0
                for j,w in enumerate(weights):
                    label(x+w/2,y+8,str(row[j]),cream if not i else ink,11)
                    x+=w
        if name=='roof24':
            vals=[4,1,3,0,2,4]
            line(26,24,404,24,gray,.7)
            for j,v in enumerate(vals):
                x=30+74*j
                y=24+24*v
                line(x,24,x,y,gray,.5)
                if j:line(x-74,24+24*vals[j-1],x,y,teal,2.2)
                label(x,5,str(j)+'/5' if j not in (0,5) else str(j//5),gray,10)
            d.add(Polygon([30,120,67,108,104,48],fillColor=gold,strokeColor=None))
            line(30,120,104,48,teal,2)
            line(30,120,67,108,rust);line(67,108,104,48,rust)
            for j,v in enumerate(vals):point(30+74*j,24+24*v)
            label(145,117,'Extra area',rust,11)
            line(103,114,71,101,rust,.8)
        elif name=='ramp24':
            for t in (0,1):
                x=22+218*t
                for i in range(5):
                    d.add(Rect(x+i*33,28,33,18*(i+t),strokeColor=cream,fillColor=pale if not t else gold))
                    line(x+i*33,28+18*(i+t),x+(i+1)*33,28+18*(i+t),teal if not t else rust,1.5)
                line(x,28,x+165,28,gray,.8);line(x,28,x+165,118,ink,1.8)
                label(x+82,6,'Left ends' if not t else 'Right ends',teal if not t else rust)
        elif name=='gaps24':
            table([['Pieces','Lower sum','Upper sum','Gap'],[5,'0.4','0.6','0.2'],[10,'0.45','0.55','0.1'],[100,'0.495','0.505','0.01'],[1000,'0.4995','0.5005','0.001']],[90,120,120,100])
        elif name=='floors24':
            cuts=[22,94,232,300,408]
            f=lambda x: 30+max(0,85-abs(x-159)*.6)+.08*(x-22)
            for a,b in zip(cuts,cuts[1:]):
                ys=[f(t) for t in range(a,b+1)]
                lo,hi=min(ys),max(ys)
                d.add(Rect(a,17,b-a,lo-17,strokeColor=cream,fillColor=pale))
                d.add(Rect(a,lo,b-a,hi-lo,strokeColor=cream,fillColor=color('#FCE6BB')))
                line(a,lo,b,lo,teal,2);line(a,hi,b,hi,rust,2)
            for a,b in zip([22,159,159+85/.6],[159,159+85/.6,408]):line(a,f(a),b,f(b),ink,1.7)
            line(22,17,408,17,ink,.7)
            label(82,139,'Floor',teal,11);label(344,139,'Ceiling',rust,11)
        elif name=='refine24':
            for j,(title,cuts) in enumerate([('Thirds',[0,2,4,6]),('Halves',[0,3,6]),('Together',[0,2,3,4,6])]):
                y=80-34*j
                label(49,y+5,title,ink,11)
                for i,(a,b) in enumerate(zip(cuts,cuts[1:])):
                    d.add(Rect(111+a*50,y,(b-a)*50,20,strokeColor=cream,fillColor=[teal,pale,gold,mint][i]))
        elif name=='trapezoid24':
            x=98
            d.add(Rect(x,24,235,100,strokeColor=gray,fillColor=pale))
            d.add(Polygon([x,24,x+235,24,x+235,44,x,104],fillColor=gold,strokeColor=None))
            line(x,104,x+235,44,ink,1.5)
            label(218,6,'One common width',gray,10)
            label(67,62,'4',rust);label(363,31,'1',rust)
            label(211,46,'Original',ink);label(211,103,'Rotated copy',teal)
        elif name=='signed24':
            d.add(Polygon([40,67,40,13,212,67],fillColor=gold,strokeColor=None))
            d.add(Polygon([212,67,384,121,384,67],fillColor=pale,strokeColor=None))
            line(31,67,399,67,gray,1);line(40,13,384,121,ink)
            for x,y,t in [(40,78,'0'),(213,46,'1/2'),(384,47,'1'),(90,46,'−1/4'),(336,84,'+1/4')]:label(x,y,t)
        elif name=='arc24':
            from math import radians
            x,y=127,74
            d.add(Circle(x,y,63,strokeColor=gray,strokeWidth=.7,fillColor=None))
            def arcpoint(j):return x+63*cos(radians(j)),y+63*sin(radians(j))
            for j in range(-32,78):line(*arcpoint(j),*arcpoint(j+1),teal,3)
            for j in [-32,78]:line(x,y,*arcpoint(j),gray,1)
            line(*arcpoint(-32),*arcpoint(78),rust,2)
            for j in [-32,78]:point(*arcpoint(j))
            label(311,90,'Travel along the arc',teal)
            label(311,56,'Distance along the chord',rust)
        elif name in ('circles24','alias24'):
            for X,N in ([(72,3),(215,4),(358,5)] if name=='circles24' else [(115,5),(315,6)]):
                d.add(Circle(X,69,43,fillColor=None,strokeColor=gray,strokeWidth=.65))
                for j in range(N):
                    u=2*pi*j*(5 if name=='alias24' else 1)/N
                    arr(X,69,43*cos(u),43*sin(u),rust if name=='alias24' and N==5 else teal)
                label(X,4,str(N)+' samples',ink,11)
        elif name=='sign24':
            table([['Wave m',0,1,2,3,4],['Step k',0,4,3,2,1]],[105]+[65]*5)
        elif name=='lampwave24':
            line(28,23,404,23,gray,.75)
            def wave(j):return 29+3*j,23+43*(1+cos(j*pi/60))
            for j in range(120):line(*wave(j),*wave(j+1),teal,1.8)
            for j,t in enumerate(['0','1/4','1/2','3/4','1']):
                X,Y=wave(j*30)
                line(X,23,X,Y,gray,.65);point(X,Y,rust);label(X,5,t,ink,10)
                label(X,Y+10,str([4,2,0,2,4][j]),rust,11)
        elif name=='classes24':
            table([['Frequency', '−2','−1',0,1,2,3],['Remainder',3,4,0,1,2,3]],[112]+[53]*6)
        elif name=='models24':
            for k,X in enumerate([16,160,304]):
                label(X+55,7,['List','Strip','Wave'][k],ink,11)
                line(X,27,X+110,27,gray,.7)
                if k<2:
                    for j,v in enumerate([4,1,3,0,2]):
                        x=X+27*j;y=27+v*16
                        if k==1 and j:
                            if j==1:line(x-27,91,x-12,88,rust);line(x-12,88,x,y,rust)
                            else:line(x-27,27+[4,1,3,0,2][j-1]*16,x,y,teal)
                        point(x,y)
                else:
                    for j in range(110):line(X+j,59+32*cos(pi*j/55),X+j+1,59+32*cos(pi*(j+1)/55),teal,1.7)
        elif name=='chooser23':
            for j in range(4):
                x=24+37*j
                d.add(Circle(x,53,14,strokeColor=None,fillColor=ink))
                label(x,49,'3',cream)
            arr(155,53,27,0)
            label(210,46,'12',ink,20)
            for y,cap,k in [(78,'Divide by 2',teal),(28,'Divide by 4',rust)]:
                arr(233,53,46,y-53,k)
                label(324,y-4,cap,k,11)
                label(401,y-6,'6' if y==78 else '3',k,17)
            label(80,16,'Brightnesses',gray,10)
        elif name=='angles23':
            for i,(x,y) in enumerate([(43,47),(192,37),(337,64)]):
                if i==2:
                    arr(x,y,46,0);arr(x+46,y-7,-46,0,rust)
                else:
                    arr(x,y,46,0)
                    arr(x+46,y,46*(1-i),46*i,rust)
                    if i:line(x,y,x+46,y+46,gray,1.3)
                label([89,215,360][i],9,['Length 2','Length √2','Length 0'][i])
        elif name=='slots23':
            x,y=57,39
            for j,(a,b) in enumerate([(57,0),(0,57),(-57,0),(0,-57)]):
                arr(x,y,a,b,rust if j%2 else teal)
                x+=a;y+=b
            for i,t in enumerate(['1','i','−1','−i']):
                x=211+52*i
                d.add(Rect(x,46,48,42,fillColor=pale,strokeColor=None))
                label(x+24,62,t,ink,15)
            label(85,10,'Sum = 0',teal)
            label(312,10,'Length of list = 2',teal)
        elif name=='walks23':
            for j,n in enumerate([1,4,6,4,1]):
                x=47+84*j
                for i in range(n):
                    d.add(Circle(x,32+15*i,6.1,strokeColor=None,fillColor=teal if j==2 else rust))
                label(x,6,str(2*j-4),ink)
                label(x,32+15*n,str(n)+' walk'+('s' if n!=1 else ''),gray,10)
        elif name=='pairs23':
            for j in range(4):
                b,c=(1 if j<2 else -1),(1 if j%2==0 else -1)
                for col,a in enumerate([1,-1]):
                    x=11+216*col
                    y=77-j*24
                    for k,v in enumerate([a,b,c,a*c]):
                        X=x+46*k
                        d.add(Rect(X,y,45,22,strokeColor=None,fillColor=(teal if v==1 else rust) if k==3 else pale))
                        label(X+22,y+6,'+' if v==1 else '−',cream if k==3 else ink,13)
                        if not j:label(X+22,106,['First','Second','Third','1 × 3'][k],gray,10)
        elif name=='strip23':
            for j,n in enumerate([4,16]):
                x=13+j*215
                for k in range(n):
                    d.add(Rect(x+189*k/n,29,189/n,55,strokeColor=cream,strokeWidth=.9,fillColor=teal))
                label(x+94,7,str(n)+' pieces',ink,11)
                label(x+94,93,'Width 1/'+str(n)+' each',teal,11)
        elif name=='lamps23':
            d.add(Circle(119,79,55,fillColor=None,strokeColor=gray,strokeWidth=1.5))
            for j in range(5):
                x=119+55*cos(2*pi*j/5)
                y=79+55*sin(2*pi*j/5)
                d.add(Circle(x,y,15,fillColor=ink,strokeColor=None))
                label(x,y-4,str(j),cream)
            label(311,100,'Step 0',teal)
            label(311,67,'10',ink,25)
            label(311,43,'total brightness',gray,11)
        elif name in ('hands23','align23'):
            m=2 if name=='align23' else 0
            for j in range(5):
                x=112+65*j
                d.add(Rect(x-27,4,54,150,fillColor=pale if j==m else cream,strokeColor=None))
                label(x,163,'Lamp '+str(j),teal if j==m else ink,10)
                for k in range(5):
                    y=139-30*k
                    if j==0:label(40,y-4,'Step '+str(k),gray,10)
                    a=2*pi*k*(j-m)/5
                    d.add(Circle(x,y,12,fillColor=None,strokeColor=gray,strokeWidth=.45))
                    arr(x,y,11*cos(a),11*sin(a),rust if j==m else teal)
        elif name=='readings23':
            table([['Step k','Horizontal','Vertical'],[0,'10.000','0.000'],[1,'2.500','0.812'],[2,'2.500','−3.441'],[3,'2.500','3.441'],[4,'2.500','−0.812']],[110,160,160])
        elif name=='column23':
            for j in range(5):
                x=42+86*j
                label(x,98,'Lamp '+str(j),ink,11)
                if j:
                    for k in range(5):
                        a=2*pi*j*k/5
                        arr(x,57,26*cos(a),26*sin(a))
                else:
                    for k in range(5):arr(x-21,37+k*10,42,0,rust)
                label(x,6,'5' if not j else '0',rust if not j else teal)
        elif name=='turn23':
            table([['Step','Turn','a','b'],[1,'−2/5','−0.809017','−0.587785'],[2,'−4/5','0.309017','0.951057']],[80,86,132,132])
        elif name=='recover23':
            from cmath import exp
            measured=[10,2.5+.812j,2.5-3.441j,2.5+3.441j,2.5-.812j]
            rows=[['Lamp','Step 1','Step 2','Estimate']]
            for j in range(5):
                v=[(z*exp(-2j*pi*j*k/5)).real for k,z in enumerate(measured)]
                rows.append([j]+[format(w,'.6f').replace('-','−') for w in (v[1],v[2],sum(v)/5)])
            table(rows,[66,121,121,122])
        elif name=='error23':
            d.add(Circle(108,70,64,strokeColor=teal,fillColor=None,strokeWidth=1.4))
            d.add(Rect(76,38,64,64,strokeColor=rust,fillColor=pale))
            line(108,70,140,102,rust,1.6)
            line(108,70,172,70,teal,1.5)
            point(108,70)
            label(309,91,'Half side = 0.0005',rust)
            label(309,66,'Radius = 0.001',teal)
            label(309,40,'Errors enlarged for clarity',gray,10)
        elif name=='checks23':
            table([['Input','Step 0','Step 1','Step 2','Step 3','Step 4'],['1, 1, 1, 1, 1',5,0,0,0,0],['1, 0, 0, 0, 0',1,1,1,1,1]],[115]+[63]*5)
        elif name=='conjugate23':
            line(60,66,355,66,gray,.9)
            line(135,6,135,126,gray,.9)
            for j in [1,-1]:
                k=teal if j==1 else rust
                arr(135,66,113,47*j,k)
                label(298,62+47*j,'a + bi' if j==1 else 'a − bi',k)
            label(380,62,'Real',gray,10)
        elif name=='gram23':
            label(87,62,'U*U =',teal,16)
            for i in range(5):
                for j in range(5):
                    x=141+43*j
                    y=105-25*i
                    d.add(Rect(x,y,41,23,fillColor=teal if i==j else pale,strokeColor=None))
                    label(x+20,y+7,'5' if i==j else '0',cream if i==j else ink)
        elif name=='mean23':
            table([['Lamp',0,1,2,3,4],['Brightness',4,1,3,0,2],['Mean',2,2,2,2,2],['Deviation',2,'−1',1,'−2',0]],[120]+[62]*5)
        elif name=='grid23':
            table([['List','First','Second','Third'],['A',1,2,3],['B',4,2,0],['A + B',5,4,3],['A − B','−3',0,3]],[105,108,109,108])
        elif name=='alias23':
            for j,k in enumerate([1,6]):
                y=125-74*j
                label(26,y-4,'k = '+str(k),teal,10)
                line(62,y,412,y,gray,.6)
                prev=(62,y)
                for i in range(1,241):
                    cur=(62+350*i/240,y+27*sin(2*pi*i*k/240))
                    line(*prev,*cur,teal,1.6)
                    prev=cur
                for i in range(5):
                    x=62+70*i
                    line(x,y-29,x,y+29,gray,.4)
                    point(x,y+27*sin(2*pi*i/5),rust)
                    if j:label(x,5,str(i)+'/5',ink,10)
        elif name=='nine22':
            for x in range(-1,2):
                for y in range(-1,2):
                    n=x*x+y*y
                    X,Y=215+50*x,71+50*y
                    d.add(Circle(X,Y,[20,16,13][n],fillColor=[ink,teal,pale][n],strokeColor=None))
                    label(X,Y-4,['1','1/2','1/4'][n],ink if n==2 else cream,11)
        elif name=='outer22':
            table([['x','q','1','q'],['q','q²','q','q²'],['1','q','1','q'],['q','q²','q','q²']],[94,112,112,112])
        elif name=='exponents22':
            for i in range(-2,3):
                for j in range(-2,3):
                    X,Y=215+50*i,64+25*j
                    d.add(Rect(X-24,Y-12,48,23,fillColor=teal if not j else (gold if j==2 else pale),strokeColor=None))
                    label(X,Y-4,str(i*i+j*j),cream if not j else ink,11)
        elif name=='minor22':
            poly([(49,22),(113,22),(177,86),(113,86)])
            for X,Y,s in [(49,22,'0'),(113,22,'a'),(177,86,'a + b'),(113,86,'b')]:
                point(X,Y)
                label(X,Y+11 if Y>40 else Y-17,s,ink,11)
            mat(320,57,[['1','q'],['q²','q⁵']],54)
        elif name in ('shear22','contain22'):
            if name=='shear22':
                for X,s in [(105,0),(322,1)]:
                    for i in range(-2,3):
                        for j in range(-1,2):point(X+39*i,77+39*j,gray)
                    poly([(X+39*(i+s*j),77+39*j) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]])
                    for i in range(-1,2):
                        for j in range(-1,2):point(X+39*(i+s*j),77+39*j,teal)
                    label(X,7,'Slanted basis' if s else 'Ordinary basis')
            else:
                d.add(Rect(147,8,136,136,strokeColor=gray,fillColor=None))
                poly([(215+17*(i+j),76+17*j) for i,j in [(-2,-2),(2,-2),(2,2),(-2,2)]])
                for x in range(-4,5):
                    for y in range(-4,5):
                        on=abs(x-y)<=2 and abs(y)<=2
                        d.add(Circle(215+17*x,76+17*y,2.4 if on else 1.2,fillColor=teal if on else gray,strokeColor=None))
                label(68,73,'Bound 2',teal)
                label(360,73,'Bound 4',gray)
        elif name in ('line22','signbell22'):
            for x in range(-3,4):
                X=215+60*x
                label(X,8,str(x),gray,11)
                label(X,79,('−' if name=='signbell22' and x%2 else '')+['1','1/2','1/16','1/512'][abs(x)],rust if name=='signbell22' and x%2 else teal,11)
                d.add(Circle(X,45,[18,13,7,3][abs(x)],fillColor=rust if name=='signbell22' and x%2 else teal,strokeColor=None))
        elif name=='tail22':
            for j in range(21):
                x=25+j*19
                d.add(Rect(x-8,35,16,23,fillColor=teal if j in [0,9,20] else pale,strokeColor=None))
                if j in [0,9,20]:label(x,66,str(16+j),teal,11)
            label(215,9,'Dark squares mark the exponents we need',ink,11)
        elif name=='rings22':
            for X,n in zip([53,161,269,377],[1,2,4,5]):
                d.add(Circle(X,65,18*n**.5,fillColor=None,strokeColor=teal,strokeWidth=1))
                for i in range(-2,3):
                    for j in range(-2,3):
                        if i*i+j*j==n:point(X+i*18,65+j*18,rust)
                d.add(Circle(X,65,1.5,fillColor=gray,strokeColor=None))
                label(X,5,'n = '+str(n),ink,11)
        elif name=='twentyfive22':
            table([['First square','Second square','Choices','Dots'],[0,25,'1 x 2',2],[9,16,'2 x 2',4],[16,9,'2 x 2',4],[25,0,'2 x 1',2]],[110,130,105,85])
        elif name=='orbit22':
            d.add(Circle(107,70,41,strokeColor=gray,fillColor=None))
            for x,y in [(2,1),(-1,2),(-2,-1),(1,-2)]:
                line(107,70,107+18.34*x,70+18.34*y,teal,1)
                point(107+18.34*x,70+18.34*y)
            point(322,70,rust)
            label(107,6,'Four distinct points',teal)
            label(322,6,'One fixed point',rust)
        elif name=='weights22':
            table([['n','Count','Theta total','Zeta total'],[1,1,'1/2','1'],[2,1,'1/4','1/4'],[4,1,'1/16','1/16'],[5,2,'2/32','2/25']],[65,85,145,135])
        elif name=='bells22':
            line(15,32,415,32,gray,.6)
            for i in range(-4,5):
                x=215+46*i
                line(x,30,x,34,gray,1)
                label(x,16,str(i),gray,9)
            for q,k,X,t in [(.9,ink,67,'q = 9/10'),(.5,teal,215,'q = 1/2'),(1/16,rust,363,'q = 1/16')]:
                prev=(15,32+100*q**((200/46)**2))
                for i in range(-199,201):
                    cur=(215+i,32+100*q**((i/46)**2))
                    line(*prev,*cur,k,1.7)
                    prev=cur
                label(X,145,t,k,11)
        elif name in ('powers21','layers21','diag21','divisors21','corner21','box21'):
            cols={'powers21':4,'layers21':3,'diag21':5,'divisors21':6,'corner21':10,'box21':4}[name]
            rows=2 if name=='layers21' else cols
            w={'powers21':68,'layers21':45,'diag21':52,'divisors21':41,'corner21':16,'box21':49}[name]
            h=15 if name=='corner21' else 21
            for layer in range(2 if name=='layers21' else 1):
                x0=(108+layer*214 if name=='layers21' else 215)-(cols+1)*w/2
                for i in range(-1,rows):
                    for j in range(-1,cols):
                        X,Y=x0+(j+1)*w,3+(rows-1-i)*h
                        head=min(i,j)<0
                        fill=teal if head else pale
                        if name in ('powers21','layers21'):
                            v='x' if i==j==-1 else 2**max(0,j)*3**max(0,i)*5**(layer if not head else 0)
                            if v in (12,60) and not head:fill=gold
                        elif name=='diag21':
                            v='+' if i==j==-1 else max(i,j) if head else i+j
                            if not head and v==3:fill=gold
                        elif name=='box21':
                            v='j / i' if i==j==-1 else max(i,j) if head else 2**j*3**i
                            if not head:fill=[gold,gold,mint,pale][max(i,j)]
                        else:
                            v='x' if i==j==-1 else (i+1 if j<0 else j+1) if head else (i+1)*(j+1)
                            if name=='divisors21' and v==6 and not head:fill=gold
                            if name=='corner21' and not head:
                                fill=gold if max(i,j)<3 else mint if v<=10 else pale
                                v=''
                        d.add(Rect(X,Y,w-1,h-1,fillColor=fill,strokeColor=None))
                        label(X+w/2,Y+(h-9)/2,str(v),cream if head else ink,9 if h==15 else 11)
                if name=='layers21':label(x0+w*2,height-13,['Without 5','With 5'][layer],teal)
            if name=='corner21':
                for y,k,t in [(118,gold,'3 by 3'),(85,mint,'Also kept'),(52,pale,'Omitted')]:
                    d.add(Rect(329,y-4,12,12,fillColor=k,strokeColor=None))
                    label(382,y-2,t,ink,10)
        elif name=='list21':
            table([['Power of 2',1,2,4,8,16],['Weight',1,'1/4','1/16','1/64','1/256']],[110]+[64]*5)
        elif name=='holes21':
            for n in range(1,21):
                x=6+42*((n-1)%10)
                y=43 if n<=10 else 10
                k=teal if n in (1,2,3,4,6,8,9,12,16,18) else pale
                d.add(Rect(x,y,39,29,fillColor=k,strokeColor=None))
                label(x+20,y+10,str(n),cream if k==teal else gray,12)
        elif name=='gap21':
            line(22,30,408,30,gray,1)
            for x,s,k in [(62,'Partial sum',ink),(235,'Prime product',teal),(375,'Full sum',rust)]:
                point(x,30,k)
                label(x,8,s,k,11)
            for x,y in [(62,79),(235,54)]:
                line(x,y,375,y,teal if y==79 else rust,1.4)
                for a in (x,375):line(a,y-4,a,y+4,gray,1)
            label(218,86,'Ordinary tail',teal,11)
            label(305,61,'Missing weight',rust,11)
        elif name=='product21':
            table([['Prime','New factor','Product to five decimal places'],[2,'4/3','1.33333'],[3,'9/8','1.50000'],[5,'25/24','1.56250'],[7,'49/48','1.59505'],[11,'121/120','1.60834']],[74,116,240])
        elif name=='loss21':
            v=1
            for i,p in enumerate([3,5,7]):
                y=74-i*32
                label(58,y+5,'Keep '+str(p-1)+'/'+str(p),ink,11)
                d.add(Rect(115,y,300,19,fillColor=pale,strokeColor=None))
                d.add(Rect(115,y,300*v,19,fillColor=gold,strokeColor=None))
                v*=(p-1)/p
                d.add(Rect(115,y,300*v,19,fillColor=teal,strokeColor=None))
        elif name=='local21':
            table([['Exponent k',0,1,2,3,4],['Prime 2',1,1,1,1,1],['Prime 3',1,0,1,0,1],['Prime 5',1,2,3,4,5]],[110]+[64]*5)
        elif name=='quotient21':
            table([['Prime','Gaussian','Ordinary','Ratio'],['2','1 / (1 - r)','1 / (1 - r)','1'],['3 mod 4','1 / (1 - r²)','1 / (1 - r)','1 / (1 + r)'],['1 mod 4','1 / (1 - r)²','1 / (1 - r)','1 / (1 - r)']],[95,115,110,110])
        elif name=='missing20':
            for x in (70,215):
                d.add(Circle(x,68,43,strokeColor=gray,fillColor=None,strokeWidth=.5))
                for j in range(int(x==215),5):arr(x,68,43*cos(2*pi*j/5),43*sin(2*pi*j/5),teal if j else rust)
            arr(378,68,-43,0,rust)
            for x,s in zip([70,215,357],['Start','Erase one','Sum']):label(x,4,s)
        elif name=='rotmatrix20':
            for x,s,M in [(105,'R',[['a','-b'],['b','a']]),(325,'R - I',[['a - 1','-b'],['b','a - 1']])]:
                mat(x,31,M,52)
                label(x,72,s,teal)
        elif name=='chord20':
            for x,L in [(71,50),(264,100)]:
                X,Y=x+.6*L,27+.8*L
                arr(x,27,L,0)
                arr(x,27,.6*L,.8*L)
                line(X,Y,x+L,27,rust,2.7)
                label(x+.8*L+15,27+.4*L,'d' if L==50 else '2d',rust)
                label(x+.5*L,6,'Length '+str(L//50))
        elif name=='partial20':
            for n in range(9):
                x=39+44*n
                y=29+49*(n%2)
                if n:line(x-44,107-y,x,y,gray,1)
                point(x,y,teal if n%2 else rust)
                label(x,6,str(n),ink,10)
            for y,v in [(29,'0'),(78,'1')]:label(12,y-4,v,teal)
        elif name=='lists20':
            table([['n',1,2,3,4,5,6],['First',1,'1/2','1/3','1/4','1/5','1/6'],['Second',1,'1/4','1/9','1/16','1/25','1/36']],[82]+[58]*6)
        elif name=='gap20':
            x=15
            for j,w in enumerate([200,100,50,25,25]):
                d.add(Rect(x,26,w,31,strokeColor=cream,fillColor=[teal,ink,teal,ink,gold][j]))
                if j<3:label(x+w/2,37,['1/2','1/4','1/8'][j],cream)
                x+=w
            label(374,6,'Gap = 1/16',rust)
        elif name=='ceiling20':
            d.add(Rect(100,75,316,31,fillColor=pale,strokeColor=None))
            for y,s in [(75,'A - 1/100'),(106,'A')]:
                line(100,y,416,y,teal,1)
                label(51,y-4,s,teal)
            for j in range(9):
                x=119+j*35
                point(x,106-96*.62**j,rust)
            label(295,32,'Every later total stays in the band',ink,11)
        elif name=='blocks20':
            table([['Indices','Count','Each exceeds','Total exceeds'],['2 to 3',2,'1/4','1/2'],['4 to 7',4,'1/8','1/2'],['8 to 15',8,'1/16','1/2']],[100,72,129,129])
        elif name=='light20':
            table([['Indices','Count','Each at most','Total at most'],['1',1,1,1],['2 to 3',2,'1/4','1/2'],['4 to 7',4,'1/16','1/4'],['8 to 15',8,'1/64','1/8']],[100,72,129,129])
        elif name=='ratio20':
            table([['Exponent s','1','5/4','3/2','2'],['Ratio',1,'1 / fourth root of 2','1 / root 2','1/2']],[105,40,138,88,59])
        elif name in ('border20','extremes20'):
            k=1 if name=='border20' else 3
            step=54/k
            for j in range(-k,k+1):
                line(161,65+j*step,269,65+j*step,pale,1)
                line(215+j*step,11,215+j*step,119,pale,1)
            d.add(Rect(161,11,108,108,strokeColor=teal,fillColor=None,strokeWidth=.8))
            for i in range(-k,k+1):
                for j in range(-k,k+1):
                    if max(abs(i),abs(j))==k:point(215+i*step,65+j*step,rust if abs(i*j)==k*k else teal)
            label(331,115,'n = '+str(2*k*k),rust)
            label(331,61,'n = '+str(k*k),teal)
            label(215,61,'Origin',gray,10)
        elif name=='count20':
            table([['n']+list(range(1,11)),['Dots',4,4,0,4,8,0,0,4,4,8],['c(n)',1,1,0,1,2,0,0,1,1,2]],[70]+[36]*10)
        elif name=='nesting20':
            d.add(Rect(147,4,136,136,strokeColor=gray,fillColor=None))
            d.add(Circle(215,72,44*2**.5,strokeColor=rust,strokeWidth=1.7,fillColor=None))
            d.add(Rect(171,28,88,88,strokeColor=teal,fillColor=pale))
            line(215,72,259,116,rust,1.6)
            line(215,72,259,72,teal,1.7)
            label(238,56,'k',teal)
            label(73,68,'Inner square',teal)
            label(359,68,'Larger square',gray)
    elif name.endswith('19'):
        def hand(x,y,r,t,k=teal):
            u,v=cos(2*pi*t),sin(2*pi*t)
            X,Y=x+r*u,y+r*v
            h=min(6,r*.33)
            line(x,y,X,Y,k,2)
            for sign in (-1,1):line(X,Y,X-h*u+sign*h*.55*v,Y-h*v-sign*h*.55*u,k,1.7)
            return X,Y
        def ring(x,y,r):
            d.add(Circle(x,y,r,fillColor=None,strokeColor=gray,strokeWidth=.7))
        if name=='clocks19':
            for i in range(5):
                x=43+86*i
                ring(x,53,28)
                hand(x,53,24,(i+1)/4,rust if i==4 else teal)
                label(x,5,str(i))
        if name=='units19':
            for j in range(4):
                x=54+107*j
                ring(x,56,30)
                hand(x,56,27,j/4)
                label(x,5,['1','i','-1','-i'][j])
        if name in ('height19','alias19'):
            for j in range(1+(name=='alias19')):
                y=height-39-81*j
                k=(1+4*j)/4
                line(42,y,406,y,gray,.6)
                label(21,y-3,['1/4','5/4'][j],rust,11)
                prev=(48,y)
                for h in range(1,241):
                    cur=(48+h*1.46,y+27*sin(2*pi*k*h/60))
                    line(*prev,*cur,teal,1.6)
                    prev=cur
                for i in range(5):
                    x=48+87.6*i
                    line(x,y-29,x,y+29,gray,.4)
                    point(x,y+27*sin(2*pi*k*i),rust)
                    if j==int(name=='alias19'):label(x,4,str(i),ink,10)
        if name=='even19':
            for j,t in enumerate(['Position','Rate 1/4','Rate 3/4']):
                y=height-27*(j+1)
                d.add(Rect(6,y,418,26,fillColor=teal if not j else pale,strokeColor=None))
                label(61,y+9,t,cream if not j else ink,11)
                for i in range(4):label(152+76*i,y+9,str(2*i) if j==0 else ['1','-1'][i%2],cream if not j else teal)
        if name=='grid19':
            for m in range(4):
                x=112+m*90
                label(x-72,108,'m = '+str(m),ink,11)
                line(x,16,x-72,88,gray,.7)
                for n in range(3):
                    X,Y=x-n*36,16+n*36
                    point(X,Y)
                    hand(X,Y,22,m/2,teal if m%2==0 else rust)
        if name=='sums19':
            for j in range(4):hand(26+j*42,61,42,0)
            x,y=298,32
            for j in range(4):x,y=hand(x,y,60,j/4,rust)
            label(110,6,'Sum = 4')
            label(328,6,'Sum = 0')
        if name=='pentagon19':
            ring(101,67,49)
            x,y=274,24
            for j in range(5):
                hand(101,67,49,j/5)
                x,y=hand(x,y,57,j/5,rust)
            point(x,y)
        if name=='roots19':
            for x,m in [(103,1),(322,2)]:
                ring(x,72,46)
                for i in range(6):
                    a=i*pi/3
                    point(x+46*cos(a),72+46*sin(a),teal if i%m==0 else gray)
                    if not i%m:hand(x,72,42,i/6,rust)
                label(x,4,'Step = '+str(m)+'/6')
        if name=='cycles19':
            for j,m in enumerate([2,3,6]):
                y=height-23-j*44
                label(40,y-4,str(m)+'/6',ink)
                for i in range(6):
                    x=105+57*i
                    ring(x,y,17)
                    hand(x,y,14,i*m/6,rust if j==2 else teal)
        if name=='filter19':
            for h,cap in enumerate(['Remainder','Keep zero']):
                x=34+219*h
                for i,j in [(i,j) for i in range(10) for j in range(6)]:
                    r=(i+2*j)%5
                    X,Y=x+i*16,28+j*17
                    if h:point(X,Y,teal if not r else pale)
                    else:label(X,Y-4,str(r),rust if not r else gray,11)
                label(x+72,3,cap)
        if name=='half19':
            line(85,16,345,16,gray,.8)
            for j in range(5):
                hand(215,16,75,j/10,teal if j else rust)
                label(215+97*cos(pi*j/5),(27 if j==0 else 12)+97*sin(pi*j/5),str(j)+'/10',ink,11)
    elif name=='walk18':
        for i in range(11):
            for j in range(2):
                x,y=35+36*i,36+36*j
                point(x,y,ink if (i+2*j)%5==0 else pale)
        for x,X,Y in [(35,215,36),(215,395,36),(395,323,72)]:
            line(x,36,X,Y,rust if Y>36 else teal,2.8)
            point(X,Y)
        for x,s in [(35,'(0, 0)'),(215,'(5, 0)'),(395,'(10, 0)')]:label(x,12,s)
        label(323,88,'(8, 1)',rust)
        for x in (125,305):label(x,46,'a',teal)
        label(373,65,'b',rust)
    elif name=='levels18':
        for m in range(3):
            cx=124+100*m
            line(cx+80,17,cx-80,97,teal,1.6)
            for j in range(-2,3):point(cx-40*j,57+20*j,ink)
            label(cx-80,111,'m = '+str(m),teal)
        line(124,57,224,57,rust,3)
        line(124,57,84,77,rust,3)
        label(174,65,'a',rust)
        label(108,78,'b',rust)
        label(124,37,'(0, 0)')
    elif name=='cells18':
        for x,dx,dy,ex,ey,title in [(94,160,0,-64,32,'Original cell'),(340,6.4,12.8,0,32,'Dual cell')]:
            y=29
            poly([(x,y),(x+dx,y+dy),(x+dx+ex,y+dy+ey),(x+ex,y+ey)])
            label(x+dx/2+ex/2,91,title,teal)
            label(x+dx/2+ex/2,7,'Area 5' if dx>10 else 'Area 1/5')
    elif name=='stretch18':
        for x,dx,title in [(70,30,'Start'),(215,90,'Stretch'),(360,10,'Dual')]:
            label(x,113,title,teal)
            for j in range(4):line(x-54,9+30*j,x+54,9+30*j,gray,.6)
            for i in range(-6,6):
                t=x+(i+.5)*dx
                if abs(t-x)<=54:line(t,9,t,99,gray,.6)
            poly([(x-dx/2,39),(x+dx/2,39),(x+dx/2,69),(x-dx/2,69)])
    elif name=='pairing18':
        for y,M,T in [(97,[['1/5',0],['2/5',1]],[[1,0],[0,1]]),(29,[[5,-2],[0,1]],[[25,-10],[-10,5]])]:
            label(29,y-4,"B'D" if y>50 else "B'B",teal)
            mat(113,y,[[5,0],[-2,1]],35)
            mat(219,y,M,35)
            label(282,y-4,'=')
            mat(359,y,T,39)
    elif name in ('fifths18','correction18','equalread18'):
        rows={'fifths18':[['x','-2','-1','0','1','2','3'],['m','0','1/5','2/5','3/5','4/5','1'],['Allowed','yes','no','no','no','no','yes']],
              'correction18':[['Arrow','On a','On b'],['(1/5, 0)','1','-2/5'],['(1/5, 2/5)','1','0']],
              'equalread18':[['Arrow','On a','On b'],['t','r','s'],['ru + sv','r','s'],['Difference','0','0']]}[name]
        for j,row in enumerate(rows):
            y=height-27*(j+1)
            d.add(Rect(5,y,420,26,fillColor=teal if not j else pale,strokeColor=None))
            for i,v in enumerate(row):label(5+420*(i+.5)/len(row),y+9,v,cream if not j else ink,11)
    elif name=='decimalplaces':
        for i in range(1,25):
            x=15+17*(i-1)
            hot=i in (1,2,6,24)
            d.add(Rect(x-8,23,16,25,fillColor=gold if hot else pale,strokeColor=None))
            label(x,31,str(int(hot)),ink,12)
            if hot or i in (10,15,20):label(x,8,str(i),teal,10)
        label(215,61,'Place after the decimal point',gray,11)
    if name=='onefactor':
        for i in range(4):
            x=54+107*i
            for j in range(3):
                u=x+23*(j-1)
                d.add(Rect(u-11,29,21,26,fillColor=gold if j<i else pale,strokeColor=None))
                label(u,38,'y' if j<i else 'x')
            if i<3:
                line(x+37,42,x+68,42);line(x+62,47,x+68,42);line(x+62,37,x+68,42)
            label(x,9,['Start','One change','Two changes','Three changes'][i],gray,10)
    if name=='exceptioncuts':
        for i in range(4):
            x=62+102*i
            d.add(Circle(x,48,18,fillColor=pale if i!=2 else gold,strokeColor=None))
            label(x,43,'0' if i!=2 else '≠ 0',ink,13)
            label(x,12,'Cut '+str(i+1),gray,11)
        label(215,80,'One possible set of readings for a cubic',teal,12)
    tables.update({
        'testtenths':[['Input','3/10','7/10','8/10'],['Reading','−82/100','−2/100','28/100']],
        'clearsquare':[['×','q','p'],['q','q²','qp'],['p','pq','p²']],
        'amplify':[['Term','Weight size','Slots','Allowance'],['5x³','5','3','15'],['−4x²','4','2','8'],['7','7','0','0']],
        'papercuts':[['n','Visible part','Denominator','Next place'],['1','0.1','10','2'],['2','0.11','100','6'],['3','0.110001','1,000,000','24']]})

    if name=='twozeros':
        line(58,39,372,39,teal,2)
        for x,t,f in [(58,'(0, 1/2)','F = 0'),(215,'(1/2, 1/2)','F = −3/8'),(372,'(1, 1/2)','F = 0')]:
            point(x,39,rust if x==215 else teal)
            label(x,54,t,ink,12);label(x,14,f,rust if x==215 else teal,12)
    if name=='twoboxes':
        for i,t in enumerate(['L + 1','L','1']):
            x=80+135*i
            d.add(Rect(x-46,13,92,46,fillColor=gold if i==2 else pale,strokeColor=None))
            label(x,30,t,ink,18)
        label(148,30,'−',teal,20);label(283,30,'=',teal,20)
    if name=='linezeros':
        for x in [47,151]:
            line(x,18,x,122,gray,1);line(47,x-29,151,x-29,gray,1)
        line(47,18,151,122)
        for v in (13,39,65,91):point(47+v,18+v,rust)
        label(41,6,'0');label(151,6,'1');label(36,118,'1')
        label(292,86,'Every point (r, r)',teal,15)
        label(292,59,'y − x = r − r = 0',ink,15)
        label(292,31,'Four sample values of r',gray,11)
    if name=='onlyzero':
        d.add(Rect(98,23,234,33,fillColor=pale,strokeColor=None))
        line(23,39,407,39,gray,1)
        for x,t in [(98,'−1 / q'),(215,'0'),(332,'1 / q')]:
            d.add(Circle(x,39,5,fillColor=teal if x==215 else cream,strokeWidth=2,strokeColor=teal))
            label(x,6,t,ink,12)
            if x!=215:label(x+(21 if x==98 else 17),12,'d',ink,9)
        label(215,65,'Allowed magnitude is smaller than one grid step',teal,11)
    if name=='mixedwalk':
        for i,t in enumerate(['AAB','aAB','aaB','aab']):
            x=51+i*110
            for j,ch in enumerate(t):
                u=x+(j-1)*23
                d.add(Rect(u-10,27,20,27,fillColor=gold if j==i-1 else pale,strokeColor=None))
                label(u,35,ch,ink,13)
            label(x,8,['Start','Change A','Change A','Change B'][i],gray,10)
            if i<3:
                line(x+37,41,x+72,41);line(x+66,45,x+72,41);line(x+66,37,x+72,41)
    tables.update({
        'dealdigits':[['Place','1','2','6','24','120','720'],['A','1','0','1','0','1','0'],['B','0','1','0','1','0','1']],
        'turncuts':[['Turn','a','b','Step'],['1','0.1','0','Right'],['2','0.1','0.01','Up'],['3','0.100001','0.01','Right'],['4','0.100001','0.01 + 1/10²⁴','Up']],
        'mixedslots':[['Slot 1','Slot 2','Slot 3','Product'],['x','x','y','x²y'],['1','x','y','xy'],['1','1','y','y']],
        'fourslots':[['Product','www','wwu','wuu','uuu'],['u = w = x','x³','x³','x³','x³']],
        'dropdegree':[['Term','x³y','x²y','xy²','y³'],['Apply rule','3x²y','2xy','y²','0']],
        'diffweights':[['Term','1','x','y','x²','xy','y²'],['Weight','−2','0','0','1','−2','1']]})

    tables.update({
        'sixreadings':[['1','x','y','x²','xy','y²']]+[[1,x,y,x*x,x*y,y*y] for x,y in [(-2,4),(-1,1),(0,0),(1,1),(2,4),(3,8)]],
        'evalkey':[['In the table','In the problem'],['One row','One point'],['One column','One monomial'],['Weights w','Polynomial P'],['Product Mw','Readings of P']],
        'lastcolumn':[['Row','1','2','3','4','5','6'],['x² − y','0','0','0','0','0','s² − t']],
        'fallingtable':[['1','z','z(z − 1)','3 factors','4 factors'],[1,0,0,0,0],[1,1,0,0,0],[1,2,2,0,0],[1,3,6,6,0],[1,4,12,24,24]],
        'residuefive':[['Input','−2','−1','0','1','2'],['Mod 2','0','1','0','1','0'],['Mod 3','1','2','0','1','2']],
        'localread':[['Move','Linear part','Remainder'],['Right by h','1728h','288h²'],['Up by k','−288k','0']],
    })
    if name=='curveandline':
        line(38,18,337,18,gray,1);line(157,10,157,144,gray,1)
        def oncurve(t):return 157+50*t,18+12*t*t
        for j in range(-48,64):line(*oncurve(j/20),*oncurve((j+1)/20),teal,2)
        for j in range(-2,3):point(*oncurve(j))
        line(307,9,307,145,rust,1.8);point(307,114,rust)
        label(366,110,'(3, 8)',rust,12);label(353,42,'s = 3',rust,12)
        label(94,111,'t = s²',teal,13)
    if name=='sixthdot':
        line(30,20,358,20,gray,1);line(158,10,158,148,gray,1)
        for x in range(-2,4):
            u=158+54*x
            label(u,2,str(x),gray,10)
            if x<3:point(u,20+13*x*x,teal)
        for y in [1,4,8,9]:
            label(141,17+13*y,str(y),gray,9)
        for y in (8,9):
            point(320,20+13*y,rust);label(370,16+13*y,'(3, '+str(y)+')',rust,11)
    if name=='rankfreedom':
        for i in range(2):
            y=52-i*33
            label(55,y,'Rank '+str(5-i))
            for j in range(6):
                x=119+52*j
                d.add(Rect(x-24,y-7,47,23,fillColor=gold if j>=5-i else pale,strokeColor=None))
                label(x,y,'Free' if j>=5-i else 'Fixed',ink,10)
    if name=='fiveroots':
        line(36,29,394,29,gray,1)
        for j in range(-2,3):
            point(215+76*j,29,rust);label(215+76*j,9,str(j))
        label(215,45,'Five zeros of the substituted polynomial',teal,11)
    if name=='tangentgap':
        def chart(h,d):return (92+170*h,31+20*d)
        for j in range(-15,65):
            a=j/50;b=(j+1)/50
            line(*chart(a,a*a),*chart(b,b*b),teal,2)
        line(41,31,315,31,gray,1.4)
        point(92,31);label(92,10,'Start',gray,10)
        line(262,31,262,51,rust,2);point(262,51,teal)
        label(305,39,'Gap h²',rust,11);label(332,68,'Curve',teal,11)
        label(255,11,'Tangent',gray,10)
        label(215,88,'Vertical change after subtracting 6h',ink,12)
    if name=='jacrows':
        mat(102,48,[[1,0],['−6',1]],37);mat(201,48,[['h'],['k']],37)
        label(262,44,'=',teal,16);mat(338,48,[['h'],['k − 6h']],72)
        for x,t in [(102,'Jacobian'),(201,'Move'),(338,'Linear response')]:label(x,5,t,teal,11)
    if name=='areashear':
        poly([(62,74),(119,74),(119,131),(62,131)])
        poly([(293,74),(350,17),(350,74),(293,131)])
        line(293,74,350,74,gray,1)
        for x in [62,119,293,350]:
            point(x,74,rust)
        label(90,46,'Square',teal,11);label(215,97,'Area factor 1',ink,12)
    if name=='twolines':
        for y,t in [(80,'v = 0'),(31,'v = −1')]:
            line(30,y,348,y,teal,1.4);label(380,y-4,t,teal,11)
        for i in range(6):
            x=50+i*55
            point(x,80 if i<5 else 31,rust);label(x,8,str(i-2),gray,10)

    if name in ['pencilline','tiltedfit']:
        def xy(x,y):return (150+47*x,31+11*y)
        line(32,31,345,31,gray,1);line(150,5,150,145,gray,1)
        for j in range(-47,63):line(*xy(j/20,(j/20)**2),*xy((j+1)/20,((j+1)/20)**2),teal,2)
        if name=='pencilline':
            line(*xy(3,-1),*xy(3,10),rust);label(344,68,'x = 3',rust)
        else:
            line(*xy(-2,-2),*xy(4,10),rust);label(204,133,'y = 2x + 2',rust)
        for x in range(-2,3):point(*xy(x,x*x))
        point(*xy(3,8),rust);label(371,105,'(3, 8)',rust);label(70,108,'y = x²',teal)
    if name=='widekernel':
        line(41,109,389,13,teal,1.7)
        for i,t in enumerate(['(−100, 101)','(0, 0)','(100, −101)']):
            x=79+136*i;y=61-(x-215)*96/348
            point(x,y,rust);label(x,y+18 if i else y-24,t,ink,11)
    if name=='labelgrid':
        mat(103,71,[[1,1,1,0,0],[0,0,1,1,1]],28)
        label(103,19,'Two counters',teal,11)
        for i in range(4):
            label(264+27*i,10,str(i),gray,10);label(241,25+25*i,str(i),gray,10)
            for j in range(4):
                x=264+27*i;y=29+25*j
                d.add(Rect(x-11,y-10,22,20,fillColor=gold if i==j==1 else pale,strokeColor=None))
                if abs(i-j)==3:label(x,y-4,'×',rust)
                else:point(x,y,teal)
        label(305,123,'Pairs of counts',teal,11)
    if name in ['rowspan','fivegap']:
        vals=range(-4,15) if name=='rowspan' else range(-5,6)
        step=350/(len(vals)-1)
        pos=lambda t:40+step*(t-vals[0])
        if name=='fivegap':d.add(Rect(pos(-2)-10,22,4*step+20,28,fillColor=pale,strokeColor=None))
        line(35,36,395,36,gray,1)
        for t in vals:
            x=pos(t);line(x,31,x,41,gray,1)
            if name=='rowspan' or t%5==0:point(x,36,teal if name=='rowspan' or t==0 else rust)
            if name=='fivegap' or t in [-4,0,4,8,12,14]:label(x,8,str(t),ink,10)
        label(215,61,'19 integer positions' if name=='rowspan' else 'Allowed range from −2 through 2',teal,12)
    tables.update({
        'sameanswer':[['Weights','Reading'],['1     0     0     1','2 + 5 = 7'],['0     1     1     0','3 + 4 = 7'],['1   −1   −1     1','7 − 7 = 0']],
        'extrachoices':[['Rows','Columns','Test','B that works'],['2','3','B > 100','101'],['2','6','B⁴ > 100','4']],
        'sixwidths':[['Point','(−2, 4)','(−1, 1)','(0, 0)','(1, 1)','(2, 4)','(3, 8)'],['Sum','155','10','1','10','155','912']],
        'searchcount':[['What we vary','Choices','Cases'],['All ten weights','3¹⁰','59,049'],['Four free weights','3⁴','81']],
        'powercollect':[['Power','0','1','2','3','4','5','6'],['First','1','x','y','xy','y²','xy²','y³'],['Second','','','x²','x³','x²y','','']],
        'threepairs':[['Group','Difference','Factored'],['Power 2','x² − y','1 × (x² − y)'],['Power 3','x³ − xy','x(x² − y)'],['Power 4','x²y − y²','y(x² − y)']],
        'clearrow':[['Term','1','x','y','x²','xy','y²'],['Value','1','1/2','1/3','1/4','1/6','1/9'],['× 36','36','18','12','9','6','4']]})

    def latticeplot(cx,cy,scale,P,Q,rx,ry):
        for x in range(-rx,rx+1):
            for y in range(-ry,ry+1):
                if ((x+2*y)%5==0 if P else x%5==0):
                    point(cx+x*scale,cy+y*scale,gray)
        poly([(cx+scale*x,cy+scale*y) for x,y in Q])
        for x,y in Q:point(cx+x*scale,cy+y*scale,rust)
    flatcell=[(0,0),(5,0),(3,1),(-2,1)]
    squarecell=[(0,0),(2,-1),(3,1),(1,2)]
    if name=='allowedpairs':
        for x in range(-5,6):
            for y in range(-5,6):
                u=215+15*x;v=91+15*y
                hot=(x+2*y)%5==0
                d.add(Circle(u,v,3.2 if hot else 1.45,fillColor=teal if hot else color('#B9C8C6'),strokeColor=None))
        for x in [-5,0,5]:label(215+15*x,0,str(x),gray,10)
        for y in [-5,0,5]:label(124,87+15*y,str(y),gray,10)
        point(215,91,rust);label(361,88,'Origin in red',rust,11)
    if name=='reachpair':
        for i in range(6):
            for j in range(3):point(86+i*50,23+j*50,gray if (i+2*j)%5==0 else pale)
        for x,y,u,v in [(86,23,336,23),(336,23,236,73),(236,73,136,123)]:
            line(x,y,u,v,teal,2)
            from math import atan2
            theta=atan2(v-y,u-x)
            for angle in [theta-.45,theta+.45]:line(u,v,u-10*cos(angle),v-10*sin(angle))
        for x,y,t in [(86,5,'(0, 0)'),(336,5,'(5, 0)'),(267,80,'(3, 1)'),(136,135,'(1, 2)')]:label(x,y,t)
        label(211,6,'a',rust);label(272,37,'b',rust);label(172,87,'b',rust)
    if name=='realandinteger':
        for j,cx in enumerate([63,281]):
            pts=[(cx+21*x,47+21*y) for x,y in flatcell]
            if not j:poly(pts)
            else:
                for k in range(4):line(*pts[k],*pts[(k+1)%4],gray,1)
                for p in pts:point(*p,rust)
            label(cx+32,14,['Real coefficients','Integer coefficients'][j],teal)
    if name=='cellneighbors':
        for j in range(-2,3):
            for i in range(-1,2):
                pts=[(189+16*(x+5*i-2*j),66+16*(y+j)) for x,y in flatcell]
                for k in range(4):line(*pts[k],*pts[(k+1)%4],gray,.8)
                for p in pts:point(*p,gray)
        poly([(189+x*16,66+y*16) for x,y in flatcell])
        for x,y in flatcell:point(189+x*16,66+y*16,rust)
        label(211,5,'One tile for each integer address',teal,11)
    if name=='fiveresidues':
        for j in range(5):
            for i in range(5):
                r=(i+2*j)%5
                d.add(Rect(111+42*i,19+20*j,40,18,fillColor=[ink,pale,gold,mint,color('#EDCABF')][r],strokeColor=None))
                label(131+42*i,24+20*j,str(r),cream if not r else ink,10)
            label(91,24+20*j,'y = '+str(j),gray,10);label(131+42*j,4,'x = '+str(j),gray,10)
    if name=='equaltiles':
        latticeplot(85,75,18,True,flatcell,4,3)
        latticeplot(298,75,18,True,squarecell,5,3)
        label(110,3,'Basis a, b',teal);label(325,3,'Basis u, v',teal)
    if name=='shortestfour':
        d.add(Circle(215,83,30*5**.5,fillColor=None,strokeColor=teal,strokeWidth=1.4))
        d.add(Rect(185,53,60,60,fillColor=pale,strokeColor=gray))
        for x,y in [(2,-1),(-2,1),(1,2),(-1,-2)]:
            line(215,83,215+x*30,83+y*30,teal,1);point(215+x*30,83+y*30,rust)
        point(215,83);label(344,101,'Radius √5',teal);label(85,69,'Box of height 1',gray,11)
    if name=='foldarea':
        def block(x,y,w,h,col):
            d.add(Rect(x,y,w,h,fillColor=col,strokeColor=ink,strokeWidth=1))
        block(41,41,105,35,mint);block(41,76,105,35,gold)
        block(218,41,105,35,mint);block(323,41,70,35,gold);block(288,41,35,35,rust)
        label(94,89,'Upper strip',ink,11);label(94,54,'Lower strip',ink,11)
        label(306,94,'Overlap',rust);line(306,90,306,76,rust,1)
        for x,t in [(218,'0'),(288,'2'),(323,'3'),(393,'5')]:label(x,23,t,gray,10)
        label(92,9,'Area 6',teal,11);label(305,5,'Cell area 5',teal,11)
    if name=='differencebox':
        d.add(Rect(166,21,110,110,fillColor=pale,strokeColor=teal))
        line(199,32,243,32,rust);line(243,32,243,120,rust)
        line(199,32,243,120);point(199,32);point(243,120)
        label(221,21,'x',rust);label(256,73,'y',rust);label(219,4,'5/2')
    if name=='differentneighbors':
        latticeplot(90,76,18,True,squarecell,4,3)
        latticeplot(282,76,18,False,[(0,0),(5,0),(5,1),(0,1)],5,3)
        label(98,2,'Shortest length √5',teal,11);label(315,2,'Shortest length 1',teal,11)
    tables.update({
        'celladdress':[['Address','Integer moves','Remainder'],['2.3','2','0.3'],['−0.4','−1','0.6']],
        'liftbasis':[['Arrow','On paper','In the plane','Squared length'],['u','(2, −1)','(2, −1, 0)','5 to 5'],['v','(1, 2)','(1, 2, 1)','5 to 6']]})

    if name=='tipoutside':
        d.add(Rect(137,59,144,96,fillColor=pale,strokeColor=teal))
        for x,y,k in [(161,131,teal),(137,59,rust)]:
            point(x,y,k);line(x,y,x+96,y-48,k,2)
            line(x+96,y-48,x+84,y-48,k);line(x+96,y-48,x+89,y-38,k)
        label(177,138,'v',teal);label(266,72,'u',teal)
        label(104,54,'(0, 0)',gray);label(275,9,'(2, −1)',rust)
    if name=='promises':
        poly([(70,29),(115,65),(70,101),(25,65)])
        point(70,65);point(48,65,rust);point(92,65,rust)
        d.add(Circle(238,65,38,fillColor=pale,strokeColor=teal))
        point(211,65);point(248,65,rust);point(174,65,rust);line(174,65,248,65,gray,1)
        d.add(Circle(358,65,39,fillColor=pale,strokeColor=teal))
        d.add(Circle(358,65,20,fillColor=cream,strokeColor=teal))
        line(329,65,387,65,rust,1);point(329,65);point(387,65)
        for x,t in [(70,'Both'),(219,'Convex only'),(358,'Symmetric only')]:label(x,7,t,ink,11)
    if name=='midpointtrick':
        d.add(Rect(111,9,208,156,fillColor=cream,strokeColor=teal,strokeWidth=1.6))
        d.add(Rect(163,48,104,78,fillColor=pale,strokeColor=teal))
        line(163,113,267,61,gray,1);line(267,61,267,139,rust,2)
        for x,y,t,dx,dy in [(215,87,'0',-4,-16),(241,113,'u',-9,-1),(189,100,'v',-5,8),(163,113,'2v',-14,0),(267,139,'2u',17,-1),(267,61,'−2v',20,-4),(267,100,'u − v',26,-4)]:
            point(x,y,rust if x==267 else ink);label(x+dx,y+dy,t,ink,11)
        label(123,146,'K',teal,11);label(184,57,'½K',teal,11)
    if name=='fivesquare':
        d.add(Rect(155,21,120,120,fillColor=pale,strokeColor=teal))
        for x in range(-3,4):
            for y in range(-3,4):
                if (x+2*y)%5==0:point(215+x*24,81+y*24,ink if x==y==0 else rust if max(abs(x),abs(y))<=2 else gray)
        label(215,4,'5',teal);label(341,79,'Area 25',teal,12)
    if name=='openclosed':
        for i,x in enumerate([110,320]):
            d.add(Rect(x-45,28,90,90,fillColor=pale,strokeColor=teal,strokeDashArray=None if i else [4,3]))
            for j in [-1,0,1]:
                for k in [-1,0,1]:
                    d.add(Circle(x+45*j,73+45*k,3.4,fillColor=ink if i or j==k==0 else cream,strokeColor=ink))
            label(x,5,['Open square','Closed square'][i],teal)
    if name=='onlythirteen':
        line(45,33,385,33,gray,1)
        for x,t in [(65,'0'),(215,'13'),(365,'26')]:
            d.add(Circle(x,33,5,fillColor=rust if x==215 else cream,strokeColor=rust))
            label(x,10,t)
        label(215,53,'Positive and below 26',teal)
    if name=='thirteenrows':
        for i in range(13):
            x=46+i*30;label(x,6,str(i),gray,10)
            for j in range(5):
                y=25+j*20
                d.add(Circle(x,y,4 if i==5*j%13 else 2,fillColor=rust if i==5*j%13 else gray,strokeColor=None))
        for j in range(5):label(16,21+j*20,str(j),teal,10)
        label(216,121,'Allowed x remainders at heights y = 0 to 4',teal,11)
    if name=='cutthirteen':
        d.add(Rect(141,15,144,144,fillColor=gold,strokeColor=gray))
        poly([(213+x*18,87+y*18) for x,y in [(4,2),(2,4),(-2,4),(-4,2),(-4,-2),(-2,-4),(2,-4),(4,-2)]])
        line(213,87,285,123,teal,1.4);point(213,87);point(285,123,rust)
        label(317,120,'(4, 2)',rust,11);label(211,64,'Area 56',teal,12)
        label(79,136,'Area 2',ink,11);line(106,139,149,151,ink,1)
        label(213,2,'8',gray,10)
    tables.update({
        'twopromises':[['Source','Conclusion for u − v'],['Blichfeldt and distinct inputs','A nonzero lattice vector'],['Symmetry and convexity','A point in K']],
        'halves':[['Dimension','Original size','After halving lengths'],['1','Length 1','1/2'],['2','Area 1','1/4'],['3','Volume 1','1/8']],
        'octscale':[['Quantity','For 13','For p'],['Cell area','13','p'],['Octagon area','56','56p/13'],['Squared length bound','20','20p/13']],
        'inversepairs':[['Partner','2','3','4','5','6'],['Inverse','7','9','10','8','11'],['Product','14','27','40','40','66']],
        'oppositepairs':[['First','1','2','3','4','5','6'],['Last','12','11','10','9','8','7'],['Mod 13','−1²','−2²','−3²','−4²','−5²','−6²']],
        'squareresidues':[['Add','0','1'],['0','0','1'],['1','1','2']]})

    def arrow15(p,q,col=teal,width=1.8):
        from math import hypot
        x,y=p;u,v=q
        r=hypot(u-x,v-y)
        e,f=(u-x)/r,(v-y)/r
        line(x,y,u,v,col,width)
        for j in (-1,1):line(u,v,u-7*e+j*3*f,v-7*f-j*3*e,col,width)
    if name=='oldsquare':
        def loc(x,y):return 227+24*x,21+24*y
        poly([loc(*p) for p in [(0,0),(2,3),(-1,5),(-3,2)]])
        for x,y,dx,dy,t in [(0,0,0,-17,'0'),(2,3,40,0,'(2, 3)'),(-1,5,0,9,'(−1, 5)'),(-3,2,-39,0,'(−3, 2)')]:
            point(*loc(x,y));label(227+24*x+dx,21+24*y+dy,t,ink,11)
        arrow15(loc(0,0),loc(2,3));arrow15(loc(0,0),loc(-3,2),rust)
    if name=='twowalks':
        for offset,path in [(28,[(0,0),(2,3),(5,1)]),(179,[(0,0),(2,3),(4,6),(7,4),(10,2),(13,0)])]:
            pts=[(offset+16*x,36+16*y) for x,y in path]
            line(offset,36,pts[-1][0],36,gray,.7)
            for p,q in zip(pts,pts[1:]):arrow15(p,q,teal if q[1]>p[1] else rust)
            for x,y in pts:point(x,y)
        label(66,13,'u − v = (5, 1)',ink,11);label(281,13,'2u − 3v = (13, 0)',ink,11)
        label(65,105,'One backward step',rust,10)
    if name in ('turnorbit','eightcircle'):
        cx,cy=215,90
        def pos(x,y):return cx+17*x,cy+17*y
        for i in range(-4,5):
            for j in range(-4,5):
                d.add(Circle(*pos(i,j),1.25,fillColor=color('#BCCEC9'),strokeColor=None))
        d.add(Circle(cx,cy,17*13**.5,fillColor=None,strokeColor=gray,strokeWidth=1))
        point(cx,cy)
        for sign in ([1,-1] if name=='eightcircle' else [1]):
            k=teal if sign==1 else rust
            for x,y in [(2,3),(-3,2),(-2,-3),(3,-2)]:
                x=sign*x
                if name=='turnorbit':arrow15((cx,cy),pos(x,y),teal)
                point(*pos(x,y),k)
                label(cx+17*x+(31 if x>0 else -31),cy+17*y+(10 if y>0 else -16),('(%d, %d)'%(x,y)).replace('-','−'),k,10)
    if name=='gramturn':
        mat(100,51,[['x','−y'],['y','x']],38)
        mat(316,51,[['p','0'],['0','p']],38)
        label(100,6,'Columns of C',teal,11);label(316,6,'Gram matrix',teal,11)
        arrow15((163,51),(251,51));label(207,63,'Pair columns',gray,10)
    if name=='unimodinverse':
        mat(108,51,[['a','b'],['c','d']],40)
        mat(319,51,[['d','−b'],['−c','a']],40)
        label(108,7,'Address matrix U',teal,11);label(319,7,'Inverse of U',teal,11)
        label(214,48,'det U = 1',gray,11)
    if name=='twothirteens':
        for s,c in [(1,111),(-1,319)]:
            k=teal if s==1 else rust
            for x in range(-6,7):
                for y in range(-5,6):
                    hot=(x-s*5*y)%13==0
                    d.add(Circle(c+x*13,89+y*13,3 if hot else 1,fillColor=k if hot else color('#C9D9D3'),strokeColor=None))
            arrow15((c,89),(c-s*39,115),k)
            label(c,3,'X = '+('5Y' if s==1 else '−5Y')+' modulo 13',k,11)
    if name=='page3again':
        mat(99,73,[[1,'−2'],[2,1]],38);label(99,21,'Matrix B',teal,11)
        poly([(303,20),(333,80),(273,110),(243,50)])
        arrow15((303,20),(333,80));arrow15((303,20),(243,50),rust)
        label(366,78,'(1, 2)',teal,11);label(209,44,'(−2, 1)',rust,11)
        label(273,120,'(−1, 3)',ink,11);label(303,3,'0',ink,11)
    if name=='normalizedray':
        d.add(Circle(182,55,44,fillColor=pale,strokeColor=gray))
        arrow15((182,55),(226,55),gray)
        arrow15((182,55),(226,143),teal)
        point(182,55);point(182+44/5**.5,55+88/5**.5,rust)
        label(264,140,'(1, 2)',teal);label(303,94,'(1/√5, 2/√5)',rust)
        line(207,94,254,94,rust,1);label(264,52,'(1, 0)',gray)
    if name=='fouraddresses':
        for u,v in [(1,0),(0,1),(-1,0),(0,-1)]:
            arrow15((100,77),(100+46*u,77+46*v),teal)
            label(100+72*u,73+55*v,'(%d, %d)'%(u,v),gray,10)
            arrow15((320,77),(320+13*(2*u-3*v),77+13*(3*u+2*v)),rust)
        label(100,0,'Basis addresses',teal,11);label(320,0,'Actual arrows for 13',rust,11)
    if name=='squareproduct':
        for cx,t,r in [(68,'5',[[1,'−2'],[2,1]]),(214,'13',[[2,'−3'],[3,2]]),(360,'65',[['−4','−7'],[7,'−4']])]:
            mat(cx,54,r,37);label(cx,7,'Determinant '+t,teal,11)
        label(142,49,'×',rust,17);label(287,49,'=',rust,17)
    tables.update({'splitfactors':[['Factor','Value','Divisibility'],['4 − 8 × 7','−52','13 × (−4)'],['4 + 8 × 7','60','5 × 12']]})

    if name=='nearmark':
        line(22,42,408,42,gray,1)
        for j in [10,15,20]:
            x=42+34*(j-10)
            point(x,42);label(x,16,str(j))
        line(212,42,280,42,teal,3);line(280,42,382,42,rust,3)
        point(280,42);label(280,63,'17',ink,14)
        label(246,52,'2',teal,11);label(331,52,'3',rust,11)
    if name=='divisorgrid':
        def dot16(m,n):return (207+14*(3*m-2*n),85+14*(2*m+3*n))
        for j in [-1,0,1]:
            line(*dot16(-1,j),*dot16(1,j),gray,1)
            line(*dot16(j,-1),*dot16(j,1),gray,1)
        poly([dot16(*p) for p in [(0,0),(1,0),(1,1),(0,1)]])
        for m in [-1,0,1]:
            for n in [-1,0,1]:point(*dot16(m,n))
        for x,y,t in [(201,68,'0'),(292,111,'3 + 2i'),(141,130,'−2 + 3i'),(221,163,'1 + 5i')]:label(x,y,t,teal,11)
    if name=='nearestcorner':
        for x in [50,270]:
            d.add(Rect(x,25,108,108,fillColor=pale,strokeColor=teal))
            h,v=(34,42) if x==50 else (54,54)
            line(x,25,x+h,25,rust,2);line(x+h,25,x+h,25+v,rust,2)
            line(x,25,x+h,25+v,ink,1.4)
            point(x+h,25+v);point(x,25)
            label(x+54,6,'A nearby corner' if x==50 else 'Four equal choices',teal,11)
        for x,y in [(378,25),(270,133),(378,133)]:line(324,79,x,y,gray,1)
        label(298,34,'s/2',rust,10);label(337,49,'s/2',rust,10)
    if name=='quotientcell':
        x,y=156,27
        d.add(Rect(x,y,117,117,fillColor=pale,strokeColor=teal))
        for i,j,t in [(0,0,'3 − 3i'),(1,0,'4 − 3i'),(0,1,'3 − 2i'),(1,1,'4 − 2i')]:
            point(x+i*117,y+j*117)
            label(x+i*117,y+j*117+(9 if j else -19),t,ink,11)
        line(264,72,273,27,rust,2);point(264,72,rust)
        label(355,69,'Exact quotient',rust,11);line(271,72,306,72,rust,1)
        line(214.5,27,214.5,144,gray,.6);line(156,85.5,273,85.5,gray,.6)
    if name=='triphome':
        def original16(x,y):return (210+26*(x-16),98+26*y)
        pts=[(15,-3),(18,-1),(16,2),(13,0)]
        poly([original16(*p) for p in pts])
        for (x,y),t,dx,dy in zip(pts,['15 − 3i','18 − i','16 + 2i','13'],[0,35,0,-22],[-15,-6,9,-4]):
            u,v=original16(x,y);point(u,v);label(u+dx,v+dy,t,ink,11)
        arrow15(original16(18,-1),original16(17,0),rust,2)
        point(*original16(17,0),rust);label(222,105,'17',rust,11)
    if name=='turngcd':
        for i in range(-4,5):
            line(215+18*i,6,215+18*i,150,pale,1)
            line(143,78+18*i,287,78+18*i,pale,1)
        line(140,78,290,78,gray,1);line(215,4,215,152,gray,1)
        arrow15((215,78),(269,42),rust);arrow15((215,78),(251,132))
        for j in range(30):
            a=-.588+j*pi/60
            line(215+38*cos(a),78+38*sin(a),215+38*cos(a+pi/60),78+38*sin(a+pi/60),gray,1)
        label(302,34,'3 − 2i',rust);label(285,133,'2 + 3i',teal);label(144,111,'× i',teal,14)
    if name=='factortree':
        for x,y,u,v in [(215,131,115,80),(215,131,315,80),(115,80,65,26),(115,80,165,26),(315,80,265,26),(315,80,365,26)]:
            line(x,y,u,v,gray,1.3)
        for x,y,s,n in [(215,131,'10',100),(115,80,'2',4),(315,80,'5',25),(65,26,'1 + i',2),(165,26,'1 − i',2),(265,26,'2 + i',5),(365,26,'2 − i',5)]:
            d.add(Rect(x-38,y-18,76,36,fillColor=ink if y>100 else pale,strokeColor=None))
            label(x,y+2,s,cream if y>100 else ink,12);label(x,y-12,'Norm '+str(n),mint if y>100 else teal,10)
    if name=='regroup65':
        for i,pairs16 in enumerate([['a','b','f','c'],['a','c','f','b']]):
            y=93-i*60
            for j,t in enumerate(pairs16):
                x=53+42*j+(22 if j>=2 else 0)
                d.add(Rect(x-19,y-15,38,32,fillColor={'a':ink,'b':gold,'c':pale,'f':teal}[t],strokeColor=None))
                label(x,y-4,t,cream if t in ['a','f'] else ink,14)
            label(127,y-4,'×',gray)
            label(321,y-4,['(−4 + 7i)(−4 − 7i)','(8 + i)(8 − i)'][i],teal,13)
    tables.update({
        'fourquotients':[['Quotient q','0','1','−i','1 − i'],['Multiple','0','1 + i','1 − i','2'],['Remainder','1','−i','i','−1']],
        'divisortest':[['Known multiples of d','Another multiple of d'],['a and b','r = a − bq'],['b and r','a = bq + r']],
        'fallingnorms':[['Step','Start','First','Second','Third'],['Entry','3 + 2i','−1 + i','1','0'],['Norm','13','2','1','0']],
        'dividesboth':[['Term','Reason d divides it'],['sdb','Contains d'],['tab','Contains ab']],
        'matchfactor':[['Factor','Associate','Unit'],['1 + i','1 − i','−i'],['2 + i','−1 + 2i','i']]})

    def shell17(cx,cy,n,scale,mode):
        radius=n**.5
        size=int(radius)+1
        d.add(Circle(cx,cy,radius*scale,fillColor=None,strokeColor=teal,strokeWidth=1.1))
        for x in range(-size,size+1):
            for y in range(-size,size+1):
                actual=x*x+y*y==n
                if not actual and mode=='clean':continue
                tint=rust
                if mode=='split' and (x-2*y)%5:tint=teal
                if mode=='axes' and x*y==0:tint=teal
                d.add(Circle(cx+x*scale,cy+y*scale,3.2 if actual else 1.05,fillColor=tint if actual else color('#BCCAC8'),strokeColor=None))
    if name=='twocircles17':
        for cx,n in [(111,15),(315,45)]:
            shell17(cx,91,n,9.7,'grid')
            label(cx,5,'Squared radius '+str(n),ink,11)
    if name=='scaleboth17':
        for cx,n in [(101,5),(320,45)]:
            shell17(cx,83,n,9,'clean')
            point(cx,83);line(cx,83,cx+(18 if n==5 else 54),83+(9 if n==5 else 27),rust)
            label(cx,6,'Norm '+str(n),ink,11)
        arrow15((153,83),(230,83));label(192,94,'× 3',teal)
    if name=='splitfive17':
        shell17(210,81,5,23,'split')
        label(334,100,'2 + i and turns',rust,11);label(334,54,'2 − i and turns',teal,11)
    if name=='two1170':
        cx,cy=205,80
        d.add(Circle(cx,cy,2*1170**.5,fillColor=None,strokeColor=gray))
        line(cx-76,cy,cx+76,cy,gray,.6);line(cx,cy-76,cx,cy+76,gray,.6)
        arrow15((cx,cy),(139,98),teal);arrow15((cx,cy),(247,134),rust)
        label(95,99,'(−33, 9)',teal,11);label(286,134,'(21, 27)',rust,11)
    if name=='twelve25':
        shell17(202,83,25,12,'axes')
        label(341,99,'4 on axes',teal,11);label(341,67,'8 off axes',rust,11)
    if name=='idealcell17':
        def ij17(i,j):return 194+40*i,16+40*j
        pts=[ij17(0,0),ij17(2,1),ij17(1,3),ij17(-1,2)]
        d.add(Polygon([c for pt in pts for c in pt],fillColor=pale,strokeColor=None))
        for j in range(4):
            d.add(Line(*pts[j],*pts[(j+1)%4],strokeWidth=1.4,strokeColor=teal,strokeDashArray=[4,3] if j in (1,2) else None))
        for i in range(-1,3):
            for j in range(4):
                on=0<=2*i+j<5 and 0<=-i+2*j<5
                d.add(Circle(*ij17(i,j),3.2 if on else 2.3,fillColor=rust if on else cream,strokeColor=rust if on else gray))
        label(83,90,'Solid edges',teal,11);label(83,74,'include the origin',gray,10)
        label(346,90,'Dashed edge',teal,11);label(346,74,'excluded',gray,10)
        label(234,147,'(1, 3)',ink,10)
    if name=='zetacount17':
        for j,h in enumerate([1,1,0,1,2,0,0,1,1,2],1):
            x=23+36*j
            if h:d.add(Rect(x-10,25,20,22*h,fillColor=teal if h==1 else rust,strokeColor=None))
            label(x,6,str(j),ink,10);label(x,28+22*h,str(h),gray,10)
        line(40,24,403,24,gray,1);label(23,6,'n',teal,10)
    tables.update({
        'primeclasses17':[['Prime','Factorization','Behavior'],['2','(−i)(1 + i)²','Ramifies'],['5','(2 + i)(2 − i)','Splits'],['3','3','Stays prime']],
        'buildnorm17':[['Remove from n','Multiply by','Norm gained'],['2','1 + i','2'],['p = a² + b²','a + bi','p'],['q², with q inert','q','q²']],
        'threechoices17':[['Copies of A','Product','Value'],['0','B²','3 − 4i'],['1','AB','5'],['2','A²','3 + 4i']],
        'six325':[['Multiply','2 + 3i','2 − 3i'],['3 − 4i','18 + i','−6 − 17i'],['5','10 + 15i','10 − 15i'],['3 + 4i','−6 + 17i','18 − i']],
        'divisorvotes17':[['Divisor','1','3','5','9','15','45'],['Vote','+1','−1','+1','+1','−1','+1']],
        'powervotes17':[['Prime','Power 0','1','2','3','4'],['2','1','0','0','0','0'],['Split','1','1','1','1','1'],['Inert','1','−1','1','−1','1']]})

    if name in tables:
        for i,row in enumerate(tables[name]):
            for j,cell in enumerate(row):
                w=412/len(row);x=9+w*(j+.5);y=height-21-i*24
                accent=(name=='powercollect' and j in [3,4,5] and i) or (name=='sameanswer' and i==3) or (name=='sixreadings' and i==6 and j in [2,3]) or (name=='fallingtable' and i==j+1) or (name=='dealdigits' and i and cell=='1') or (name=='powergrid' and i*j==2) or (name=='sixterms' and cell=='xy') or (name=='gather' and j==2 and i)
                d.add(Rect(x-w/2+1,y-6,w-2,22,fillColor=ink if not i else gold if accent else pale,strokeColor=None))
                label(x,y,str(cell),cream if not i else teal if i%2 else ink,11)
    if name=='curvecheck':
        line(50,23,388,23,gray,1);line(72,8,72,137,gray,1)
        def pos(t):return 72+112*t,23+18*t*t
        for i in range(50):line(*pos(i/20),*pos((i+1)/20))
        line(72,23,352,113,rust)
        for t in [0,1,2]:
            x,y=pos(t);point(x,y);label(x,5,str(t))
        label(175,71,'2x',rust);label(372,130,'x²',teal);label(285,108,'(2, 4)')
    if name=='gapbound':
        line(40,47,390,47,teal,3)
        for x,t in [(40,'a'),(185,'b'),(390,'c')]:point(x,47);label(x,24,t)
        label(112,57,'u',rust);label(288,57,'v',rust)
        line(40,14,390,14,gray,1);label(215,0,'u + v ≤ 10',teal,11)

    if name=='multsites':
        for a,b,s,x,y in [((98,32),(332,32),'j',215,16),((98,32),(215,145),'i',138,95),((215,145),(332,32),'k',291,95)]:
            line(*a,*b,teal,2.3);point(*a);label(x,y,s,rust,14)
        label(58,30,'X[i,j]');label(374,30,'Y[j,k]');label(215,158,'Output [i,k]')
    if name=='booklets':
        pts=[]
        for n in range(1,11):
            x=41+37*(n-1);y=33+(n%2)*104/n
            pts.append((x,y));label(x,14,str(n),gray,10)
        for y,s in [(33,'3'),(85,'4'),(137,'5')]:
            line(33,y,391,y,gray,.45);label(18,y-4,s)
        for u,v in zip(pts,pts[1:]):line(*u,*v,teal,1.4)
        for x,y in pts:point(x,y,rust if y>33 else teal)
        label(246,117,'Average price per booklet',teal)
        label(265,100,'Order size along the bottom',gray,10)
    if name=='inffloor':
        for y in (98,35):
            line(100,y,380,y,gray,.6);label(48,y-4,'Set A' if y==98 else 'Set B')
            for x,s in [(104,'3'),(237,'3.5'),(370,'4')]:label(x,y-20,s,gray,10)
        for x in (104,237,370):point(x,98,teal)
        for n in range(1,11):point(104+266/n,35,teal)
        d.add(Circle(104,35,4,strokeColor=rust,fillColor=cream,strokeWidth=1.5))
        label(212,55,'approaching 3',rust,10)
    if name=='remainder':
        for i in range(23):
            x=19+i*17
            d.add(Rect(x,37,15,25,fillColor=rust if i>=20 else (teal if i//5%2==0 else ink),strokeColor=None))
        for i in range(4):label(60+i*85,71,'5')
        label(383,71,'3',rust);label(215,10,'23 = 4 × 5 + 3')
    if name=='pairgrid':
        for j in range(4):
            label(133+66*j,116,'B'+str(j+1),rust)
            for i in range(3):
                x,y=133+66*j,84-32*i
                d.add(Rect(x-32,y-9,63,29,fillColor=pale,strokeColor=None))
                label(x,y,f'A{i+1} B{j+1}',ink,11)
        for i in range(3):label(69,84-32*i,'A'+str(i+1),teal)
    if name=='rankdirections':
        for y,l,r,desc,k in [(87,'D(r)','T','Rank     /     minimize r',teal),(23,'T','D(d)','Subrank     /     maximize d',rust)]:
            label(54,y,l,ink,15);label(380,y,r,ink,15)
            line(99,y+4,333,y+4,k);line(323,y+10,333,y+4,k);line(323,y-2,333,y+4,k)
            label(215,y+16,desc,k)
    if name=='bilinear':
        for y,s in [(102,'Weighted sum of X'),(24,'Weighted sum of Y')]:
            label(78,y,s);line(150,y+4,201,67,teal,1.5)
        d.add(Circle(213,67,15,strokeColor=None,fillColor=teal));label(213,61,'×',cream,17)
        for i in range(3):
            y=101-34*i
            line(228,67,302,y,teal,1.5);point(302,y,rust)
            label(359,y-4,'Output '+str(i+1),gray)
    if name=='seven':
        recipes=[('(a + d)','(e + h)'),('(c + d)','e'),('a','(f − h)'),('d','(g − e)'),('(a + b)','h'),('(c − a)','(e + f)'),('(b − d)','(g + h)')]
        for i,(left,right) in enumerate(recipes):
            y=166-24*i
            if not i%2:d.add(Rect(34,y-6,362,22,fillColor=pale,strokeColor=None))
            label(81,y,'P'+str(i+1),teal);label(173,y,left);label(236,y,'×',rust);label(313,y,right)
    if name=='pairedaddress':
        for i in range(4):
            y=120-32*i
            label(100,y-3,f'{i:02b}',gray,11)
            for j in range(4):
                x=146+40*j
                if not i:label(x,148,f'{j:02b}',gray,11)
                d.add(Rect(x-18,y-13,36,27,fillColor=rust if (i,j)==(2,1) else (pale if i//2==j//2 else color('#C6E4DD')),strokeColor=None))
        line(206,9,206,135,ink,1.7);line(125,72,287,72,ink,1.7)
        line(186,56,310,56,rust,1.5);label(363,52,'(10, 01)',rust)
    if name=='mixedgate':
        for i,(a,b,s) in enumerate([('Constant','Mixed','Reuse'),('Mixed','Constant','Reuse'),('X only','Y only','New'),('Y only','X only','New')]):
            y=95-i*26
            for x,v in [(96,a),(215,b),(334,s)]:
                d.add(Rect(x-58,y-6,116,24,fillColor=teal if x==334 and i>=2 else pale,strokeColor=None))
                label(x,y+1,v,cream if x==334 and i>=2 else ink,11)
        for x,s in [(96,'From U'),(215,'From V'),(334,'Product')]:label(x,124,s,gray,11)
    if name=='exponentline':
        import math
        line(43,61,382,61,teal,2)
        for value,s,desc,y,k in [(2,'2','Cut',30,ink),(2.25,'2.25','Reported value',88,rust),(math.log2(7),'2.807…','Seven products',30,ink)]:
            x=43+(value-2)*420;point(x,61,k);label(x,y,s,k,14);label(x,y+(-16 if y==30 else 19),desc,k,10)

    if name in ('batchtriangle','threeviews'):
        a,b,c=(147,25),(307,25),(147,145)
        views=name=='threeviews'
        for u,v in [(a,b),(a,c),(b,c)]:line(*u,*v,teal if u==a or views else rust,2.5)
        for (x,y),s in zip([a,b,c],['A','B','C']):point(x,y)
        for x,y,s in [(227,9,'i' if views else '4'),(128,80,'j' if views else '3'),(243,95,'h' if views else '5')]:label(x,y,s)
        label(105,20,'A (i, j)' if views else 'A')
        label(345,20,'B (i, h)' if views else 'B')
        label(105,142,'C (j, h)' if views else 'C')
    if name=='manyblocks':
        for i in range(3):
            for j in range(3):
                x,y=171+j*44,84-i*33
                d.add(Rect(x-21,y-7,42,32,fillColor=teal if i==j else pale,strokeColor=None))
                label(x,y+4,'H' if i==j else '0',cream if i==j else gray)
        label(71,62,'Rows at B',gray,10)
        label(215,125,'Columns at C',gray,10)
    if name in ('impostor','goodrows','cartons','batchbill'):
        if name=='impostor':
            rows=[['Row','Triple','A sees','B sees','C sees'],['Red','001','00','01','01'],['Blue','010','01','00','10'],['Gold','100','10','10','00']]
        if name=='goodrows':
            rows=[['Start','Step','Triple','A sees','B sees','C sees']]+[[i,j,t,t[:2],t[0]+t[2],t[1:]] for i,j,t in [(0,0,'000'),(0,1,'012'),(1,0,'111'),(1,1,'123')]]
        if name=='cartons':
            rows=[['Point','Cartons','Loose','Code']]+[[f'({i}, {j})',i,j,12*i+j] for i,j in [(0,5),(3,4),(4,3),(5,0)]]
        if name=='batchbill':
            rows=[['Plan','AB bits','AC bits','BC bits','Cost'],['Separate',480,480,0,'3,360'],['Block',273,273,273,'3,276']]
        w=402/len(rows[0])
        for i,row in enumerate(rows):
            for j,v in enumerate(row):
                x=14+w*(j+.5);y=height-26-27*i
                mark=name=='impostor' and v=='00'
                d.add(Rect(x-w/2+1,y-6,w-2,25,fillColor=ink if not i else rust if mark else pale,strokeColor=None))
                label(x,y+2,str(v),cream if not i or mark else teal,11)
    if name=='steps':
        for y,vals,title in [(86,[0,1,2],'Three allowed steps'),(30,[0,1],'Two allowed steps')]:
            label(96,y-4,title,ink,11);line(202,y,392,y,gray,.8)
            for i in vals:
                x=202+95*i;point(x,y,teal);label(x,y+11,str(i),teal,11)
            if y==30:
                d.add(Circle(249.5,y,4,strokeColor=rust,fillColor=cream))
                label(249.5,y-19,'1/2',rust,10)
    if name=='chord':
        # Rotate the chord so its midpoint lies directly above the origin.
        import math
        r=60;ox=91;oy=71
        d.add(Circle(ox,oy,r,strokeColor=teal,fillColor=None))
        a=r/math.sqrt(50);b=7*a
        for dx in [-a,a]:
            line(ox,oy,ox+dx,oy+b,gray,.8);point(ox+dx,oy+b)
        line(ox-a,oy+b,ox+a,oy+b,rust,2)
        label(ox,oy-13,'O');label(288,120,'Enlarged chord',teal,11)
        curve=[(289+720*math.sin(t/1000),32+720*(math.cos(t/1000)-7/math.sqrt(50))) for t in range(-160,161,2)]
        for q,v in zip(curve,curve[1:]):line(*q,*v,teal,2)
        a=720/math.sqrt(50)
        line(289-a,32,289+a,32,rust,2);point(289,32,rust)
        for x,z in [(289-a,'u'),(289+a,'v')]:point(x,32);label(x,14,z)
        label(289,13,'midpoint',rust,10)
        line(289,46,289,78,gray,.65);label(289,88,'circle boundary',gray,10)
    if name=='crowded':
        for i in range(6):
            for j in range(6):
                x,y=81+i*25,23+j*25
                d.add(Circle(x,y,5 if i*i+j*j==25 else 2,fillColor=rust if i*i+j*j==25 else gray,strokeColor=None))
            label(81+i*25,6,str(i),gray,9);label(62,20+i*25,str(i),gray,9)
        arc=[(81+125*cos(i*pi/160),23+125*sin(i*pi/160)) for i in range(81)]
        for q,v in zip(arc,arc[1:]):line(*q,*v,teal,1)
        label(322,96,'36 grid points',ink,13)
        label(322,71,'4 on this circle',rust,13)
        label(322,45,'x² + y² = 25',teal,12)
    if name=='switches':
        mat(83,55,[[1,0],[0,1],[1,1]],36)
        mat(291,55,[[0,1,0,1],[0,0,1,1],[0,1,1,2]],49)
        for x,ss,step in [(83,['u','v'],36),(291,['00','10','01','11'],49)]:
            for i,t in enumerate(ss):label(x+step*(i-(len(ss)-1)/2),100,t,rust)
        label(83,4,'Original columns',teal,11);label(291,4,'Switch settings',teal,11)
    if name=='recipes':
        mat(48,52,[[1,0],[0,1],[1,1]])
        mat(176,52,[[1,2,-1,0],[1,2,-1,0]])
        mat(347,52,[[1,2,-1,0],[1,2,-1,0],[2,4,-2,0]])
        label(97,48,'×');label(262,48,'=')
        for x,k in [(48,'X'),(176,'R'),(347,'XR')]:label(x,99,k,teal)
    if name=='firstgram':
        mat(105,46,[[1,0],[0,1],[1,1]],42);mat(320,46,[[2,1],[1,2]],42)
        label(105,94,'Columns of X');label(320,94,'Gram matrix G')
        label(212,43,'Pair columns',rust,11)
    if name=='sametrace':
        poly([(36,36),(124,36),(168,112.21),(80,112.21)])
        line(36,36,80,112.21,rust,3)
        line(270,36,358,36,teal,5);line(270,36,358,36,rust,2)
        for x in (36,124,270,358):point(x,36)
        label(101,11,'Rank 2');label(314,11,'Rank 1');label(314,66,'u and v coincide',rust,11)
    if name=='gramheight':
        poly([(83,31),(239,31),(317,166.1),(161,166.1)])
        line(161,31,161,166.1,rust)
        line(83,31,161,31,rust,4);label(121,12,'shadow',rust,10)
        label(204,93,'height',rust);label(104,95,'s');label(210,14,'base r')
    if name=='rowgram':
        mat(133,53,[[int(i*4==j) for j in range(9)] for i in range(3)],23)
        mat(355,53,[[int(i==j) for j in range(3)] for i in range(3)])
        label(133,100,'Three-label flattening');label(355,100,'Row pairings')
    if name=='isotropic':
        for x,s,t in [(110,'Real numbers',5),(318,'Modulo 5',0)]:
            mat(x-44,45,[[1],[2]],31);mat(x+48,45,[[t]],31)
            label(x,87,s);label(x+2,41,'Gram',rust,10)
            label(x-44,4,'rank 1',gray,10);label(x+48,4,'rank '+str(int(t!=0)),gray,10)
    if name in ('patterns','digits','grouping','filter','counts'):
        def row(y,items,width=96,head=False):
            for i,s in enumerate(items):
                x=215+(i-(len(items)-1)/2)*width
                d.add(Rect(x-width/2+1,y-5,width-2,21,fillColor=ink if head else pale,strokeColor=None))
                label(x,y,str(s),cream if head else teal,11)
        if name=='patterns':
            for x,title,items in [(105,'Even parity',['000','011','101','110']),(322,'Agreement',['000','111'])]:
                label(x,116,title)
                for i,s in enumerate(items):
                    y=90-24*i
                    for j,v in enumerate(s):
                        d.add(Circle(x-47+24*j,y+4,8,fillColor=teal if v=='1' else cream,strokeColor=teal))
                    label(x+48,y,s,ink,11)
        if name=='digits':
            for i,a in enumerate('ABC'):
                label(38,81-i*32,a)
                for j in range(10):
                    x=79+j*34;y=81-i*32
                    d.add(Rect(x-14,y-7,28,26,fillColor=teal if j==7 else pale,strokeColor=None))
                    label(x,y,str(j),cream if j==7 else ink)
        if name=='grouping':
            row(109,['Copy 1','Copy 2','A','B','C'],77,True)
            for i,s in enumerate(['00','01','10','11']):row(86-23*i,[s[0]*3,s[1]*3,s,s,s],77)
        if name=='filter':
            row(107,['Input at A','Image at A','Sites B, C'],119,True)
            for i,s in enumerate(['00','01','10','11']):row(84-23*i,[s,['(1, 0)','(0, 0)','(0, 0)','(0, 1)'][i],',  '.join(s)],119)
        if name=='counts':
            row(109,['Shared bits','Cut bound','Two per bit'],124,True)
            for i in range(1,5):row(109-23*i,[i,(3*i+1)//2,2*i],124)
    if name in ('diagonal','flat','blocks','select'):
        def grid(x,y,rows,cols,values,w,blocks=False):
            for j,a in enumerate(cols):label(x+j*w,y+30,a,gray,10)
            for i,a in enumerate(rows):
                label(x-40,y-i*27,a,gray,10)
                for j,b in enumerate(values[i]):
                    k=rust if blocks and i>=2 else teal
                    d.add(Rect(x+j*w-w/2+1,y-i*27-7,w-2,25,fillColor=k if b!='0' else pale,strokeColor=None))
                    label(x+j*w,y-i*27,b,cream if b!='0' else gray,12)
        bits=['00','01','10','11']
        if name=='diagonal':
            for i,x in enumerate([92,307]):
                label(x+16,100,'C = '+str(i))
                grid(x,46,'01','01',['10','00'] if i==0 else ['00','01'],44)
        elif name=='flat':
            grid(143,47,'01',bits,['1000','0001'],59)
            label(231,100,'Joint label at B and C',teal,10);label(49,34,'A')
        else:
            grid(149,100,bits,bits,['ab00','cd00','00ab','00cd'] if name=='blocks' else ['1000','0000','0000','0000'],49,True)
            label(60,57,'B');label(222,150,'C')
    if name in ('cut','pricetri'):
        a,b,h=(122,34),(306,34),(122,172)
        if name=='cut':
            a,b,h=(115,33),(310,33),(213,163)
            d.add(Circle(*a,30,strokeColor=rust,fillColor=None,strokeWidth=2))
        for u,v in [(a,b),(a,h),(b,h)]:line(*u,*v,teal,2)
        for (x,y),s in zip((a,b,h),'ABC'):
            point(x,y);label(x+14 if s=="B" else x-13,y+5,s)
        if name=='cut':
            label(213,17,'i');label(144,100,'j');label(284,100,'k')
            label(47,56,'cut at A',rust,10)
        else:
            label(214,14,'4');label(102,98,'3');label(229,111,'5')

    if name=='copies':
        for i in range(3):
            label(72,87-32*i,['One copy','Two copies','Three copies'][i])
            for j in range(2**(i+1)):
                x=151+j*32;y=87-32*i
                d.add(Rect(x-13,y-7,27,24,fillColor=teal if j<2**i else pale,strokeColor=None))
                label(x,y,'1',cream if j<2**i else ink)

    if name=='strips':
        for y,n,k,title in [(74,5,teal,'Sum'),(27,3,rust,'Difference')]:
            label(59,y-4,title,k)
            for i in range(n):
                d.add(Rect(122+50*i,y-9,48,18,fillColor=k,strokeColor=None))
            label(140+50*n,y-4,str(n))
    if name=='twins':
        for x,a,b in [(25,82.5,49.5),(240,112.2,39.6)]:
            p=[(x,64),(x+a,64+b),(x+165,64),(x+165-a,64-b)]
            poly(p)
            line(*p[0],*p[2],teal,2)
            line(*p[1],*p[3],rust,2)
            for q in p:point(*q)
            label(x+44,69,'5',teal);label(x+a+15,64+b-8,'3',rust)
    if name=='foot':
        line(64,24,352,24,gray,1)
        line(64,24,136,24,teal,3);point(136,24,teal)
        line(64,24,172,168,ink,2);point(172,168)
        line(172,24,172,168,rust,2);point(172,24)
        line(160,24,160,36);line(160,36,172,36)
        label(100,9,'u',teal);label(190,9,'(3, 0)')
        label(110,114,'v');label(224,163,'(3, 4)')
        label(238,92,'remainder (0, 4)',rust)
        label(290,33,'line through u',gray,10)
    if name=='agree':
        for x,t,s in [(69,pi,'−1'),(192,pi/2,'0'),(320,0,'+1')]:
            for a,k,l in [(0,teal,52),(t,rust,36)]:
                j,h=x+l*cos(a),41+l*sin(a)
                line(x,41,j,h,k,2);point(j,h,k)
            point(x,41);label(x,12,s)
    if name=='balls':
        for x,p,title in [(55,1,'Street'),(161,2,'Euclidean'),(269,4,'Fourth power'),(375,0,'Maximum')]:
            path=[]
            for i in range(128):
                a,b=cos(i*pi/64),sin(i*pi/64)
                r=(abs(a)**p+abs(b)**p)**(1/p) if p else max(abs(a),abs(b))
                path.append((x+41*a/r,68+41*b/r))
            poly(path)
            line(x-46,68,x+46,68,gray,.6);line(x,22,x,114,gray,.6)
            line(x,68,x+43,111,rust,1)
            point(*path[16],rust);label(x,6,title,ink,11)
    if name=='hull':
        for x in (110,315):
            if x==110:poly([(x+48,65),(x,113),(x-48,65),(x,17)])
            else:d.add(Circle(x,65,48,fillColor=pale,strokeColor=teal))
            for i in range(4):point(x+48*cos(i*pi/2),65+48*sin(i*pi/2))
        line(315,113,363,65,rust,2.6);point(339,89,rust)
        label(393,95,'chord',rust)
    if name=='testbars':
        for i,(s,v,t) in enumerate([('Street',8,'8'),('Euclidean',4,'4'),('Fourth power',8**.5,'2.83'),('Maximum',2,'2')]):
            y=99-i*26;label(58,y-4,s,ink,11)
            d.add(Rect(124,y-7,32*v,14,fillColor=teal if i==1 else gray,strokeColor=None))
            label(141+32*v,y-4,t)
        line(252,8,252,116,rust,2);label(252,120,'Target 4',rust,10)
    if name=='failure':
        for i,(s,a,b,z) in enumerate([('e',4,0,1),('f',4,4,0),('e + f',9,1,2)]):
            x=73+i*142
            d.add(Rect(x-65,6,130,92,fillColor=pale,strokeColor=None))
            label(x,77,'Step '+s,teal)
            label(x,48,f'({a} − {b}) / 4')
            label(x,19,str(z),rust,15)
    if name=='midpoint':
        for y,sign,k in [(83,'+',teal),(28,'−',rust)]:
            line(75,y,355,y,k,1.5)
            for x,end in [(75,' − h'),(215,''),(355,' + h')]:
                point(x,y,k);label(x,y+11,'x '+sign+' y'+end,k,11)
    if name=='ellipse':
        for x,r in [(109,26),(320,52)]:
            poly([(x+r*cos(i*pi/48),62+52*sin(i*pi/48)) for i in range(96)])
            line(x-62,62,x+62,62,gray,.7);line(x,4,x,120,gray,.7)
            point(x+r,62,rust)
        label(215,76,'stretch × 2',rust,11)
        line(178,62,252,62,rust);line(245,67,252,62,rust);line(245,57,252,62,rust)
    if name=='waves':
        d.add(Circle(74,67,46,fillColor=pale,strokeColor=teal))
        for i in range(4):
            a,b=cos(i*pi/2),sin(i*pi/2)
            line(74,67,74+46*a,67+46*b,gray,1)
            point(74+46*a,67+46*b,teal)
            label(74+60*a,63+60*b,str(i+1),ink,10)
        for y,title,vals,k in [(101,'Mark',[1,2,3,4],gray),(64,'c',[1,0,-1,0],teal),(27,'s',[0,1,0,-1],rust)]:
            label(187,y,title,k)
            for i,v in enumerate(vals):label(244+i*46,y,str(v).replace('-','−'),k)
    if name=='lamps':
        for i,s in enumerate(['000','011','101','110']):
            y=95-i*27
            for j,v in enumerate(s):
                x=133+82*j
                d.add(Circle(x,y,11,fillColor=teal if v=='1' else pale,strokeColor=None))
                label(x,y-4,v,cream if v=='1' else ink,11)
        for j,k in enumerate('ABC'):label(133+82*j,115,k)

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

# Keep the 540-point drawing grid. Narrow the side margins symmetrically.
# Body pages spend the extra height on leading and illustration clearances.
PAGE = (500, 780)
SIDE = (540 - PAGE[0]) / 2
EXTRA = PAGE[1] - 740
FOOT = 711 + EXTRA
c=Canvas(str(root/'First-Course.pdf'),pagesize=PAGE,invariant=1)
c._doc.Catalog.setPageLayout('SinglePage')
c.setAuthor('ChatGPT');c.setTitle('What Survives Transformation? | A First Course in Arithmetic Tensor Geometry')
def text_runs(s,f,z):
    runs=[]
    for i,part in enumerate(re.split(r'\^(\[[^]]+\]|\(\(n \+ 1\)!\)|\([^()]+\)|\d+|[kdmnqsNpjh])',s)):
        if i%2 and part.startswith(('(', '[')):part=part[1:-1]
        size=z*.72 if i%2 else z
        runs.append((part,size,z*.44 if i%2 else 0,pm.stringWidth(part,f,size)))
    return runs
def txt(x,y,s,f='R',z=13,k=ink,center=False):
    if any(t in s for t in 'ₐₓᵧ'):
        subs={'ₐ':'a','ₓ':'x','ᵧ':'y'}
        parts=re.split('([ₐₓᵧ])',s)
        widths=[pm.stringWidth(subs[t],f,z*.72) if t in subs else pm.stringWidth(t,f,z) for t in parts]
        if center:x-=sum(widths)/2
        for t,w in zip(parts,widths):
            if t in subs:txt(x,y+z*.2,subs[t],f,z*.72,k)
            elif t:txt(x,y,t,f,z,k)
            x+=w
        return
    if any(t in s for t in '≡⟨⟩‖⊗') and f!='Math':
        pieces=[(t,'Math' if t in '≡⟨⟩‖⊗' else f) for t in re.split('([≡⟨⟩‖⊗])',s) if t]
        if center:x-=sum(pm.stringWidth(t,font,z) for t,font in pieces)/2
        for t,font in pieces:
            txt(x,y,t,font,z,k)
            x+=pm.stringWidth(t,font,z)
        return
    width=pm.stringWidth(s,f,z)
    if center:x-=width/2
    assert x>=0 and x+width<540,s
    assert all(ord(a) in pm.getFont(f).face.charToGlyph for a in s),s
    c.setFillColor(k);c.setFont(f,z)
    if '^' not in s:
        c.drawString(x,740-y,s)
        return
    runs=text_runs(s,f,z)
    if center:x+=(width-sum(r[3] for r in runs))/2
    for part,size,dy,w in runs:
        c.setFont(f,size);c.drawString(x,740-y+dy,part);x+=w
def bg(k):
    c.setFillColor(k);c.rect(0,-EXTRA,540,PAGE[1],fill=1,stroke=0)
def new_page(k):
    c.showPage()
    c.translate(-SIDE,EXTRA)
    bg(k)
c.translate(-SIDE, EXTRA)
bg(ink)
c.translate(0,-EXTRA/2)
txt(46,43,'VOLUME I     /     INDEPENDENT STUDY EDITION     /     DRAFT     0.55a','H',11,mint)
txt(43,103,'What Survives','B',43,cream)
txt(43,155,'Transformation?','B',43,cream)
txt(46,191,'A First Course in Arithmetic Tensor Geometry','H',18,gold)
for i in range(19):
    a=pi/2-i*.073
    p=[(270+s*61+t*61*cos(a),449+t*61*sin(a)) for s,t in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    c.setStrokeColor(gold if i==0 else mint);c.setLineWidth(1.75 if not i else .7)
    for j,q in enumerate(p):c.line(*q,*p[j-1])
c.bookmarkPage('coverpage')
sections=[(4,'What does geometry preserve?'),(15,'Vectors and rotations'),(24,'Orthogonality and cancellation'),(45,'What does a shared index cost?'),(63,'Gram matrices and volume'),(71,'The cost of many copies'),(88,'The mathematics of optimality'),(111,'From equations to tensor powers'),(127,'How close is too close?'),(142,'When one equation has infinitely many solutions'),(160,'What can a table of points reveal?'),(179,'How small can the weights be?'),(197,'Lattices and fundamental regions'),(214,'Minkowski’s convex body theorem'),(232,'The arithmetic of rotations'),(251,'Division on a square grid'),(272,'Counting sums of two squares'),(296,'Which arrows read whole numbers?'),(310,'How can a wave recognize a lattice?'),(327,'Why symmetry forces cancellation'),(332,'How much weight lies on each circle?'),(350,'How do the primes supply the terms?'),(371,'How does a square grid separate?'),(391,'Can waves reconstruct a list?'),(411,'Why the square root keeps returning'),(418,'From five lamps to continuous waves'),(440,'How much area lies under the Gaussian?'),(457,'When functions become vectors'),(473,'Can we recover the height from the area?'),(489,'Can two meters drift apart?'),(505,'Products, tensor products and infinitesimal change'),(525,'What forces the quadratic exponent?'),(547,'How soon does the octagon fail?'),(553,'Building a rotating wave'),(571,'The Gaussian hears its own shape'),(587,'A bell at every integer'),(601,'Can a wave find a point?'),(621,'Poisson summation and the dual lattice'),(639,'The theta transformation'),(657,'Measuring all scales'),(679,'The scale mirror and the central lamp'),(697,'One derivative in every direction'),(719,'How far does agreement travel?')]
sections.extend([[745, 'A common half-plane'], [756, 'Where the series cannot go'], [767, 'The functional equation'], [776, 'What symmetry can forbid'], [787, 'The arithmetic of waves']])
interludes={327:'I',411:'II',457:'III',547:'IV'}
part_starts=[4,45,111,197,296,332,473,571,679]
numerals=['I','II','III','IV','V','VI','VII','VIII','IX']
ranges=['1–3','4–7','8–12','13–17','18–19','20–25','26–30','31–36','37–44']
def first_volume(filename):
    # Shared guides include a separate appendix for the second volume.
    return (root/filename).read_text(encoding='utf-8-sig').partition('\n## Volume II\n')[0]
def supplement(filename):
    return first_volume(filename).split('\n## ')[1:]
part_pages=supplement('part-guides.md')
lab_pages=supplement('workshop.md')
part_titles=[p.splitlines()[0] for p in part_pages]
assert len(part_titles)==len(part_starts)
def part_of(page):
    return max(i for i,start in enumerate(part_starts) if start<=page)
review_index=745+sum(len(supplement(p)) for p in sorted((root/'chapters').glob('4*.md')))
guide_map=review_index+1
workshop_start=guide_map+len(part_pages)
chapter_number=0
rows=[[] for _ in part_starts]
for first,title in sections:
    if first not in interludes:chapter_number+=1
    tag=interludes.get(first,'%02d'%chapter_number)
    rows[part_of(first)].append((first,tag,title))
def entry(y,label,page,dest):
    txt(85,y,label,'B',12.4 if len(label)>40 else 14,cream)
    num=str(page)
    txt(491-pm.stringWidth(num,'H',12),y,num,'H',12,gold)
    c.linkRect('',str(dest),(43,740-y-6,498,740-y+15),thickness=0)
txt(47,392,'PARTS','H',11,mint)
txt(371,392,'CHAPTERS','H',10,mint)
txt(465,392,'PAGE','H',10,mint)
for i,title in enumerate(part_titles):
    y=414+i*21
    txt(47,y,numerals[i],'H',12,mint)
    entry(y,title,part_starts[i],part_starts[i])
    txt(390,y,ranges[i],'H',11,mint)
def reference_rows(t):
    records=[]
    for line in t.splitlines():
        if not line.startswith('|'):continue
        term,page,note=[v.strip() for v in line.strip('|').split('|')]
        if not page.isdigit():continue
        wrapped=['']
        for w in note.split():
            a=(wrapped[-1]+' '+w).strip()
            if pm.stringWidth(a,'R',12)>425:wrapped.append(w)
            else:wrapped[-1]=a
        records.append((term,int(page),wrapped))
    return records
def paginate_reference(items):
    batches=[[]];y=0
    for entry in items:
        dy=31+17*len(entry[2])
        if y+dy>540:batches.append([]);y=0
        batches[-1].append(entry);y+=dy
    return batches
terms,signs=(reference_rows(t) for t in supplement('reference.md'))
g_pages=paginate_reference(terms)
s_pages=paginate_reference(signs)
ref_start=workshop_start+len(lab_pages)
notation_start=ref_start+1+len(g_pages)
ref_batches=g_pages+s_pages
def ref_label(i):
    if i>=len(g_pages):return ['Vectors, matrices, lattices and complex numbers','Counting functions and series','Waves, sums and integrals','Integrals and sampling'][i-len(g_pages)]
    items=ref_batches[i]
    return items[0][0]+'  –  '+items[-1][0]
def ref_dest(i):return 'p'+str(ref_start+1+i)
def ref_page(i,menu=False):
    n=ref_start if menu else ref_start+1+i
    new_page(cream);c.bookmarkPage('p'+str(n))
    if menu:
        c.addOutlineEntry('Glossary and notation','p'+str(n),level=0,closed=True)
        txt(54,43,'REFERENCE    /    FIND A TERM OR SYMBOL','H',10,teal)
        txt(54,94,'Glossary and notation','B',22)
        txt(54,126,'Choose a range. Each entry links to a worked example or discussion.','R',12)
        y=156
        for j,batch in enumerate(ref_batches):
            if j in (0,len(g_pages)):
                txt(54,y,'Glossary' if j==0 else 'Notation','H',14,teal)
                y+=23
            txt(62,y,ref_label(j),'R',12,ink)
            txt(454,y,str(ref_start+j+1),'H',11,teal)
            c.linkRect('',ref_dest(j),(54,737-y,486,753-y),thickness=0)
            y+=21
        assert y<650
        txt(54,668,'Prerequisite map     '+str(map_start),'H',12,teal)
        c.linkRect('','p'+str(map_start),(54,65,250,87),thickness=0)
    else:
        tag='GLOSSARY' if i<len(g_pages) else 'NOTATION'
        if i in (0,len(g_pages)):c.addOutlineEntry(tag.title(),ref_dest(i),level=1,closed=True)
        c.addOutlineEntry(ref_label(i),ref_dest(i),level=2)
        txt(54,43,tag+'    /    SELECT AN ENTRY TO SEE IT IN USE','H',10,teal)
        txt(54,90,ref_label(i),'B',16)
        y=129
        for term,target,lines in ref_batches[i]:
            txt(54,y,term,'H',13,teal)
            txt(418,y,'Page '+str(target),'H',10,teal)
            c.linkRect('','p'+str(target),(53,735-y,485,754-y),thickness=0)
            y+=19
            for line in lines:
                txt(54,y,line,'R',12)
                y+=17
            y+=12
        assert y-29<683
    txt(54,FOOT,'WHAT SURVIVES TRANSFORMATION?','H',9,gray)
    foot(236,'Contents','toc3')
    foot(302,'Glossary','p'+str(ref_start))
    foot(370,'Notation','p'+str(notation_start))
    txt(465,FOOT,str(n),'H',11,teal)
print('Glossary, notation, pages',len(terms),len(signs),ref_start,notation_start,ref_start+len(ref_batches))

map_start=ref_start+1+len(ref_batches)
c.setFillColor(mint);c.rect(46,740-638,450,38,fill=1,stroke=0)
txt(59,624,'Contents by chapter','B',16,ink)
txt(419,624,'2–3','H',13,ink)
c.linkRect('','toc2',(46,102,496,140),thickness=0)
txt(47,663,'Chapters 1–19     /     2','H',12,gold)
txt(303,663,'Chapters 20–44     /     3','H',12,gold)
c.linkRect('','toc2',(43,67,230,95),thickness=0)
c.linkRect('','toc3',(295,67,498,95),thickness=0)

txt(47,708,'Acknowledgements and rights    /    869','H',11,mint)
c.linkRect('','publication',(44,26,329,47),thickness=0)
txt(362,708,'CC BY 4.0','H',10,mint)
txt(440,708,'Source','H',10,mint)
c.linkURL('https://creativecommons.org/licenses/by/4.0/',(356,26,425,47),relative=1,thickness=0)
c.linkURL('https://github.com/nemonesciat/Arithmetic-Tensor-Geometry',(434,26,494,47),relative=1,thickness=0)
sources={
    '[C]':'https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026',
    '[23]':'https://doi.org/10.1007/BF02165411',
    '[24]':'https://www.jirka.org/ra/realanal.pdf',
    '[25]':'https://press.princeton.edu/books/ebook/9781400831234/fourier-analysis-0',
    '[26]':'https://math.mit.edu/~jerison/103/handouts/fseries3.pdf',
    '[27]':'https://press.princeton.edu/books/hardcover/9780691113852/complex-analysis',
    '[28]':'https://dlmf.nist.gov/5.2',
    '[29]':'https://dlmf.nist.gov/20.7',
    '[30]':'https://dlmf.nist.gov/25.4',
    '[31]':'https://terrytao.wordpress.com/2021/02/12/246b-notes-4-the-riemann-zeta-function-and-the-prime-number-theorem/',
    '[32]':'https://arxiv.org/abs/math/9512211',
    '[33]':'https://github.com/openai/math/blob/main/history.md',
    '[21]':'https://www.numdam.org/item/10.1142/S1793744211000485.pdf#page=3',
    '[22]':'https://www.kurims.kyoto-u.ac.jp/EMIS/journals/BJMA/tex_v1_n1_a12.pdf#page=3',
    '[19]':'https://mathweb.ucsd.edu/~jmckerna/Teaching/17-18/Spring/104C/l_4.pdf#page=2',
    '[20]':'https://www-users.cse.umn.edu/~garrett/m/mfms/notes_2013-14/11_waveforms.pdf#page=11',
    '[18]':'https://kconrad.math.uconn.edu/blurbs/ugradnumthy/Zinotes.pdf',
    '[16]':'https://www.math.auckland.ac.nz/~sgal018/crypto-book/main.pdf#page=361',
    '[17]':'https://www.math.uni-duesseldorf.de/~zock/minkowski.pdf#page=2',
    '[15]':'https://www.maths.tcd.ie/~mascotn/teaching/2024/MAU34109/Poly.pdf#page=135',
    '[14]':'https://ecroot.math.gatech.edu/siegel.pdf#page=8',
    '[13]':'https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/README.md',
    '[12]':'https://web.williams.edu/Mathematics/sjmiller/public_html/BrownClasses/1/CountableAlgTran.pdf#page=27',
    '[10]':'https://stacks.math.columbia.edu/tag/030D',
    '[11]':'https://www.uibk.ac.at/media/filer_public/d1/08/d108fff3-bc75-4cd4-a9a1-aa19b5c10da5/agen.pdf#page=92',
    '[A]':'https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex',
    '[B]':'https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex',
    '[7]':'https://webpages.ciencias.ulisboa.pt/~pmduarte/teoria_ergodica/Birkhoff-Kingman.pdf',
    '[8]':'https://www.cs.columbia.edu/~toni/Courses/CC2026/LectureNotes/CC2026-matrixmult.pdf',
    '[9]':'https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/README.md',
    '[5]':'https://ocw.mit.edu/courses/18-225-graph-theory-and-additive-combinatorics-fall-2023/mit18_225_f23_lec_full.pdf',
    '[6]':'https://doi.org/10.4230/LIPIcs.CCC.2020.35',
    '[4]':'https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex',
    '[1]':'https://doi.org/10.2307/1968653',
    '[2]':'https://math.uwaterloo.ca/~mrubinst/openai_erh/openai-rh-guide.pdf',
    '[3]':'https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex',
}

pages=[]
for source in sorted((root/'chapters').glob('*.md')):
    heading,*parts=source.read_text(encoding='utf-8-sig').split('\n## ')
    pages.extend((({'45-':'WORKSHOP II','46-':'EPILOGUE','19z':'INTERLUDE I','23z':'INTERLUDE II','25z':'INTERLUDE III','29z':'INTERLUDE IV'}.get(source.name[:3],source.name[:2]))+'    /    '+heading.strip()[2:].upper(),part) for part in parts)
guide_start=292
guide=(root/'study-guide.md').read_text(encoding='utf-8-sig').split('\n## ')[1:]
pages[guide_start-4:guide_start-4]=list(('REVIEW OF CHAPTERS 1–17    /    '+str(i)+' OF '+str(len(guide)),part) for i,part in enumerate(guide,1))
assert len(pages)+4==review_index
pages.append(('','Review guides'))
pages.extend(('PART '+numerals[i]+('    /    CHAPTERS ' if '–' in ranges[i] else '    /    CHAPTER ')+ranges[i],part) for i,part in enumerate(part_pages))
pages.extend(('WORKSHOP I    /    BUILD A TEST AND PROVE ITS COST',part) for part in lab_pages)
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
for leaf in (2,3):
    new_page(cream);c.bookmarkPage('toc'+str(leaf))
    span='1–19' if leaf==2 else '20–44'
    c.addOutlineEntry('Contents   /   Chapters '+span,'toc'+str(leaf),level=0)
    txt(54,43,'WHAT SURVIVES TRANSFORMATION?     /     CHAPTERS '+span,'H',10,teal)
    txt(54,88 if leaf==2 else 84,'Contents' if leaf==2 else 'Contents, continued','B',26)
    txt(458,87,'PAGE','H',10,teal)
    y=115 if leaf==2 else 109
    for i in (range(5) if leaf==2 else range(5,9)):
        toc_line(y,numerals[i]+'   '+part_titles[i],part_starts[i],major=True)
        for first,tag,label in rows[i]:
            y+=20 if leaf==2 else 16.5
            if first in interludes:label='Interlude '+tag+'   ·   '+label;tag=''
            toc_line(y,label,first,tag)
        if i==3:
            y+=19;toc_line(y,'Review of Chapters 1–17',guide_start)
        y+=26 if leaf==2 else 20
    if leaf==2:
        txt(54,675,'Chapters 20–44, workshops and reference','B',15,teal)
        txt(478,675,'3','H',12,teal)
        c.linkRect('','toc3',(50,54,490,86),thickness=0)
    else:
        for j,(label,dest) in enumerate([('Workshop II',797),('Epilogue',814),('Review guides',review_index),('Workshop I',workshop_start),('Glossary and notation',ref_start),('Prerequisite map',map_start)]):
            x=54+(j%2)*228
            yy=y+3+(j//2)*19
            txt(x,yy,label,'H',12,teal)
            txt(x+176,yy,str(dest),'H',11,teal)
            c.linkRect('','p'+str(dest),(x-3,735-yy,x+201,754-yy),thickness=0)
        txt(54,y+60,'Notes and sources','H',12,teal)
        txt(230,y+60,str(map_start+1),'H',11,teal)
        txt(282,y+60,'Research editions','H',12,teal)
        txt(458,y+60,str(map_start+14),'H',11,teal)
        for x,dest in ((54,map_start+1),(282,map_start+14)):
            c.linkRect('','p'+str(dest),(x-3,676-y,x+201,694-y),thickness=0)
        assert y+60<687+EXTRA
    for x,label,key in [(54,'Cover','coverpage'),(162,'Chapters 1–19','toc2'),(298,'Chapters 20–44','toc3')]:
        txt(x,FOOT,label,'H',10,teal)
        c.linkRect('',key,(x-3,14-EXTRA,x+95,48-EXTRA),thickness=0)
    txt(478,FOOT,str(leaf),'H',11,teal)
def linked_line(row,y,page,color):
    txt(54,y,row,'R',13,color)
    for m in re.finditer(r'\b[Pp]age (\d+)|\[(?:\d+|A|B|C)\]',row):
        if m[1] and page==546 and m[1] in ('117','119','639'):continue
        if not m[1] and m[0] not in sources:continue
        x=54+sum(run[3] for run in text_runs(row[:m.start()],'R',13))
        txt(x,y,m[0],'R',13,teal)
        rect=(x,736-y,x+pm.stringWidth(m[0],'R',13),753-y)
        if m[1]:c.linkRect('','p'+m[1],rect,thickness=0)
        else:c.linkURL(sources[m[0]],rect,relative=1)

for n,(heading,page) in enumerate(pages,4):
    title,*blocks=page.strip().split('\n\n')
    new_page(cream);c.bookmarkPage(str(n));c.bookmarkPage('p'+str(n))
    if n==review_index:
        bg(ink)
        c.addOutlineEntry('Review guides for Parts I–IX',str(n),level=0,closed=True)
        txt(52,59,'END OF VOLUME I     /     CHAPTERS 1–44','H',11,mint)
        txt(50,128,'Review guides','B',37,cream)
        txt(53,173,'The hinged square closes Volume I.','B',16,gold)
        txt(53,204,'Each guide revisits one part through a worked problem and links','R',13,cream)
        txt(53,224,'back to its chapters. Workshop I and the reference pages follow.','R',13,cream)
        def index_link(y,caption,target,part=''):
            if part:txt(53,y,part,'H',12,mint)
            txt(97 if part else 53,y,caption,'B',14,cream)
            txt(457,y,str(target),'H',12,gold)
            c.linkRect('','p'+str(target),(48,731-y,489,758-y),thickness=0)
        for y in (279,539):
            c.setStrokeColor(teal);c.setLineWidth(1);c.line(53,740-y,482,740-y)
        txt(53,267,'PART','H',10,mint);txt(97,267,'REVIEW','H',10,mint);txt(454,267,'PAGE','H',10,mint)
        for j,label in enumerate(part_titles):index_link(301+j*28,label,guide_map+j,numerals[j])
        for j,(caption,target) in enumerate([('Workshop I. The rank of a divisibility test',workshop_start),('Workshop II. From a square to the zeta function',797),('Glossary and notation',ref_start),('Prerequisite map',map_start)]):
            index_link(566+j*26,caption,target)
        index_link(670,'Notes and sources',map_start+1)
        for x,caption,key in [(53,'Contents','toc3'),(163,'Chapter 44','787'),(352,'Epilogue','814')]:
            txt(x,704,caption,'H',10,mint)
            c.linkRect('',key,(x-3,23,x+pm.stringWidth(caption,'H',10)+4,51),thickness=0)
        txt(457,704,str(n),'H',11,gold)
        continue
    main=n<review_index
    menu=guide_map<=n<workshop_start
    if main:
        i=part_of(n)
        if n in part_starts:
            c.addOutlineEntry('Part '+numerals[i]+'   '+part_titles[i],str(n),level=0,closed=True)
        if n in (797,814):c.addOutlineEntry(heading,str(n),level=0,closed=True)
        if n in dict(sections) or n==guide_start:
            c.addOutlineEntry('Review of Chapters 1–17' if n==guide_start else ('Chapter '+str(int(heading[:2]))+'   '+dict(sections)[n] if heading[:2].isdigit() else heading),str(n),level=1,closed=True)
        c.addOutlineEntry(title,'p'+str(n),level=1 if n>=797 else 2)
    elif menu:
        i=n-guide_map
        c.addOutlineEntry('Review of Part '+numerals[i]+'   '+part_titles[i],str(n),level=1)
    else:
        if n==workshop_start:c.addOutlineEntry('Workshop I   Build a test and prove its cost',str(n),level=0,closed=True)
        c.addOutlineEntry(title,'p'+str(n),level=1)
    if main and heading[:2].isdigit():heading='CHAPTER '+str(int(heading[:2]))+heading[2:]
    if n in part_starts:
        c.setFillColor(ink);c.rect(0,674,540,66,fill=1,stroke=0)
        txt(54,25,'PART '+numerals[i],'H',12,gold)
        txt(132,25,part_titles[i],'B',15,cream)
        txt(54,50,heading,'H',10,mint)
    elif menu or n in (guide_start,workshop_start,797,814):
        c.setFillColor(teal);c.rect(0,681,540,59,fill=1,stroke=0)
        if menu:
            txt(54,36,'REVIEW GUIDE','H',13,cream)
            txt(187,36,heading,'H',10,cream)
            txt(419,36,str(i+1)+' OF 9','H',10,cream)
        else:txt(54,36,heading,'H',12,cream)
    else:txt(54,43,heading,'H',10,teal)
    # Keep the title and the first paragraph together below the opening band.
    inset=28 if n in part_starts else 15 if menu or n in (guide_start,workshop_start,797,814) else 0
    # Keep single-line headings inside the 432-point text column.
    heading_size=min(18 if menu and i==6 else 22,432/pm.stringWidth(title,'B',1))
    txt(54,94+inset,title,'B',heading_size)
    if n==review_index-1:
        c.setFillColor(ink);c.rect(0,-EXTRA,540,48,fill=1,stroke=0)
        txt(54,FOOT+1,'END OF VOLUME I','H',10,gold)
    elif menu:
        txt(54,FOOT,'All review guides','H',10,teal)
        c.linkRect('',str(review_index),(50,14-EXTRA,175,48-EXTRA),thickness=0)
    else:txt(54,FOOT,'WHAT SURVIVES TRANSFORMATION?','H',9,gray)
    txt(465,FOOT,'%02d'%n,'H',11,cream if n==review_index-1 else teal)
    def foot(x,caption,dest):
        txt(x,FOOT,caption,'H',10,mint if n==review_index-1 else teal)
        c.linkRect('',dest,(x-4,14-EXTRA,x+pm.stringWidth(caption,'H',10)+4,46-EXTRA),thickness=0)
    foot(231,'Contents','toc2' if (main or menu) and i<5 else 'toc3')
    if n==review_index-1:foot(293,'Review guides',str(review_index))
    elif 797<=n<814:foot(293,"Solutions" if n<805 else "Problems","p805" if n<805 else "p798")
    elif main or menu:
        foot(293,'Review guide' if main else 'Read part',str(guide_map+i if main else part_starts[i]))
    else:foot(293,'Workshop',str(workshop_start))
    foot(378,'Glossary','p'+str(ref_start))
    y=132+inset
    if menu:
        for first,tag,chapter_title in rows[i]:
            hue=rust if first in interludes else teal
            txt(54,y,tag,'H',11,hue)
            txt(85,y,chapter_title,'H',12,ink)
            txt(459,y,str(first),'H',11,hue)
            c.linkRect('',str(first),(50,737-y,490,753-y),thickness=0)
            y+=17 if i in (5,8) else 19
        c.setStrokeColor(teal);c.setLineWidth(.65);c.line(54,740-y+6,486,740-y+6)
        y+=16
    for s in blocks:
        if s.startswith('!'):
            d=draw(s.split('/')[-1].split('.')[0])
            renderPDF.draw(d,c,55,740-y-d.height+12);y+=d.height+22
        elif s.startswith('### '):
            txt(54,y+3,s[4:],'H',15,teal)
            for m in re.finditer(r'\b[Pp]age (\d+)',s[4:]):
                x=54+pm.stringWidth(s[4:4+m.start()],'H',15)
                c.linkRect('','p'+m[1],(x,733-y,x+pm.stringWidth(m[0],'H',15),750-y),thickness=0)
            y+=29
        elif s.startswith('> ') and any(t in s for t in ('∫₀∞','∫₁ˣ','∫₁∞','∫₁ᴰ')):
            marker=next(t for t in ('∫₀∞','∫₁ˣ','∫₁∞','∫₁ᴰ') if t in s)
            left,right=s[2:].split(marker)
            lo,hi={'∫₀∞':('0','∞'),'∫₁ˣ':('1','x'),'∫₁∞':('1','∞'),'∫₁ᴰ':('1','D')}[marker]
            w1=sum(u[3] for u in text_runs(left,'B',15))
            w2=sum(u[3] for u in text_runs(right,'B',15))
            xx=270+(w1-w2-25)/2
            assert xx-w1>51
            if left:txt(xx-w1,y+6,left,'B',15,teal)
            txt(xx,y+9,'∫','Math',24,teal)
            txt(xx+13,y-5,hi,'Math' if hi=='∞' else 'R',10,teal)
            txt(xx+10,y+13,lo,'R',10,teal)
            txt(xx+25,y+6,right,'B',15,teal)
            y+=45
        elif s.startswith('> F(b) − F(a) = ∫'):
            txt(158,y+6,'F(b) − F(a) =','B',15,teal)
            txt(270,y+9,'∫','Math',24,teal)
            txt(283,y-5,'b','R',10,teal);txt(280,y+13,'a','R',10,teal)
            txt(296,y+6,'F′(t) dt.','B',15,teal);y+=45
        elif s.startswith('> A(x) = ∫₀ˣ') or s.startswith('> A(x + h) − A(x) = ∫ₓ'):
            first=s.startswith('> A(x) =')
            xx=252 if first else 285
            left='A(x) =' if first else 'A(x + h) − A(x) ='
            txt(xx-8-pm.stringWidth(left,'B',15),y+6,left,'B',15,teal)
            txt(xx,y+9,'∫','Math',24,teal)
            txt(xx+13,y-5,'x' if first else 'x + h','R',10,teal)
            txt(xx+10,y+13,'0' if first else 'x','R',10,teal)
            txt(xx+(25 if first else 46),y+6,'f(t) dt.','B',15,teal)
            y+=45
        elif s.startswith('> ') and len(s)<70:
            face='Math' if '⊗' in s else 'B'
            display_size=min(15,432/sum(r[3] for r in text_runs(s[2:],face,1)))
            txt(270,y+4,s[2:],face,display_size,teal,True);y+=40
        else:
            call=s.startswith('> ')
            a=''
            words=re.findall(r'\b[Pp]age \d+\S*|\S+',s.removeprefix('> '))
            for b in words+['END']:
                if b=='END' or pm.stringWidth(a+' '+b,'R',13)>431:
                    linked_line(a,y,n,teal if call else ink)
                    y+=20;a=''
                a=(a+' '+b).strip()
            y+=12
    print(n,y-31)
    assert y-31<683+EXTRA
ref_page(0,True)
for j in range(len(ref_batches)):ref_page(j)
new_page(cream);c.bookmarkPage('p'+str(map_start))
c.addOutlineEntry('Prerequisite map','p'+str(map_start),level=0)
txt(54,43,'PREREQUISITE MAP    /    SELECT A GOAL OR A REVIEW PAGE','H',10,teal)
txt(54,92,'Where should I start?','B',22)
txt(54,124,'For the full course, begin on page 4. To enter at a later point, try a','R',12)
txt(54,141,'question below. Follow the goal if ready, or revisit the pages at right.','R',12)
y=182
for row in first_volume('prerequisites.md').splitlines():
    if not row.startswith('|'):continue
    goal,review,dest,check=[v.strip() for v in row.strip('|').split('|')]
    if not dest.isdigit():continue
    txt(54,y,goal,'H',13,teal)
    c.linkRect('','p'+dest,(53,735-y,310,754-y),thickness=0)
    for j,num in enumerate(reversed(review.split(', '))):
        x=455-j*40
        txt(x,y,num,'H',11,rust)
        c.linkRect('','p'+num,(x-3,735-y,x+27,754-y),thickness=0)
    txt(54,y+19,check,'R',12)
    y+=46
foot(236,'Contents','toc3')
foot(302,'Glossary','p'+str(ref_start))
foot(370,'Notation','p'+str(notation_start))
txt(465,FOOT,str(map_start),'H',11,teal)
txt(54,684,'Notes and sources     '+str(map_start+1),'H',12,teal)
c.linkRect('','p'+str(map_start+1),(53,51,270,71),thickness=0)
notes=supplement('reading-notes.md')
assert len(notes)==17 and map_start==851
for j,leaf in enumerate(notes):
    n=map_start+1+j
    title,body=leaf.strip().split('\n',1)
    new_page(cream);c.bookmarkPage('p'+str(n))
    c.addOutlineEntry('Notes and sources' if j==0 else title,'p'+str(n),level=int(j>0))
    txt(54,43,'VOLUME I     /     '+('NOTES AND SOURCES' if j==0 else 'READING NOTES' if j<10 or j>=14 else 'SOURCES AND ATTRIBUTION'),'H',10,teal)
    txt(54,91,title,'B',21)
    y=127
    for block in body.strip().split('\n\n'):
        if block.startswith('### '):
            txt(54,y,block[4:],'H',15,teal);y+=30;continue
        if j==0 and block.startswith('I    '):
            for k,entry in enumerate(notes[1:10],1):
                head=entry.splitlines()[0].split('    ',1)
                txt(54,y,head[0],'H',12,teal);txt(93,y,head[1],'B',13)
                txt(452,y,str(n+k),'H',12,teal)
                c.linkRect('','p'+str(n+k),(50,735-y,481,754-y),thickness=0)
                y+=25
            y+=8;continue
        row=''
        for word in re.findall(r'\b[Pp]age \d+\S*|\S+',block)+[None]:
            if word is None or pm.stringWidth(row+' '+word,'R',13)>429:
                linked_line(row,y,n,ink)
                y+=20;row=''
            if word:row=(row+' '+word).strip()
        y+=12
    if j==0:
        for k,label in enumerate(('Geometry','Analysis','Primes','Research')):
            x=54+108*k
            txt(x,y,label,'H',12,teal)
            c.linkRect('','p'+str(n+10+k),(x-2,735-y,x+88,754-y),thickness=0)
        y+=31
    print(n,y-31)
    assert y-31<683+EXTRA
    foot(54,'Contents','toc3');foot(158,'All notes','p852');foot(259,'Sources','p862');foot(365,'Glossary','p831')
    txt(465,FOOT,str(n),'H',11,teal)
from publication import publication_page
publication_page(c, 'I', '0.55a', 869, 'toc2')
c.save()
