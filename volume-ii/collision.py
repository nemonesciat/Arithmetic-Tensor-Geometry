"""Coordinate lines and residue calculations for Chapter 19."""
from itertools import product

collision_sizes = dict(cube19=178, count19=125, boards19=132, blind19=94,
                       axes19=168, match19=100, terms19=124, sums19=178,
                       strip19=96, budget19=107)

def draw_collision(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    def tile(x,y,t,k=pale,w=42):
        box(x-w/2,y-14,w,28,k)
        label(x,y+4,t,cream if k==teal else ink,12)
    if name in ('cube19','sums19'):
        nodes=list(product(range(2),repeat=3))
        def xy(i,j,k):
            return 77+180*i+93*j,155-43*j-91*k
        for a in nodes:
            for b in nodes:
                if sum(abs(i-j) for i,j in zip(a,b))==1 and a<b:
                    line(*xy(*a),*xy(*b),teal if not sum(a) else gray,2.4 if not sum(a) else .8)
        for a in nodes:
            x,y=xy(*a)
            i,j,k=a
            value=(i+2*j+k)%3 if name=='sums19' else (2+2*i+4*j+6*k if sum(a)<2 else '?')
            tile(x,y,str(value),gold if not sum(a) else teal if sum(a)==1 else pale,31)
            label(x+(36 if i else -36),y+4+(-12 if j and not i else 12 if i and not j else 0),''.join(map(str,a)),gray)
    elif name=='count19':
        table([['Address','First list','Second list','Third list','Reading'],
               ['100','A','y','z','4'],['010','x','B','z','6'],
               ['001','x','y','C','8']],[85,80,100,85,80])
    elif name=='boards19':
        for x,t,values in [(112,'First switch off',[2,8,6,6]),(318,'First switch on',[4,7,3,3])]:
            label(x,16,t,teal,13)
            for j in range(2):
                label(x-23+j*46,41,str(j),gray)
                label(x-62,66+j*32,str(j),gray)
            for j,v in enumerate(values):
                tile(x-23+j%2*46,62+j//2*32,str(v),gold if t.endswith('on') and j==3 else pale)
    elif name=='blind19':
        table([['First list','Second list','Third list','000, 100, 010, 001','111'],
               ['(0, 1)','(0, 1)','(0, 1)','All zero','1'],
               ['(0, 2)','(0, 1)','(0, 1)','All zero','2']],[75,86,75,142,52])
    elif name=='axes19':
        for dx,dy,t,x,y in [(54,0,'T(i,0,0)',379,123),(-28,18,'T(0,j,0)',58,154),(0,-32,'T(0,0,k)',217,16)]:
            line(165,108,165+3*dx,108+3*dy,teal,2)
            for m in range(1,4):dot(165+m*dx,108+m*dy,teal,4)
            label(x,y,t,teal,12)
        dot(165,108,gold,8)
        label(128,98,'q',ink,14)
    elif name=='match19':
        table([['Pivot','Inverse mod 9','Line entry','Ratio mod 9'],
               ['2','5','8','4'],['11','5','17','4']],[80,130,100,120])
    elif name=='terms19':
        table([['Changes','After division by m','Modulo p'],
               ['One','ubc + avc + abw','ubc + avc + abw'],
               ['Two','m(uvc + ubw + avw)','0'],['Three','m squared times uvw','0']],[80,208,142])
    elif name=='strip19':
        table([['Tables','Agreement','Chosen entries','Quotient'],
               ['T and S','Modulo 32','44 and 12','32 / 32 = 1'],
               ['T/4 and S/4','Modulo 8','11 and 3','8 / 8 = 1']],[112,94,120,104])
    elif name=='budget19':
        for x in (125,174,223):
            line(x,26,x,83,teal)
            tile(x,22,'1')
            tile(x,83,'1')
        for x in (287,336,385):line(336,29,x,82,rust)
        tile(336,22,'One pair',gold,126)
        for x in (287,336,385):tile(x,83,'1',gold)
        label(48,26,'Before',teal)
        label(48,87,'At most',teal)
