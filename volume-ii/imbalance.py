"""Chapter 35. Weights, savings and the equality case."""
from math import sqrt

sizes35 = dict(boards35=139, blind35=145, scores35=153, savings35=155,
               pair35=142, next35=134, circle35=166, bound35=158,
               steps35=138, fork35=150, diagonal35=143, finish35=147)


def draw35(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    def board(x,vals,caption):
        for i,t in enumerate(vals):
            a=x-44+45*(i%2)
            b=10+39*(i//2)
            box(a,b,43,37,pale if t=='0' else teal)
            label(a+21.5,b+23,t,ink if t=='0' else cream,13)
        label(x,114,caption)
    if name=='boards35':
        board(111,['1','1','1','2'],'Third digit 1')
        board(319,['−1','2','−1','1'],'Third digit 2')
    elif name=='blind35':
        for i,(a,b) in enumerate([(7,7),(4,10),(7,7)]):
            y=10+i*46
            label(41,y+18,['First','Second','Third'][i])
            for x,w,k in [(89,a,teal),(89+23*a,b,ink)]:
                box(x,y,w*23,29,k)
                label(x+w*11.5,y+19,w,cream,12)
    elif name=='scores35':
        table([['Switch','a','b','c','ac − b²','Gap²'],
               ['First','7','6','7','13','144'],
               ['Second','4','0','10','40','36'],
               ['Third','7','2','7','45','16']],[92,51,51,51,99,86])
    elif name=='savings35':
        label(166,14,'Left after adjustment',teal)
        label(371,14,'Saved',rust)
        for j,n in enumerate((13,40,45)):
            y=29+j*42
            length=2*sqrt(n)
            label(40,y+18,('First','Second','Third')[j])
            box(83,y,20*length,26,teal)
            box(83+20*length,y,20*(14-length),26,rust)
            label(139,y+17,f'{length:.2f}',cream)
            label(400,y+17,f'{14-length:.2f}',rust)
    elif name=='pair35':
        table([['','Four positions','Weight'],
               ['U','1,   1,   −1,   2','7'],
               ['V','1,   2,   −1,   1','7'],
               ['U + V','2,   3,   −2,   3','26'],
               ['V − U','0,   1,   0,   −1','2']],[104,229,97])
    elif name=='next35':
        board(108,['2','3','0','√13'],'First board')
        board(322,['−2','3','0','−√13'],'Second board')
    elif name=='circle35':
        from math import cos,sin,pi
        x,y,r=113,84,67
        for i in range(100):
            t=i*pi/50
            u=(i+1)*pi/50
            line(x+r*cos(t),y-r*sin(t),x+r*cos(u),y-r*sin(u),gray,.85)
        line(x,y,x+.8*r,y,teal,2)
        line(x+.8*r,y,x+.8*r,y-.6*r,rust,2)
        line(x,y,x+.8*r,y-.6*r,ink,1.6)
        dot(x,y,ink,2.5)
        dot(x+.8*r,y-.6*r,ink,3)
        label(x+26,y+17,'4/5',teal)
        label(x+90,y-18,'3/5',rust)
        label(316,52,'Imbalance   4/5',teal,12)
        label(316,84,'Retained   3/5',rust,12)
        label(316,116,'Saved   2/5',ink,12)
    elif name=='bound35':
        table([['Imbalance','At least saved','Actual saving'],
               ['0','0%','0%'],['1/5','2%','2.02%'],
               ['3/5','18%','20%'],['4/5','32%','40%'],
               ['1','50%','100% in the limit']],[130,135,165])
    elif name=='steps35':
        for i in range(7):
            x=23+i*64
            h=93*(.8**i)
            box(x,110-h,7,h,teal)
            if i<6:line(x+7,110-h,x+64,110-h,gray,.9)
            label(x+3,128,i)
        line(10,110,421,110,gray,.8)
        label(295,22,'One fifth saved per step',ink)
    elif name=='fork35':
        table([['If the limit of S is','Absolute gaps','Relative gaps'],
               ['Zero','Tend to zero','May persist'],
               ['Positive','Tend to zero','Tend to zero']],[153,130,147])
    elif name=='diagonal35':
        board(108,['x','0','0','y'],'U')
        board(322,['r','s','t','u'],'V')
    elif name=='finish35':
        table([['Array','Initial S','Δ','Limiting S'],
               ['D','2','1','2'],['W','3','0','0'],
               ['Four lamps','19','16','8'],
               ['Opening boards','14','0','0']],[147,91,75,117])
