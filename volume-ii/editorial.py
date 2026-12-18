"""Figures for the worked examples and the graph-volume interlude."""
from math import sin,cos,pi,log
from reportlab.pdfbase.pdfmetrics import stringWidth

tables = {
    'diags31': [['Moves', 'Diagonal', 'Squares', 'Product'], ['Integer', '1 and 2', '5', '2'], ['Orthogonal', '2 ± √2', '12', '2']],
    'areas31': [['Columns', '1, 2', '1, 3', '2, 3'], ['Area', '1', '1', '−1'], ['Square', '1', '1', '1']],
    'signs27test': [['Product', 'Left', 'Right', 'Output'], ['1', '0', '0', '0'], ['2', '0', '1', '0'], ['3', '1', '0', '0'], ['4', '−1', '0', '0'], ['5', '0', '−1', '0'], ['6', '0', '0', '1'], ['7', '0', '0', '−1']],
    'gains77': [['Light count', '0', '1', '2', '3', '4'], ['Words', '1', '4', '6', '4', '1'], ['Mass × 625', '256', '256', '96', '16', '1']],
    'tangent81': [['T', 'Unit velocity', 'Dot product', 'Rate'], ['(3,4)', '(0.6,0.8)', '5', '5/√26'], ['(3,4)', '(−0.8,0.6)', '0', '0']],
    'layers81': [['Order', 'Pieces on the diagonal board', 'Sum of squares'], ['0', '1', '1'], ['1', '3, 0, 0, 4', '25'], ['2', '12', '144']],
    'cuts81': [['Rows indexed by', 'Row for zero', 'Row for one'], ['Last switch', '1 0 0 1', '0 0 0 0'], ['First switch', '1 0 0 0', '0 0 1 0']],
    'trial1530': [['First hand', 'Second hand', 'Top row', 'Bottom row'], ['(1,1)', '(2,3)', '2 3', '2 3'], ['(2,3)', '(1,1)', '2 2', '3 3']],
    'trial1538': [['Change', 'New slips', 'Sum', 'Cost'], ['−3, −3, −3', '−2, −1, 3', '0', '27'], ['0, 0, −9', '1, 2, −3', '0', '81']],
    'trial1546': [['Second angle', '0°', '45°', '90°', '135°', '180°'], ['Bill', '1', '1.5', '1', '0.5', '1']],
    'trial1556': [['Row', 'Minus', 'Plus', 'Bills'], ['A²', '1 4 6 4 1', '1 4 6 4 1', '70, 70'], ['2AB', '2 4 0 −4 −2', '2 4 4 4 2', '40, 56'], ['B²', '1 0 −2 0 1', '1 0 2 0 1', '6, 6']],
    'trial1566': [['First', 'Second', 'Points (c,a) and (b,d)', 'Slope'], ['2 × 4', '4 × 2', '(4,2) (4,2)', '½'], ['2 × 4', '2 × 4', '(2,2) (4,4)', '1'], ['4 × 2', '4 × 2', '(4,4) (2,2)', '1'], ['4 × 2', '2 × 4', '(2,4) (2,4)', '2']],
    'sieve91': [['Divisors of 30', '1', '2, 3, 5', '6, 10, 15', '30'], ['Signed count', '30', '−15 −10 −6', '5 +3 +2', '−1']],
    'trial1585': [['Stop at u', 'π/2', 'π', '2π'], ['Last reading', '4', '0', '16'], ['Average', '6 + 16/π', '6', '6']],
    'trial1593': [['T', '10', '100', '300', '600'], ['δT', '0.100', '0.995', '2.985', '5.970'], ['Mean', '3.997', '3.686', '2.104', '1.897']],
    'trial1603': [['Power of 3', '1', '2', '4'], ['1', '1', '2', '4'], ['3', '3', '6', '12'], ['9', '9', '18', '36']],
    'trial1612': [['Total k', '0', '1', '2', '3', '4', '5'], ['Four choices', '1', '4', '10', '20', '35', '56'], ['Removed', '0', '0', '1', '4', '10', '20'], ['Left', '1', '4', '9', '16', '25', '36']],
    'trial1622': [['Ratio c', '1', '4', '9', '16'], ['Cosine', '1', '0.8', '0.6', '8/17'], ['Sine', '0', '0.6', '0.8', '15/17']],
    'trial1633': [['Fourth mean', 'Real part', 'Imaginary part', 'Squared radius'], ['148/5', '0.2', '0.8', '0.68'], ['164/5', '0.6', '0.8', '1']],
    'trial1417': [['Drawers', 'Before, kept', 'After, kept'], ['A B E', '5 of 6', '2 of 4'], ['A B C', '2 of 6', '3 of 4'], ['A B C E', '6 of 6', '3 of 4']],
    'trial1439': [['Light letters', '0', '1', '2', '3', '4'], ['One word', '81', '27', '9', '3', '1'], ['Whole layer', '81', '108', '54', '12', '1']],
    'trial1450': [['Allowed units lost', '1', '4', '13', '40'], ['Words kept', '15', '14', '11', '8'], ['Address bits', '4', '4', '4', '3']],
    'trial1461': [['Visits', '1', '2', '5', '10'], ['Cosine', '0.800', '0.640', '0.328', '0.107'], ['Squared share', '0.640', '0.410', '0.107', '0.012']],
    'trial1472': [['Line', 'First square', 'Second square', 'Total'], ['Horizontal', '9', '0', '9'], ['Tilted', '3.24', '10.24', '13.48'], ['Vertical', '0', '16', '16']],
    'trial1483': [['Kept', 'Restored', 'Squared error'], ['Both', '(0,1)', '0'], ['First', '(3,0)', '10'], ['Second', '(−3,1)', '9'], ['Neither', '(0,0)', '1']],
    'trial1494': [['Input', 'Ticket and differences', 'After dropping differences'], ['1 1 1 1', '1 0 0 0', '1 1 1 1'], ['1 2 1 0', '1 1 0 −1', '1 1 1 1'], ['0 1 1 1', '0 1 1 1', '0 0 0 0']],
    'trial1505': [['Lit positions', 'Individual losses', 'Joint loss'], ['100, 010, 001', 'One third each', '1'], ['111', 'One each', '1'], ['000, 111', 'One half each', 'One half']],
    'trial1518': [['Ticket changed', 'Seats affected', 'Squared error'], ['1', 'All seven', '7'], ['2', '2, 4, 5', '3'], ['5', '5', '1']],
}
sizes_edit={key:26*len(rows) for key,rows in tables.items()}
sizes_edit.update(dict.fromkeys('thread31 seat66all rows85change string81 graph81 scale81 fold86 orth87 swing88 split89 price90 sieve91plot time92 wait93 box94new double95 angle96 mirror97'.split(),134))

def draw_edit(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    if name in tables:
        rows=tables[name]
        widths=[max(stringWidth(x,'H',11) for x in col)+11 for col in zip(*rows)]
        pad=(430-sum(widths))/len(widths)
        table(rows,[w+pad for w in widths])
        return
    def path(pts,col=teal):
        for p,q in zip(pts,pts[1:]):line(*p,*q,col,2)
    def tri(x,y,w,h,s,t):
        path([(x,y),(x+w,y),(x+w,y-h)],gray)
        line(x,y,x+w,y-h,teal,2.6)
        path([(x+w-9,y),(x+w-9,y-9),(x+w,y-9)],gray)
        label(x+w/2,y+17,s)
        label(x+w+17,y-h/2+3,t,rust)
    def bars(x,y,values,w,h):
        for i,v in enumerate(values):
            box(x+i*w,y-max(v*h,0),w-4,abs(v*h),teal if v>=0 else rust)
        line(x-4,y,x+len(values)*w,y,gray)
    if name=='thread31':
        for y,x in [(32,131),(94,291)]:
            line(48,y,382,y,ink,2)
            for j in (48,x,382):dot(j,y,rust if j==x else teal,6)
            label(215,y+23,'Diameter  1',gray)
    elif name=='seat66all':
        for x,u,v in [(100,30,0),(317,20,20)]:
            path([(x-49,5),(x+49,5),(x+49,103),(x-49,103),(x-49,5)])
            for s in [-1,1]:line(x-49,54-s*49,x+49,54+s*49,gray)
            dot(x+u,54-v,rust,5)
            label(x,125,'A working seat' if not v else 'A failing seat')
    elif name=='rows85change':
        for x in (86,330):
            for i in range(4):
                for j in range(4):
                    change=x==330 and (i,j)==(2,1)
                    box(x+26*j-51,26*i+2,24,24,rust if change else teal if i==j else pale)
                    label(x+26*j-39,26*i+18,'−1' if change else int(i==j),cream if change or i==j else gray)
            label(x,124,'Identity' if x==86 else 'After subtraction')
        label(205,56,'Row 3 − row 2',rust)
    elif name=='string81':
        tri(52,106,270,90,'x','1')
        line(52,106,135,106,rust,4)
        line(135,106,126.7,81.1,gray)
        line(52,106,126.7,81.1,gold,3)
        label(105,67,'Projection')
        label(210,38,'Thread',teal)
    elif name=='graph81':
        for x,h,c in [(52,69,'10'),(262,92,'17')]:
            tri(x,108,23,h,'1',str(h//23))
            label(x+90,59,'Square  '+c,teal)
    elif name=='scale81':
        for j,(t,s) in enumerate([(0.1,'1/10'),(0.25,'1/4'),(1,'1')]):
            y=7+j*33
            label(39,y+15,'t = '+s)
            x=84
            for v,k in zip((1,25*t*t,144*t**4),(gray,teal,rust)):
                w=333*v/(1+25*t*t+144*t**4)
                box(x,y,w,22,k);x+=w
        for j,k in enumerate((gray,teal,rust)):
            box(42+j*136,112,13,13,k);label(91+j*136,123,'Order '+str(j),k)
    elif name=='fold86':
        for x,v in [(95,[2,3,2,3]),(325,[2,2,3,3])]:
            for i,b in enumerate(v):
                u=x-24+48*(i%2);y=21+42*(i//2)
                box(u-22,y-17,44,34,rust if i in [1,2] else teal)
                label(u,y+4,b,cream)
            label(x,114,'Middle sum   5')
        label(210,48,'Transpose',gray)
    elif name=='orth87':
        tri(44,106,180,60,'Silent part','')
        label(124,49,'Original',teal)
        label(313,76,'Common part',rust)
        line(224,106,224,46,rust,3)
    elif name in ('swing88','time92','wait93'):
        f,top,span,words={
            'swing88':(lambda x:1+sin(2*x)/2,1.5,2*pi,'A full turn of the second hand'),
            'time92':(lambda x:(2+2*cos(x))**2,16,2*pi,'A full turn of the second lamp'),
            'wait93':(lambda x:2+2*sin(x)/x if x else 4,4,6*pi,'Three beats     ·     mean from the start')}[name]
        line(30,102,398,102,gray)
        m={'swing88':1,'time92':6,'wait93':2}[name]
        line(30,102-90*m/top,398,102-90*m/top,rust)
        label(17,106-90*m/top,m,rust)
        path([(30+368*i/180,102-90*f(i*span/180)/top) for i in range(181)])
        label(215,125,words)
    elif name=='split89':
        for x,b in [(32,[2,4,0,-4,-2]),(265,[2,4,4,4,2])]:
            bars(x,53,b,27,11)
            label(x+65,121,'Opposite signs' if x==32 else 'Equal signs')
    elif name=='price90':
        for x,b in [(18,[1,2,2,3,2,2,1,2,1]),(252,[1,2,3,4,3,2,1])]:
            bars(x,98,b,20,21)
            label(x+len(b)*10,120,'Squares   32' if x==18 else 'Squares   44')
    elif name=='sieve91plot':
        from math import gcd
        for x in (61,268):
            for i in range(1,11):
                for j in range(1,11):
                    dot(x+10*i,109-j*10,teal if gcd(i,j)==1 and (x==61 or max(i,j)>5) else pale,3.4)
            label(x+54,124,'Primitive points' if x==61 else 'Outer border')
    elif name=='box94new':
        for j in range(3):
            for i in range(3):
                v=2**i*3**j
                box(30+45*i,9+36*j,42,33,teal if v<=9 else rust)
                label(51+45*i,30+36*j,v,cream)
        label(300,50,'Shelf alone     5, 7, 8',teal)
        label(300,80,'Box alone     12, 18, 36',rust)
    elif name=='double95':
        for j in range(5):
            for i in range(5):dot(66+17*(i+j),55+12*(i-j),teal if i<j else rust,5)
        label(135,128,'Five by five')
        bars(261,94,[1,2,3,4,5,4,3,2,1],16,16)
        label(331,122,'Slice by difference')
    elif name=='angle96':
        tri(57,104,120,90,'4','3')
        label(99,43,'5',teal)
        label(316,49,'Cosine   4/5')
        label(316,76,'Square   16/25',teal)
    elif name=='mirror97':
        for x,k in [(80,1),(300,-1)]:
            y=64+40*k
            path([(x,y),(x+94,y),(x+150,y-80*k),(x+56,y-80*k),(x,y)])
            line(x+56,y-80*k,x+94,y,rust,2)
            dot(x+56,y-80*k,ink)
            label(x+72,126,'Above' if k==1 else 'Below')
    else:raise KeyError(name)
