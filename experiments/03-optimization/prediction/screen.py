"""Exploratory shortlist using only predictor columns for both choices."""
import csv, collections
for precision in ['float','grid']:
    blocks=collections.defaultdict(list)
    for dataset in ['seeds','banknote']:
        with open(dataset+'-outcomes.csv') as f:
            for row in csv.DictReader(f):
                if row['precision']==precision:
                    blocks[dataset,row['rep'],row['layout'],row['eta']].append(row)
    assert len(blocks)==320
    for k in [1,2,4,8,16,32]:
        hits=wins=same=0
        for block in blocks.values():
            assert len(block)==32
            shortlist=sorted(block,key=lambda r:float(r['scalar']))[:k]
            by_one=lambda r: (float(r['one']),block.index(r))
            pick=min(shortlist,key=by_one)
            same+=pick==min(block,key=by_one)
            hits+=float(pick['gap'])==min(float(r['gap']) for r in block)
            wins+=float(pick['gap'])<float(pick['rr'])
        print(precision,k,same,hits,wins)
