"""Paired samples of the minimum margin along the frozen edit direction."""
import csv
from pathlib import Path
base=Path(__file__).resolve().parent
with (base/'slices.csv').open(encoding='utf8') as f:rows={int(r['id']):r for r in csv.DictReader(f)}
ink='#152f44';teal='#06746e';rust='#aa4024';gray='#667b86'
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 352" width="940" height="352" role="img" aria-label="Sampled minimum trace leads from scale 1 to 1.50, showing a return to success and a late failure">','<rect width="940" height="352" fill="#fffefa"/>']
def text(x,y,t,n=14,col=ink,align='start'):
 s.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{n}" fill="{col}" text-anchor="{align}">{t}</text>')
def line(a,b,x,y,c='#ccd6d6',width=1):
 s.append(f'<path d="M{a} {b} L{x} {y}" fill="none" stroke="{c}" stroke-width="{width}"/>')
text(22,31,'Two sections through the trace fibre',22)
text(22,55,'Minimum lead over all legal rival digits, in natural log units. Segments connect sampled values only.')
for l,i,caption in [(57,21,'Loss and recovery'),(522,4,'Loss near the endpoint')]:
 text(l,85,f'Case {i}    /    {caption}',17)
 for k in [-3,-2,-1,0,1,2,3]:
  y=200-31*k
  line(l,y,l+365,y,ink if not k else '#e6e7df')
  text(l-11,y+5,str(k),13,gray,'end')
 pairs=[]
 for q,key in [(1,'m100'),(1.25,'m125'),(1.375,'m1375'),(1.5,'m150')]:
  v=float(rows[i][key]);x=l+(q-1)*730;y=200-31*v
  if pairs:line(*pairs[-1][:2],x,y,gray,1.5)
  pairs.append((x,y,v));text(x,319,str(q),13,ink,'middle')
 for x,y,v in pairs:
  col=teal if v>0 else rust
  s.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{col}"/>')
  text(x,y+(-10 if v>0 else 19),f'{v:+.2f}',13,col,'middle')
text(470,342,'Correction scale',13,ink,'middle')
s.append('</svg>')
(base/'sections.svg').write_text('\n'.join(s)+'\n',encoding='utf8')
