"""Render the observed traces. Each rectangle is one independently decoded branch."""
from pathlib import Path
import csv
base=Path(__file__).resolve().parent
with (base/'results.csv').open(encoding='utf8') as stream:
    rows=list(csv.DictReader(stream))
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1344 870" width="1344" height="870" role="img" aria-label="Sixty arithmetic examples at eight edit scales. Colors classify the change in the decoded trace.">']
def box(x,y,w,h,fill):
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>')
def text(x,y,s,size=13,align='middle',ink='#153448'):
    svg.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" text-anchor="{align}" fill="{ink}">{s}</text>')
box(0,0,1344,870,'#fffef9')
text(22,32,('Synthetic example' if rows[0].get('synthetic') else 'Preservation along a recurrent displacement'),23,'start')
text(22,56,'Each column is a displacement scale. The reference is the unmodified trace in column 0.',15,'start')
palette=['#c9e1ed','#9fddc6','#f4b099','#eeece4','#e1d9ee']
for x,c,l in zip([22,195,334,461,659],palette,['Kept correct','Repaired','Spoiled','Same wrong trace','Different wrong trace']):
    box(x,74,15,15,c)
    text(x+21,86,l,14,'start')
for j,name in enumerate(['Estimation','Held out']):
    left=21+660*j
    text(left,123,name,18,'start')
    text(left+35,148,'Case',13)
    for col,t in enumerate(['−½','0','½','1','1¼','1½','1¾','2']):
        text(left+106+71*col,148,t,14)
    for i,r in enumerate(rows[30*j:30*j+30]):
        y=156+23*i
        text(left+35,y+15,str(int(r['id'])+1))
        for col,k in enumerate(['back','native','half','unit','q5','q6','q7','double']):
            good=r[k]=='C'
            orig=r['native']=='C'
            code=(0 if orig else 1) if good else (2 if orig else 3 if r[k]==r['native'] else 4)
            x=left+72+71*col
            box(x,y,69,21,palette[code])
            text(x+34,y+15,['=','+','−','=','≠'][code])
svg.append('</svg>')
(base/'preservation.svg').write_text('\n'.join(svg)+'\n',encoding='utf8')

