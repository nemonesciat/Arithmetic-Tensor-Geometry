from pathlib import Path
from pypdf import PdfReader,PdfWriter,Transformation,PageObject
from pypdf.generic import NameObject,DecodedStreamObject,DictionaryObject
from pypdf.annotations import Link
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from io import BytesIO
import csv,re,sys
pm.registerFont(TTFont('H','C:/Windows/Fonts/segoeuib.ttf'))
D=Path(__file__).parent
base=Path(sys.argv[1])
for i,src in enumerate([base/'First-Course.pdf',base/'volume-ii/Volume-II.pdf'],1):
 name='ATG-Volume-'+'I'*i
 old=PdfReader(src).pages[0]
 r=PdfReader(D/(name+'.pdf'))
 pages={int(a[1]):int(a[2]) for a in csv.reader(open(D/f'map{i}.csv',encoding='utf-8-sig'))}
 w=PdfWriter(clone_from=r)
 p=w.pages[0];p.pop('/Annots',None);p.pop('/Contents',None);p[NameObject('/Resources')]=DictionaryObject()
 raw=old.get_contents().get_data().decode('latin1').splitlines()
 old.pop('/Annots',None)
 nums=[]
 for j,t in enumerate(raw):
  if j==6:raw[j]=''
  if 'Contents by chapter' in t:break
  m=re.search(r'BT 1 0 0 1 4[678]\S+ ([\d.]+) Tm /F2\+0 12 Tf 14.4 TL \((\d+)\)',t)
  if m:
   nums.append((float(m[1])+20,pages[int(m[2])]))
   raw[j]=''
 assert len(nums)==8+i,nums
 st=DecodedStreamObject();st.set_data(('\n'.join(raw[:j+1])+'\n').encode('latin1'));old[NameObject('/Contents')]=st
 buf=BytesIO();c=Canvas(buf,pagesize=(612,792));c.setFillColor(HexColor('#142F42'));c.rect(0,0,612,792,fill=1,stroke=0);c.showPage();c.save()
 p.merge_page(PdfReader(buf).pages[0])
 p.merge_transformed_page(old,Transformation().translate(56,6))
 buf=BytesIO();c=Canvas(buf,pagesize=(612,792));c.translate(56,6)
 def tx(x,y,t,size=11,col='#72E1BF',right=False):
  c.setFont('H',size);c.setFillColor(HexColor(col));(c.drawRightString if right else c.drawString)(x,y,t)
 def link(rect,n):
  w.add_annotation(0,Link(rect=tuple(v+(56 if j%2==0 else 6) for j,v in enumerate(rect)),**({'target_page_index':n-1} if type(n)==int else {'url':n})))
 tx(26,717,'VOLUME '+'I'*i+'     /     INDEPENDENT STUDY EDITION     /     LAYOUT PROOF')
 for y,n in nums:
  tx(464,y,str(n),12,'#FFC373',True);link([24,y-4,476,y+12],n)
 tx(449,136,'2–'+str(2*i+1),13,'#142F42',True);link([25,122,476,160],2)
 ranges=['1–25','26–44'] if i==1 else ['1–28','29–55','56–81','82–97']
 for j,v in enumerate(ranges):
  x=27+448*j/len(ranges)
  tx(x,98,'Ch. '+v+'   /   '+str(j+2),11,'#FFC373');link([x,90,x+448/len(ranges)-3,112],j+2)
 tx(27,51,'Acknowledgements and rights    /    '+str(len(r.pages)))
 link([25,45,260,66],len(r.pages))
 tx(340,51,'CC BY 4.0',10);tx(420,51,'Source',10)
 link([334,45,403,66],'https://creativecommons.org/licenses/by/4.0/')
 link([416,45,477,66],'https://github.com/nemonesciat/Arithmetic-Tensor-Geometry')
 tx(27,23,'Teal links lead to sections. A number in parentheses identifies a chapter and equation.',9,'#FFFCF4')
 c.showPage();c.save();p.merge_page(PdfReader(buf).pages[0])
 path=D/(name+'-Classic.pdf');w.write(path)
 import pypdfium2 as pdf
 d=pdf.PdfDocument(path);d[0].render(scale=.74).to_pil().save(D.parent/f'new{i}.png')
 print(i,len(d),nums,flush=True)
 check=PdfReader(path)
 assert len(r.pages)==len(check.pages)
 assert all(a.get_contents().get_data()==b.get_contents().get_data() and len(a.get('/Annots',[]))==len(b.get('/Annots',[])) for a,b in zip(list(r.pages)[1:],list(check.pages)[1:]))
 ids={a.indirect_reference.idnum for a in check.pages}
 assert all(ref.get_object()['/Dest'][0].idnum in ids for a in check.pages for ref in a.get('/Annots',[]) if '/Dest' in ref.get_object())
 print('verified',i,flush=True)
