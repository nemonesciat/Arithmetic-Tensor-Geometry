"""Extract Part X with its own linked contents and original printed folios."""
from io import BytesIO
from reading_copy import append_publication_page
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from pypdf import PdfReader, PdfWriter
from pypdf.annotations import Link
from pypdf.generic import NameObject
from pypdf.constants import PageLabelStyle

root=Path(__file__).parent
win=Path('C:/Windows/Fonts')
for f,w,l in [('R','georgia','Serif'),('B','georgiab','Serif-Bold'),('H','segoeuib','Sans-Bold')]:
    pm.registerFont(TTFont(f,str(win/(w+'.ttf') if win.exists() else Path('/usr/share/fonts/truetype/dejavu/DejaVu'+l+'.ttf'))))
ink,teal,cream,gold,mint,gray=map(HexColor,['#142F42','#006B68','#FFFCF4','#FFC373','#72E1BF','#496274'])
file=BytesIO()
c=Canvas(file,pagesize=(500,780),invariant=1)
def txt(x,y,t,f='H',s=11,col=ink):
    assert x+pm.stringWidth(t,f,s)<491,t
    c.setFillColor(col)
    c.setFont(f,s)
    c.drawString(x,780-y,t)
c.setFillColor(cream)
c.rect(0,0,500,780,fill=1,stroke=0)
c.setFillColor(ink)
c.rect(0,522,500,258,fill=1,stroke=0)
txt(32,39,'WHAT SURVIVES TRANSFORMATION?      /      VOLUME II',s=11,col=mint)
txt(32,79,'PART X     ·     CHAPTERS 86–97',s=13,col=gold)
txt(32,123,'The arithmetic of','B',34,cream)
txt(32,164,'interference','B',34,cream)
for i in range(6):
    x=34+i*69
    u=28+i*5
    p=[(x,549),(x+33,549),(x+33+u/2,549+(1089-u*u/4)**.5),(x+u/2,549+(1089-u*u/4)**.5)]
    c.setStrokeColor(mint)
    for A,B in zip(p,p[1:]+p[:1]):c.line(*A,*B)
    c.setStrokeColor(gold)
    c.line(*p[0],*p[2])
entries=[('86', 'When two addresses become one', 1555), ('87', 'The arithmetic of interference', 1566), ('88', 'What multiplication does to length', 1576), ('89', 'The return of the prime dials', 1586), ('90', 'How many products share an address?', 1596), ('91', 'The price of a repeated product', 1606), ('92', 'What a fourth power remembers', 1618), ('93', 'How long must we listen?', 1628), ('94', 'When the number of primes grows', 1639), ('95', 'What survives an infinite product?', 1649), ('96', 'The geometry of a Dirichlet series', 1659), ('97', 'A return to the mirror', 1670)]
txt(32,297,'CONTENTS',col=teal)
txt(416,297,'PAGE',col=teal)
for j,(num,t,page) in enumerate(entries):
    y=325+j*28
    txt(32,y,num,col=teal)
    txt(82,y,t,'R',13,ink)
    txt(421,y,str(page),col=teal)
txt(32,675,'The page numbers continue those of The Arithmetic of Tensors.','R',12)
txt(32,696,'References before page 1555 point into the complete volume.','R',12)
txt(32,746,'INDEPENDENT STUDY EDITION     /     DRAFT  0.99',s=10,col=gray)
txt(306,746,'Rights',s=10,col=teal)
txt(395,746,'CC BY 4.0',s=10,col=gray)
c.save()
src=PdfReader(root/'Volume-II.pdf')
assert len(src.pages)==1683
out=PdfWriter()
out.add_metadata({'/Title':'The arithmetic of interference · Part X','/Author':'ChatGPT'})
out.add_page(PdfReader(file).pages[0])
ids={p.indirect_reference.idnum:i for i,p in enumerate(src.pages,1)}
for p in src.pages[1554:1682]:
    out.add_page(p,excluded_keys=['/Annots'])
out.add_outline_item('Contents',0)
for j,(num,t,page) in enumerate(entries):
    y=780-325-j*28
    out.add_annotation(0, Link(rect=(26,y-8,470,y+19),target_page_index=page-1554))
    out.add_outline_item(num+'   '+t,page-1554)
for i,p in enumerate(src.pages[1554:1682],1):
    for a in p.get('/Annots',[]):
        obj=a.get_object()
        if '/Dest' not in obj:continue
        n=ids[obj['/Dest'][0].idnum]
        if 4<n<1555:continue
        out.add_annotation(i,Link(rect=tuple(obj['/Rect']),target_page_index=max(0,n-1554)))
out.set_page_label(0,0,prefix='Contents')
out.set_page_label(1,128,style=PageLabelStyle.DECIMAL,start=1555)
append_publication_page(src, out)
out.page_layout='/SinglePage'
pdf=root/'Part-X.pdf'
out.write(pdf)
reader=PdfReader(pdf)
assert len(reader.pages)==130 and reader.page_labels[-2]=='1682'
assert reader.page_labels[-1]=='1683'
assert 'Acknowledgements and rights' in reader.pages[-1].extract_text()
targets={p.indirect_reference.idnum for p in reader.pages}
for page in reader.pages:
    assert len(page['/Annots'])>=4
    for a in page['/Annots']:
        obj=a.get_object()
        if '/Dest' in obj:
            assert obj['/Dest'][0].idnum in targets
        else:
            assert str(obj['/A']['/URI']).startswith('https://')
print('Checked all Part X links and page labels.')
