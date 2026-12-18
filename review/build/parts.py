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
import re,csv
from pypdf.generic import RectangleObject
from pypdf.annotations import Link
D=dest
for i,path in enumerate(paths,1):
 title='ATG-Volume-'+'I'*i
 r=PdfReader(D/(title+'-Revised.pdf'));w=PdfWriter(clone_from=r)
 rows=list(csv.reader(open(D/f'map{i}.csv',encoding='utf-8-sig')))
 chapters={int(a[1]):a[4] for a in rows}
 seq=list(dict.fromkeys(chapters.values()))+['end']
 orig=pdf.PdfDocument(path)
 heads={}
 for k in range(1,3 if i==1 else 4):
  for s in orig[k].get_textpage().get_text_range().splitlines():
   m=re.fullmatch('([IVX]+) (.+) ([0-9]+)',s)
   if m:heads[chapters[int(m[3])]]=(m[1],m[2])
 assert len(heads)==8+i
 now=None;cursor=0;count=0
 pages=range(1,3 if i==1 else 5)
 for k in pages:
  p=w.pages[k];anns=p['/Annots'];items=list(anns)[1:]
  lines=p.get_contents().get_data().decode('latin1').splitlines()
  baseLines=lines[:22];new=baseLines[:]
  entries=seq[cursor:cursor+len(items)];cursor+=len(items)
  assert len(entries)==len(items)
  groups={}
  for j,key in enumerate(entries):
   if key in heads:now=heads[key];groups[j]=now;count+=1
   elif j==0:groups[j]=(now[0],now[1]+', continued')
  pitch=min(21,(613-24*len(groups)-12)/len(items))
  buf=BytesIO();c=Canvas(buf,pagesize=(612,792))
  y=678;links=[];shifts={}
  for j,(key,ref) in enumerate(zip(entries,items)):
   ann=ref.get_object();x,b,u,t=map(float,ann['/Rect']);original=b+4
   if j in groups:
    num,part=groups[j];y-=5
    c.setFillColor(HexColor('#006960'));c.setFont('H',10);c.drawString(53,y,'PART '+num)
    c.setFont('B',12.5);c.drawString(145,y,part)
    c.setStrokeColor(HexColor('#9cbfb9'));c.setLineWidth(.45);c.line(53,y-4.5,553,y-4.5)
    links.append((y,ann['/Dest'][0].idnum));y-=19
   shifts[original]=y
   ann[NameObject('/Rect')]=RectangleObject([x,y-3,u,y+11])
   y-=pitch
  for line in lines[22:]:
   m=re.match(r'BT 1 0 0 1 \S+ ([\d.]+) Tm',line)
   if m:line=line[:m.start(1)]+str(round(shifts[float(m[1])],3))+line[m.end(1):]
   new.append(line)
  st=DecodedStreamObject();st.set_data(('\n'.join(new)+'\n').encode('latin1'));p[NameObject('/Contents')]=st
  c.showPage();c.save();p.merge_page(PdfReader(buf).pages[0])
  ids={page.indirect_reference.idnum:j for j,page in enumerate(w.pages)}
  for h,oid in links:w.add_annotation(k,Link(rect=(53,h-5,553,h+12),target_page_index=ids[oid]))
  print(i,k,len(items),list(groups.values()),round(y))
 assert cursor==len(seq) and count==8+i
 out=D/(title+'-Grouped.pdf');w.write(out)
 rr=PdfReader(out)
 assert len(rr.pages)==len(r.pages)
 def targets(doc):
  ids={p.indirect_reference.idnum:j for j,p in enumerate(doc.pages)}
  return [[ids[a.get_object()['/Dest'][0].idnum] for a in p.get('/Annots',[]) if '/Dest' in a.get_object()] for p in doc.pages]
 a,b=targets(r),targets(rr)
 for j,(p,q) in enumerate(zip(r.pages,rr.pages)):
  assert a[j]==b[j][:len(a[j])]
  if j not in pages:assert p.get_contents().get_data()==q.get_contents().get_data()
 d=pdf.PdfDocument(out)
 for k in pages:d[k].render(scale=.8).to_pil().save(dest/f'g{i}{k}.png')
 print('verified',len(rr.pages))
