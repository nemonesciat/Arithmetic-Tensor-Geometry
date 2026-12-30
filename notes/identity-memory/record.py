"""Small JSON interface for storing and querying ordered subtraction trees."""
import ast,json,sys
from memory import encode,decode,recover

def pack(source):
    if not isinstance(source,str) or len(source)>4096:raise ValueError('use at most 4096 characters')
    tree=ast.parse(source,mode='eval').body
    names=[];ends=[]
    def visit(t):
        if isinstance(t,ast.BinOp) and isinstance(t.op,ast.Sub):
            visit(t.left)
            i=len(ends);ends.append(0)
            visit(t.right)
            ends[i]=len(names)
        elif isinstance(t,ast.Name):names.append(t.id)
        elif isinstance(t,ast.Constant) and type(t.value)==int and t.value>=0:names.append(str(t.value))
        else:raise ValueError('only subtraction, names and unsigned integers')
        if len(names)>128:raise ValueError('at most 128 leaves')
    visit(tree)
    d,h=encode(ends)
    return dict(leaves=names,signs=''.join('+-'[i] for i in d),hints=list(h.values()))

def query(record,plus):
    names=record['leaves']
    signs=record['signs']
    hints=record['hints']
    if not isinstance(names,list) or not 2<=len(names)<=128 or not isinstance(signs,str) or len(signs)!=len(names):
        raise ValueError('shape')
    if not all(isinstance(x,str) and (x.isidentifier() or x.isdecimal()) for x in names):
        raise ValueError('invalid leaf')
    depth=tuple('+-'.index(x) for x in signs)
    colour=min(range(2),key=lambda c:depth[1:-1].count(c))
    gaps=[i for i in range(1,len(names)-1) if depth[i]==colour]
    if not isinstance(hints,list) or len(hints)!=len(gaps):raise ValueError('wrong probe count')
    p=dict(zip(gaps,hints))
    ends=decode(depth,p)
    coeffs=recover(depth,p,plus)
    return dict(endpoints=ends,terms=list(zip(coeffs,names)))

if __name__=='__main__':
    request=json.load(sys.stdin)
    if 'source' in request: result=pack(request['source'])
    else: result=query(request['record'],request.get('plus',[]))
    print(json.dumps(result))
