"""Chapter 28. Coordinates at the three ends of the matrix product."""
basis_sizes=dict(shear28=137,frames28=153,term28=121,inverse28=105,scales28=129,
    scalar28=111,normalize28=129,listen28=118,diagonal28=131,last28=127,
    count28=108,decode28=110,difference28=131,branch28=157,levels28=115,gaps28=117)

def draw_basis(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    def arrow(x,y,u,v,k=teal):
        from math import hypot
        r=hypot(u-x,v-y);a=(u-x)/r;b=(v-y)/r
        line(x,y,u,v,k,1.8)
        for s in [-1,1]:line(u,v,u-6*a+s*3*b,v-6*b-s*3*a,k,1.8)
    def board(x,y,vals,hi=(),w=37):
        for j,v in enumerate(vals):
            a=x+(j%2-.5)*w;b=y+29*(j//2)
            k=gold if j in hi else teal if v else pale
            box(a-w/2+1,b,w-2,27,k);label(a,b+18,v,cream if k==teal else ink,12)
    def tile(x,y,t,w,k):
        box(x-w/2,y-13,w,26,k);label(x,y+4,t,cream if k in (teal,ink,rust) else ink,11)
    if name=='shear28':
        for x,t,v in [(63,'Left input',[1,2,0,1]),(215,'Right input',[1,-2,0,1]),(367,'Product',[1,0,0,1])]:
            label(x,18,t);board(x,33,v,[1] if x<300 else [])
        label(139,67,'x',ink,15);label(291,67,'=',ink,15)
        label(215,120,'The two middle changes undo one another.',teal,12)
    elif name=='frames28':
        for x,t,dx,dy in [(61,'Start     C',-11,-7),(215,'Middle     B',15,6),(369,'Finish     A',-19,4)]:
            a=x-15;y=96
            for j in range(-1,4):
                line(a+j*14,y+16,a+j*14,y-51,pale)
                line(a-17,y-j*14,a+48,y-j*14,pale)
            arrow(a,y,a+42,y,gray);arrow(a,y,a,y-42,gray)
            arrow(a,y,a+39,y+dy);arrow(a,y,a+dx,y-40,rust);dot(a,y,ink,3)
            label(x,137,t,ink,12)
        for x,t in [(138,'Y'),(292,'X')]:
            arrow(x-28,75,x+22,75);label(x,60,t,teal,14)
        label(215,17,'Old axes in gray, new axes in color',gray)
    elif name=='term28':
        table([['Part of a term','Original','After the change'],['Left reading','l(X)','l(inverse(A) X B)'],['Right reading','r(Y)','r(inverse(B) Y C)'],['Output board','W','A W inverse(C)']],[130,92,208])
    elif name=='inverse28':
        table([['Term','Constant','Linear','Quadratic'],['Product','I','mH - mH','-m x m x H x H'],['Modulo 2m','I','0','0']],[102,75,96,157])
    elif name=='scales28':
        table([['u','v','Left','Right','Output']]+[[str(u),str(v),str(u),str(v),str(u^v)] for u in range(2) for v in range(2)],[68,68,94,94,106])
    elif name=='scalar28':
        table([['Change','Left list','Right list','Output list'],['H = I','1','0','1'],['K = I','1','1','0'],['L = I','0','1','1']],[113,100,105,112])
    elif name=='normalize28':
        for x,t,v in [(61,'Original H',[1,0,1,1]),(215,'Add I',[1,0,0,1]),(369,'Normalized H',[0,0,1,0])]:
            label(x,18,t);board(x,34,v,[3])
        label(138,67,'+',teal,16);label(292,67,'=',teal,16)
        label(215,116,'One representative with a zero in the marked corner',teal)
    elif name=='listen28':
        table([['Reading','Coefficient of a','of b','of c','of d'],['Change of a','h(1,1) + k(1,1)','k(2,1)','h(1,2)','0'],['Change of d','0','h(2,1)','k(1,2)','0']],[108,129,69,69,55])
    elif name=='diagonal28':
        board(96,37,list('abcd'),(),51);board(326,37,['h + k','h','k',0],(0,),61)
        label(96,20,'Entries of X');label(326,20,'Correction multipliers')
        arrow(169,64,242,64)
        label(215,119,'Compare the bottom row, then the first column.',teal)
    elif name=='last28':
        for x,t,v,w in [(57,'Y',list('efgh'),37),(187,'L',['u','v','w',0],37),(346,'YL',['ue + wf','ve','ug + wh','vg'],74)]:
            label(x,17,t);board(x,33,v,(),w)
        label(122,67,'x',ink,14);label(249,67,'=',ink,14)
        label(216,113,'The changes in e and h expose w and v.',teal)
    elif name=='count28':
        for x,n,t,k in [(0,14,'14 list scalings',teal),(14,3,'3 H',gold),(17,3,'3 K',pale),(20,3,'3 L',gold)]:
            box(8+18*x,31,18*n-1,30,k);label(8+18*x+9*n,50,t,cream if k==teal else ink)
        label(215,17,'23 independent binary directions')
        line(260,70,421,70,gray);label(340,89,'9 basis changes',teal)
    elif name=='decode28':
        table([['Old reading','Change','Unaffected by rescaling'],['a','a + c','Coefficient of c'],['d','0','Coefficients of b and c'],['c + d','c','Sum of coefficients of c and d']],[93,97,240])
    elif name=='difference28':
        tile(85,24,'Blue correction',143,ink);tile(345,24,'Gold correction',143,gold)
        arrow(85,41,166,94);arrow(345,41,264,94)
        label(215,65,'Same Jacobian',gray)
        tile(215,109,'Same demand',145,teal)
        line(161,24,269,24,rust);label(215,15,'Kernel shift',rust,10)
    elif name=='branch28':
        for j,y in enumerate([14,54,94,134]):
            label(43,y+4,['Mod 2','Mod 4','Mod 8','Mod 16'][j],gray)
            if j==0:dot(238,y,teal,5);continue
            for x,k in [(143,teal),(334,rust)]:
                line(238 if j==1 else x,y-40,x,y,k,2);dot(x,y,k,5)
            arrow(157,y,319,y,gray)
        label(238,44,'Change lists and bases',gray,10)
        label(143,154,'Known path',teal);label(334,154,'Chosen path',rust)
    elif name=='levels28':
        table([['Modulus','New steps','Coefficient arrays'],['2','0','1'],['4','1','8,388,608'],['8','2','70,368,744,177,664']],[103,118,209])
    elif name=='gaps28':
        label(215,15,'Binary positions counted from the units place',ink,11)
        for j in range(17):
            x=23+24*j;k=teal if j in (0,1,4,9,16) else pale
            box(x-11,32,22,24,k);label(x,48,int(k==teal),cream if k==teal else gray,10)
            label(x,73,j,gray,9)
        label(215,104,'Higher positions run to the right.',teal)
