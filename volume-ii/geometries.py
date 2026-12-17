"""Vector artwork for the interlude after Chapter 29."""
geo_sizes=dict(pin29b=132,signed29b=126,twelve29b=146,places29b=98,costs29b=124,
    tilt29b=136,route29b=140,fixed29b=149,forced29b=130,jump29b=156,
    meeting29b=134,twice29b=140,return29b=117)

def draw_geo(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    def arrow(x,y,X,Y,k=teal):
        from math import hypot
        r=hypot(X-x,Y-y)
        a,b=(X-x)/r,(Y-y)/r
        line(x,y,X,Y,k,1.7)
        for s in (-3,3):
            line(X,Y,X-6*a+s*b,Y-6*b-s*a,k,1.7)
    def frame(cx,y,u,v,cap,under=False):
        a,b=u;c,e=v
        x=cx-(a+c)/2
        if under:
            box(x,y+e,a,-e,pale)
            line(x+a,y,x+a,y+e,gray,.8)
            line(x,y,x,y+e,gray,.8)
        for i in (0,1):
            line(x+i*c,y+i*e,x+i*c+a,y+i*e+b,teal,2)
            line(x+i*a,y+i*b,x+i*a+c,y+i*b+e,teal,2)
        dot(x,y,ink,3)
        dot(x+a+c,y+b+e,rust,4)
        label(cx,y+23,cap)
    if name=='pin29b':
        for j,(u,v,s) in enumerate([((34,0),(0,-34),'Original'),((0,-34),(-34,0),'Turn'),
                ((-34,0),(0,-34),'Reflect'),((34,0),(34,-34),'Shear'),((34,0),(0,0),'Project')]):
            frame(43+86*j,82,u,v,s)
        label(215,16,'One marked corner',teal)
    elif name=='signed29b':
        for j,(a,c,s) in enumerate([(44,44,'Shear   +1'),(88,0,'Stretch   +2'),(-44,0,'Reflect   −1')]):
            x=72+143*j-(a+c)/2
            line(x+a,84,x+a+c,40,gray)
            line(x+c,40,x+a+c,40,gray)
            arrow(x,84,x+a,84)
            arrow(x,84,x+c,40,rust)
            dot(x,84,ink,3)
            label(72+143*j,108,s)
    elif name=='twelve29b':
        for y,m,n,s in [(10,2,6,'A'),(94,1,12,'B')]:
            label(44,y+m*10+4,s,teal,15)
            for j in range(n):
                for i in range(m):box(87+20*j,y+20*i,19,19,teal if (i+j)%2 else pale)
            label(377,y+m*10+4,f'{m} × {n}')
    elif name=='places29b':
        table([['Number','Ordinary','At 2','At 3','Other primes'],['12','12','1/4','1/3','1'],['−12','12','1/4','1/3','1']],[78,92,66,66,128])
    elif name=='costs29b':
        for j,(k,c) in enumerate([(4,18),(24,22),(8,24)]):
            y=22+j*39
            label(44,y+4,f'{c} adds')
            for i in range(k):dot(100+i*11,y,teal,4)
            label(395,y+4,str(k),rust,13)
    elif name in ('tilt29b','return29b'):
        for j,t in enumerate([1,.5 if name=='tilt29b' else .125,0]):
            frame(72+143*j,85,(56,0),(56*t,-56),['S(1)','S(1/2)' if t==.5 else 'S(1/8)','I'][j],True)
    elif name=='route29b':
        for x,y,s in [(56,32,'(x, y)'),(374,32,'(x + ty, y)'),(56,111,'(x/t, y)'),(374,111,'(x/t + y, y)')]:
            box(x-52,y-16,104,32,pale)
            label(x,y+4,s)
        arrow(56,52,56,91)
        arrow(374,91,374,52)
        arrow(115,111,315,111)
        arrow(115,32,315,32,rust)
        label(215,22,'S(t)',rust)
        label(215,100,'S',teal)
        label(97,75,'Undo P(t)')
        label(338,75,'P(t)')
    elif name=='fixed29b':
        for j,x in enumerate([105,325]):
            if j:box(x-83,6,166,108,pale)
            line(x,6,x,114,gray,1)
            line(x-83,60,x+83,60,gray if j else teal,1 if j else 3)
            for a in range(-2,3):
                for b in range(-1,2):
                    if j or b==0:dot(x+a*32,60+b*35,teal)
                    else:arrow(x+a*32,60+b*35,x+a*32-b*17,60+b*35,rust)
            label(x,138,['S   /   Fixed line','I   /   Fixed plane'][j])
    elif name=='forced29b':
        for i,t in enumerate(['1','1/2','1/3','1/4','…','0']):
            x=131+54*i
            label(x,31,t,rust if i==5 else ink)
            if i<4:line(x,44,x,76,gray,1)
            dot(x,90,rust if i==5 else teal,12) if i!=4 else None
            label(x,94,'c' if i!=4 else '…',cream if i!=4 else ink)
        label(51,31,'Entry t')
        label(51,94,'Reading')
    elif name=='jump29b':
        for j,x in enumerate((32,253)):
            label(x+75,14,['Fixed dimension','Distance moved'][j])
            line(x,32,x,126,gray,1)
            line(x,126,x+149,126,gray,1)
            for i in range(3):label(x-13,130-i*41,i,gray,10)
            for i in (0,1):label(x+140*i,143,i,gray,10)
            label(x+159,130,'t')
            if not j:
                line(x,85,x+140,85,teal,2)
                dot(x,85,teal,5)
                dot(x,85,cream,3)
                dot(x,44,rust,5)
            else:
                line(x,126,x+140,85,rust,2)
                dot(x,126,rust)
    elif name=='meeting29b':
        for s,k,t in [(-1,teal,'X'),(1,rust,'Y')]:
            label(56,70+s*41,'Orbit of '+t,k)
            for i in range(7):
                u=.65**i
                dot(370-257*u,66+s*41*u,k,3.8)
            arrow(114,66+s*19,228,66+s*19,k)
        dot(370,66,ink,5)
        label(390,70,'Z')
    elif name=='twice29b':
        for x in range(100,325,56):line(x,13,x,119,gray,.6)
        for y in (36,92):line(81,y,350,y,gray,.6)
        for x,y,t in [(212,36,'(2, 1)'),(156,92,'(1, 0)'),(100,92,'(0, 0)')]:
            dot(x,y,ink)
            label(x,y+23 if y==92 else 23,t)
        arrow(206,42,162,86)
        arrow(149,92,107,92,rust)
        label(190,79,'N',teal)
        label(128,82,'N',rust)
