"""A finite decision before purchasing calibration. A probe costs h bits.
A calibration reads one bit on every instrument. Menus share a source space.
"""
from functools import lru_cache
from fractions import Fraction
from recursive_discovery import choose,infer


def campaign(menus,prices,read_scan,policy="gate",depth=2):
    # Fixed protocol. Precommit quotas before observing any measurements.
    if len(menus)!=8 or any(len(x)!=8 for x in menus):
        raise ValueError("eight menus on eight common instruments required")
    @lru_cache(None)
    def plan(loads,t,level):
        quota = (72-8*t)//3
        result = [choose(rows,3,loads,prices,quota//8+(i<quota%8),level)
                  for i,rows in enumerate(menus)]
        return sum(x for x,_ in result),[ids for _,ids in result]
    blind = tuple(1<<i for i in range(8))
    exact = (0,)*8
    idle = plan(blind,0,depth)
    # If rank 2, probability of first filling at 2, 3, or later is 12,9,11 over 32.
    # Lower rank cannot saturate the declared upper bound of two.
    if policy=="gate":
        upper = Fraction(12*plan(exact,2,depth)[0]+9*plan(exact,3,depth)[0]
                         +11*plan(blind,3,depth)[0],32)
        policy = "blind" if upper<=idle[0] else "stop"
    if policy not in ("blind","stop","fixed"):
        raise ValueError("unknown policy")
    samples = []
    if policy!="blind":
        for _ in range(3):
            samples.append(read_scan())
            if policy=="stop" and infer(8,2,samples)[2]:
                break
    loads,r,sat = infer(8,2,samples)
    reward,choices = plan(tuple(loads),len(samples),depth)
    return reward,choices,len(samples),sat


def schema(tool):
    def vec(item,n):
        return dict(type="array",minItems=n,maxItems=n,items=item)
    bit=dict(type="integer",minimum=0,maximum=1)
    row=vec(dict(type="integer",minimum=0,maximum=7),5)
    return tool("atg_calibration_plan",
        "72-bit design. Eight menus of eight modulo-eight rows on five coordinates. "
        "Same unknown high-bit error subspace of dimension at most two across menus. "
        "Pass scans=[] first, then append only requested independent uniform error "
        "samples. No hardware is contacted. Returns next action or final selections.",
        dict(menus=vec(vec(row,8),8),prices=vec(dict(type="integer",minimum=1,maximum=10000),5),
             scans=dict(type="array",maxItems=3,items=vec(bit,8))),["menus","prices","scans"])


def solve(menus,prices,scans):
    def vec(xs,n,lo,hi):
        return isinstance(xs,list) and len(xs)==n and all(type(x) is int and lo<=x<=hi for x in xs)
    if not vec(prices,5,1,10000) or not isinstance(menus,list) or len(menus)!=8 or not all(
            isinstance(m,list) and len(m)==8 and all(vec(v,5,0,7) for v in m) for m in menus):
        raise ValueError("expected eight 8 by 5 menus and five prices")
    if not isinstance(scans,list) or len(scans)>3 or not all(vec(x,8,0,1) for x in scans):
        raise ValueError("at most three binary eight-vectors")
    infer(8,2,scans)
    try:
        value,ids,t,sat=campaign(menus,prices,iter(scans).__next__)
    except StopIteration:
        return dict(action="request_scan",next_cost=8,spent=8*len(scans),
                    instruction="Supply one more independent uniform eight-bit error sample.")
    if t!=len(scans):
        raise ValueError("unexpected scans after stopping. Only append requested samples.")
    return dict(action="read",selected=ids,value=value,calibration_bits=t*8,
                reading_bits=3*sum(map(len,ids)),saturated=sat,
                scope="Total certified formal parity value. Replay each menu with atg_recursive_discover, h=3, error_bound=2 and the same scans.")


if __name__ == "__main__":
    import random,csv
    from pathlib import Path
    from statistics import mean
    import discovery
    from recursive_discovery import closure,verify
    prices=[1,2,4,8,16]
    results=[]
    for seed in range(83000,83100):
        rng=random.Random(seed)
        labels=[1,2]+[rng.randrange(4) for _ in range(6)]
        rng.shuffle(labels)
        scans=[[((x&y).bit_count()%2) for x in labels] for y in [rng.randrange(4) for _ in range(3)]]
        for family in ["late","mixed"]:
            menus=[]
            for j in range(8):
                rows=[]
                for i in range(8):
                    if family=="late":
                        row=[1,2*rng.randrange(2),0,0,0]
                        row=[x+4*rng.randrange(2) for x in row]
                    else:
                        row=[rng.randrange(8) for _ in prices]
                    rows.append(row)
                menus.append(rows)
            rec=dict(seed=seed,family=family)
            for name,policy,depth in [('binary','blind',0),('blind','blind',2),
                    ('fixed','fixed',2),('stop','stop',2),('gate','gate',2)]:
                it=iter(scans)
                value,ids,t,sat=campaign(menus,prices,it.__next__,policy,depth)
                cost=8*t+3*sum(map(len,ids))
                assert cost<=72
                # Check every reported parity witness under the actual unseen loads.
                model,_,_=infer(8,2,scans[:t])
                for rows,sel in zip(menus,ids):
                    part=[rows[i] for i in sel]
                    certs,_=closure(part,3,[model[i] for i in sel],depth)
                    assert all(verify(part,3,[labels[i] for i in sel],v,c) for v,c,_ in certs)
                rec.update({name:value,name+'_bits':cost,name+'_scans':t,
                    name+'_ids':' '.join(''.join(map(str,j)) for j in ids)})
            # One division always removes the unknown top bit, so saturation has
            # no effect on this score. Same choices and same calibration invoices.
            assert rec['blind']==sum(choose(rows,3,labels,prices,3,1)[0] for rows in menus)
            rec['one_stop']=sum(choose(rows,3,labels,prices,len(q),1)[0]
                                for rows,q in zip(menus,rec['stop_ids'].split()))
            results.append(rec)
    with Path(__file__).with_name('paired.csv').open('w',newline='',encoding='utf8') as out:
        w=csv.DictWriter(out,fieldnames=list(results[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(results)
    for f in ['late','mixed']:
        group=[x for x in results if x['family']==f]
        print(f)
        for k in ('binary','blind','fixed','stop','gate','one_stop'):
            diff=[x[k]-x['blind'] for x in group]
            print(k,round(mean(x[k] for x in group),3),
                  mean(x.get(k+'_bits',x['stop_bits']) for x in group),
                  sum(y>0 for y in diff),diff.count(0),sum(y<0 for y in diff))
        print('stopped at two',sum(x['stop_scans']==2 for x in group),
              'gate skips',sum(x['gate_scans']==0 for x in group))
