from memory import encode,decode,recover
from trees import forms

def evaluate(ends,flipped,start=1):
    if not ends:return (1,)
    root=ends.index(start+len(ends))
    left=evaluate(ends[:root],flipped,start)
    right=evaluate(ends[root+1:],flipped,start+root+1)
    return left+tuple((1 if start+root in flipped else -1)*s for s in right)

def check():
    records=edits=0
    for n in range(2,11):
        for signs,ends in forms(1,n):
            for h in range(1,n+1):
                d,p=encode(ends,h)
                assert len(p)<=(n-2)//h and decode(d,p,h)==ends
                records+=1
            d,p=encode(ends)
            assert signs==recover(d,p)
            for flip in [[i] for i in range(1,n)]+[list(range(1,n,2))]:
                assert recover(d,p,flip)==evaluate(ends,flip)
                edits+=1
    for d,p in [((0,1,0,1),{}),((0,1,0,1),{1:2,2:4}),((0,0),{})]:
        try:decode(d,p)
        except ValueError:pass
        else:raise AssertionError('expected rejection')
    print(records,'records',edits,'edit checks')
if __name__=='__main__':check()
