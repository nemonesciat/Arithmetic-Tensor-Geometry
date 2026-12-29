from pathlib import Path
S=['<svg xmlns="http://www.w3.org/2000/svg" width="1060" height="344" viewBox="0 0 1060 344" font-family="Georgia,serif" fill="#172f3a"><rect width="1060" height="344" fill="#faf9f4"/>']
def text(x,y,t,size=18,anchor='start',c='#172f3a'):
    S.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{c}">{t}</text>')
def path(d,c,w=2):
    S.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"/>')
ink='#172f3a';teal='#006f70';rust='#aa4a22'
text(30,39,'I    Elimination of a unit pair',24)
text(525,39,'II    A cubic interaction at binary precision',24)
path('M486 20 V324','#d4d8d3',1)
text(65,82,'source',16);text(357,82,'target',16)
path('M112 116 H381 l-9 -5 m9 5 l-9 5',ink)
path('M112 230 L381 116 l-11 -1 m11 1 l-6 8',teal,3)
path('M112 116 L381 230 l-6 -8 m6 8 l-11 1',rust,3)
for x,y,t in [(96,116,'a'),(96,230,'b'),(398,116,'a + xb'),(398,230,'ya')]:
    text(x,y+6,t,20,'end' if x<100 else 'start')
text(241,106,'1');text(172,225,'x',21,'start',teal);text(307,225,'y',21,'start',rust)
text(30,284,'The first coordinate forces a = −xb.',19)
text(30,313,'The remaining coordinate is −xyb.',19)
for h in range(4):
    y=231-43*h
    text(542,y+6,str(h),16,'end')
    path(f'M554 {y} H1025','#d4d8d3',1)
for a in range(1,8):
    x=585+68*(a-1)
    text(x,257,str(a),16,'middle')
    for i,v in enumerate([min(3,a),max(0,min(3,a-3))]):
        if v:
            S.append(f'<rect x="{x-19+20*i}" y="{231-43*v}" width="18" height="{43*v}" fill="{[teal,rust][i]}"/>')
text(787,82,'Minimum channels at either cut',17,'middle')
text(787,285,'Precision a  (modulo 2ᵃ)',17,'middle')
for x,c,t in [(545,teal,'Coefficients'),(760,rust,'Samples at 0 and 2')]:
    path(f'M{x} 313 h27',c,6);text(x+37,319,t,17)
Path('plate.svg').write_text('\n'.join(S+['</svg>']),encoding='utf8')
