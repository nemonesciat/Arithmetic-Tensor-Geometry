sizes44=dict(hinges44=160,area44=126,one44=109,three44=119,record44=119,spend44=120,corner44=171,order44=145,stairs44=186,select44=125,pause44=140,common44=124,knot44=164,join44=132,merge44=128,gap44=135,prime44=105)
def draw44(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    if name=='hinges44':
        for x,dx,h in [(53,0,100),(215,80,60)]:
            pts=[(x,122),(x+100,122),(x+100+dx,122-h),(x+dx,122-h)]
            for i,p in enumerate(pts):line(*p,*pts[(i+1)%4],teal,4)
            if dx:line(x+dx,122,x+dx,122-h,rust,1.4)
            for p in pts:dot(*p,ink,4)
            label(x+50+dx/2,149,'height  '+('3/5' if dx else '1'))
    elif name=='area44':
        table([['u','v','Dot product','Area'],['(1, 0)','(0, 1)','0','1'],['(1, 0)','(4/5, 3/5)','4/5','3/5'],['(1, 0)','(1, 0)','1','0']],[95,125,120,90])
    elif name=='one44':
        table([['First row','Second row','Determinant','Squared length'],['(1, 0)','(0, 1)','1','2'],['(1, 9)','(0, 1)','1','83']],[93,105,109,123])
    elif name=='three44':
        table([['Board','Two copies','Four copies','Six copies'],['Opposites','2','    ','    '],['Signed square','0','4','    '],['Five lamps','0','0','12']],[130,100,100,100])
    elif name=='record44':
        table([['Board','F','G','H'],['First','nonzero','.','.'],['Second','0','nonzero','.'],['Third','0','0','nonzero']],[112,106,106,106])
    elif name=='spend44':
        table([['(x, y)','F','G','G - xF'],['(1, 1)','0','1','1'],['(2, 4)','0','16','16'],['(3, 9)','0','81','81']],[115,105,105,105])
    elif name in ('corner44','stairs44'):
        tips=[(2,1)] if name=='corner44' else [(4,0),(2,2),(1,4),(0,5)]
        def pos(i,j):return 97+39*i,138-22*j
        for i,j in tips:
            x,y=pos(i,j)
            box(x-7,15,344-x,y-8,pale)
        for i in range(7):
            label(97+39*i,159,i)
            for j in range(6):
                dot(*pos(i,j),rust if (i,j) in tips else teal if any(i>=a and j>=b for a,b in tips) else gray,4.4 if (i,j) in tips else 2)
        for j in range(6):label(73,142-22*j,j)
        label(39,25,'y power')
        label(381,159,'x power')
        if name=='corner44':dot(*pos(1,3),gold,4)
    elif name=='order44':
        table([['Order','Product','Total degree','Power of x'],['1','x³','3','3'],['2','xy²','3','1'],['3','y³','3','0'],['4','x²','2','2']],[80,115,125,110])
    elif name=='select44':
        for j,nums in enumerate([[3,1,2,1,2,4,3,5],[4,2,1,3,2,0,4,5]]):
            label(45,31+38*j,['First','Second'][j])
            for i,v in enumerate(nums):
                x=102+42*i
                box(x-18,10+38*j,36,32,gold if i in [1,3,6,7] else pale if i==4 else cream)
                label(x,31+38*j,v)
        label(215,109,'Green and gold first. Keep gold on the second pass.',teal)
    elif name=='pause44':
        for i,x in enumerate((73,215,357)):
            line(x-48,56,x+48,56,gray)
            line(x,12,x,100,teal if i<2 else gray,4 if i<2 else 1)
            if i==2:dot(x,56,rust,5)
            label(x,123,['After x²','After x to the fourth','After y to the sixth'][i])
    elif name=='common44':
        for i,k in enumerate([2,4,6]):
            label(37,28+38*i,'FGH'[i])
            for j in range(12):
                x=78+28*j
                box(x-13,9+38*i,26,26,pale if j//k%2==0 else gold)
                label(x,27+38*i,j+1)
    elif name=='knot44':
        pts=[(138,29),(292,29),(292,131),(138,131)]
        for i,(x,y) in enumerate(pts):
            for j in range(i):line(x,y,*pts[j],rust if i<3 else teal,2)
        for i,(x,y) in enumerate(pts):
            dot(x,y,ink,5)
            label(x+(-22 if x<200 else 22),y+5,i+1,ink,14)
    elif name=='join44':
        for j,x in enumerate([95,335]):
            box(x-49,25,98,82,pale)
            label(x,71,['First','Second'][j],ink,14)
            for y in [43,66,89]:line(x+(49 if j else -49),y,x+(78 if j else -78),y,gray)
        for y in [51,81]:line(144,y,286,y,teal,2)
        label(215,32,'Settle both')
    elif name=='merge44':
        table([['New piece','Wires settled','Wires still loose on piece'],['1 with 2','1','4'],['12 with 3','2','3'],['123 with 4','3','0']],[117,120,193])
    elif name=='gap44':
        for i,k in enumerate([1,2,3]):
            y=23+i*43
            label(40,y+4,'q = '+str(k))
            x=91+259/(k*k)
            line(91,y,406,y,gray)
            line(91,y,x,y,rust,4)
            dot(91,y,ink)
            dot(x,y,teal)
            label(91,y+17,'0')
            label(x,y+17,['1','1/4','1/9'][i])
    elif name=='prime44':
        table([['Unit square','Determinant','Two-copy drawing'],['Integers','1','2'],['Modulo two','1','0']],[135,130,165])
