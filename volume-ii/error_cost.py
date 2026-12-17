"""Scaled diagrams for rational errors and local measurements."""
from math import sqrt, cos, sin, pi
error_sizes=dict(lamps14=97,inspect14=118,grid14=90,primitive14=78,scale14=89,
                 rulers14=174,support14=113,threshold14=142,sieve14=88,odd14=82,
                 budget14=109,steps14=111,squares14=98,strips14=184,rounds14=160,gaps14=87)

def draw_error(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    def tile(x,y,w,h,t,col=pale,size=12):
        box(x,y,w,h,col)
        label(x+w/2,y+h/2+size*.33,t,cream if col in (teal,ink) else ink,size)
    if name=='lamps14':
        for j,(v,t) in enumerate([(4,'2/15'),(9,'3/10')]):
            y=18+42*j
            label(47,y+4,'lamp '+str(j+1))
            box(84,y-8,31*v,16,teal if j==0 else ink)
            label(109+31*v,y+4,t)
        line(84,4,84,81,gray,1)
        label(84,94,'0',gray)
    elif name=='inspect14':
        table([['Lamp','Ordinary','At 2','At 3','At 5','Product'],['First','2/15','1/2','3','5','1'],['Second','3/10','2','1/3','5','1'],['Maximum','3/10','2','3','5','9']],[79,80,59,59,59,94])
    elif name=='grid14':
        line(34,46,394,46,gray)
        for j in range(11):
            x=34+36*j
            line(x,41,x,51,teal)
            label(x,70,j)
            if j in (4,9):
                dot(x,46,rust,5)
                label(x,27,['2/15','3/10'][int(j==9)],rust,13)
    elif name=='primitive14':
        for i,(t,u) in enumerate([('E','(8/15, 6/5)'),('15 E','(8, 18)'),('B','(4, 9)')]):
            x=10+147*i
            label(x+57,18,t,teal)
            tile(x,29,114,43,u,gold if i==2 else pale)
            if i<2:line(x+115,50,x+146,50,gray)
    elif name=='scale14':
        table([['Scale','At 2','At 3','At 5','At 7','Product'],['6/35','1/2','1/3','5','7','35/6']],[80,62,62,62,62,102])
    elif name=='rulers14':
        x,y=210,87
        r=7*sqrt(97)
        for j in range(96):
            a,b=2*pi*j/96,2*pi*(j+1)/96
            line(x+r*cos(a),y+r*sin(a),x+r*cos(b),y+r*sin(b),teal,1.6)
        for u in (-63,63):
            line(x+u,y-63,x+u,y+63,rust)
            line(x-63,y+u,x+63,y+u,rust)
        line(x-80,y,x+80,y,gray,.7)
        line(x,y-80,x,y+80,gray,.7)
        line(x,y,x+28,y-63,ink,2)
        dot(x,y,ink,3)
        dot(x+28,y-63,ink,4)
        label(x-9,y+15,'O')
        label(x+90,y+4,'x')
        label(x-12,12,'y')
        label(276,16,'(4, 9)')
        label(73,50,'square',rust,13)
        label(73,68,'radius 9',rust)
        label(352,109,'circle',teal,13)
        label(352,127,'radius \u221a97',teal)
    elif name=='support14':
        for j in range(3):
            x=71+144*j
            for i in range(9):
                tile(x-36+24*(i%3),6+24*(i//3),22,22,1 if i<(j+1)**2 else '',teal if i<(j+1)**2 else pale)
            label(x,100,['1 step','2 steps','3 steps'][j])
    elif name=='threshold14':
        for i in range(1,6):
            h=40*sqrt(i)
            x=65*i
            box(x-17,108-h,34,h,teal if i<4 else rust)
            label(x,127,i)
        line(25,108,365,108,gray)
        line(25,32,365,32,ink,1.6)
        label(397,36,'0.019')
        label(394,125,'lamps',gray)
    elif name in ('sieve14','odd14','gaps14'):
        n={'sieve14':16,'odd14':6,'gaps14':12}[name]
        x=lambda j:35+360*j/n
        if name=='gaps14':
            for j in [2,6,10]:box(x(j-1),30,60,20,pale)
        line(35,40,395,40,gray)
        for j in range(n+1):
            line(x(j),36,x(j),44,gray)
            if name=='sieve14' and j%8==0:
                dot(x(j),40,teal,5)
                label(x(j),65,['0','8/30','16/30'][j//8])
            if name=='odd14':
                label(x(j),65,197+j)
                if j in (3,4):
                    dot(x(j),40,rust if j==3 else teal,5)
                    label(x(j),20,'bound' if j==3 else 'first odd',rust if j==3 else teal)
            if name=='gaps14':
                if j in [2,6,10]:dot(x(j),40,teal,5)
                if j in [4,5]:
                    dot(x(j),40,rust,4)
                    label(x(j),22,j-2,rust)
                if j in [1,2,3,5,6,7,9,10,11]:label(x(j),69,j-2)
    elif name=='budget14':
        for j in range(4):
            tile(86+34*(j%2),5+34*(j//2),32,32,'1',teal)
        tile(275,5,66,66,'4',gold,15)
        label(119,94,'four unit errors')
        label(308,94,'one error of size 2')
    elif name=='steps14':
        table([['Step','Error','Denominator','Height'],['1/2','1/4','4','1'],['1/4','1/16','16','1'],['1/8','1/64','64','1']],[90,100,145,95])
    elif name=='squares14':
        table([['Family','First error','Denominator'],['Unrestricted','4/201','201'],['Centered','4/225','225']],[165,115,150])
    elif name=='strips14':
        box(95,20,140,140,pale)
        box(95,6,140,14,teal)
        box(235,20,14,140,teal)
        box(235,6,14,14,gold)
        label(165,95,'1',ink,16)
        label(165,175,'1')
        line(243,13,286,13,ink,.9)
        label(331,17,'1/100')
        line(242,84,286,84,ink,.9)
        label(331,88,'1/10')
        label(165,17,'1/10',cream,10)
    elif name=='rounds14':
        for i,t in enumerate(['A','B','C','Z']):
            label(169+32*i,20,t)
            label(137,49+32*i,t)
            for j in range(4):
                k=int(i==3)+int(j==3)
                tile(154+32*j,29+32*i,30,30,['1','u','u\u00b2'][k],[pale,gold,teal][k])
        label(72,91,'round 1',gray)
        label(331,20,'round 2',gray)
