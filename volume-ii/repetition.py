"""Chapter 11. All plots use exact data before projection into page coordinates."""
from reportlab.lib.colors import HexColor

repeat_sizes=dict(unit11=92,partner11=114,split11=159,corner11=148,four11=113,
                  cube11=161,join11=98,decay11=152,orders11=161,read11=118,
                  basis11=132,repeat11=87,ceiling11=114,regroup11=121)

def draw_repeat(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    light=HexColor('#9FBBB7')
    def tile(x,y,w,h,t,k=pale,z=11):
        box(x,y,w,h,k)
        label(x+w/2,y+h/2+z*.32,t,cream if k in (ink,teal) else ink,z)
    def matrix(x,y,values,w,h,key=None):
        for i,row in enumerate(values):
            for j,t in enumerate(row):
                tile(x+j*w,y+i*h,w-2,h-2,t,gold if (i,j)==key else pale)
    if name=='unit11':
        line(33,43,397,43,gray,1)
        for j in range(4):
            x=65+100*j
            dot(x,43,rust if j==2 else teal if j==1 else gray,4 if j in (1,2) else 2)
            label(x,66,str(1503+j))
        label(165,23,'together',teal)
        label(265,23,'pure lower bound',rust)
    elif name=='partner11':
        for i in range(2):
            x=60+219*i
            label(x+44,16,['dual partners','scaled partners'][i],teal)
            matrix(x,26,[[1 if i==0 else 47,0],[0,1 if i==0 else 47]],45,41)
        line(171,66,259,66,gray)
        label(215,55,'× 47',rust,13)
    elif name=='split11':
        x,y=215,78
        line(46,y,384,y,gray,.75)
        line(x,5,x,151,gray,.75)
        for j in range(-4,5):
            for k in range(-1,2):
                dot(x+40*j,y-60*k,teal,2.7)
        for i in (-2,2,4):
            label(x+i*20,y+16,i,gray)
        for j in [-3,3]:
            label(x-13,y-j*20+4,j,gray)
        line(x,y,x+80,y-60,rust,1.8)
        line(x+80,y-60,x+80,y,light)
        dot(x+80,y-60,rust)
        label(x+99,y-43,'(4,3)',rust)
        label(x-11,y+16,'O')
        label(398,y+4,'x')
        label(x+11,11,'y')
    elif name=='corner11':
        for j in range(2):
            x=48+j*216
            for i,t in enumerate(['P','Q']):
                label(x+34+i*71,17,t,teal)
                label(x-15,54+i*56,t,teal)
            for i,t in enumerate(['P with P','P with Q','Q with P','Q with Q']):
                tile(x+i%2*71,26+i//2*56,69,54,('47I' if i==1 else '0') if j else t,
                     gold if i==1 else pale)
    elif name=='four11':
        for i,t in enumerate(['A with A','A with B','B with A','B with B']):
            x=8+109*i
            label(x+43,16,t,teal)
            v=[0]*4
            v[i]=[4,6,6,9][i]
            matrix(x,27,[v[:2],v[2:]],43,40,divmod(i,2))
    elif name=='cube11':
        def point(i,j,k):
            return 86+103*i+148*j,116-33*i-70*k
        for i in (0,1):
            for j in (0,1):
                for k in (0,1):
                    for axis,bit in enumerate((i,j,k)):
                        if not bit:
                            dest=[i,j,k]
                            dest[axis]=1
                            line(*point(i,j,k),*point(*dest),light if axis==0 else (teal if not i else rust),1.4)
        for i in (0,1):
            for j in (0,1):
                for k in (0,1):
                    x,y=point(i,j,k)
                    color=rust if i else teal
                    dot(x,y,color,3)
                    label(x+(21 if j else -21),y+4,f'{i}{j}{k}',color)
        label(125,153,'first slot 0',teal)
        label(304,153,'first slot 1',rust)
    elif name=='join11':
        for j in range(5):
            tile(70+j*56+(14 if j>=2 else 0),5,54,31,'10011'[j],gold if j>=2 else pale)
            tile(77+j*56,56,54,31,'10011'[j],gold if j>=2 else pale)
    elif name=='decay11':
        def pt(q,v):return 49+347*q/3008,123-103*v
        for v,t in [(0,'0'),(.5,'1/2'),(1,'1')]:
            line(*pt(0,v),*pt(3008,v),light,.7)
            label(31,pt(0,v)[1]+4,t,gray)
        line(49,20,49,123,gray,.8)
        last=pt(0,1)
        for q in range(8,3009,8):
            cur=pt(q,(1504/1505)**q)
            line(*last,*cur,teal,1.9)
            last=cur
        for q in (0,1504,3008):
            x,y=pt(q,(1504/1505)**q)
            line(x,y,x,123,gray,.6)
            dot(x,y,rust,3.1)
            label(x,140,q,gray)
        label(104,12,'relative length',gray)
        label(314,140,'pairs',gray)
    elif name=='orders11':
        table([['slots','pairs','singles','total cost','root']] +
              [[str(i),str(i//2),str(i%2),str(v),f'{v**(1/i):.3f}']
               for i in range(1,7) for v in [3**(i//2)*2**(i%2)]],[67,67,85,105,106])
    elif name=='read11':
        for j in (0,1):
            x=27+j*255
            label(x+60,15,['coefficients','dual test'][j],teal)
            matrix(x,26,[[3,-2],[1,5]] if not j else [[0,1],[0,0]],60,42,(0,1))
        label(215,61,'pairing',gray)
        label(215,85,'-2',rust,17)
    elif name=='basis11':
        for i in (0,1):
            x=64+i*217
            for j in range(-1,5):
                for k in range(-1,3):dot(x+j*25,65-k*25,light,2)
            for j,k in [(1,0),(3*i,1)]:
                line(x,65,x+25*j,65-25*k,teal,2)
                dot(x+25*j,65-25*k,teal,3)
            label(x-10,79,'O')
            label(x+39,119,['unit basis','sheared basis'][i],teal,12)
    elif name=='repeat11':
        for j in range(23):
            x=12+17*j+4*(j//5)
            tile(x,17,15,24,'',teal if j<20 else gold)
        for j in range(4):label(53+j*89,62,'5',teal)
        label(391,62,'3',rust)
    elif name=='ceiling11':
        for i,(t,k) in enumerate([('one copy',rust),('block root',teal),('infimum',ink)]):
            y=18+39*i
            label(71,y+4,t,k)
            line(138,y,395,y,k,1.2)
        box(196,58,122,37,pale)
        label(257,80,'possible gap',ink)
    else:
        assert name=='regroup11'
        for j,g in enumerate([3,4]):
            for i in range(12):
                tile(12+i*34,12+56*j,32,35,i+1,pale if (i//g)%2==0 else gold)
