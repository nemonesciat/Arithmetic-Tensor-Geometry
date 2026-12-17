from math import exp
sizes41=dict(twins41=154,after41=154,pairs41=148,shear41=132,copies41=150,floor41=147,tangent41=154,mean41=116,read41=128)
def draw41(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    if name in ('twins41','after41','pairs41','read41'):
        for j,x in enumerate((108,322)):
            pair=name=='pairs41'
            vals='abcd' if pair else [1,1,0 if name=='after41' else 1,(-2*j if name=='after41' else 1-2*j)]
            for i,v in enumerate(vals):
                X=x-29+58*(i%2)
                Y=27+47*(i//2)
                box(X-26,Y-20,52,40,gold if (i in (0,3))!=bool(j) and pair or (not pair and i==3) else pale)
                label(X,Y+6,v,ink,17)
            label(x,117,(['ad','bc'] if pair else ['det = 0','det = -2'] if name=='read41' else ['A','B'])[j],teal,13)
    elif name=='shear41':
        table([['Before','After addition','Extra term'],['ad','a(d + ub)','uab'],['bc','b(c + ua)','uab']],[110,200,120])
    elif name=='copies41':
        table([['Address','First','Second','Third']]+[[s,*s] for s in ('111','122','212','221')],[115,105,105,105])
    elif name=='floor41':
        line(22,112,408,112,rust,1.6)
        for i in range(12):dot(34+32*i,112-95*.73**i,teal,4)
        label(215,135,'capacity',rust,12)
        label(245,28,'squared lengths',ink,12)
    elif name=='tangent41':
        def pt(t):return 172+153*t,118-29*exp(2*t)
        line(16,118,408,118,gray,1)
        line(172,8,172,142,gray,1)
        line(42,89+58*130/153,380,89-58*208/153,rust,1.6)
        for i in range(-95,65):line(*pt(i/100),*pt((i+1)/100),teal,2)
        dot(172,89,ink)
        label(218,25,'exp(2s)',teal,12)
        label(354,78,'1 + 2s',rust,12)
        label(406,137,'s')
    elif name=='mean41':
        for j in range(2):
            for i in range(6):
                v=(i+2*j)%6+1
                box(8+52*i,10+53*j,45,39,gold if v==1 else pale)
                label(30+52*i,35+53*j,v,ink,14)
            label(374,35+53*j,'mean  3.5',teal,13)


