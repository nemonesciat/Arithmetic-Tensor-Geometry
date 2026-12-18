"""Extract Part VIII with its own linked contents and original printed folios."""
from io import BytesIO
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
txt(32,79,'PART VIII     ·     CHAPTERS 66–75',s=13,col=gold)
txt(32,123,'The height of','B',34,cream)
txt(32,164,'what survives','B',34,cream)
for j,weights in enumerate([[3,1],[9,3,3,1],[27,9,9,3,9,3,3,1]]):
    x=34
    for i,w in enumerate(weights):
        b=432*w/sum(weights)
        c.setFillColor([mint,gold][i%2]);c.rect(x,576-17*j,b-2,12,fill=1,stroke=0);x+=b
entries=[('66', 'Where should the fifth visitor stand?', 1277), ('67', 'The height of what survives', 1290), ('68', 'What did the inequality cost?', 1303), ('V', 'A right angle in the printer', 1318), ('69', 'What does the missing space cost?', 1321), ('70', 'Can every cut be wrong?', 1334), ('71', 'Does the order matter?', 1347), ('72', 'How much of a digit can we spend?', 1360), ('73', 'What the field permits', 1373), ('74', 'Two tensors with the same discriminant', 1386), ('75', 'The conservation law', 1399)]
txt(32,297,'CONTENTS',col=teal)
txt(416,297,'PAGE',col=teal)
for j,(num,t,page) in enumerate(entries):
    y=325+j*28
    txt(32,y,num,col=teal)
    txt(82,y,t,'B' if j in [3] else 'R',13,teal if j in [3] else ink)
    txt(421,y,str(page),col=teal)
txt(32,675,'The page numbers continue those of The Arithmetic of Tensors.','R',12)
txt(32,696,'References before page 1277 point into the complete volume.','R',12)
txt(32,746,'INDEPENDENT STUDY EDITION     /     DRAFT  0.97a',s=10,col=gray)
txt(395,746,'CC BY 4.0',s=10,col=gray)
c.save()
src=PdfReader(root/'Volume-II.pdf')
assert len(src.pages)==1640
out=PdfWriter()
out.add_metadata({'/Title':'The height of what survives · Part VIII','/Author':'ChatGPT'})
out.add_page(PdfReader(file).pages[0])
ids={p.indirect_reference.idnum:i for i,p in enumerate(src.pages,1)}
for p in src.pages[1276:1411]:
    out.add_page(p,excluded_keys=['/Annots'])
out.add_outline_item('Contents',0)
for j,(num,t,page) in enumerate(entries):
    y=780-325-j*28
    out.add_annotation(0, Link(rect=(26,y-8,470,y+19),target_page_index=page-1276))
    out.add_outline_item(num+'   '+t,page-1276)
for i,p in enumerate(src.pages[1276:1411],1):
    for a in p.get('/Annots',[]):
        obj=a.get_object()
        if '/Dest' not in obj:continue
        n=ids[obj['/Dest'][0].idnum]
        if 4<n<1277:continue
        out.add_annotation(i,Link(rect=tuple(obj['/Rect']),target_page_index=max(0,n-1276)))
out.set_page_label(0,0,prefix='Contents')
out.set_page_label(1,135,style=PageLabelStyle.DECIMAL,start=1277)
out.page_layout='/SinglePage'
pdf=root/'Part-VIII.pdf'
out.write(pdf)
reader=PdfReader(pdf)
assert len(reader.pages)==136 and reader.page_labels[-1]=='1411'
targets={p.indirect_reference.idnum for p in reader.pages}
for page in reader.pages:
    assert len(page['/Annots'])>=4
    for a in page['/Annots']:
        assert a.get_object()['/Dest'][0].idnum in targets
print('Checked all Part VIII links and page labels.')
