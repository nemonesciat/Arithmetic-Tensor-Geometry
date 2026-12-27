from pathlib import Path
import sys, math, os, re
os.chdir(Path(__file__).resolve().parent)

from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
for f,n in zip('gbisuhx',['georgia','georgiab','georgiai','segoeui','segoeuib','seguisym','cambria']):
 if f!='x':pm.registerFont(TTFont(f,'C:/Windows/Fonts/'+n+'.ttf'))
ink='#172E36';teal='#08655E';rust='#AC4529';grey='#46646B';paper='#FCF9F0';pale='#E7EFE9';gold='#D8A03D'
c=canvas.Canvas('Synthetic-arithmetic-cohomology.pdf',pagesize=(500,780))
c.setTitle('Synthetic arithmetic cohomology | Eight calculations')
c.setAuthor('Ben Krueger, curator • OpenAI Codex, text and calculations')
def line(x,y,X,Y,col=grey,w=.65):
 c.setLineWidth(w);c.setStrokeColor(HexColor(col));c.line(x,780-y,X,780-Y)
def box(x,y,w,h,col):
 c.setFillColor(HexColor(col));c.rect(x,780-y-h,w,h,fill=1,stroke=0)
def dot(x,y,r,col):
 c.setFillColor(HexColor(col));c.circle(x,780-y,r,fill=1,stroke=0)
missing=set()
def runs(s,f):
 out=[]
 for a in s:
  k=next((z for z in [f,'h','s','g'] if ord(a) in pm.getFont(z).face.charWidths),None)
  if not k:missing.add(a);k=f
  if out and out[-1][0]==k:out[-1][1]+=a
  else:out.append([k,a])
 return out
def width(s,f,n):return sum(pm.stringWidth(a,k,n) for k,a in runs(s,f))
def tx(x,y,s,n=11,f='g',col=ink,align=0):
 x-=align*width(s,f,n)
 if x<0 or x+width(s,f,n)>499:print('overflow',s)
 c.setFillColor(HexColor(col))
 for k,a in runs(s,f):
  c.setFont(k,n);c.drawString(x,780-y,a);x+=pm.stringWidth(a,k,n)
def mid(x,y,s,n=10,f='u',col=ink):tx(x,y,s,n,f,col,.5)
def wrap(s,n,f,w):
 a=['']
 for v in s.split():
  t=(a[-1]+' '+v).strip()
  if width(t,f,n)>w:a.append(v)
  else:a[-1]=t
 return a
def plot(i,y):
 def t(x,v,s,n=10,f='u',color=ink):mid(x,y+v,s,n,f,color)
 def l(x,v,X,V,col=grey,w=.8):line(x,y+v,X,y+V,col,w)
 def d(x,v,col=teal):dot(x,y+v,3,col)
 def panel(x):box(x-98,y+4,196,103,pale)
 if i==1:
  for x,a in [(141,3),(359,17)]:
   panel(x)
   l(x-84,77,x+84,77);l(x,12,x,82)
   for j in range(-75,75):l(x+j,77-a*(j/40)**2,x+j+1,77-a*((j+1)/40)**2,teal,1.8)
   d(x,77,rust);t(x,97,str(a)+'t²      order 2',10,'g')
 elif i==2:
  for x,z in [(141,-5),(359,-4)]:
   panel(x)
   for X,V,u,v,s,dx,dy in [(-44,66,0,18,'2',-12,-2),(0,18,44,66,'3',12,-2),(44,66,-44,66,str(z),0,13)]:
    l(x+X,V,x+u,v,teal,1.4);d(x+X,V)
    for sign in (1,-1):
     h=(X+u)/2;k=(V+v)/2
     l(x+h,k,x+h+(X-u)*.09+sign*(v-V)*.05,k+(V-v)*.09+sign*(X-u)*.05,teal,1.3)
    t(x+h+dx,k+dy,s,10,'g')
   for dx,dy,s in [(-55,70,'A'),(0,13,'B'),(55,70,'C')]:t(x+dx,dy,s,8)
   t(x,98,'sum 0    compatible' if z==-5 else 'sum 1    obstruction',10,'u',teal if z==-5 else rust)
 elif i==3:
  for x in [141,359]:
   box(x-80,y+8,160,76,pale)
   for j in range(1,5):
    l(x-80+j*32,8,x-80+j*32,84,'#BFD2CA');l(x-80,8+j*15.2,x+80,8+j*15.2,'#BFD2CA')
   if x==141:l(x-80,84,x+80,8,teal,2.2)
   else:l(x-16,8,x-16,84,rust,2);l(x-80,53.6,x+80,53.6,rust,2)
   t(x,101,'Diagonal     χ = 4' if x==141 else 'Two fibers     χ = 6')
 elif i==4:
  t(250,12,'ONE ZERO   /   WEIGHT DIVIDED BY |P(ρ)|²',9,'u',grey)
  for n in range(3):
   v=85-30*n;l(74,v,436,v,'#C0D1C9');t(60,v+3,str(n))
  def w(j):return 55-30*math.cos(math.pi*j/180)
  for j in range(360):l(74+j,w(j),75+j,w(j+1),teal,2)
  for j,s in enumerate(['0','π/2','π','3π/2','2π']):d(74+j*90,w(90*j),rust);t(74+j*90,101,s)
  t(458,101,'uγ',9,'i')
 elif i==5:
  for x in [141,359]:
   panel(x);l(x,13,x,82);l(x-84,67,x+84,67,rust,3)
   if x==141:l(x-84,67,x+84,67,teal,1.5)
   else:l(x-14,81,x+51,16,teal,2)
   d(x,67);t(x-52,24,'y = 0',10,'i',rust)
   t(x,99,'(x, 0)     entire line' if x==141 else '(x, x)     origin only')
 elif i in (6,8):
  rows=([['p = 2,  Sha trivial','m = 1','2','3','4'],['M = Z / 4Z','2','4','4','4'],['M = Z','2','4','8','16']] if i==6 else [['Place','Real','2','3','Other primes'],['Size of 12','12','1/4','1/3','1']])
  xs=[122,232,294,355,423] if i==6 else [95,183,251,320,412]
  for j,row in enumerate(rows):
   box(36,y+7+29*j,428,28,teal if not j else pale)
   for x,s in zip(xs,row):t(x,25+29*j,s,10,'u' if not j else 'g',paper if not j else ink)
  if i==8:t(250,89,'12 × 1/4 × 1/3 = 1',12,'i',rust)
  else:t(250,109,'Finite index and missing rank agree through level two.',10,'i',grey)
 elif i==7:
  for x,a,b in [(141,2,1),(359,8,2)]:
   panel(x);t(x,22,'Free basis' if a==2 else 'First point doubled',10,'u',teal)
   for dx,sgn in [(-38,1),(38,-1)]:
    l(x+dx,32,x+dx,75);l(x+dx,32,x+dx+6*sgn,32);l(x+dx,75,x+dx+6*sgn,75)
   for j,n in enumerate([a,b,b,3]):t(x-16+32*(j%2),49+20*(j//2),str(n),13,'g')
   t(x,95,'det = '+str(3*a-b*b),11,'i',rust)
pages=Path('text.txt').read_text('utf8').strip().split('\n\n')
for i,page in enumerate(pages,1):
 title,src,*paras=page.splitlines()
 box(0,0,500,780,paper)
 tx(36,29,'ATG    /    SYNTHETIC ARITHMETIC COHOMOLOGY',9.2,'u',teal)
 tx(464,29,['I   /   COHOMOLOGY','II   /   TWO AXES','III   /   LOCAL DATA','IV   /   VOLUME'][(i-1)//2],8.6,'u',grey,1)
 line(36,39,464,39,teal)
 tx(36,81,'%02d'%i,23,'g',rust)
 tx(80,81,title,min(24,381/width(title,'g',1)),'g',ink)
 c.bookmarkPage(str(i));c.addOutlineEntry(title,str(i))
 def layout(n,render):
  y=101
  for p in paras:
   if p=='*':
    if render:plot(i,y)
    y+=120
   elif p[0]=='#':
    if render:tx(36,y+13,p[1:],13,'b',teal)
    y+=22
   elif p[0]=='=':
    if render:mid(250,y+16,p[1:],min(n+1.5,423/width(p[1:],'g',1)),'g',rust)
    y+=30
   else:
    f='i' if p.startswith('~') else 'g'
    for a in wrap(p.lstrip('~'),n,f,427):
     if render:tx(36,y+n,a,n,f,grey if f=='i' else ink)
     y+=n*1.36
    y+=7
  return y
 n=12.4
 while True:
  if layout(n,False)<=(691 if i==8 else 727):break
  n-=.1
 end=layout(n,True);print(i,round(n,1),round(end))
 line(36,733,464,733,grey,.45)
 label,url=src.split('|')
 tx(36,751,label,9.1,'u',teal)
 if i==8:
  tx(36,714,'Part IV   /   Absolute comparison',9.1,'u',teal)
  c.linkURL('https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/build/main.tex#L340-L352',(36,60,205,78),relative=0)
 c.linkURL(url,(35,24,430,42),relative=0)
 tx(464,751,f'{i}   /   8',9,'u',rust,1)
 c.showPage()
c.save()
print('missing',missing)