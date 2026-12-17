"""Exact board layouts for Chapter 36. Coordinates run across each row."""
sizes36 = dict(extra36=202, ranks36=148, shrink36=163, obstacle36=144,
               lists36=170, signs36=143, normal36=151, action36=139,
               volume36=159, floor36=122, level36=156, cases36=143,
               missing36=150, model36=142, compare36=148)


def draw36(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    def board(x,y,values,w=32,highlight=-1):
        for i,t in enumerate(values):
            a=x-w+(i%2)*w
            b=y+(i//2)*w
            color=rust if i==highlight else pale if t=='0' else teal
            box(a+1,b+1,w-2,w-2,color)
            label(a+w/2,b+w/2+4,t,ink if color==pale else cream,12)

    if name=='extra36':
        for i,x in enumerate((115,245,375)):
            label(x,16,'Board '+str(i+1))
            for j in range(2):
                board(x,26+91*j,('100'+str(j),'0100','0010')[i],36,
                      3 if i==0 and j else -1)
        for j in range(2):label(28,68+91*j,'AB'[j],ink,15)
    elif name=='ranks36':
        table([['Cut','Largest possible','A','B'],
               ['Two rows','2','2','2'],['Two columns','2','2','2'],
               ['Three boards','3','3','3']],[142,158,65,65])
    elif name in ('shrink36','obstacle36'):
        rows=[['Address','Row','Column','Board','Total'],
              ['111','3','3','−4','2'],['122','3','−3','2','2'],
              ['213','−3','3','2','2']]
        if name=='obstacle36':
            rows=rows[:2]+[['221','−3','−3','−4','−10']]
        table(rows,[96,70,94,89,81])
    elif name=='lists36':
        table([['Position','Board 1','Board 2','Board 3'],
               ['11','1','0','0'],['12','0','1','0'],
               ['21','0','0','1'],['22','h','0','0']],[112,106,106,106])
    elif name=='signs36':
        table([['Omit','Sign','Minor','Component'],
               ['11','−','h','−h'],['12','+','0','0'],
               ['21','−','0','0'],['22','+','1','1']],[106,88,108,128])
    elif name=='normal36':
        for x,title,v in [(110,'A','0'),(320,'B','−1')]:
            board(x,9,[v,'0','0','1'],43)
            label(x,120,'Normal for '+title)
            label(x,140,'Determinant  '+v,teal)
    elif name=='action36':
        table([['On board entries','On normal entries','Product'],
               ['Multiply by 2','Multiply by 1/2','Unchanged'],
               ['Multiply by 1/2','Multiply by 2','Unchanged']],[149,155,126])
    elif name=='volume36':
        # Orthographic image of a shear of the first two edges of a box.
        for j,dx in enumerate((32,0)):
            x=31+214*j
            def point(i,k,l):return x+94*i+dx*k+37*l,107-67*k-26*l
            for i in (0,1):
                for k in (0,1):
                    for l in (0,1):
                        p=point(i,k,l)
                        for axis in range(3):
                            q=[i,k,l]
                            if q[axis]:continue
                            q[axis]=1
                            line(*p,*point(*q),teal if not i+k+l else gray,
                                 2 if not i+k+l else .7)
            dot(*point(0,0,0),ink,3)
            label(x+70,140,('Leaning edge','Perpendicular height')[j])
    elif name=='floor36':
        table([['Twice the area','Volume squared','Weight bound'],
               ['2|P|','≤  N · N','≤  (S/3)³']],[121,172,137])
    elif name=='level36':
        for i,(title,weights) in enumerate([('Before',(2,1,1)),('After',(2**(1/3),)*3)]):
            x=105+220*i
            for j,v in enumerate(weights):
                a=x+(j-1)*48
                box(a-16,111-44*v,32,44*v,(teal,ink,rust)[j])
                label(a,101,j+1,cream)
            line(x-90,111,x+90,111,gray,.7)
            label(x,137,title)
    elif name=='cases36':
        table([['Boards','Normal','Next move'],
               ['Dependent','Zero','Empty one board'],
               ['Independent','Rank one','Rotate the normal'],
               ['Independent','Rank two','Equalize its axes']],[139,118,173])
    elif name=='missing36':
        for i,x in enumerate((73,215,357)):
            board(x,10,('1000','0100','0010')[i],44)
            label(x,123,('11','12','21')[i],teal)
    elif name=='model36':
        for i,x in enumerate((73,215,357)):
            board(x,10,(['1','0','0','−s'],'0100','0010')[i],42)
            label(x,120,('Weight 2','Weight 1','Weight 1')[i])
    elif name=='compare36':
        table([['Format','Invariant degree','Capacity'],
               ['2 × 2 × 2','4','2√|Δ|'],
               ['2 × 2 × 3','6','3 × cube root of 2|P|']],[113,134,183])
