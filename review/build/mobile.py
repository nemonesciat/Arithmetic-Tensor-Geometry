"""Build the mobile edition directly from a full-size textbook PDF."""
import re,sys
from pathlib import Path
from pypdf import PdfReader,PdfWriter
from pypdf.generic import DecodedStreamObject,RectangleObject
import pypdfium2 as pdf
from PIL import ImageChops

def margins(s):
    # Only reposition running furniture, never the book's text or figures.
    for old,new in [(b'32 760',b'54 760'),(b'32 30',b'48 30'),(b'550 30',b'530 30'),(b'75 30',b'85 30')]:
        s=s.replace(b'BT 1 0 0 1 '+old+b' Tm /',b'BT 1 0 0 1 '+new+b' Tm /')
    return s.replace(b'n 32 750 m 580 750 l S',b'n 54 750 m 548 750 l S')

def links(doc):
    ids={p.indirect_reference.idnum:i for i,p in enumerate(doc.pages)}
    for i,p in enumerate(doc.pages):
        for a in p.get('/Annots',[]):
            link=a.get_object()
            d=link.get('/Dest')
            yield i,tuple(link['/Rect']),ids[d[0].idnum] if d else str(link.get('/A',{}).get('/URI'))

def build(src,out):
    w=PdfWriter(clone_from=src)
    for p in w.pages:
        assert tuple(p.mediabox)==(0,0,612,792)
        raw=p.get_contents().get_data()
        data=margins(raw)
        if data!=raw:
            st=DecodedStreamObject()
            st.set_data(data)
            p.replace_contents(st)
            p.compress_content_streams(level=9)
        p.mediabox=RectangleObject([36,0,566,792])
        p.cropbox=RectangleObject([36,0,566,792])
    w.write(out)
    print(out,out.stat().st_size,flush=True)
    a,b=map(PdfReader,[src,out])
    ll=list(links(a))
    assert ll==list(links(b))
    print('links',len(ll),'outside',[(i+1,r) for i,r,_ in ll if r[0]<36 or r[2]>566][:6],flush=True)
    x,y=map(pdf.PdfDocument,[src,out])
    assert len(x)==len(y)
    edges=[];diffs=[]
    for i in range(len(x)):
        p,q=x[i],y[i]
        assert q.get_size()==(530,792)
        t,u=p.get_textpage(),q.get_textpage()
        if ''.join(t.get_text_bounded().split())!=''.join(u.get_text_bounded().split()):diffs.append(i+1)
        t.close();u.close()
        im=q.render(scale=1).to_pil()
        before=p.render(scale=1).to_pil()
        for l,r in [(0,43),(560,612)]:
            strip=before.crop((l,48,r,743))
            bounds=ImageChops.difference(strip.crop((0,0,r-l-1,695)),strip.crop((1,0,r-l,695))).getbbox()
            # The original review-guide banners end at x=36 and x=576.
            if bounds and (l,bounds) not in [(0,(35,0,36,17)),(560,(15,0,16,17))]:
                edges.append((i+1,l))
        for l,r in [(0,7),(523,530)]:
            if ImageChops.difference(im.crop((l,0,r-1,792)),im.crop((l+1,0,r,792))).getbbox():
                edges.append((i+1,'trim'))
        # Rendering at a different origin can change antialiasing slightly.
        diff=ImageChops.difference(before.crop((36,48,566,743)),im.crop((0,48,530,743)))
        pixels=sum(diff.convert('L').histogram()[1:])
        if pixels>150: print('inspect',i+1,pixels,flush=True)
        p.close();q.close()
    print('pages',len(y),'text changes',diffs[:30],'edges',len(edges),edges[:50],flush=True)
    assert not diffs and not edges
if __name__=='__main__':
    src=Path(sys.argv[1])
    build(src,Path(sys.argv[2]))
