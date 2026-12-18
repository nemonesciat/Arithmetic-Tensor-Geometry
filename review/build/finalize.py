from pypdf import PdfReader,PdfWriter
import pypdfium2 as pdf
from pathlib import Path
import sys
import csv,re
from refs import keys
v=int(sys.argv[1])
prefix='ATG-Volume-'+'I'*v
name=prefix+('-Spaced.pdf' if v==1 else '-Reference.pdf')
target=prefix+'-Math.pdf'
if v==1:
 # The manuscript's Part VII guide points at old p. 755 (gamma function
 # solutions). Its three-dial problem is Workshop I, old p. 826.
 from pypdf.generic import NameObject,DecodedStreamObject
 reader=PdfReader(name)
 corrected=PdfWriter(clone_from=reader)
 mapping={int(r[1]):int(r[2]) for r in csv.reader(open('map1.csv',encoding='utf-8-sig'))}
 workshop=len(corrected.pages)-len(PdfReader(Path(sys.argv[2])/'First-Course.pdf').pages)+826
 guide=corrected.pages[workshop-4]
 old=mapping[755]
 data=guide.get_contents().get_data()
 label=f'page {old}'.encode()
 assert data.count(label)==2
 content=DecodedStreamObject()
 content.set_data(data.replace(label,f'page {workshop}'.encode()))
 guide[NameObject('/Contents')]=corrected._add_object(content)
 dests=[a.get_object()['/Dest'] for a in guide['/Annots'] if '/Dest' in a.get_object()]
 selected=[d for d in dests if d[0].idnum==corrected.pages[old-1].indirect_reference.idnum]
 assert len(selected)==1
 selected[0][0]=corrected.pages[workshop-1].indirect_reference
 name='corrected.pdf'
 corrected.write(name)
w=PdfWriter(clone_from=name)
for p in w.pages:p.compress_content_streams(level=9)
w.compress_identical_objects()
w.write(target)
print(name,Path(target).stat().st_size,flush=True)
a,b=map(PdfReader,[name,target])
x,y=map(pdf.PdfDocument,[name,target])
assert len(x)==len(y)
def links(r):
 ids={p.indirect_reference.idnum:i for i,p in enumerate(r.pages)}
 for p in r.pages:
  for o in p.get('/Annots',[]):
   l=o.get_object();d=l.get('/Dest')
   yield (list(l['/Rect']),ids[d[0].idnum] if d else str(l.get('/A',{}).get('/URI')))
assert list(links(a))==list(links(b))
pages=[]
for j in range(len(x)):
 p,q=x[j],y[j]
 assert p.get_size()==q.get_size()
 assert p.render(scale=1).to_pil().tobytes()==q.render(scale=1).to_pil().tobytes(),j
 tp=q.get_textpage()
 pages.append(tp.get_text_bounded())
 tp.close()
 assert pages[-1].strip(),j+1
 p.close();q.close()
print('verified',len(x),flush=True)
print('links',len(list(links(b))))
missing=[]
for row in csv.reader(open(f'map{v}.csv',encoding='utf-8-sig')):
 key=keys[v,int(row[1])]
 if not any('§'+key in s.replace(' ','') for s in pages[int(row[2])-1:int(row[3])]):missing.append(key)
print('missing',len(missing),missing[:12])
print('page refs',[(j+1,r) for j,s in enumerate(pages) for r in re.findall(r'(?i)\bpages?\s+\d+',s)][:15])
Path(f'check{v}.txt').write_text('\f'.join(pages),'utf8')

assert not missing,missing
assert not any(int(n)>len(x) for n in re.findall(r'(?i)\bpages?\s+(\d+)', '\n'.join(pages)))

# The printed glossary pointer and its destination must agree. The
# rotation table comes from an SVG, independently of the Markdown.
if v==1:
 field_page=int(next(r[2] for r in csv.reader(open("map1.csv",encoding="utf-8-sig")) if r[1]=="288"))
 guide=next(i for i,t in enumerate(pages) if f"Field Page {field_page}" in t)
 assert "form a field" in " ".join(pages[field_page-1].split())
 assert any(o.get_object()["/Dest"][0].idnum==b.pages[field_page-1].indirect_reference.idnum
            for o in b.pages[guide]["/Annots"] if "/Dest" in o.get_object())
else:
 text=" ".join(" ".join(pages).split())
 assert "Start with Smith forms P M Q = A" in text
 assert "transpose(X) J X J" not in text
 assert "ωT 0.100 0.995" in text and "δT 0.100" not in text
 assert any("Symbols by part" in page and "A square submatrix (Ch. 67)" in page for page in pages)
 pos=next(i for i,t in enumerate(pages) if "4MS/(Th)" in t)
 from ctypes import create_string_buffer
 import pypdfium2.raw as raw
 pg=y[pos]
 tp=pg.get_textpage()
 start=tp.search("4MS/(Th)").get_next()[0]
 for offset in (5,6):
  buf=create_string_buffer(128)
  raw.FPDFText_GetFontInfo(tp,start+offset,buf,128,None)
  assert b"Italic" in buf.value,buf.value
 tp.close()
 pg.close()
