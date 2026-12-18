from pathlib import Path
import sys
import xml.etree.ElementTree as ET
dest=Path(__file__).resolve().parent
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from io import BytesIO
for f,w in [('R','georgia'),('I','georgiai'),('B','georgiab'),('H','segoeuib'),('M','cambria')]:
 pm.registerFont(TTFont(f,'C:/Windows/Fonts/'+w+('.ttc' if f=='M' else '.ttf'),subfontIndex=int(f=='M')))
ink='#142F42';teal='#006B68'
def T(s,z=17,f='M',dy=0):
 return (pm.stringWidth(s,f,z),[(0,dy,f,z,s)])
def I(s,z=17,dy=0):return T(s,z,'I',dy)
def join(*args):
 w=0;v=[]
 for a in args:
  if isinstance(a,(float,int)):w+=a;continue
  v.extend((x+w,*r) for x,*r in a[1]);w+=a[0]
 return w,v
def stack(w,*args):
 return w,[(x+(w-b[0])/2,y+d,*r) for b,d in args for x,y,*r in b[1]]
def show(b,x,y,col=ink):
 if not active:return
 c.setFillColor(HexColor(col));c.setStrokeColor(HexColor(col))
 for u,v,f,z,s in b[1]:
  if f=='-':c.setLineWidth(.83);c.line(x+u,792-y+v,x+u+z,792-y+v)
  else:c.setFont(f,z);c.drawString(x+u,792-y+v,s)
import re, math
ink='#172b38';teal='#006960';rust='#ad4024';grey='#506577'
def line(x,y,u,v,col=grey,l=.6):
 c.setStrokeColor(HexColor(col));c.setLineWidth(l);c.line(x,792-y,u,792-v)
def label(x,y,s,z=9,f='H',col=teal):show(T(s,z,f),x,y,col)
def svg(name,y,w):
 root=image(name)
 scale=w/float(root.get('width'));h=scale*float(root.get('height'))
 c.saveState();c.translate(L+(476-w)/2,792-y-h);c.scale(scale,scale)
 for obj in root.iter():
  tag=obj.tag.split('}')[-1]
  if tag in ('svg','title','desc','clipPath','g') or not obj.get('style'):continue
  st=dict(a.strip().split(':',1) for a in obj.get('style').split(';') if a.strip())
  def rgb(k,fn):
   s=st.get(k,'none')
   if s.strip()=='none':return 0
   fn(*(float(q)/100 for q in re.findall(r'([\d.]+)%',s)));return 1
  sf=dict(stroke=rgb('stroke',c.setStrokeColorRGB),fill=rgb('fill',c.setFillColorRGB))
  c.setLineWidth(float(st.get('stroke-width','1')))
  def vals(keys):return [float(obj.get(k)) for k in keys.split()]
  if tag=='text':
   c.setFont('H',float(st['font-size'].strip().replace('px','')))
   xx,yy=vals('x y');
   for dx,dy,ff,zz,ss in box(obj.text or '',c._fontsize,'H',False)[1]:c.setFont(ff,zz);c.drawString(xx+dx,yy+dy,ss)
  elif tag=='rect': c.rect(*vals('x y width height'),**sf)
  elif tag=='ellipse':
   x,v,rx,ry=vals('cx cy rx ry');c.ellipse(x-rx,v-ry,x+rx,v+ry,**sf)
  elif tag=='circle':c.circle(*vals('cx cy r'),**sf)
  elif tag in ('path','polygon'):
   raw=obj.get('points') or obj.get('d')
   assert not re.search('[A-KN-Y]',raw),raw
   p=c.beginPath();v=list(map(float,re.findall(r'-?[\d.]+',raw)))
   p.moveTo(*v[:2])
   for j in range(2,len(v),2):p.lineTo(*v[j:j+2])
   if tag=='polygon' or raw.endswith('Z'):p.close()
   c.drawPath(p,**sf)
  else:raise ValueError(tag)
 c.restoreState()
 return h


import zipfile,functools,csv,collections,time
from pypdf import PdfReader,PdfWriter,Transformation
from pypdf.generic import NameObject
repo=Path(sys.argv[1]).resolve()
V=int(sys.argv[2]);roman=['','I','II'][V]
src=repo/('volume-ii' if V==2 else '')
original=src/('Volume-II.pdf' if V==2 else 'First-Course.pdf')
out=dest/('ATG-Volume-'+roman+'.pdf')
archive=zipfile.ZipFile(dest/'sources.zip')
@functools.lru_cache(40)
def image(n):
 data=archive.read(f'{V}/{n}.svg')
 if V==2 and n=='trial1593':
  data=data.decode('utf8').replace('δT','ωT').encode('utf8')
 return ET.fromstring(data)
pm.registerFont(TTFont('S','C:/Windows/Fonts/seguisym.ttf'))
glyphs={f:pm.getFont(f).face.charToGlyph for f in ['R','B','H','M','S','I']}
miss=set()
@functools.lru_cache(100000)
def box(s,z,font='R',math=True):
 a=[];last=None
 for g in s:
  f=font
  if math and (g in '∑√∫∏⊕⊗∧‖≈≤≥≠∞⟨⟩⊥≡' or (font=='M' and g.isdigit())):f='M'
  if ord(g) not in glyphs[f]:
   f=next((k for k in ['M','S','R'] if ord(g) in glyphs[k]),'R')
   if ord(g) not in glyphs[f]:miss.add(g)
  if f!=last:a.append([f,'']);last=f
  a[-1][1]+=g
 return join(*(T(v,z,f) for f,v in a))
@functools.lru_cache(50000)
def base_token(s,z,mode):
 if mode in ['B','H','R']:return box(s,z,mode)
 pieces=[]
 for m in re.finditer(r'[_^](?:\([^()]+\)|[a-zA-Z0-9α-ω]+)|[a-zA-Z]+|[^a-zA-Z_^]+|.',s):
  t=m[0]
  if t[0] in '_^' and len(t)>1:
   q=t[1:];q=q[1:-1] if q.startswith('(') else q
   pieces.append(stack((b:=box(q,z*.73,'I' if q.isalpha() and len(q)==1 else 'M'))[0],(b,z*(.46 if t[0]=='^' else -.22))))
  else:
   f='M' if mode=='eq' else 'R'
   if re.fullmatch('[a-zA-Z]',t) and (mode=='eq' or t not in ('a','A','I')):f='I'
   if (mode=='eq' or t in 'Th MS ac bd im mx ab bc cd ad xy uv rs aj bj nk jk mn pq rs st wx yz jk ax by bx ay cx dx dy xt tx fx ix iy iz iz nt it ij ji nm xy jk lm pq pu vx uw abcd abc abd bcd acd xy ijk xyz'.split()) and t.isalpha() and (len(t)==2 or t in ('abc','abcd','xyz','ijk')) and t not in ['if','or','of','in','to','is','at','on','by','as','an']:f='I'
   pieces.append(box(t,z,f))
 return join(*pieces)
def endscript(t,pos):
 if t[pos] in '([':
  close={'(':')','[':']'};stack=[]
  for j in range(pos,len(t)):
   if t[j] in close:stack.append(close[t[j]])
   elif t[j] in ')]':
    if stack.pop()!=t[j]:raise ValueError(t)
    if not stack:return j+1
  raise ValueError(t)
 m=re.match(r'[0-9]+|[a-zA-Zα-ω]',t[pos:])
 if not m:raise ValueError(t)
 return pos+len(m[0])
def lex(t):
 j=0
 while j<len(t):
  if t[j] in '^_' and not t.startswith('_checks.py',j):
   stop=endscript(t,j+1);s=t[j+1:stop]
   yield t[j],s[1:-1] if s[0] in '([' else s
   j=stop
  else:
   start=j;j+=1
   while j<len(t) and t[j] not in '^_':j+=1
   yield '',t[start:j]
def words(t):
 # Keep whitespace inside scripts in one typographic unit.
 a=''.join((k+'('+s.replace(' ','\u2007')+')' if k else s) for k,s in lex(t))
 for m in re.finditer(r'[^ \t\r\n]+',a):
  yield m[0].replace('\u2007',' '),m.start()>1 and a[m.start()-2:m.start()]=='  '
def typeset(t,z,mode,depth=0):
 seq=[]
 for kind,s in lex(t):
  if kind:
   q=typeset(s,z*(.73 if not depth else .78),mode,depth+1)
   shift=(.46 if kind=='^' else -.22)*z
   if kind=='^' and seq and seq[-1][1]:
    prev=seq[-1][1][-1][4]
    if prev.endswith('T'):seq.append(.115*z)
    elif prev.endswith('t') and s.startswith(('p','q')):seq.append(.065*z)
   seq.append(stack(q[0],(q,shift)))
  elif depth:
   seq.append(box(s,z,'I' if s.isalpha() and len(s)==1 else 'M'))
  elif '_checks.py' in t:
   seq.append(box(s,z,'R'))
  elif s in ('∫₀∞','∫₁∞'):
   lower=base_token(s[1],z,mode);upper=box('∞',z*.72,'M')
   seq.append(join(base_token('∫',z,mode),stack(max(lower[0],upper[0]),(lower,0),(upper,z*.485))))
  elif s.startswith('M(i,j)'):
   seq.append(join(base_token('M',z,mode),.125*z,base_token('(i,',z,mode),.17*z,base_token('j)',z,mode),typeset(s[6:],z,mode) if s[6:] else (0,[])))
  elif s.startswith('M(f'):seq.append(join(base_token('M',z,mode),.115*z,base_token('(',z,mode),.115*z,base_token(s[2:],z,mode)))
  elif s.startswith('M('):seq.append(join(base_token('M',z,mode),.125*z,base_token(s[1:],z,mode)))
  else:seq.append(base_token(s,z,mode) if s else (0,[]))
 return join(*seq)
def regression():
 for s,expected in [('t^2V',[('','t'),('^','2'),('','V')]),('t^3fff',[('','t'),('^','3'),('','fff')]),('10^((n + 1)!)',[('','10'),('^','(n + 1)!')]),('H_(floor(x))',[('','H'),('_','floor(x)')]),('v^[(1−s)/2]',[('','v'),('^','(1−s)/2')])]:
  assert list(lex(s))==expected
 assert ''.join(q[-1] for q in typeset('closing_checks.py',10,'body')[1])=='closing_checks.py'
 assert typeset('p_i^(h_i)',10,'body')[1][-1][1]>0
 assert list(words('q^(n + 1) = x'))[0][0]=='q^(n + 1)'
regression()

from refs import keys,refs,origins
from edit import revise
def token(s,z,mode):
 if mode in ['R','B','H']:return box(s,z,mode)
 return typeset(s,z,mode)
def wrap(s,w,z,mode='body'):
 result=[];row=[];width=0
 for t,wide in (words(s) if mode in ('body','eq') else ((a,False) for a in s.split())):
  b=token(t,z,mode);pad=z*(1.2 if wide and mode=='eq' else .255)
  if width+pad+b[0]>w and row:result.append(row);row=[];width=0
  if b[0]>w:
   zz=z*w/b[0]*.99
   assert zz>7,t
   b=token(t,zz,mode)
  if row:width+=pad
  row.append((width,b,t));width+=b[0]
 if row:result.append(row)
 return result
def size(row):return row[-1][0]+row[-1][1][0] if row else 0
def paint(row,x,y,col=ink,refs=False):
 for dx,b,t in row:
  matches=re.findall(r'(?<!·)§([RIWEV·X0-9]+\.\d+)',t)
  for j,key in enumerate(matches):
   target=origins[V,key]
   x0=x+dx+b[0]*j/len(matches)
   if active:c.linkRect('',str(target),(x0,789-y,x0+b[0]/len(matches),803-y),thickness=0)
  show(b,x+dx,y,teal if matches else col)
def fit(s,x,y,w,z,f='H',col=teal):
 b=box(s,z,f);show(box(s,min(z,z*w/max(1,b[0])),f),x,y,col)
def link(target,x,y,w):c.linkRect('',target,(x,788-y,x+w,804-y),thickness=0)
def header(key,title):
 global L,S,y,side
 pg=c.getPageNumber();L,S=(62,32) if pg%2==0 else (74,486)
 fit('ARITHMETIC TENSOR GEOMETRY',32,32,240,9)
 fit('VOLUME '+roman+'     /     '+key.upper(),409,32,170,9)
 line(32,42,580,42,ink,.8)
 label(32 if pg%2==0 else 550,762,str(pg).zfill(2),11,'B',ink)
 fit(title.upper(),75,762,270,8.5,'H',grey);fit('CONTENTS',478,762,58,8.5);link('toc',478,762,57)
 y=62;side=65
def finishpage():
 if folios:
  label(358,762,'§'+keys[V,folios[0]]+('–§'+keys[V,folios[-1]] if folios[-1]!=folios[0] else ''),8.4,'H',grey)
 folios.clear()
 c.showPage()
folios=[]
def mark(s):
 def repl(m):
  return m[1]+'@'+m[2]
 return re.sub(r'(\b[Pp]ages? )(\d+(?:[–-]\d+)?)',repl,s)
def buildblock(t):
 kind='p';z=11.25;lead=15.6;extra=8;mode='body';w=476
 if t.startswith('!['):
  alt,n=re.fullmatch(r'!\[(.*?)\]\(figures/(.*?).svg\)',t).groups()
  r=image(n);fw=389;h=fw*float(r.get('height'))/float(r.get('width'))
  caption=wrap(alt,443,9.25,'R')
  return 'fig',h+19+11.5*len(caption),(n,fw,caption,alt)
 if t.startswith('|'):
  rows=[list(map(str.strip,r.strip('| ').split('|'))) for r in t.splitlines() if not re.fullmatch(r'[\s|:-]+',r)]
  return 'table',len(rows)*17+12,rows
 if t.startswith('### '):kind='sub';t=t[4:];z=12;lead=16;extra=11;mode='B'
 elif t.startswith('> '):
  t=t[2:]
  if '?' in t or len(re.findall('[a-zA-Z]{4,}',t))>3:kind='call';mode='body';w=450;extra=16
  else:kind='eq';mode='eq';w=428;z=14;lead=19;extra=17
 elif t.startswith('['):kind='source';mode='R';z=10;lead=14
 if kind in ['p','call','eq']:t=re.sub(r'(?<![a-zA-Z])-(?=\d)|(?<= )-(?= )','−',t)
 if kind=='eq' and re.match(r'^d [^=]+ / d [^=]+ = ',t):
  lhs,rhs=t.split(' = ',1);a,b=lhs.split(' / ',1)
  def expr(x):
   return join(*[token(v,13,'eq') if v!=' ' else 3.2 for v in re.split('( )',x)])
  n,d=expr(a),expr(b);ww=max(n[0],d[0])+5
  formula=join(stack(ww,(n,8),(d,-10),((ww,[(0,3,'-',ww,'')]),0)),expr(' = '+rhs))
  if formula[0]<370:return 'fraction',55,formula
 rows=wrap(t,w,z,mode)
 return kind,len(rows)*lead+extra,(rows,lead,t)
files=sorted(n for n in archive.namelist() if n.startswith(str(V)+'/') and n.endswith('.md'))
if V==1:files.insert(17,files.pop())
first=4 if V==1 else 5;end=869 if V==1 else 1683;old=first
chapters=[];inter=0
for file in files:
 t,*sects=archive.read(file).decode('utf-8-sig').strip().split('\n## ')
 title=t.strip()[2:];f=file.split('/')[1]
 if f.startswith('study'):key='Review'
 elif f[2]!='-':
  inter+=1;key='Interlude '+['','I','II','III','IV','V','VI'][inter]
  if V==2:title=sects[0].splitlines()[0]
 elif V==1 and f[:2] in ('45','46'):key='Workshop II' if f[:2]=='45' else 'Epilogue'
 else:key='Chapter '+str(int(f[:2]))
 seq=[]
 for sect in sects:
  h,*blocks=re.split(r'\n\s*\n',sect.strip())
  seq.append((old,h,blocks));old+=1
 chapters.append((key,title,revise(V,key,seq)))
assert old==(816 if V==1 else 1683)
tocpages=math.ceil(len(chapters)/29)
stats=collections.Counter();flags=[];ledger=[];issues=[]
def render(draw):
 global c,y,side,flags
 globals()['active']=draw
 c=Canvas(str(dest/f'temp{V}.pdf') if draw else BytesIO(),pagesize=(612,792),pageCompression=1)
 c.setTitle('What Survives Transformation?   /   Volume '+roman+'   /   Layout proof')
 front(draw)
 for key,title,seq in chapters:
  header(key,title);eq=0;prefix=keys[V,seq[0][0]].split('.')[0]
  if draw:c.addOutlineEntry(key+'   '+title,str(seq[0][0]),level=0)
  for ix,(orig,h,blocks) in enumerate(seq):
   flags=[]
   if not draw:flags=[]
   parsed=[buildblock(re.sub(r'\[([Pp]ages? [0-9–-]+) \((?:interlude after )?Chapter [0-9]+\)\]\([^)]+\.md\)',r'\1',b.strip())) for b in blocks if b.strip() and not b.startswith('|')]
   opening=ix==0
   ht=0 if opening else 35
   if not opening and (y+ht+max(85,parsed[0][1] if parsed else 0)>740 or side>680):
    finishpage();header(key,title)
   if opening:
    rr=wrap(title,476,20.5,'B')
    for r in rr:paint(r,L,y+18);y+=24
    y+=11
   startpage=c.getPageNumber()
   if draw:
    assert mapping[orig]==startpage
    c.bookmarkHorizontalAbsolute(str(orig),800-y)
   else:mapping[orig]=startpage
   if not opening or title!=h:
    fit('§'+keys[V,orig]+'   '+h,L,y+15,476,14,'B',teal);y+=29
   folios.append(orig)
   for j,(kind,ht,data) in enumerate(parsed):
    want=ht
    if j+1<len(parsed):
     nxt=parsed[j+1]
     if kind=='sub' or (nxt[0] in ('eq','fraction') and kind=='p'):want+=nxt[1]
     if kind=='sub' and j+2<len(parsed) and parsed[j+2][0]=='eq':want+=parsed[j+2][1]
    if (y+want>742 and j>0) or y+ht>743:
     assert j>0,(key,h,ht)
     finishpage();header(key,title);folios.append(orig)
    if kind=='fraction':
     eq+=1;label(L+439,y+27,'('+prefix+'.'+str(eq)+')',9,'R',grey);show(data,L+(461-data[0])/2,y+27)
    elif kind=='fig':
     name,w,caption,alt=data
     if draw:svg(name,y+1,w)
     for k,row in enumerate(caption):paint(row,L+(476-size(row))/2,y+ht-13-(len(caption)-1-k)*11.5,grey)
    elif kind=='table':
     cols=max(map(len,data));cw=476/cols
     for k,row in enumerate(data):
      for q,v in enumerate(row):
       f='H' if k==0 else 'R'
       if pm.stringWidth(v,f,8)>cw-5:flags.append(('tight table',v))
       fit(v,L+cw*q+2,y+12+k*17,cw-5,9.5,f,teal if k==0 else ink)
      line(L,y+16+k*17,L+476,y+16+k*17,teal if k==0 else '#CAD7D8',.45)
    else:
     rows,lead,txt=data
     if re.search('previous page|next page|facing page|page before',txt,re.I):flags.append(('relative reference',txt[:105]))
     if kind=='eq':
      eq+=1;label(L+439,y+19,'('+prefix+'.'+str(eq)+')',9,'R',grey)
      if len(rows)>1:flags.append(('wrapped display',txt[:100]))
     if kind=='call':line(L,y+3,L,y+ht-10,teal,1.5)
     for k,r in enumerate(rows):
      x=L+((461-size(r))/2 if kind=='eq' else 12 if kind=='call' else 0)
      paint(r,x,y+{'eq':19,'sub':16,'call':14}.get(kind,11.5)+k*lead,teal if kind=='sub' else ink,kind in ('p','call'))
    y+=ht
    if draw:
     stats[kind]+=1
     if kind=='eq' and ('^' in txt or '_' in txt) and ('/' in txt or '^(' in txt):
      flags.append(('review complex notation',txt[:95]))
   if draw:
    ledger.append((V,orig,startpage,c.getPageNumber(),key,h))
    for cat,v in flags:issues.append((V,orig,startpage,cat,v))
   y+=3
  finishpage()
 print('body',V,c.getPageNumber()-1,stats,miss,flush=True)
 if draw:
  assert not miss,miss
  for n in range(old,end+1):
   c.bookmarkPage(str(n))
   if n==old:c.addOutlineEntry('Original reference pages' if V==1 else 'Publication details',str(n))
   header('Reference','Source edition   /   '+str(n))
   for obj in origpdf.pages[n-1].get('/Annots',[]):
    an=obj.get_object()
    rect=tuple(float(v)*.85+(93.5 if j%2==0 else 68) for j,v in enumerate(an['/Rect']))
    if '/Dest' in an:
     target=byid.get(an['/Dest'][0].idnum,0)
     c.linkRect('',str(target) if target>=first else 'toc',rect,thickness=0)
    elif '/A' in an and '/URI' in an['/A']:c.linkURL(an['/A']['/URI'],rect,thickness=0)
   c.showPage()
  c.save()

def front(draw):
 c.bookmarkPage('cover');c.addOutlineEntry('What Survives Transformation?','cover')
 label(59,82,'ARITHMETIC TENSOR GEOMETRY     /     VOLUME '+roman,11)
 line(59,103,553,103,teal,1.2)
 label(56,206,'What Survives',43,'B',ink);label(56,263,'Transformation?',43,'B',ink)
 label(60,308,'A first course in arithmetic tensor geometry',18,'R',teal)
 for i in range(9):
  a=math.pi*i/19;u=118*math.cos(a);v=118*math.sin(a)
  line(202,515,202+u,515-v,grey,.7);line(202+u,515-v,320+u,515-v,teal,.85)
  line(320,515,320+u,515-v,grey,.7)
 line(202,515,320,515,ink,1.2)
 label(60,613,'AUTOMATED LAYOUT PROOF     /     SOURCE '+('0.55a' if V==1 else '0.99'),10)
 for j,r in enumerate(wrap('Page references in the text use the original edition. Follow teal links or use the source numbers in the margins. The contents and footers use the new pagination. Reference pages at the end retain their original layout.',475,11)):paint(r,60,646+16*j,grey)
 label(60,740,'Contents   ›',13,'B',teal);link('toc',60,740,110);c.showPage()
 for i in range(tocpages):
  if not i:c.bookmarkPage('toc');c.addOutlineEntry('Contents','toc')
  header('Contents','What survives transformation?');label(53,87,'Contents' if not i else 'Contents, continued',21,'B',ink)
  for j,(key,title,seq) in enumerate(chapters[i*29:i*29+29]):
   y0=123+j*20.5;n=seq[0][0]
   fit(key,53,y0,82,10);fit(title,145,y0,366,11.5,'R',ink)
   label(526,y0,str(mapping.get(n,0)),10)
   if draw:link(str(n),53,y0,508)
  if i==tocpages-1:
   fit('Reference and publication pages' if V==1 else 'Publication details',53,y0+23,400,11)
   label(526,y0+23,str(mapping.get(old,0)),10)
   if draw:link(str(old),53,y0+23,508)
  c.showPage()
origpdf=PdfReader(original);byid={p.indirect_reference.idnum:i+1 for i,p in enumerate(origpdf.pages)}
mapping={}
render(False)
for k in range(old,end+1):mapping[k]=c.getPageNumber()+k-old
render(True)
with open(dest/f'map{V}.csv','w',newline='',encoding='utf-8-sig') as f:csv.writer(f).writerows(ledger)
with open(dest/f'flags{V}.csv','w',newline='',encoding='utf-8-sig') as f:csv.writer(f).writerows(issues)
print(collections.Counter(i[3] for i in issues),flush=True)
r=PdfReader(dest/f'temp{V}.pdf');orig=origpdf
writer=PdfWriter(clone_from=r)
for n in range(old,end+1):
 a=orig.pages[n-1];a.pop('/Annots',None)
 writer.pages[mapping[n]-1].merge_transformed_page(a,Transformation().scale(.85).translate(93.5,68))
writer.write(out)
print('done',out,flush=True)
