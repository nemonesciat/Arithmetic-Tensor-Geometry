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
import csv,re
from pypdf.generic import NameObject,DecodedStreamObject,RectangleObject
D=dest
for i,path in enumerate(paths,1):
 src=PdfReader(path)
 title='ATG-Volume-'+'I'*i
 before=PdfReader(D/(title+'-Classic.pdf'))
 w=PdfWriter(clone_from=before)
 mapping={int(a[1]):int(a[2]) for a in csv.reader(open(D/f'map{i}.csv',encoding='utf-8-sig'))}
 start=816 if i==1 else 1683
 mapping.update({n:n-len(src.pages)+len(w.pages) for n in range(start,len(src.pages)+1)})
 for n in range(start,len(src.pages)+1):
  num=mapping[n];p=w.pages[num-1];q=src.pages[n-1]
  anns=p['/Annots']
  # The glossary needs the field operations, not just a choice of weights.
  if i==1 and n==837:
   links=[a.get_object()['/Dest'] for a in anns if '/Dest' in a.get_object()]
   field=[d for d in links if d[0].idnum==w.pages[mapping[164]-1].indirect_reference.idnum]
   assert len(field)==1
   field[0][0]=w.pages[mapping[288]-1].indirect_reference
  assert len(anns)==len(q['/Annots'])+1
  del anns[0]
  for a,o in zip(anns,q['/Annots']):
   a.get_object()[NameObject('/Rect')]=RectangleObject([float(v)+(56 if j%2==0 else 6) for j,v in enumerate(o.get_object()['/Rect'])])
  p.pop('/Contents',None);p.pop('/Resources',None)
  q.pop('/Annots',None)
  lines=q.get_contents().get_data().decode('latin1').splitlines()
  found=0
  for j,l in enumerate(lines):
   m=re.search(r'BT 1 0 0 1 ([\d.]+) (-?[\d.]+) Tm .+ TL \((Page )?(\d+)\) Tj',l)
   if m:
    x,y=float(m[1]),float(m[2]);digit=int(m[4])
    if digit==n and y<40 and x>400:
     found+=1
     lines[j]=l.replace('('+m[4]+')','('+str(num)+')')
    elif (x>=350 or n==851 and x>275) and digit in mapping and (n<=825 or 831<=n<=852):
     if i==1 and n==837 and digit==164:digit=288
     lines[j]=l.replace(m[4]+') Tj',str(mapping[digit])+') Tj')
   # In the source a linked phrase can be drawn twice, once in teal.
   # Translate both copies once, including an en dash in the font subset.
   if i==1 and n>=817 and not (m and 831<=n<=852 and x>=350):
    def mapped(mo):
     a=int(mo[2]);b=int(mo[4]) if mo[4] else None
     return mo[1]+str(mapping[a])+(mo[3]+str(mapping[b]) if b and mapping[a]!=mapping[b] else '')
    lines[j]=re.sub(r'((?:[Pp]ages?|map|sources) +)(\d+)(?:(\\002|–|-)(\d+))?\b',mapped,lines[j])
  assert found==1,(n,found)
  dark=n==816
  bg='.078431 .184314 .258824' if dark else '1 1 1'
  lines=[l for l in lines if l not in ('n 0 -40 540 780 re f*','n 0 0 500 780 re f*')]
  st=DecodedStreamObject();st.set_data((bg+' rg\nn -56 -6 612 792 re f*\n'+'\n'.join(lines)+'\n').encode('latin1'))
  q[NameObject('/Contents')]=st;q.cropbox=RectangleObject([-56,-6,556,786])
  p.merge_transformed_page(q,Transformation().translate(56,6))
  p[NameObject('/Annots')]=anns
 out=D/(title+'-Revised.pdf');w.write(out)
 d=pdf.PdfDocument(out)
 for j in range(mapping[start],len(d)+1):
  pg=d[j-1];t=pg.get_textpage().get_text_range()
  assert 'SOURCE EDITION' not in t and str(j) in t,j
  im=pg.render(scale=.76).to_pil()

 r=PdfReader(out);ids={pg.indirect_reference.idnum for pg in r.pages}
 assert all(a.get_object()['/Dest'][0].idnum in ids for page in r.pages for a in page.get('/Annots',[]) if '/Dest' in a.get_object())
 print(out,len(d),flush=True)
