from pathlib import Path
from collections import Counter
ink='#132f41';sea='#006963';red='#a74022';gold='#dfa13c';pale='#d9e1dc'
def start(h):
 return [f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="{h}" viewBox="0 0 1080 {h}" fill="{ink}" font-family="Georgia,serif"><rect width="1080" height="{h}" fill="#f6f7f1"/>']
def text(x,y,s,z=21,a="start",color=ink):
 S.append(f'<text x="{x}" y="{y}" font-size="{z}" text-anchor="{a}" fill="{color}">{s}</text>')
def save(f):Path(f+'.svg').write_text(''.join(S+['</svg>']),encoding='utf8')
S=start(372)
for j,(f,title) in enumerate([('det','47 deterministic assignments'),('shared','48 assignments in 24 pairs')]):
 w=list(map(int,Path('proof/'+f+'.txt').read_text().strip()))
 print(Counter(w))
 x=42+534*j
 text(x,39,title,26)
 for i,z in enumerate(w):
    s,b=divmod(i,8)
    S.append(f'<circle cx="{x+12+29*s}" cy="{76+29*b}" r="{[3,8,10.5,13][z]}" fill="{[pale,sea,gold,red][z]}"/>')
 for s in range(16):text(x+12+s*29,313,f'{s:x}',17,'middle')
text(37,353,'Weight in units of 1/64',20)
for i,(c,name) in enumerate(zip([pale,sea,gold,red],['0','1','2','3'])):
 S.append(f'<circle cx="{286+72*i}" cy="347" r="{[3,8,10.5,13][i]}" fill="{c}"/>')
 text(305+72*i,354,name,19)
text(690,353,'Columns index the sixteen slopes',20)
save('weights')
S=start(264)
text(31,38,'Equal sample sizes for seven binary measurements',26)
for j,name in enumerate(['Pairs','Triples']):
 text(31,111+67*j,name,22)
 for i in range(1,13):
    x=118+i*74
    if j==0:text(x,74,str(4*i),19,'middle')
    color=sea if (i%2==0 or (j==0 and i>=3)) else (red if j==0 else pale)
    S.append(f'<rect x="{x-29}" y="{89+j*67}" width="58" height="31" rx="4" fill="{color}"/>')
for i,(c,name) in enumerate([(sea,'Realized'),(red,'Compatible denominator, too few rows'),(pale,'Excluded by divisibility')]):
 x=[30,242,736][i]
 S.append(f'<rect x="{x}" y="224" width="24" height="16" fill="{c}"/>')
 text(x+35,239,name,20)
save('sizes')
