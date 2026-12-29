from math import cos,sin,pi
from pathlib import Path
S=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 356" width="1100" height="356" fill="#163345" font-family="Georgia,serif"><rect width="1100" height="356" fill="#f6f6ef"/>']
def label(x,y,s,size=20,col='#163345',anchor="middle"):
 S.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{col}">{s}</text>')
def line(a,b,c,w=2):
 S.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{c}" stroke-width="{w}"/>')
teal='#006a67';red='#a64119'
for j,(x,c,title) in enumerate([(140,teal,'Star'),(395,red,'Complete')]):
 label(x,44,title,26)
 pts=[(x+a,157+b) for a,b in [(-68,-61),(68,-61),(68,61),(-68,61)]]
 for i,a in enumerate(pts):
  for k,b in enumerate(pts):
   if i<k and (j or i==0):line(a,b,c,3)
 for i,(a,b) in enumerate(pts):
  S.append(f'<circle cx="{a}" cy="{b}" r="18" fill="{c}"/>')
  label(a,b+7,i+1,20,'white')
 label(x,283,['threshold  1/2','threshold  1/4'][j],22,c)
 label(x,321,['Bell-local','Bell-nonlocal'][j],22,c)
line((532,26),(532,330),'#c3ccc5')
label(807,44,'Visibility of the parity correlation',24)
for j,(name,c,r) in enumerate([('Star',teal,2),('Complete',red,1)]):
 y=119+j*80
 label(584,y-22,name,20,c,'start')
 line((584,y),(1032,y),'#d8dcd5',11)
 line((584,y),(584+112*r,y),c,11)
for i,s in enumerate(['0','1/4','1/2','3/4','1']):
 x=584+i*112
 line((x,230),(x,240),'#657784')
 label(x,266,s)
line((808,74),(808,235),'#18384d',2)
label(807,319,'Line at 1/2  ·  coloured intervals are local',19)
Path('plate.svg').write_text(''.join(S+['</svg>']),encoding='utf-8')
