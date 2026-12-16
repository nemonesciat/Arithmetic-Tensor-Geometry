"""Chapter 8. All coordinates are in page points, down from the top."""
from reportlab.graphics.shapes import Polygon

dimensions=dict(sheet8=142,three8=99,system8=94,free8=94,lists8=105,wires8=117,
                star8=203,blocks8=100,pick8=126,stack8=113,product8=131,
                measure8=95,parity8=135,metric8=115,collision8=99)

def draw_complement(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    def panel(x,y,w,h,t,k=pale,f=ink,z=12):
        box(x,y,w,h,k)
        label(x+w/2,y+h/2+4,t,f,z)
    def poly(pts,k):
        d.add(Polygon([a for x,y in pts for a in (x,d.height-y)],fillColor=k,strokeColor=None))
    if name=='sheet8':
        poly([(34,107),(159,51),(399,78),(274,134)],pale)
        x,y=182,93
        poly([(x,y),(235,69),(324,79),(271,103)],gold)
        for u,v,t in [(235,69,'U'),(271,103,'W'),(182,13,'N')]:
            line(x,y,u,v,rust if t=='N' else teal,2)
            dot(u,v,rust if t=='N' else teal,3)
            label(u+13,v+3,t)
        dot(x,y,ink,3)
        label(110,100,'solution plane',teal)
    elif name=='three8':
        table([['view','12','13','23'],['area','5','-3','2'],['normal','z = 5','y = 3','x = 2']],[100,110,110,110])
    elif name in ('system8','free8'):
        free=name=='free8'
        rows=[['C',-2,1,1,0],['D',-1,-3,0,1]] if free else [['A',1,0,2,1],['B',0,1,-1,3]]
        for j,t in enumerate('xyst'):
            label(133+76*j,15,t,gray)
        for i,row in enumerate(rows):
            for j,v in enumerate(row):
                panel(19+76*j,23+i*35,74,33,str(v),teal if not j else pale if (j>2)==free else gold,cream if not j else ink)
    elif name=='lists8':
        table([['view','12','13','14','23','24','34'],['p','1','-1','3','-2','-1','7'],['q','7','1','-2','3','1','1']],[70]+[60]*6)
    elif name=='wires8':
        for i,s in enumerate(['1234','1324','1423']):
            for j,t in enumerate(s):
                a=23+143*i+j*32
                b=23+143*i+(int(t)-1)*32
                k=teal if j<2 else rust
                line(a,24,b,78,k,2)
                label(a,17,t,k)
                label(b,93,t,k)
            label(71+143*i,115,['0 swaps    +','1 swap    -','2 swaps    +'][i])
    elif name=='star8':
        table([['I','p','J','inversions','sign','q at J'],
               ['12','1','34','0','+','1'],['13','-1','24','1','-','1'],
               ['14','3','23','2','+','3'],['23','-2','14','2','+','-2'],
               ['24','-1','13','3','-','1'],['34','7','12','4','+','7']],[60,60,60,100,60,90])
    elif name=='blocks8':
        for i,(t,u) in enumerate([('A     k rows','I'),('B     r rows','J')]):
            x=12+i*216
            label(x+92,15,t)
            for j in range(5):
                panel(x+j*37,25,35,43,str(j+1),gold if (j in [0,2])==(i==0) else pale)
            label(x+92,88,u+' = '+('13' if not i else '245'),teal)
    elif name=='pick8':
        for j in range(4):
            label(114+j*65,13,j+1)
        for i,row in enumerate([[1,0,2,1],[0,1,-1,3],[0,1,0,0],[0,0,0,1]]):
            label(48,36+i*27,['A','B','axis 2','axis 4'][i])
            for j,v in enumerate(row):
                panel(82+j*65,19+27*i,63,25,str(v),gold if i>=2 and v else pale if i<2 and j%2==0 else cream)
    elif name in ('stack8','product8'):
        prod=name=='product8'
        label(79,16,'T' if prod else 'S')
        label(312,16,'T times transpose of S' if prod else 'S times transpose of S')
        panel(9,25,140,40,'A',teal,cream)
        panel(9,67,140,40,'unit rows J' if prod else 'B',gold)
        line(158,66,190,66,gray)
        for i,t in enumerate(['G','0','unused' if prod else '0','B at J, transposed' if prod else 'Gram of B']):
            panel(198+115*(i%2),25+42*(i//2),113,40,t,[teal,pale,pale,gold][i],cream if not i else ink,11)
    elif name=='measure8':
        table([['primitive list','maximum','sum of squares'],['1, -1, 3, -2, -1, 7','7','65'],['7, 1, -2, 3, 1, 1','7','65']],[194,96,140])
    elif name=='parity8':
        for i in range(-2,3):
            for j in range(-2,3):
                x,y=102+i*27,66-j*27
                dot(x,y,teal if (i+j)%2==0 else rust,5)
                if (i+j)%2:dot(x,y,cream,3.6)
        for x,y in [(129,39),(129,93)]:
            line(102,66,x,y,teal,1.7)
        label(278,31,'Free coordinates (s,t)',ink)
        label(278,63,'Filled    /    same parity',teal)
        label(278,94,'Open    /    opposite parity',rust)
        label(278,119,'One half of the grid survives',gray)
    elif name=='metric8':
        line(30,57,192,57,gray,.6)
        line(111,1,111,113,gray,.6)
        for a,b,k in [(49,-49,ink),(49,49,teal),(26,52,rust)]:
            line(111-a,57-b,111+a,57+b,k,2)
        for i,(t,k) in enumerate([('Fixed direction    (1,1)',ink),('Usual normal    (1,-1)',teal),('Weighted normal    (1,-2)',rust)]):
            label(307,28+i*32,t,k,12)
    else:
        assert name=='collision8'
        for y,t in [(3,'(1,1,0)'),(59,'(0,0,1)')]:
            panel(12,y,103,37,t)
            line(115,y+18,201,49,teal)
        panel(190,31,53,36,'3',gold)
        label(331,44,'x + 2y + 3z')
        label(331,66,'same answer',teal)
