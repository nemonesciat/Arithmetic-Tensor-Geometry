"""Binary derivative of the seven products in Chapters 17 and 23."""
from itertools import product
from dial import read23, out23
left27=[(1,0,0,1),(0,0,1,1),(1,0,0,0),(0,0,0,1),(1,1,0,0),(-1,0,1,0),(0,1,0,-1)]
terms=list(zip(left27, read23, out23))
coords=list(product(range(4),repeat=3))
labels=['abcd'[i]+'egfh'[j]+'PRQS'[k] for i,j,k in coords]
def digit(term,axis,pos):
    a,b,c=[v if h!=axis else tuple(int(i==pos) for i in range(4)) for h,v in enumerate(term)]
    return sum(((a[i]*b[j]*c[k])%2)<<s for s,(i,j,k) in enumerate(coords))
cols=[digit(z,h,i) for z in terms for h in range(3) for i in range(4)]
def reduce27(x,basis):
    for j in sorted(basis):
        if (x>>j)&1:x^=basis[j]
    return x
def insert27(x,basis):
    x=reduce27(x,basis)
    if x:basis[(x&-x).bit_length()-1]=x
def trace27():
    basis={};ranks=[]
    for j,x in enumerate(cols,1):
        insert27(x,basis)
        if j%12==0:ranks.append(len(basis))
    missing=[j for j in range(64) if j not in basis]
    tests=[sum(((reduce27(1<<j,basis)>>m)&1)<<j for j in range(64)) for m in missing]
    return ranks,tests

def growth27():
    reached=1<<labels.index('aeR')
    levels=[]
    while True:
        new={}
        for k,x in enumerate(cols,1):
            extra=x&~reached
            if extra.bit_count()==1:new.setdefault(extra,k)
        if not new:return levels
        levels.append([(k,labels[b.bit_length()-1]) for b,k in new.items()])
        reached|=sum(new)

recipe_sizes=dict(fault27=130,target27=124,recipe27=190,pair27=128,size27=155,
    silent27=116,pass27=130,key27=112,four27=144,start27=137,middle27=205,
    end27=253,test27=113,basis27=135,free27=105,error27=125,signs27=170)

def draw_recipe(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    def grid(x,title,marks,accent=None):
        label(x,13,title,ink,12)
        for i,t in enumerate('abcd'):
            label(x-46,46+19*i,t,gray,10)
            label(x-28.5+19*i,28,'egfh'[i],gray,10)
            for j,v in enumerate('egfh'):
                a=x-28.5+19*j;b=42+19*i
                val=marks.get(t+v,0)
                k=rust if t+v==accent else teal if val else pale
                box(a-9,b-9,18,18,k);label(a,b+3,val,cream if val else gray,9)
    def strip(rows,heads):
        for i,row in enumerate(rows):
            y=15+i*25;label(52,y+4,heads[i],ink,10)
            for j,v in enumerate(row):
                x=132+65*j;k=teal if v else pale
                box(x-31,y-11,62,22,k)
                if v:label(x,y+4,v,cream,11)
    if name=='fault27':
        grid(100,'Required R',{'ce':1,'dg':1})
        grid(316,'Reported R',{'ce':1,'dg':1,'ae':2},'ae')
        line(183,67,233,67,gray);label(208,58,'+ 2ae',rust)
    elif name=='target27':
        for x,t,p in zip([60,166,272,378],'PRQS',['ae bg','ce dg','af bh','cf dh']):
            grid(x,t,{k:1 for k in p.split()})
    elif name=='recipe27':
        rows=[['Product','Left','Right','Destinations']]
        for j,z in enumerate(terms,1):
            rows.append([str(j)]+[' + '.join(t for t,n in zip(s,v) if n) for s,v in zip(['abcd','egfh','PRQS'],z)])
            rows[-1][-1]=rows[-1][-1].replace(' + ',', ')
        table(rows,[84,108,108,130])
    elif name=='pair27':
        grid(111,'Change in R',{'ae':1});grid(319,'Change in S',{'ae':1})
        label(215,72,'Move 13',teal)
    elif name=='size27':
        table([['Products','Change left','Change right','Change output'],['1','4','4','4'],['2, 5','2','4','2'],['3, 4','4','2','2'],['6, 7','2','2','4']],[91,108,108,123])
    elif name=='silent27':
        table([['Address','Left rows','Right rows','Output rows'],['bfR','b     5, 7','f     3, 6','R     2, 4'],['cgQ','c     2, 6','g     4, 7','Q     3, 5']],[88,106,114,122])
    elif name=='pass27':
        strip([['aeR','aeS',''],['','aeS','aeQ'],['aeR','','aeQ']],['Move 13','Move 29','Sum'])
        line(111,83,322,83,gray)
        label(215,110,'The two copies of aeS cancel.',teal)
    elif name=='key27':
        table([['List','First','Second','Third','Fourth'],['Left','1    a','2    b','3    c','4    d'],['Right','5    e','6    g','7    f','8    h'],['Output','9    P','10    R','11    Q','12    S']],[83,84,90,85,88])
    elif name=='four27':
        strip([['','x','y','z','w'],['Home','x','','',''],['Home','','y','',''],['Home','','','z',''],['Home','','','','w']],['Move','Pair x','Pair y','Pair z','Sum'])
    elif name in ('start27','middle27','end27'):
        offset={'start27':0,'middle27':3,'end27':6}[name]
        group=growth27()[offset:offset+3]
        rows=[['Round '+str(i+1+offset) for i in range(3)]]
        for i in range(max(map(len,group))):
            rows.append([('%d     %s'%r[i]) if i<len(r) else '' for r in group])
        table(rows,[143,144,143])
    elif name=='test27':
        table([['Request','bfR and cgQ clear?','Even?','Possible?'],['aeR','Yes','No','No'],['bfR, cgQ','No','Yes','No'],['aeR, aeQ','Yes','Yes','Yes']],[104,158,75,93])
    elif name=='basis27':
        for j in range(4):
            label(48,40+23*j,'Pair '+str(j+1),gray)
            for k,t in enumerate(['Home','aeS','aeQ','afS','ceS']):
                x=115+68*k
                if not j:label(x,16,t)
                dot(x,36+23*j,gold if not k else teal if k==j+1 else pale,8)
        label(222,129,'Four of the 61 pairs',teal)
    elif name=='free27':
        for a,b,t,k in [(0,61,'61 independent changes',teal),(61,75,'14 scalings',gold),(75,84,'9 more',pale)]:
            box(5+5*a,36,5*(b-a)-1,24,k);label(5+2.5*(a+b),52,t,cream if not a else ink,10)
        label(215,19,'84 coefficient digits',ink,12);line(310,69,425,69,gray)
        label(367,89,'23 free digits',teal)
    elif name=='error27':
        for k,t in enumerate('PRQS'):
            marks={a+b:2 for i,a in enumerate('abcd') for j,b in enumerate('egfh')
                   if sum(abs(x[i]*y[j]*z[k]) for x,y,z in terms)==2}
            grid(60+106*k,'Error in '+t,marks)
    elif name=='signs27':
        rows=[['Product','Negate','Move','Marks']]
        for n,t in zip([24,32,41,57,61,76],['S','h','e','P','a','d']):
            rows.append([str(1+(n-1)//12),t,str(n),', '.join(v for j,v in enumerate(labels) if cols[n-1]>>j&1)])
        table(rows,[82,94,79,175])
