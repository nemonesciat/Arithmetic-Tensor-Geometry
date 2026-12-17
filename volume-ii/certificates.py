"""Chapter 37. Two polynomial certificates for four binary slots."""
from math import sqrt

sizes37 = dict(five37=159, board37=186, shear37=153, chain37=126,
               degree37=145, terms37=134, box37=144, bounds37=159,
               mod37=128, opposite37=146, pairs37=163, signs37=148,
               move37=152, interval37=128, rational37=136)

addresses37 = ('11','12','21','22')
example37 = ((1,1,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,2))


def draw37(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    if name=='five37':
        for j,addr in enumerate(('1111','1112','1212','2121','2222')):
            x=41+87*j
            for i,v in enumerate(addr):
                a=x-36+18*i
                box(a,23,17,33,teal if i<2 else ink)
                label(a+8.5,44,v,cream,12)
            label(x,88,2 if j==4 else 1,rust,15)
        label(215,129,'Row pair     /     Column pair',ink)
    elif name=='board37':
        for i,addr in enumerate(addresses37):
            label(99,58+34*i,addr,teal)
            label(157+52*i,19,addr,ink)
            for j,v in enumerate(example37[i]):
                x=157+52*j
                box(x-25,37+i*34,50,32,rust if i==j else pale)
                label(x,58+i*34,v,cream if i==j else ink,13)
    elif name=='shear37':
        table([['Slot','Lists mixed together','Other pair'],
               ['First','Rows 11, 21','Rows 12, 22'],
               ['Second','Rows 11, 12','Rows 21, 22'],
               ['Third','Columns 11, 21','Columns 12, 22'],
               ['Fourth','Columns 11, 12','Columns 21, 22']],[88,177,165])
    elif name=='chain37':
        for i,(top,bottom) in enumerate([('Integer input','F(T) is integral'),('Allowed move','F(gT) = F(T)'),('Size estimate','Bound on length')]):
            x=66+i*149
            box(x-63,23,126,30,teal)
            label(x,42,top,cream)
            label(x,81,bottom)
        for x in (132,281):
            line(x,38,x+17,38,ink,1.4)
            for k in (-1,1):line(x+12,38+k*3,x+17,38,ink,1.4)
    elif name=='degree37':
        table([['Degree d','Bound on |F|','Bound on S'],
               ['2','C S','|F| / C'],['4','C S²','√(|F| / C)'],
               ['6','C S³','Cube root of (|F| / C)']],[99,140,191])
    elif name=='terms37':
        for j,perm in enumerate(((0,1,2,3),(1,0,2,3),(1,2,0,3))):
            x=71+j*144
            for a,b in enumerate(perm):
                for k in range(4):
                    box(x-44+22*k,6+22*a,20,20,(teal if j!=1 else rust) if k==b else pale)
            label(x,118,('Plus','Minus','Plus')[j])
    elif name=='box37':
        table([['Row','11','12','21','22'],
               ['Squared length','2','1','1','4'],
               ['Product so far','2','2','2','8']],[138,73,73,73,73])
    elif name=='bounds37':
        for i,(caption,v) in enumerate([('All terms',sqrt(2/24)),('Four entries',4*sqrt(2/24)),('Row volume',4*sqrt(2))]):
            y=15+49*i
            label(58,y+17,caption)
            box(123,y,41*v,24,teal)
            label(398,y+17,f'{v:.3f}',ink)
    elif name=='mod37':
        table([['Modulus','Diagonal','Determinant','Conclusion'],
               ['2','1, 1, 1, 0','0','Undecided'],
               ['3','1, 1, 1, 2','2','Nonzero over Z']],[86,116,104,124])
    elif name=='opposite37':
        for j,(a,b) in enumerate([('1111','2222'),('1212','2121'),('1112','2221')]):
            x=71+j*144
            for k in range(4):
                u=x-39+26*k
                line(u,43,u,71,gray,.8)
                for i,v in enumerate((a[k],b[k])):
                    box(u-12,12+59*i,24,31,teal if v=='1' else ink)
                    label(u,32+59*i,v,cream,12)
            label(x,130,('1 × 2','1 × 1','1 × 0')[j],rust,12)
    elif name=='pairs37':
        table([['First address','Opposite','Sign','Contribution'],
               ['1111','2222','+','2'],['1112','2221','−','0'],
               ['1212','2121','+','1'],['Other five','Opposite pairs','Either','0']],[116,117,75,122])
    elif name=='signs37':
        table([['First digits','Product','Sign from first slot'],
               ['1 then 2','u(1) v(2)','+'],['2 then 1','u(2) v(1)','−']],[128,112,190])
    elif name=='move37':
        table([['Row','11','12','21','22'],
               ['11','√2','√2 / 3','0','0'],['12','0','1','0','0'],
               ['21','0','0','1','−2/3'],['22','0','0','0','√2']],[78,88,88,88,88])
    elif name=='interval37':
        def X(v):return 25+47*v
        line(X(0),65,X(8),65,gray,.8)
        line(X(6),65,X(20/3),65,teal,5)
        for v,t,dx,y in [(0,'0',0,92),(4*sqrt(2),'4√2',-10,39),(6,'6',-7,93),(20/3,'20/3',10,39),(8,'8',0,92)]:
            x=X(v)
            dot(x,65,teal if v in (6,20/3) else ink,3)
            label(x+dx,y,t)
        label(139,116,'Squared length',gray)
    elif name=='rational37':
        table([['Array','Squared length','Determinant','Pair sum'],
               ['T','8','2','3'],['T / 2','2','1/8','3/4'],
               ['T / 3','8/9','2/81','1/3']],[89,140,112,89])
