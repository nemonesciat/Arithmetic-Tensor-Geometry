import csv,collections,sys
d=collections.defaultdict(lambda:[0]*7)
seeds=collections.defaultdict(int)
rows=list(csv.DictReader(open(sys.argv[1],encoding='utf-8-sig')))
fresh=len(rows)==768
seeds_used=range(101,117) if fresh else range(1,33)
assert len(rows)==(768 if fresh else 7680)
for r in rows:
 k=r['regime'],r['policy']
 n=4096 if fresh else 1024 if k[0]=='long' else 64
 h,s,l,a,v,t=[int(r[i]) for i in 'solved spent loss setup states retired'.split()]
 assert 0<=h<=n and 0<=s<=l<=6*n and a<=1344+105*(r['epoch']=='1') and v<=299
 for j,x in enumerate([h,s,l,a,v,t,n]): d[k][j]+=x
 seeds[k,int(r['seed'])]+=l+a
for k,(h,s,l,a,v,t,n) in d.items():
 print(*k,*[round(x,3) for x in [100*h/n,s/n,l/n,(l+a)/n,v/(8*len(seeds_used)),t/(8*len(seeds_used))]],sum(seeds[k,i]<seeds[(k[0],'frozen'),i] for i in seeds_used))
