"""Check paired ledgers and summarize one run. Requires Python 3 only."""
from pathlib import Path
from statistics import median
from collections import Counter
import csv
rows = list(csv.DictReader(Path(__file__).with_name("results.csv").open(encoding="utf-8-sig")))
by = {(r["regime"],int(r["seed"]),int(r["batch"]),r["arm"]):r for r in rows}
assert len(rows)==len(by)==5120
arms="exact absent packing potential adaptive".split()
def total(rr,keys):
    return sum(int(r[k]) for r in rr for k in keys.split())
for regime in "repeat mixed noise shift".split():
    for seed in range(101,117):
        for b in range(16):
            rr=[by[regime,seed,b,a] for a in arms]
            assert len({(r["bank"],r["cells"]) for r in rr})==1
            for r in rr:
                assert 0<=int(r["full"])<=int(r["cells"])<=432
                assert 0<=total([r],"work shadow selection")<=103712
    print(regime,Counter(r["policy"] for r in rows if r["arm"]=="adaptive" and r["batch"]=="2" and r["regime"]==regime))
    for arm in arms:
        rr=[r for r in rows if r["arm"]==arm and r["regime"]==regime]
        cost=total(rr,"work shadow selection")
        if arm=="exact":baseline=cost
        print(arm,cost,round(100*(1-cost/baseline),2),total(rr,"full"),median(int(r["us"]) for r in rr),total(rr,"us"))

print("Totals")
for arm in arms:
    rr=[r for r in rows if r["arm"]==arm]
    print(arm,total(rr,"work shadow selection"),total(rr,"us"))
transfer=list(csv.DictReader(Path(__file__).with_name("transfer.csv").open(encoding="utf-8-sig")))
lookup={(int(r["seed"]),int(r["batch"]),r["arm"]):r for r in transfer}
assert len(lookup)==len(transfer)==512
for seed in range(301,317):
    for b in range(16):
        p,h=[lookup[seed,b,a] for a in ["potential","hybrid"]]
        assert p["cells"]==h["cells"] and p["full"]==h["full"] and int(h["work"])<=int(p["work"])
for arm in ["potential","hybrid"]:
    rr=[r for r in transfer if r["arm"]==arm]
    print(arm,total(rr,"full"),total(rr,"work"),total(rr,"us"))
