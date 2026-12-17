"""Diagrams for reduction of pure tables and their sums."""
reduction_sizes = dict(halves18=102, shares18=108, shift18=130, minimum18=109,
                       switch18=143, slices18=138, witness18=94, choice18=105, digits18=110)

def draw_reduction(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    def cell(x,y,t,k=pale,w=38):
        box(x-w/2,y,w-2,29,k)
        label(x-1,y+19,t,cream if k==teal else ink,13)
    if name=='halves18':
        table([['Numerators','Sum','Half','Parity'],['1 and 1','2','1','Odd'],
               ['1 and 3','4','2','Even']],[145,85,85,115])
    elif name=='shares18':
        table([['Question','Check','Answer modulo 5'],['3x = 1','3 times 2 = 6','2'],
               ['5x = 1','5x always gives 0','No solution']],[122,164,144])
    elif name=='minimum18':
        table([['List','Entries','Valuations at 2','Least'],['A','1/2, 3','-1, 0','-1'],
               ['B','4, 2','2, 1','1'],['C','5, 8','0, 3','0']],[70,125,150,85])
    elif name=='switch18':
        table([['Address','uuu','eee','Difference / 2','Parity'],['000','1','1','0','0'],
               ['001, 010, 100','2','0','1','1'],['011, 101, 110','4','0','2','0'],
               ['111','8','0','4','0']],[112,58,58,125,77])
    elif name=='witness18':
        table([['Slice of T','Upper left','Upper right'],['First switch off','0','1'],
               ['First switch on','1','2']],[176,127,127])
    elif name=='digits18':
        for i,t in enumerate(['Difference mod 9','Quotient mod 3']):
            label(80,27+59*i,t,teal,12)
            for j in range(3):
                x=202+87*j
                if not i:line(x,36,x,66,gray)
                cell(x,7+59*i,str((1 if i else 3)*j),gold if j==1 else pale,60)
    elif name=='shift18':
        for x,a,b in [(113,['1/2','3/2'],['2','6']),(340,['1','3'],['1','3'])]:
            for i in range(2):
                label(x-61,54+i*32,a[i],teal,13)
                label(x-19+i*38,24,b[i],teal,13)
                for j in range(2):cell(x-19+j*38,35+i*32,str(3**(i+j)))
            label(x,117,'Original' if x==113 else 'Rescaled',gray)
        label(219,72,'=',ink,17)
    elif name=='slices18':
        for x,t,entries in [(73,'A','0110'),(215,'B','1000'),(357,'A + B','1110')]:
            label(x,18,t,teal,14)
            for j,v in enumerate(entries):
                cell(x-19+38*(j%2),33+31*(j//2),v,teal if v=='1' else pale)
            label(x,119,'Rank 1' if t=='B' else 'Rank 2',rust if t=='B' else gray,12)
    elif name=='choice18':
        for i in range(3):
            x=73+i*142
            for j in range(3):
                cell(x+38*(j-1),18,'f' if i==j else 'e',gold if i==j else pale)
            label(x,78,['100','010','001'][i],teal,13)
