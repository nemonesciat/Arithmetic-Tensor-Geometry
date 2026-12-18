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
import csv,re,zipfile
from pypdf.annotations import Link
from pypdf.generic import DictionaryObject
D=dest
src=zipfile.ZipFile(D/'sources.zip')
navy='#142F42';gold='#FFC373';mint='#72E1BF';teal='#006B68';cream='#FFFCF4'
def text(x,y,s,f,z,col,maxw=520):
 z=min(z,maxw/pm.stringWidth(s,f,1))
 c.setFillColor(HexColor(col));c.setFont(f,z);c.drawString(x,792-y,s)
 return x+pm.stringWidth(s,f,z)
def begin():
 global buf,c
 buf=BytesIO();c=Canvas(buf,pagesize=(612,792))
def apply(p):
 c.showPage();c.save();p.merge_page(PdfReader(buf).pages[0],over=False)
def nav(x,y,x2,n):
 w.add_annotation(pg-1,Link(rect=(x,789-y,x2,803-y),target_page_index=n-1))
for i,path in enumerate(paths,1):
 name='ATG-Volume-'+'I'*i
 r=PdfReader(D/(name+'-Grouped.pdf'));w=PdfWriter(clone_from=r)
 old=pdf.PdfDocument(path)
 rows=list(csv.reader(open(D/f'map{i}.csv',encoding='utf-8-sig')))
 starts={}
 for a in rows:starts.setdefault(a[4],a)
 mapped={int(a[1]):int(a[2]) for a in rows}
 for n in range(int(rows[-1][1])+1,len(old)+1):mapped[n]=len(r.pages)-len(old)+n
 parts={}
 for k in range(1,i+2):
  for s in old[k].get_textpage().get_text_range().splitlines():
   m=re.fullmatch('([IVX]+) (.+) ([0-9]+)',s)
   if m:parts[int(m[3])]=(m[1],m[2])
 files=sorted(n for n in src.namelist() if n.startswith(str(i)+'/') and n.endswith('.md'))
 if i==1:files.insert(17,files.pop())
 assert len(files)==len(starts)
 records=[];changed=set()
 for key,file in zip(starts,files):
  a=starts[key];pg=int(a[2]);n=int(a[1]);h=a[5]
  t=src.read(file).decode('utf-8-sig').splitlines()[0][2:]
  if n in parts:part=parts[n]
  special=i==2 and key.startswith('Interlude')
  if special:t=h
  records.append((key,t,pg,n,part))
  p=w.pages[pg-1];changed.add(pg)
  lines=p.get_contents().get_data().decode('latin1').splitlines()
  assert 'CONTENTS' in lines[18]
  if special:
   ix=next(j for j,l in enumerate(lines[19:],19) if l.startswith('BT ') and '20.5 Tf' not in l)-2
  else:ix=next(j for j,l in enumerate(lines[19:],19) if 'Tm /F3+0 14 Tf' in l)+1
  data=lines[:1]+lines[10:19]+lines[ix:]
  st=DecodedStreamObject();st.set_data(('\n'.join(data)+'\n').encode('latin1'));p[NameObject('/Contents')]=st
  begin();x=62 if pg%2==0 else 74
  c.setFillColor(HexColor(navy));c.rect(0,792-66,612,66,stroke=0,fill=1)
  if key in ['Workshop II','Review','Epilogue']:
   text(x,28,key.upper(),'H',12,gold)
   text(x,51,t,'B',15,cream,476)
  else:
   text(x,26,'PART '+part[0],'H',12,gold)
   text(x+92,26,part[1],'B',15,cream,395)
   text(x,51,key.upper()+('' if special else '    /    '+t.upper()),'H',10.5,mint,476)
  sys.path.insert(0,str(dest))
  from refs import keys
  text(x,89 if special else 110,'§'+keys[i,n]+'   '+h,'B',18 if special else 20,navy,476)
  apply(p)
 ranges=['1–25','26–44'] if i==1 else ['1–28','29–55','56–81','82–97']
 extra=[('Workshop II',797),('Epilogue',814),('Review guides',816),('Workshop I',826),('Glossary and notation',831),('Prerequisite map',851),('Notes and sources',852),('Research editions',865)]
 for j,span in enumerate(ranges):
  pg=j+2;changed.add(pg);p=w.pages[pg-1]
  p.pop('/Contents',None);p.pop('/Annots',None);p[NameObject('/Resources')]=DictionaryObject()
  begin();text(52,37,'WHAT SURVIVES TRANSFORMATION?    /    CHAPTERS '+span,'H',10,teal)
  text(52,81,'Contents' if j==0 else 'Contents, continued','B',23,navy)
  text(525,80,'PAGE','H',9,teal)
  subset=[a for a in records[29*j:29*j+29] if a[0] not in ('Workshop II','Epilogue')]
  gaps=sum(n in parts or k==0 for k,(_,_,_,n,_) in enumerate(subset))
  bottom=616 if i==1 and j==1 else 725
  pitch=min(21,(bottom-99-24*gaps)/len(subset));y=99
  for k,(key,t,target,n,part) in enumerate(subset):
   if n in parts or k==0:
    y+=14
    text(52,y,part[0],'B',13,teal)
    text(94,y,part[1]+('' if n in parts else ', continued'),'B',13,teal,420)
    text(525,y,str(target),'H',10,teal);nav(52,y,555,target);y+=10
   y+=pitch-4
   if key.startswith('Chapter'):
    text(52,y,key.split()[1],'H',10.5,teal)
    end=text(94,y,t,'R',11.5,navy,411)
   else:
    end=text(94,y,(key+'   ·   ' if key!='Review' else '')+t,'R',11.25,navy,411)
   c.setDash(0.8,3.1);c.setLineWidth(.55);c.setStrokeColor(HexColor('#607877'));c.line(end+5,795-y,517,795-y);c.setDash()
   text(525,y,str(target),'H',10.5,teal);nav(52,y,556,target);y+=4
  if i==1 and j==1:
   for ix,(s,n) in enumerate(extra):
    x=52+259*(ix%2);v=635+22*(ix//2)
    text(x,v,s,'H',12,teal,188);text(x+201,v,str(mapped[n]),'H',12,teal);nav(x,v,x+235,mapped[n])
  if i==2 and j==3:
   text(52,y+27,'Publication details','H',12,teal);text(525,y+27,str(len(r.pages)),'H',11,teal);nav(52,y+27,554,len(r.pages))
  text(52,761,'Cover','H',10,teal);nav(52,761,100,1)
  for a,ran in enumerate(ranges):
   x=133+a*(376/len(ranges));text(x,761,'Chapters '+ran,'H',10,teal);nav(x,761,x+88,a+2)
  text(544,761,str(pg),'H',11,teal);apply(p)
 out=D/(name+'-Restored.pdf');w.write(out)
 rr=PdfReader(out);ids={p.indirect_reference.idnum:j+1 for j,p in enumerate(rr.pages)}
 assert len(rr.pages)==len(r.pages)
 for j,(a,b) in enumerate(zip(r.pages,rr.pages),1):
  if j not in changed:assert a.get_contents().get_data()==b.get_contents().get_data()
  targets=[ids[o.get_object()['/Dest'][0].idnum] for o in b.get('/Annots',[]) if '/Dest' in o.get_object()]
  if i==1 and j==3:assert all(mapped[n] in targets for s,n in extra)
 d=pdf.PdfDocument(out)
 for k in changed:
  p=d[k-1];im=p.render(scale=.81).to_pil()
  if k in (2,3,4,5,6,221,565,941):im.save(dest/f's{i}-{k}.png')
 print(i,len(changed),len(d),flush=True)
