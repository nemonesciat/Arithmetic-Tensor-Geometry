"""Local maxima and the two ways to group six list heights."""
from itertools import product

global_sizes=dict(corners21=164,places21=156,scale21=99,choice21=114,
    powers21=96,tests21=104,ratio21=105,letters21=125,witness21=102,
    bound21=100,collect21=151,bills21=110,growth21=118)

def draw_global(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    def tile(x,y,t,w=44,col=pale,z=12):
        box(x-w/2,y-14,w,28,col)
        label(x,y+4,t,cream if col in (teal,ink) else ink,z)
    if name=='corners21':
        for x,title,hot in [(38,'Ordinary size',0),(261,'Size at 17',3)]:
            label(x+65,14,title,teal,13)
            def loc(a,b,c):return x+85*a+45*b,137-32*b-68*c
            for a in product(range(2),repeat=3):
                for b in product(range(2),repeat=3):
                    if a<b and sum(abs(i-j) for i,j in zip(a,b))==1:
                        line(*loc(*a),*loc(*b),gray,1)
            for a in product(range(2),repeat=3):
                X,Y=loc(*a)
                dot(X,Y,teal,3.5)
                if sum(a)==hot:tile(X,Y,'000' if hot==0 else '111',40,gold)
    elif name=='places21':
        table([['Switches on','Ordinary','At 2','At 17'],['0','1','1','1'],
               ['1','4/17','1/4','17'],['2','16/289','1/16','289'],
               ['3','64/4913','1/64','4913'],['Maximum','1','1','4913']],[114,115,100,101])
    elif name=='scale21':
        table([['Table','Ordinary','At 2','At 17','Height'],['P(4/17)','1','1','4913','4913'],
               ['(17/8) P(4/17)','17/8','8','289','4913']],[121,86,59,82,82])
    elif name=='choice21':
        table([['Ruler','(1, 1/2)','(1, 3)','(1, 1/4)','Address','Size'],
               ['Ordinary','Off','On','Off','010','3'],['At 2','On','Off','On','101','8']],[91,74,62,74,75,54])
    elif name=='powers21':
        table([['Step','List height','Each piece','Sum'],['4/17','17','4913','289'],
               ['4/101','101','1030301','10201']],[84,110,130,106])
    elif name=='tests21':
        for y,t,u in [(22,'8 = 2 x 2 x 2','3 binary digits'),(80,'9 = 3 x 3','2 ternary digits')]:
            line(70,51,188,y,gray)
            tile(194,y,t,114)
            label(339,y+4,u,teal,12)
        tile(64,51,'72',65,gold,14)
    elif name=='ratio21':
        table([['First switch','From X','From Y','Board'],['Off','U','V','A = U + V'],
               ['On','rU','sV','B = rU + sV']],[113,90,90,137])
    elif name=='letters21':
        for x,t,chars in [(113,'A     /     Off','abcd'),(317,'B     /     On','efgh')]:
            label(x,17,t,teal,13)
            for i,c in enumerate(chars):
                tile(x-23+46*(i%2),45+31*(i//2),c,44,gold if c in 'bce' else pale,14)
        label(215,114,'Gold entries lie within E of 1. All others lie within E of 0.',gray)
    elif name=='witness21':
        table([['Recipe','r','s','Sum','Product'],['C(t)','t','-t','0','-t squared'],
               ['Q(t)','t','0','t','0']],[108,67,67,78,110])
    elif name=='bound21':
        line(71,47,359,47,gray,2)
        for x,t,u in [(71,'N / (4E)','Lower bound'),(215,'n','Reduced denominator'),(359,'bd','Before cancellation')]:
            tile(x,47,t,83,gold if x==215 else pale)
            label(x,85,u,gray)
        label(215,14,'Possible order, allowing equality',teal)
    elif name=='collect21':
        for j,t in enumerate(('From X','From Y')):
            x=140+100*j
            label(x,14,t,teal)
            for i in range(3):
                tile(x,36+i*31,'H('+('X' if j==0 else 'Y')+str(i+1)+')',94)
            tile(x,133,['H(X)','H(Y)'][j],94,teal)
        for i,t in enumerate(('First','Second','Third')):
            y=36+i*31
            label(42,y+4,t,ink)
            tile(360,y,'At least N / (4E)',128,gold,11)
        label(360,14,'Row product',rust)
        label(42,137,'Product',teal)
    elif name=='bills21':
        table([['Recipe','H(X)','H(Y)','Product'],['C(4/17)','4913','4913','24137569'],
               ['Q(16/257)','16974593','1','16974593']],[110,103,90,127])
    elif name=='growth21':
        table([['n','Required at least','Centered pair']]+
              [[str(n),f'{n**12//64:,}',f'{(n*n+1)**6:,}'] for n in (4,8,16)],[52,185,193])
