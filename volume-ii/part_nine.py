"""Extract Part IX with its own linked contents and original printed folios."""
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
txt(32,79,'PART IX     ·     CHAPTERS 76–85',s=13,col=gold)
txt(32,123,'The geometry of','B',34,cream)
txt(32,164,'compression','B',34,cream)
for i in range(1,32):
    h=i.bit_length()-1
    x=250+26*(i-2**h-(2**h-1)/2)*2**(4-h)
    y=589-h*14
    if h:
        c.setStrokeColor(mint)
        c.line(x,y,x+(1 if i%2==0 else -1)*13*2**(4-h),y+14)
    c.setFillColor(gold)
    c.circle(x,y,2.6,fill=1,stroke=0)
entries=[('76', 'Where did the length go?', 1423), ('77', 'The most crowded layer', 1435), ('78', 'Almost all the length', 1447), ('79', 'The dimension we actually need', 1459), ('80', 'Whose coordinates?', 1471), ('81', 'The best possible cut', 1483), ('VI', 'How large is a hypotenuse?', 1495), ('82', 'The price of recovery', 1503), ('83', 'What the integers permit', 1515), ('84', 'Can several observers compress together?', 1527), ('85', 'What survives compression?', 1539)]
txt(32,297,'CONTENTS',col=teal)
txt(416,297,'PAGE',col=teal)
for j,(num,t,page) in enumerate(entries):
    y=325+j*28
    txt(32,y,num,col=teal)
    txt(82,y,t,'R',13,ink)
    txt(421,y,str(page),col=teal)
txt(32,675,'The page numbers continue those of The Arithmetic of Tensors.','R',12)
txt(32,696,'References before page 1423 point into the complete volume.','R',12)
txt(32,746,'INDEPENDENT STUDY EDITION     /     DRAFT  0.99',s=10,col=gray)
txt(306,746,'Rights',s=10,col=teal)
txt(395,746,'CC BY 4.0',s=10,col=gray)
c.save()
src=PdfReader(root/'Volume-II.pdf')
assert len(src.pages)==1683
out=PdfWriter()
out.add_metadata({'/Title':'The geometry of compression · Part IX','/Author':'ChatGPT'})
out.add_page(PdfReader(file).pages[0])
ids={p.indirect_reference.idnum:i for i,p in enumerate(src.pages,1)}
for p in src.pages[1422:1554]:
    out.add_page(p,excluded_keys=['/Annots'])
out.add_outline_item('Contents',0)
for j,(num,t,page) in enumerate(entries):
    y=780-325-j*28
    out.add_annotation(0, Link(rect=(26,y-8,470,y+19),target_page_index=page-1422))
    out.add_outline_item(num+'   '+t,page-1422)
for i,p in enumerate(src.pages[1422:1554],1):
    for a in p.get('/Annots',[]):
        obj=a.get_object()
        if '/Dest' not in obj:continue
        n=ids[obj['/Dest'][0].idnum]
        if 4<n<1423:continue
        out.add_annotation(i,Link(rect=tuple(obj['/Rect']),target_page_index=max(0,n-1422)))
out.set_page_label(0,0,prefix='Contents')
out.set_page_label(1,132,style=PageLabelStyle.DECIMAL,start=1423)
append_publication_page(src, out)
out.page_layout='/SinglePage'
pdf=root/'Part-IX.pdf'
out.write(pdf)
reader=PdfReader(pdf)
assert len(reader.pages)==134 and reader.page_labels[-2]=='1554'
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
print('Checked all Part IX links and page labels.')
