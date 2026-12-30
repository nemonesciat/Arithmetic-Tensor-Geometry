"""Compact ordered tree records. Leaves are numbered 1..n. No model or parser required."""
from collections import Counter

def encode(ends,h=2):
    """ends[i-1] = last leaf in right child at infix gap i. h = multiplier order."""
    n=len(ends)+1
    if n<2 or type(h)!=int or h<1:raise ValueError('need n>=2 and positive order')
    if any(type(e)!=int or not i<e<=n for i,e in enumerate(ends,1)):raise ValueError('endpoint')
    depth=[0]
    stack=[]
    for i,e in enumerate(ends,1):
        while stack and stack[-1]==i: stack.pop()
        if stack and e>stack[-1]:raise ValueError('crossing intervals')
        stack.append(e)
        depth.append(len(stack)%h)
    count=Counter(depth[1:-1])
    colour=min(range(min(h,n)),key=lambda c:count[c])
    hints={i:ends[i-1] for i in range(1,n-1) if depth[i]==colour}
    return tuple(depth),hints

def decode(depth,hints,h=2):
    n=len(depth)
    if n<2 or type(h)!=int or h<1 or depth[0]!=0 or any(type(x)!=int or x<0 or x>=h for x in depth):
        raise ValueError('baseline')
    if any(type(i)!=int or type(e)!=int or not 1<=i<e<=n for i,e in hints.items()):
        raise ValueError('hint')
    stack=[]
    ends=[None]*(n-1)
    for j in range(1,n):
        # The first c stack entries remain open. A new interval then starts.
        valid=[c for c in range((depth[j]-1)%h,len(stack)+1,h)
               if all((e>j if pos<c else e==j)
                      for pos,i in enumerate(stack) if (e:=hints.get(i)) is not None)]
        if len(valid)!=1:raise ValueError('missing or conflicting probe')
        while len(stack)>valid[0]: ends[stack.pop()-1]=j
        stack.append(j)
    for i in stack: ends[i-1]=n
    if any(ends[i-1]!=e for i,e in hints.items()):raise ValueError('inconsistent endpoint')
    return tuple(ends)

def signed(depth,ends,plus=()):
    """Change specified subtractions to additions. Return a linear coefficient vector."""
    switches=set(plus)
    if any(type(i)!=int or not 1<=i<len(depth) for i in switches):raise ValueError('gap')
    if encode(ends,2)[0]!=tuple(depth):raise ValueError('inconsistent signs')
    return tuple((-1)**(v+sum(i<j<=ends[i-1] for i in switches))
                 for j,v in enumerate(depth,1))

def recover(depth,hints,plus=()):
    return signed(depth,decode(depth,hints),plus)

if __name__=='__main__':
    for ends in [(3,3,4),(4,4,4)]:
        d,p=encode(ends)
        print(ends,d,p,recover(d,p),recover(d,p,[1]))
