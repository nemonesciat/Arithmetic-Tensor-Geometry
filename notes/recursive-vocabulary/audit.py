"""Independent cost check and stream summaries. Python 3, standard library."""
import csv, collections, pathlib
import sys
fresh = '--fresh' in sys.argv
rows = list(csv.DictReader(pathlib.Path(__file__).with_name("fresh.csv" if fresh else "results.csv").open(encoding="utf-8-sig")))
policies = "raw fixed pairs frozen direct recent lag forecast".split()
streams = "stable switch alternating noise".split()
data = {(r["stream"],int(r["seed"]),int(r["round"]),r["policy"]):r for r in rows}
if fresh: policies.append("gate")
assert len(rows)==len(data)==512*len(policies)
for stream in streams:
    totals = collections.defaultdict(lambda:[0]*5)
    wins = 0
    for seed in (range(101,117) if fresh else range(1,17)):
        previous = {}
        penalty = [0,0]
        advantage = 0
        for t in range(1,9):
            group = {p:data[stream,seed,t,p] for p in policies}
            assert group["direct"]["words"]==group["recent"]["words"]
            assert group["forecast"]["words"]==group["lag" if penalty[1]<penalty[0] else "recent"]["words"]
            assert group["lag"]["words"]==data[stream,seed,max(t-1,1),"recent"]["words"]
            for j,p in enumerate(["recent","lag"]):
                penalty[j]+=int(group[p]["products"])
            for p,r in group.items():
                words=r["words"].split(".") if r["words"] else []
                assert len(words)<=4
                prior={"L","R"}
                for w in words:
                    assert w not in prior and any(w[:i] in prior and w[i:] in prior for i in range(1,len(w)))
                    prior.add(w)
                s,a,c,f,h=[int(r[k]) for k in ["setup","products","scoring_cells","forecast_parses","within8"]]
                price=sum(len(w)-1 for w in words) if p=="direct" else len(words)
                assert s==(0 if previous.get(p)==words else price)
                previous[p]=words
                assert 0<=a<=120 and 0<=s+a<=146 and 0<=c<=432 and 0<=h<=8 and 0<=f<=16
                if p in ("recent","fixed"): advantage+=(1 if p=="fixed" else -1)*(s+a)
                # Dense dot products of length eight use 8 multiplies and 7 adds.
                for i,x in enumerate([a,s,c,h,12*(s+a)+15*c//8]):
                    totals[p][i]+=x
        wins+=advantage>0
    print(stream,"recent beats fixed on products including setup",wins,"/16")
    for p,(a,s,c,h,o) in totals.items():
        print(p,*[round(x/1024,3) for x in (a,s,a+s,c,h*100,o)])
