"""One column per initially correct trace. Standard library only."""
from audit_margins import *
base=Path(__file__).resolve().parent
with (base/'margins.csv').open(encoding='utf8') as f:
 rows=sorted([r for r in parse(list(csv.DictReader(f))) if r['ok']],key=lambda r:min(r['w']))
h=366;w=936;ink='#19344a';teal='#086c64';rust='#a44321'
svg=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Forecast minimum lead for each originally correct answer, with actual outcome">']
def rect(x,y,w,h,col):svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}"/>')
def text(x,y,t,size=13,col=ink,anchor='start'):
 svg.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" font-family="Arial,sans-serif" text-anchor="{anchor}">{t}</text>')
rect(0,0,w,h,'#fffefa')
text(24,32,'Minimum forecast lead at scale 1.50',22)
text(24,56,'Only originally correct traces. Height gives the forecast in natural log units. Color gives the observed outcome.',15)
for j,(col,t) in enumerate([(rust,'Damaged'),(teal,'Retained')]):
 rect(24+120*j,73,12,12,col);text(42+120*j,84,t,14)
text(870,84,'Positive predicts retention',13,ink,'end')
limit=max(1,math.ceil(max(abs(min(r['w'])) for r in rows)))
def Y(m):return 202-97*m/limit
for tick in [-limit,0,limit]:
 rect(64,Y(tick),844,1.2,ink if tick==0 else '#d9dcd6')
 text(56,Y(tick)+5,tick,13,ink,'end')
step=844/len(rows)
for j,r in enumerate(rows):
 m=min(r['w']);x=64+(j+.5)*step
 col=rust if r['lost'] else teal
 rect(x-step*.355,min(Y(m),Y(0)),step*.71,max(.6,abs(Y(0)-Y(m))),col)
 rect(x-step*.355,310,step*.71,5,col)
 text(x,331,r['id'],min(13,step*.61),ink,'middle')
text(485,355,'Case ID, ordered by forecast lead',13,ink,'middle')
svg.append('</svg>')
(base/'leads.svg').write_text('\n'.join(svg)+'\n',encoding='utf8')
