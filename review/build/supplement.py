import sys
sys.path.pop(0)
from pathlib import Path
from pypdf import PdfReader,PdfWriter,PageObject,Transformation
import pypdfium2 as pdf
base=Path(sys.argv[1])
paths=[base/'First-Course.pdf',base/'volume-ii/Volume-II.pdf']
nums=[429,1500]
dest=Path(__file__).resolve().parent
dest.mkdir(exist_ok=True,parents=True)
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from io import BytesIO
from pypdf.generic import NameObject,DecodedStreamObject
for f,w in [('R','georgia'),('I','georgiai'),('B','georgiab'),('H','segoeuib'),('M','cambria')]:
 pm.registerFont(TTFont(f,'C:/Windows/Fonts/'+w+('.ttc' if f=='M' else '.ttf'),subfontIndex=int(f=='M')))

import csv,re,collections,math
from pypdf.annotations import Link
D=dest;infile=D/'ATG-Volume-II-Spaced.pdf'
ref=PdfReader(infile);start=len(ref.pages)
records=list(csv.reader(open(D/'map2.csv',encoding='utf-8-sig')))
M={int(r[1]):int(r[2]) for r in records}
E={int(r[1]):int(r[3]) for r in records}
ch={}
for r in records:ch.setdefault(r[4],int(r[2]))
def load(n):return (base/(n+'.md')).read_text('utf8').split('## Volume II')[-1].strip()
mint='#72E1BF';navy='#142F42';teal='#006B68';gold='#FFC373';muted='#496274';cream='#FFFCF4'
def val(t):return re.sub(r'\[([^]]+)\]\([^)]+\)',r'\1',t).replace('*','').replace(chr(96),'').strip()
def num(s):
 def sub(m):
  a=int(m[1]);b=int(m[2]) if m[2] else None
  if a not in M:return m[0]
  return str(M[a])+('–'+str(E[b]) if b and E[b]!=M[a] else '')
 return re.sub(r'(\d+)(?:–(\d+))?',sub,s)
def refs(s):
 return re.sub(r'((?:[Pp]ages?|pp?\.) )(\d+(?:–\d+)?(?:(?:, | and )\d{3,4}(?:–\d+)?)*)',lambda m:m[1]+num(m[2]),s)
def chapter(s):
 a=re.search(r'\d+',s);return ch.get('Chapter '+str(int(a[0]))) if a else None
def lines(t,w,z,f):
 a=[]
 for word in t.split():
  if pm.stringWidth(word,f,z)>w:raise ValueError(word)
  if not a or pm.stringWidth(a[-1]+' '+word,f,z)>w:a.append(word)
  else:a[-1]+=' '+word
 return a
def label(x,y,t,z=11,f='R',co=navy):
 if 'P_v' in t:
  a,b=t.split('P_v',1);label(x,y,a+'P',z,f,co);x+=pm.stringWidth(a+'P',f,z);label(x,y+2.3,'v',z*.73,'I',co);label(x+pm.stringWidth('v','I',z*.73)+.4,y,b,z,f,co);return
 if f!='M' and '∛' in t:
  a,b=t.split('∛',1);label(x,y,a,z,f,co);x+=pm.stringWidth(a,f,z);label(x,y,'∛',z,'M',co);label(x+pm.stringWidth('∛','M',z),y,b,z,f,co);return
 for g in t:
  if ord(g) not in pm.getFont(f).face.charToGlyph:missing.add((g,f))
 c.setFont(f,z);c.setFillColor(HexColor(co));c.drawString(x,792-y,t)
def rule(x,y,w):
 c.setLineWidth(.45);c.setStrokeColor(HexColor('#a7c4bf'));c.line(x,792-y,x+w,792-y)
def addlink(x,y,w,h,target):
 if target:links.append((page,(x,792-y-h,x+w,792-y),target))
def begin():
 global c,buf
 buf=BytesIO();c=Canvas(buf,pagesize=(612,792))
def finish():
 c.showPage();c.save();return PdfReader(buf).pages[0]
links=[];pages=[];loc={};missing=set();titles={}
def new(key,title,tag,cont=False):
 global page,y
 page=start+len(pages);loc.setdefault(key,page);titles[key]=title
 begin()
 c.setFillColor(HexColor(navy));c.rect(0,726,612,66,fill=1,stroke=0)
 label(54,26,tag,10.5,'H',gold);label(54,51,title+('    /    continued' if cont else ''),16,'B',cream)
 label(54,762,'WHAT SURVIVES TRANSFORMATION?',8.5,'H',muted)
 for x,s,d in [(293,'Contents',2),(366,'Review guides','menu'),(470,'Index','index')]:
  label(x,762,s,9.5,'H',teal);addlink(x,746,pm.stringWidth(s,'H',9.5)+4,21,d)
 label(531,762,str(page),10,'H',teal);y=90
def close():
 assert y<753,(page,y)
 pages.append(finish())
def row(cells,widths,target=None,head=False):
 zz=9.5 if head else 10.25
 ff=['H' if head or j==0 else 'R' for j in range(len(cells))]
 a=[lines(s,w-11,zz,f) for s,w,f in zip(cells,widths,ff)]
 h=max(map(len,a))*13+10
 def paint(y):
  x=54
  for j,(rr,w) in enumerate(zip(a,widths)):
   for k,t in enumerate(rr):label(x,y+11+13*k,t,zz,ff[j],teal if head or j==0 else navy)
   x+=w
  rule(54,y+h-4,504);addlink(54,y,504,h-3,target)
 return h,paint
def para(s,hdr=False,d=None):
 z=13 if hdr else 11;lead=17 if hdr else 15;f='B' if hdr else 'R'
 a=lines(s,502,z,f)
 def paint(y):
  for j,l in enumerate(a):label(54,y+(16 if hdr else 11)+j*lead,l,z,f,teal if hdr else navy)
  addlink(54,y,504,len(a)*lead+4,d)
 return len(a)*lead+(11 if hdr else 9),paint
def layout(key,title,tag,blocks):
 # Find feasible page breaks with consistent block spacing and repeat table headers.
 from functools import lru_cache
 @lru_cache(None)
 def best(a):
  if a==len(blocks):return (0,[])
  result=(1e12,[]);height=0
  if blocks[a][2]:height+=blocks[a][2][0]
  for j in range(a,len(blocks)):
   height+=blocks[j][0]
   if height>650:break
   if blocks[j][3]:continue
   sub,ends=best(j+1)
   score=sub+1e6+(650-height)**2
   if score<result[0]:result=score,[j+1]+ends
  return result
 a=0
 for b in best(0)[1]:
  new(key,title,tag,a>0)
  group=[v[:2] for v in blocks[a:b]]
  if blocks[a][2]:group.insert(0,blocks[a][2])
  y0=90
  for h,fn in group:fn(y0);y0+=h
  assert y0<=741

  close();a=b
 assert a==len(blocks),key
def add(bl,block,keep=False):bl.append((*block,None,keep))
def tab(bl,hd,widths,rows):
 top=row(hd,widths,head=True);add(bl,top,True)
 for cells,target in rows:bl.append((*row(cells,widths,target),top,False))
def readtable(t):
 return [[val(x) for x in l.strip().strip('|').split('|')] for l in t.splitlines() if not l.startswith('| ---')]
def generic(s):
 bl=[]
 for t in re.split(r'\n\s*\n',s.strip()):
  if t.startswith('|'):
   hd,*rs=readtable(t);key=hd[0]
   widths={'Read':[64,165,275],'Chapter':[133,371],'Example':[146,255,103],'Meeting':[130,170,117,87],'Result':[160,232,112] if len(hd)>1 and hd[1]=='Conditions' else [89,86,329],'Pages':[82,264,158]}[key]
   rows=[]
   for rr in rs:
    destn=None
    if key in ('Read','Chapter','Example','Meeting'):destn=chapter(rr[0])
    if key=='Meeting' and rr[0]=='Interlude IV':destn=ch['Interlude IV']
    if key=='Example':destn=chapter(rr[0].split('Chapters')[-1])
    col={'Meeting':3,'Result':(2 if hd[1]=='Conditions' else 1),'Pages':0}.get(key)
    if col!=None and re.match(r'^\d{3,4}',rr[col]):
     orig=int(re.match(r'\d+',rr[col])[0]);destn=M[orig];rr[col]=num(rr[col])
    rows.append(([refs(x) for x in rr],destn))
   tab(bl,hd,widths,rows)
  elif t.startswith('#'):add(bl,para(t.lstrip('# '),True),True)
  else:
   for line in t.splitlines():
    url=re.search(r'\]\((https?://[^)]+)\)',line)
    text=refs(val(line)).replace('The page numbers below are the printed numbers in both editions. ','').replace('Return to 655–660','Return to '+num('655–660')).replace('return to 655–660','return to '+num('655–660'))
    add(bl,para(text.replace('- ','• ',1) if text.startswith('- ') else text,False,url[1] if url else None))
 return bl
guides=re.split(r'(?m)^### ',load('part-guides'))[1:]
parts=[]
for g in guides:
 line,body=g.strip().split('\n\n',1);rom,t,chap=line.split(' · ')
 parts.append((rom,t,chap,refs(re.sub(r' \[[^]]+\]\([^)]+\)\.','',body))))
new('menu','Review guides','END OF VOLUME II     /     CHAPTERS 1–97')
pages.append(None)
for ix in [0,5]:
 new('review'+str(ix),'Parts I–V' if not ix else 'Parts VI–X','VOLUME II     /     REVIEW GUIDES')
 for rom,t,chap,s in parts[ix:ix+5]:
  loc['part'+rom]=page
  label(54,y+12,rom,12,'H',teal);label(97,y+12,t,13,'B',navy)
  label(462,y+12,chap,10,'H',teal);addlink(52,y-4,507,23,chapter(chap));y+=25
  for l in lines(s,504,11,'R'):label(54,y+9,l);y+=15
  if rom in ['VII','VIII','IX','X']:
   label(54,y+11,'Extended guide   ›',10,'H',teal);addlink(54,y-3,100,19,'guide'+rom);y+=18
  y+=11;rule(54,y,504);y+=17
 close()
layout('routes','Prerequisite map','VOLUME II     /     READING ROUTES',generic(load('prerequisites').replace('Use the [chapter table](volume-ii/README.md) for opening pages and workshops. ','').replace('All numbers here are Volume II chapters.','Numbers refer to Volume II chapters unless pages are specified.')))
gloss,examples,letters=load('reference').split('### ')
terms=readtable(gloss.split('\n\n')[1])[1:]
bl=[];tab(bl,['Term','Page','Meaning'],[133,77,294],[([a,num(b),c],M[int(re.search(r'\d+',b)[0])]) for a,b,c in sorted(terms)])
layout('gloss','Glossary','VOLUME II     /     REFERENCE',bl)
layout('notation','Notation','VOLUME II     /     REFERENCE',generic('Letters belong to the calculation in which they occur. '+gloss.strip().split('\n\n')[-1]+'\n\n### '+examples+'### '+letters))
bl=[]
tab(bl,['Part','Symbols in use','What to read'],[60,151,293],[
 ([rom,s,t],chapter(parts[j][2])) for j,(rom,s,t) in enumerate([
 ('I','R, H, E','Prime magnitude, projective height, Euclidean height.'),
 ('II','W, a(n)','Single-change tensor and shortest length in a lattice power.'),
 ('III','L, J, C₂','Left multiplication, Jacobian and second compound.'),
 ('IV','H, P, Δ, cap','Geometric and local readings, discriminant and squared capacity.'),
 ('V','R, Δ, D','In the planar estimate these denote diameter, half-perimeter and number of entries.'),
 ('VI','n, k, p','Transform length, number of binary levels and prime modulus.'),
 ('VII','V, e, g','Evaluation matrix and the two worst digit losses on a product grid.'),
 ('VIII','V, δ, E(R), η','Volume, gcd of maximal minors, Euclidean height and log height per direction.'),
 ('IX','H, κ, N','Entropy in bits, condition number and minimum retained count.'),
 ('X','En(A), S, V, ω','Multiplicative energy, sum of squared coefficients, observed mean and frequency gap.')])])
add(bl,para('From the picture to the term',True),True)
tab(bl,['Picture','Mathematical use'],[147,357],[
 ([a,b],None) for a,b in [
 ('Board or desk','A matrix or array. A desk acting on an input is a linear map.'),
 ('Lamp and score','An indexed term and its coefficient. A lit position has a nonzero coefficient.'),
 ('Address and shelf','A coordinate index and a finite range of indices.'),
 ('Drawer','The class of contributions giving one output coefficient.'),
 ('Visitor','An evaluation point or a request for a linear measurement.'),
 ('Ticket','A residue class in Chapter 66 or a unit of weight in Chapter 68.'),
 ('Clock or hand','A rotating complex phase. Its angular speed is the absolute frequency.'),
 ('Window','A square submatrix (Ch. 67) or time interval (Ch. 93).'),
 ('Clerk','A specified operation on the data, such as adding a dependent row.'),
 ('Song','A finite sum of oscillating terms. Frequencies log n give a Dirichlet polynomial.')]])
layout('symbols','Symbols by part','VOLUME II     /     NOTATION AND VOCABULARY',bl)
for rom,t,chap,s in parts[6:]:
 body=load('volume-ii/PART-'+rom).split('\n\n',2)[2]
 layout('guide'+rom,t,'PART '+rom+'     /     EXTENDED GUIDE     /     '+chap.upper(),generic(body))
bl=[];idx=[]
for a,b,closing,count in readtable(load('INDEX'))[1:]:
 n=int(b.split('–')[0]);idx.append(([a,num(b),closing,count],M[n]))
tab(bl,['Chapter or interlude','Pages','Closing page heading','Cues'],[200,79,181,44],idx)
layout('index','Chapter and interlude index','VOLUME II     /     REFERENCE',bl)
assert not missing,missing
print(loc,flush=True)

loc['rights']=start+len(pages)
page=start;begin();c.setFillColor(HexColor(navy));c.rect(0,0,612,792,fill=1,stroke=0)
label(54,62,'END OF VOLUME II     /     CHAPTERS 1–97',11,'H',mint)
label(53,126,'Review guides',36,'B',cream)
label(54,166,'The arithmetic of tensors',16,'B',gold)
label(54,198,'Select a part for its review or a page number for its opening chapter.',12,'R',cream)
label(54,245,'PART',10,'H',mint);label(117,245,'REVIEW',10,'H',mint);label(504,245,'PAGE',10,'H',mint)
rule(54,256,504)
for j,(rom,t,chap,s) in enumerate(parts):
 v=281+j*25
 label(54,v,rom,11.5,'H',mint);label(117,v,t,13,'B',cream)
 label(504,v,str(chapter(chap)),12,'H',gold);addlink(53,v-16,430,22,'part'+rom);addlink(490,v-16,65,22,chapter(chap))
rule(54,538,504)
entries=[('Prerequisite map','routes'),('Glossary','gloss'),('Notation','notation'),('Chapter index','index')]+[('Part '+q+' guide','guide'+q) for q in ['VII','VIII','IX','X']]
entries += [('Symbols by part','symbols'),('Closing workshop', 'closing')]
loc['closing']=loc['index']-1
for j,(t,k) in enumerate(entries):
 x=54+262*(j%2);v=572+32*(j//2)
 label(x,v,t,12,'B',cream);label(x+190,v,str(loc[k]),11.5,'H',gold);addlink(x,v-16,232,23,k)
for x,t,k in [(54,'Contents',2),(207,'Chapter 97',ch['Chapter 97']),(348,'Acknowledgements','rights')]:
 label(x,747,t,10,'H',mint);addlink(x,728,124,26,k)
label(522,747,str(page),11,'H',cream);pages[0]=finish()
w=PdfWriter(clone_from=ref)
for j,p in enumerate(pages):w.insert_page(p,start-1+j)
def edit(pg,fn):
 p=w.pages[pg-1];old=p.get_contents().get_data();data=fn(old)
 assert old!=data
 st=DecodedStreamObject();st.set_data(data);p[NameObject('/Contents')]=w._add_object(st)
for pg in [1,loc['rights']]:edit(pg,lambda b:b.replace(str(start).encode()+b')',str(loc['rights']).encode()+b')'))
def rem(s):
 return re.sub(rb'BT\s+1 0 0 1 (?:52|525) 281 Tm[^)]*\) Tj\s+T\*\s+ET',b'',s)
edit(5,rem)
p=w.pages[4];aa=p['/Annots']
for j,a in enumerate(aa):
 if a.get_object()['/Rect'][1]==278:del aa[j];break
page=5;begin()
for j,(s,key) in enumerate([('Review guides','menu'),('Prerequisite map','routes'),('Glossary','gloss'),('Notation','notation'),('Chapter index','index'),('Publication details','rights')]):
 x=52+259*(j%2);v=524+24*(j//2)
 label(x,v,s,12,'H',teal);label(x+201,v,str(loc[key]),12,'H',teal);addlink(x,v-15,238,20,key)
p.merge_page(finish())
for pg,rect,link in links:
 destpage=loc[link] if isinstance(link,str) and link in loc else link
 w.add_annotation(pg-1,Link(rect=rect,**({'target_page_index':destpage-1} if type(destpage)==int else {'url':destpage})))
tmp=pdf.PdfDocument(infile)
for j in range(ch['Chapter 97'],start):
 pg=tmp[j-1];tp=pg.get_textpage();hit=tp.search('Solution in the Part X guide').get_next()
 if hit:
  x,y,_,_=tp.get_charbox(hit[0]);break
else:raise ValueError('missing workshop')
w.add_annotation(j-1,Link(rect=(x-2,y-3,x+312,y+12),target_page_index=loc['closing']-1))
root=w.add_outline_item('Review guides and reference',start-1)
for k,v in titles.items():
 if k!='menu':w.add_outline_item(v,loc[k]-1,parent=root)
out=D/'ATG-Volume-II-Reference.pdf';w.write(out)
