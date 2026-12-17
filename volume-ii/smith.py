"""Chapter 25. Coordinates, pivot moves and residue counts."""
smith_sizes=dict(walk25=174,moves25=149,address25=144,expose25=116,clear25=116,
    gcd25=111,remainders25=122,corner25=126,chain25=136,weights25=110,divide25=117,
    record25=125,solve25=108,primes25=120,product25=133,copies25=118,kernel25=123,
    jumps25=126,align25=115)

def draw_smith(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    def arrow(x,y,u,v,k=teal):
        from math import hypot
        r=hypot(u-x,v-y);a=(u-x)/r;b=(v-y)/r
        line(x,y,u,v,k,2)
        for s in (-1,1):line(u,v,u-6*a+s*3*b,v-6*b-s*3*a,k,2)
    def grid(x,y,s,t,X,Y):
        for i in range(X+1):
            for j in range(Y+1):dot(x+s*i,y-t*j,teal if j%2==0 else pale,2.6)
        line(x-10,y,x+s*X+12,y,gray,0.7);line(x,y+6,x,y-t*Y-4,gray,0.7)
        label(x-11,y+11,'0',gray,10);label(x+s*X+20,y+4,'x',gray)
    def matrix(x,y,rows,accent=(),w=27):
        for i,row in enumerate(rows):
            for j,v in enumerate(row):
                a=x+w*(j-(len(row)-1)/2);b=y+23*i
                k=gold if (i,j) in accent else teal if v else pale
                box(a-w/2+1,b,w-2,21,k);label(a,b+15,v,cream if k==teal else ink)
    def strip(entries):
        for i,(rows,txt,focus) in enumerate(entries):
            x=71+144*i
            matrix(x,14,rows,focus)
            label(x,23*len(rows)+32,txt,ink,11)
            if i<2:arrow(x+47,14+11*len(rows),x+94,14+11*len(rows),rust)
    if name=='walk25':
        grid(52,151,47,14,7,10)
        label(38,14,'y',gray)
        for i,j,t in [(1,2,'u'),(2,6,'v')]:
            arrow(52,151,52+i*47,151-j*14);label(65+i*47,154-j*14,t)
        for j,k in [(8,teal),(9,rust)]:
            dot(287,151-j*14,k,4.5);box(299,145-j*14,49,13,cream)
            label(323,155-j*14,'(5, '+str(j)+')',k,10)
        for j in (2,6,8):label(39,154-j*14,j,gray,9)
        for i in (1,2,5):label(52+i*47,167,i,gray,9)
    elif name=='moves25':
        for j,x in enumerate((41,254)):
            grid(x,120,37,16,3,6)
            arrow(x,120,x+37,88);arrow(x+37,88,x+74,56)
            label(x+11,96,'u');label(x+48,65,'u')
            if j:arrow(x+74,56,x+74,24,rust);label(x+108,42,'v - 2u',rust)
            else:arrow(x,120,x+74,24,rust);label(x+28,65,'v',rust)
            label(x+57,145,['One move','Same endpoint'][j])
    elif name=='address25':
        for j,x in enumerate((72,292)):
            y=107;s=45
            line(x-24,y,x+85,y,gray);line(x,y+6,x,y-93,gray)
            arrow(x,y,x+s,y-44*(1-j));arrow(x,y,x,y-44,rust)
            label(x-13,y+12,'0',gray)
            label(x+65,y-44*(1-j)-6,['(1, 2)','(1, 0)'][j],teal)
            label(x-24,59,'(0, 2)',rust)
            label(x+21,139,['Old addresses','New addresses'][j])
        arrow(190,75,224,75,gray)
    elif name=='expose25':
        strip([([[4,0],[0,6]],'Original steps',()),([[4,6],[0,6]],'Add the rows',[(0,1)]),([[4,2],[0,6]],'Subtract column 1',[(0,1)])])
    elif name=='clear25':
        strip([([[2,4],[6,0]],'Swap columns',[(0,0)]),([[2,4],[0,-12]],'Clear below',[(0,0)]),([[2,0],[0,12]],'Clear right, fix sign',[(0,0),(1,1)])])
    elif name=='gcd25':
        table([['Steps','Entry GCD','Area','First divides next'],['4, 6','2','24','No'],['2, 12','2','24','Yes']],[84,108,75,163])
    elif name=='remainders25':
        table([['Entry','Division','Remainder'],['21','3 x 7 + 0','0'],['17','2 x 7 + 3','3'],['-9','(-2) x 7 + 5','5']],[93,218,119])
    elif name=='corner25':
        strip([([[6,0,0],[0,12,0],[0,0,10]],'Inspect',[(2,2)]),([[6,0,10],[0,12,0],[0,0,10]],'Add row 3',[(0,2)]),([[6,0,4],[0,12,0],[0,0,10]],'Subtract column 1',[(0,2)])])
    elif name=='chain25':
        a=[[2,0,0,0],[0,6,0,0],[0,0,30,0]]
        for i in range(3):
            x=71+144*i;matrix(x,20,a,[(k,k) for k in range(i+1)])
            label(x,110,['2 divides 6','6 divides 30','One free input'][i])
    elif name=='weights25':
        for x,t in [(65,'First weight'),(215,'Next weight'),(365,'Last weight')]:
            box(x-58,8,116,23,pale);label(x,24,t)
            box(x-58,33,116,23,teal);label(x,49,'Old minor',cream)
            line(x,56,215,84,gray)
        label(215,102,'Add the products for one new minor',ink,12)
    elif name=='divide25':
        for i,v in enumerate([2,4,12,24,72]):
            x=55+80*i;box(x-29,6,58,24,teal if i<3 else pale);label(x,22,v,cream if i<3 else gray)
            box(x-29,78,58,24,gold if i in [1,3,4] else pale);label(x,94,v)
        for i,j in enumerate([1,3,4]):arrow(55+80*i,32,55+80*j,75)
    elif name=='record25':
        table([['Size','Nonzero minors','GCD','Ratio'],['1','6, 10, 15','1','1'],['2','60, 90, 150','30','30'],['3','900','900','30']],[60,200,85,85])
    elif name=='solve25':
        strip([([[5],[-2]],'New address',()),([[5],[-1]],'New counts',[(1,0)]),([[7],[-1]],'Old counts',[(0,0)])])
    elif name=='primes25':
        table([['Prime','6, 10, 15 reduced','1, 30, 30 reduced'],['2','0, 0, 1','1, 0, 0'],['3','0, 1, 0','1, 0, 0'],['5','1, 0, 0','1, 0, 0']],[70,180,180])
    elif name=='product25':
        matrix(85,41,[[1,3],[2,6]],[(0,1),(1,0)],42)
        for j in range(2):
            label(64+42*j,30,[1,3][j],gray);label(29,56+23*j,[1,2][j],gray)
        arrow(148,63,206,63,rust)
        matrix(318,31,[[1,3,2,6]],[(0,1),(0,2)],41)
        matrix(318,80,[[1,1,6,6]],[(0,1),(0,2)],41)
        label(318,20,'Products');label(318,121,'Smith steps')
    elif name=='copies25':
        for j,r in enumerate(['abab','aabb']):
            x=110+j*210;matrix(x,5,[[v if k==i else 0 for k in range(4)] for i,v in enumerate(r)],[(i,i) for i,v in enumerate(r) if v=='b'])
        arrow(182,50,247,50,rust)
        label(110,113,'Column order');label(320,113,'Divisibility order')
    elif name=='kernel25':
        table([['Modulus','2','4','8','16','32'],['Input a multiple of','1','1','1','2','4'],['Solutions','2','4','8','8','8']],[155,55,55,55,55,55])
    elif name=='jumps25':
        table([['Modulus','1','2','4','8','16'],['Solutions','1','4','8','16','16'],['Growth factor','-','4','2','2','1'],['Steps still growing','-','2','1','1','0']],[155,55,55,55,55,55])
    elif name=='align25':
        table([['Prime part','First','Second','Third'],['Powers of 2','1','2','8'],['Powers of 3','1','3','3'],['Product','1','6','24']],[148,94,94,94])
