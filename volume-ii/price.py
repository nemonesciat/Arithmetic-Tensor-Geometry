"""The two slices, their determinant and local clearing costs."""
price_sizes=dict(dark20=135,clear20=112,recipes20=106,stairs20=161,boards20=125,
                 roots20=109,double20=106,short20=114,gap20=126,unit20=108,
                 optimum20=120,mirror20=135)

def draw_price(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    def tile(x,y,t,w=42,k=pale,z=13):
        box(x-w/2,y-15,w,30,k)
        label(x,y+4,t,cream if k in (ink,teal) else ink,z)
    def board(x,y,entries,hot=-1):
        for i,v in enumerate(entries):
            tile(x+44*(i%2)-22,y+32*(i//2),v,42,gold if i==hot else teal if v=='1' else pale)
    if name=='dark20':
        for x,t in [(86,'1/8'),(344,'-1/8')]:
            line(x,49,215,104,gray)
            tile(x,34,t,93,teal,15)
            label(x,12,'2-adic size 8',gray)
        tile(215,104,'0',62,gold,16)
        label(215,33,'Address 000',ink,12)
    elif name=='clear20':
        table([['Entry','In lowest terms','Power to clear','Cost at 2'],
               ['4/15','4/15','1','0'],['6/8','3/4','4','2'],['1/40','1/40','8','3']],[82,124,126,98])
    elif name=='recipes20':
        table([['Recipe','000','Singles','Pairs','111','Pieces at 000'],
               ['Q(16)','0','1','16','256','1/16 and -1/16'],
               ['C(4)','0','1','0','16','1/8 and -1/8']],[72,46,66,54,50,142])
    elif name=='stairs20':
        for j,(title,k) in enumerate([('One-sided',gray),('Centered at 2',rust),('Centered at odd primes',teal)]):
            x=[41,165,310][j]
            box(x-16,7,10,10,k);label(x+[29,36,54][j],16,title,k,10)
        for v in (0,2,4,6):
            y=128-v*15
            line(47,y,408,y,pale);label(29,y+4,str(v),gray,10)
        for i in range(1,7):
            x=22+i*60
            label(x,146,str(i),gray)
            for j,(v,k) in enumerate([(i,gray),((i+1)//2+1,rust),((i+1)//2,teal)]):
                box(x-19+j*14,128-15*v,12,15*v,k)
        label(215,160,'Required digits',ink,10)
    elif name=='boards20':
        for x,t,values in [(104,'A     /     Off','0110'),(326,'B     /     On','1000')]:
            label(x,19,t,teal,13);board(x,48,values,0)
        label(215,120,'Gold marks the upper left entry of each board.',gray)
    elif name=='roots20':
        table([['Choice','First contribution','Second contribution','Determinant'],
               ['z = r','0','(s - r)V','0'],['z = s','(r - s)U','0','0']],[70,121,141,98])
    elif name=='double20':
        board(88,35,['1','-z','-z','0'])
        line(157,51,220,51,gray)
        dot(220,51,teal,3)
        label(313,40,'1 times 0',ink,13)
        label(313,65,'minus (-z) times (-z)',teal,13)
    elif name=='short20':
        for i,(t,n) in enumerate([('Valuation of r',2),('Valuation of s',2),('Valuation of rs',4)]):
            y=33+i*30;label(70,y+4,t,gray)
            for j in range(5):
                box(150+51*j,y-10,47,20,(teal if i<2 else rust) if j<n else pale)
        label(374,14,'Fifth digit',rust,10)
    elif name=='gap20':
        for y,t in [(21,'Modulo 16'),(96,'Modulo 8')]:label(74,y+4,t,teal,12)
        for x,t in [(203,'4'),(355,'12')]:
            line(x,21,279,96,gray)
            tile(x,21,t,66)
        tile(279,96,'4',66,gold)
    elif name=='unit20':
        board(66,34,['1','0','0','0'],0)
        label(152,54,'minus s times',ink,10)
        board(246,34,['0','1','1','0'],0)
        label(310,54,'=',gray,14)
        board(373,34,['1','-s','-s','0'],0)
        label(215,103,'B - sA modulo p, with s reducing to zero',gray,10)
    elif name=='optimum20':
        table([['Required digits','1','2','3','4','5','6','7','8'],
               ['Minimum at odd primes','1','1','2','2','3','3','4','4'],
               ['Minimum at 2','1','2','3','3','4','4','5','5']],[158]+[34]*8)
    elif name=='mirror20':
        line(26,74,404,74,gray)
        line(102,33,328,33,teal)
        label(215,21,'Gap 2t',teal,12)
        for x,t,u in [(102,'-t','-1/(2t)'),(328,'t','1/(2t)')]:
            line(x,29,x,39,teal);dot(x,74,rust,5)
            label(x,61,t,rust,13);tile(x,111,u,92)
        dot(215,74,ink,3);label(215,63,'0',ink)
        label(215,115,'At 000',gray)
