"""Finite residue trees and correction boards for Chapter 26."""
lift_sizes=dict(tree26=192,bits26=111,quotient26=105,cube26=118,fork26=124,
    root26=126,paths26=150,neighbors26=125,depth26=144,two26=104,jac26=107,
    lines26=158,kernel26=158,smith26=100,tensor26=112,entries26=112,scale26=147)

def draw_lift(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    def node(x,y,t,k=teal,w=34):
        box(x-w/2,y-11,w,22,k);label(x,y+4,t,cream if k in (teal,rust,ink) else ink,12)
    def tree(rows,mods,sep,marked=()):
        for j,row in enumerate(rows):
            y=17+sep*j
            label(33,y+4,'mod '+str(mods[j]),gray,10)
            for a,x in row:
                if j:
                    b=a%mods[j-1]
                    line(dict(rows[j-1])[b],y-sep+10,x,y-10,teal)
        for j,row in enumerate(rows):
            for a,x in row:node(x,17+j*sep,a,rust if (j,a) in marked else teal)
    if name=='tree26':
        tree([[(1,245)],[(1,145),(3,345)],[(1,100),(5,193),(3,292),(7,385)],
              [(1,78),(9,151),(7,326),(15,405)]],[2,4,8,16],46,[(2,3),(2,5)])
        label(239,189,'Rust marks a branch with no child',rust,10)
    elif name=='bits26':
        for x,t in [(110,'011'),(320,'111')]:
            for b,offset in [('0',-45),('1',45)]:
                line(x,25,x+offset,68)
                node(x+offset,73,b+t,pale,66)
                label(x+offset,102,int(b+t,2),ink)
            node(x,18,t,teal,56)
    elif name=='quotient26':
        table([['Parent a','q','2at','8 x t x t','Next error mod 2'],['3','1','6t','8t x t','1'],['7','6','14t','8t x t','0']],[82,48,63,92,145])
    elif name=='cube26':
        for i,s in enumerate(('haa','aha','aah')):
            x=76+i*139
            for j,v in enumerate(s):node(x+35*(j-1),32,v,gold if v=='h' else teal,32)
            label(x,70,'a x a x h',ink,12)
        line(30,84,400,84,gray);label(215,105,'One change in three possible positions',teal,12)
    elif name=='fork26':
        for j,(s,t,good) in enumerate([('Slope nonzero','One lift',[1]),('Slope zero, q zero','All lift',[0,1,2]),('Slope zero, q nonzero','None lift',[])]):
            x=72+143*j;label(x,14,s,ink,10)
            for i in range(3):
                u=x+(i-1)*35;k=teal if i in good else gray
                line(x,37,u,76,k);dot(u,76,k if i in good else pale,8)
                if i not in good:
                    line(u-4,72,u+4,80,rust);line(u-4,80,u+4,72,rust)
            dot(x,37,ink);label(x,108,t,teal)
    elif name=='root26':
        table([['m','Root a','Quotient','Digit','New root'],['7','3','1','1','10'],['49','10','2','2','108'],['343','108','34','6','2166']],[71,81,94,75,109])
    elif name=='paths26':
        tree([[(3,153),(4,322)],[(10,153),(39,322)],[(108,153),(235,322)]],[7,49,343],52)
        label(237,147,'Opposite roots at every level',teal,11)
    elif name=='neighbors26':
        table([['a','a - 1','a + 1','Product','Lift to 64?'],['1','0','2','0','Yes'],['15','14','16','224','No'],['17','16','18','288','No'],['31','30','32','960','Yes']],[58,77,77,102,116])
    elif name=='depth26':
        levels=[[216],[123,309],[81,164,263,354],[141,223,303,384],[201,265,370]]
        edges=[[0,0],[0,0,1,1],[1,2,2,3],[1,2,3]]
        route=[0,1,2,1,0]
        for j,row in enumerate(levels):
            for i,x in enumerate(row):
                y=11+27*j;k=teal if i==route[j] else gray
                if j:line(levels[j-1][edges[j-1][i]],y-27,x,y,k,2 if i==route[j] else 1)
                dot(x,y,k,4)
        for y in (128,134,140):dot(201,y,teal,1.45)
    elif name=='two26':
        table([['Error','Before division','After division mod 5'],['Sum','-5 + 5u + 5v','-1 + u + v'],['Product','-15 + 10u + 5v + 25uv','-3 + 2u + v']],[77,190,163])
    elif name=='jac26':
        table([['Error','Change x','Change y','At (1, 2)','Demand'],['Sum','1','1','1, 1','1'],['Product','y','x','2, 1','3']],[80,85,85,92,88])
    elif name in ('lines26','kernel26'):
        for j,x in enumerate((62,276)):
            label(x+47,12,(['Same demand','Different demands'] if name=='lines26' else ['Kernel','Shift by (1, 0)'])[j])
            for u in range(5):
                label(x+23*u,146,u,gray,9);label(x-17,128-23*u,u,gray,9)
                for v in range(5):
                    s=(u+v)%5
                    k=(teal if s==0 else rust if j and s==1 else pale) if name=='lines26' else (teal if s==j else pale)
                    dot(x+23*u,125-23*v,k,5)
                    if name=='lines26' and not j and s==0:dot(x+23*u,125-23*v,rust,2.8)
            label(x+111,146,'u');label(x-16,22,'v')
    elif name=='smith26':
        table([['Stage','First row','Second row','Demand'],['Original','1, 1','1, 6','b1, b2'],['Row change','1, 1','0, 5','b1, b2 - b1'],['Column change','1, 0','0, 5','b1, b2 - b1']],[125,84,103,118])
    elif name=='tensor26':
        for j,t in enumerate(['a with b','u with b','a with v','u with v']):
            x=56+j*106;label(x,19,t);node(x,51,['1','5','5','25'][j],teal if j in (1,2) else pale,81)
            label(x,89,['Old board','New digit','New digit','Later'][j],ink,11)
    elif name=='entries26':
        table([['Change','Column 1','Column 2'],['Row 1','u1 + v1','3u1 + v2'],['Row 2','u2 + 2v1','3u2 + 2v2']],[90,170,170])
    elif name=='scale26':
        table([['c','New u','New v']]+[[str(c),str((c,(3+2*c)%5)),str(((1-c)%5,(-3*c)%5))] for c in range(5)],[80,175,175])
