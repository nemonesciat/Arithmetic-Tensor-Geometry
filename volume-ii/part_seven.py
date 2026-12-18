"""Extract Part VII with its own linked contents and original printed folios."""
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
txt(32,79,'PART VII     ·     CHAPTERS 58–65',s=13,col=gold)
txt(32,123,'The geometry of','B',34,cream)
txt(32,164,'measurement','B',34,cream)
c.setStrokeColor(mint)
c.setLineWidth(1.1)
c.line(41,565,459,565)
for x,v in zip([41,250-209/(5**.5),250+209/(5**.5),459],['−1','−1 / √5','1 / √5','1']):
    c.setFillColor(gold);c.circle(x,565,4.4,fill=1,stroke=0)
    txt(x-pm.stringWidth(v,'H',10)/2,239,v,'H',10,mint)
entries=[('58', 'Three visitors', 1178), ('59', 'Every pair leaves a mark', 1191), ('60', 'The square returns', 1204), ('61', 'Where should we stand?', 1217), ('62', 'Which lamp will suffer?', 1230), ('63', 'How evenly can we disagree?', 1243), ('IV', 'One integer under several rulers', 1256), ('64', 'When the visitors meet', 1260), ('65', 'Four pins on a board', 1273)]
txt(32,297,'CONTENTS',col=teal)
txt(416,297,'PAGE',col=teal)
for j,(num,t,page) in enumerate(entries):
    y=331+j*33
    txt(32,y,num,col=teal)
    txt(82,y,t,'B' if j in [6] else 'R',13,teal if j in [6] else ink)
    txt(421,y,str(page),col=teal)
txt(32,675,'The page numbers continue those of The Arithmetic of Tensors.','R',12)
txt(32,696,'References before page 1178 point into the complete volume.','R',12)
txt(32,746,'INDEPENDENT STUDY EDITION     /     DRAFT  0.99',s=10,col=gray)
txt(306,746,'Rights',s=10,col=teal)
txt(395,746,'CC BY 4.0',s=10,col=gray)
c.save()
src=PdfReader(root/'Volume-II.pdf')
assert len(src.pages)==1683
out=PdfWriter()
out.add_metadata({'/Title':'The geometry of measurement · Part VII','/Author':'ChatGPT'})
out.add_page(PdfReader(file).pages[0])
ids={p.indirect_reference.idnum:i for i,p in enumerate(src.pages,1)}
for p in src.pages[1177:1285]:
    out.add_page(p,excluded_keys=['/Annots'])
out.add_outline_item('Contents',0)
for j,(num,t,page) in enumerate(entries):
    y=780-331-j*33
    out.add_annotation(0, Link(rect=(26,y-8,470,y+19),target_page_index=page-1177))
    out.add_outline_item(num+'   '+t,page-1177)
for i,p in enumerate(src.pages[1177:1285],1):
    for a in p.get('/Annots',[]):
        obj=a.get_object()
        if '/Dest' not in obj:continue
        n=ids[obj['/Dest'][0].idnum]
        if 4<n<1178:continue
        out.add_annotation(i,Link(rect=tuple(obj['/Rect']),target_page_index=max(0,n-1177)))
out.set_page_label(0,0,prefix='Contents')
out.set_page_label(1,108,style=PageLabelStyle.DECIMAL,start=1178)
append_publication_page(src, out)
out.page_layout='/SinglePage'
pdf=root/'Part-VII.pdf'
out.write(pdf)
reader=PdfReader(pdf)
assert len(reader.pages)==110 and reader.page_labels[-2]=='1285'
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
print('Checked all Part VII links and page labels.')
