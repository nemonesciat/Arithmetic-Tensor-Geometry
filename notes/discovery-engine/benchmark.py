"""Matched slates. Python 3.10+; no model or training."""
import csv, random, sys
from itertools import product
from pathlib import Path
from itertools import combinations
from statistics import mean
sys.path.insert(0,str(Path(__file__).resolve().parent))
from discovery import analyze, solve, rank, bits

triples = list(combinations(range(10),3))
prices = [1,3,5,9]
methods = ['random','visible','independent','guaranteed','possible','expected','hindsight']
families = ['independent','shared','fixed','wrong_masks','rotated']


def actual(rows):
    # Independent scorer: enumerate all 64 combinations, count projected digits.
    u = {tuple(sum(c*x for c,x in zip(cs,col))%4 for col in zip(*rows))
         for cs in product(range(4),repeat=3)}
    low = {tuple(x%2 for x in v) for v in u}
    high = {tuple(x//2 for x in v) for v in u if not any(x%2 for x in v)}
    return sum((c-(prices[i-1] if i else 0)) *
               (len({x[i:] for x in high}).bit_length()-len({x[i:] for x in low}).bit_length())
               for i,c in enumerate(prices))


def trial(seed,family):
    rng = random.Random(seed)
    lows = [rng.choice([1,2,3,4,5,6,7]) for _ in range(10)]
    rows = [[(x>>j&1)+2*rng.randrange(2) for j in range(4)] for x in lows]
    masks = [rng.choice([1,2,3]) for _ in rows]
    independent = [1<<i for i in range(10)]
    prior = dict(independent=independent,shared=masks,fixed=[0]*10,
                 wrong_masks=independent,rotated=masks[1:]+masks[:1])[family]
    slate = rng.sample(triples,24)
    scores = []
    for ids in slate:
        sub = [rows[i] for i in ids]
        (lo,av,hi),_ = analyze(sub,prices,[prior[i] for i in ids])
        naive = analyze(sub,prices,[1,2,4])[0][1]
        scores.append([0,rank([lows[i] for i in ids]),naive,lo,hi,av])
    choices = [max(range(24),key=lambda j:scores[j][i]) for i in range(6)]
    true = masks if family in ('wrong_masks','rotated') else prior
    latent = [rng.randrange(16) for _ in range(10)]
    realized = []
    for row,load in zip(rows,true):
        x = 0
        for i,v in enumerate(latent):
            if load>>i&1:
                x ^= v
        realized.append([(a+2*(x>>j&1))%4 for j,a in enumerate(row)])
    rewards = [actual([realized[i] for i in ids]) for ids in slate]
    choices.append(rewards.index(max(rewards)))
    out = dict(seed=seed,family=family)
    for name,i in zip(methods,choices):
        out[name] = rewards[i]
        out[name+'_ids'] = ''.join(map(str,slate[i]))
    out['forecast'] = str(scores[choices[5]][5])
    return out


if __name__=='__main__':
    cases = [trial(821000+s,f) for f in families for s in range(300)]
    with Path(__file__).with_name('paired.csv').open('w',newline='',encoding='utf8') as out:
        w = csv.DictWriter(out,fieldnames=cases[0],lineterminator='\n')
        w.writeheader()
        w.writerows(cases)
    print(methods,'win tie loss vs independent')
    for family in families:
        group = [r for r in cases if r['family']==family]
        diff = [r['expected']-r['independent'] for r in group]
        print(family, [round(mean(r[m] for r in group),3) for m in methods],
              sum(x>0 for x in diff),diff.count(0),sum(x<0 for x in diff))
    # Separate exact search comparison with the whole 120-subset menu.
    count = 0
    for seed in range(200):
        rng = random.Random(822000+seed)
        rows = [[rng.randrange(4) for _ in prices] for _ in range(10)]
        loads = [rng.randrange(4) for _ in rows]
        allscores = [analyze([rows[i] for i in ids],prices,[loads[i] for i in ids])[0]
                     for ids in triples]
        for pos,goal in enumerate(['guaranteed','expected','possible']):
            r = solve(rows,prices,3,loads,goal)
            assert tuple(r['selected'])==triples[max(range(120),key=lambda i:allscores[i][pos])]
            assert r['pruned']+r['evaluated']==120
            count += r['pruned']
    print('pruned',count,'of',200*3*120)
