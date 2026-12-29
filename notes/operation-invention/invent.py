"""Finite F5 operation invention. No evaluation of user code or hidden storage."""
from itertools import combinations, permutations

OPS = ('+', '-', '*')
X = tuple(i//5 for i in range(25))
Y = tuple(i%5 for i in range(25))
ONE = (1,)*25


def schema(tool):
    val = dict(type='integer',minimum=0,maximum=4)
    row = dict(type='array',minItems=1,maxItems=64,items=val)
    code = dict(type='array',minItems=1,maxItems=16,items=dict(type='array',minItems=3,maxItems=3,
                items=dict(type='integer',minimum=0,maximum=17)))
    return tool("atg_invent","Synthesize F5 arithmetic programs for a supplied finite table. "
        "sensors are vectors across states. target is one value per state. optional extra "
        "vectors are available for purchase to separate incompatible states. Pass previous "
        "library explicitly. No training. A finite fit need not be a universal law.",
        dict(sensors=dict(type='array',maxItems=8,items=row),target=row,
             extra=dict(type='array',maxItems=8,items=row),
             library=dict(type='array',maxItems=6,items=code),
             budget=dict(type='integer',minimum=1,maximum=10000),
             policy=dict(type='string',enum=['base','frozen','replay','grow','fallback'])),
        ['sensors','target'])


def op(k,a,b):
    if k==0:
        return tuple((x+y)%5 for x,y in zip(a,b))
    if k==1:
        return tuple((x-y)%5 for x,y in zip(a,b))
    return tuple((x*y)%5 for x,y in zip(a,b))


def sequence_schema(tool):
    spec=schema(tool)['inputSchema']['properties']
    task=dict(type='object',required=['sensors','target'],additionalProperties=False,
              properties={k:spec[k] for k in ('sensors','target','extra')})
    return tool('atg_invent_sequence',
        'Run up to eight finite F5 synthesis tasks in order. Invent, verify, and pass '
        'a library to later tasks automatically. Budget is per task. No disk writes. '
        'Pass the returned library explicitly between sessions.',
        dict(tasks=dict(type='array',minItems=1,maxItems=8,items=task),
             policy=spec['policy'],library=spec['library'],budget=spec['budget']),['tasks'])


def sequence(tasks,budget=500,library=None,policy='grow'):
    if not isinstance(tasks,list) or not 1<=len(tasks)<=8:
        raise ValueError('one to eight tasks')
    log=[]
    lib=[] if library is None else library
    for task in tasks:
        if not isinstance(task,dict) or not {'sensors','target'}<=set(task)<={'sensors','target','extra'}:
            raise ValueError('supply sensors, target and optionally extra per task')
        r=solve(**task,budget=budget,library=lib,policy=policy)
        lib=r.pop('library')
        log.append(dict(r,library_size=len(lib)))
    return dict(results=log,library=lib,total_spent=sum(x['spent'] for x in log),
                solved=sum(x['status']=='verified' for x in log))


def run(code,inputs):
    values=list(inputs)
    for k,i,j in code:
        values.append(op(k,values[i],values[j]))
    return values[-1]


def conflict(sensors,target):
    seen={}
    for i,y in enumerate(target):
        key=tuple(s[i] for s in sensors)
        j=seen.setdefault(key,i)
        if target[j]!=y:
            return [j,i]
    return None


def acquire(sensors,extra,target):
    for k in range(len(extra)+1):
        for ids in combinations(range(len(extra)),k):
            if conflict(sensors+[extra[j] for j in ids],target) is None:
                return list(ids)
    return None


def validate(lib):
    if not isinstance(lib,list) or len(lib)>6:
        raise ValueError('at most six programs')
    for code in lib:
        if not isinstance(code,list) or not 1<=len(code)<=16:
            raise ValueError('use one to sixteen instructions')
        for t,line in enumerate(code):
            if (not isinstance(line,list) or len(line)!=3 or any(type(x) is not int for x in line)
                or line[0] not in range(3) or any(x not in range(3+t) for x in line[1:])):
                raise ValueError('invalid opcode or forward reference')


def solve(sensors,target,budget=500,library=None,extra=None,policy='grow'):
    library=[] if library is None else library
    extra=[] if extra is None else extra
    validate(library)
    if type(budget) is not int or not 1<=budget<=10000 or policy not in ('base','frozen','replay','grow','fallback'):
        raise ValueError('invalid budget or policy')
    if not isinstance(target,list) or not 1<=len(target)<=64 or any(
            not isinstance(a,list) or len(a)>8 for a in (sensors,extra)):
        raise ValueError('use up to eight sensors and eight extras on 1..64 states')
    if any(not isinstance(v,list) or len(v)!=len(target) or any(type(x) is not int or not 0<=x<5
            for x in v) for v in [target]+sensors+extra):
        raise ValueError('use equal length F5 vectors')
    if policy=='fallback':
        if not library or budget<4:
            return solve(sensors,target,budget,library,extra,'grow' if not library else 'base')
        trial=solve(sensors,target,budget//4,library,extra,'grow')
        if trial['status']!='budget':
            return dict(trial,restarted=False)
        plain=solve(sensors,target,budget-trial['spent'],[],extra,'base')
        plain.update(library=list(library),restarted=True,spent=plain['spent']+trial['spent'])
        return plain
    pair=conflict(sensors,target)
    buy=acquire(sensors,extra,target) if pair else []
    out=dict(conflict=pair,buy=buy,library=list(library),spent=0,
             scope='Finite table only. Codes start with constant 1 then inputs. Opcodes 0,1,2 are +,-,* mod 5.')
    if buy is None:
        return dict(out,status='impossible',witness=conflict(sensors+extra,target))
    cols=[(1,)*len(target)]+[tuple(s) for s in sensors+[extra[i] for i in buy]]
    goal=tuple(target)
    values=list(cols)
    idx={v:i for i,v in enumerate(values)}
    # The first registers are immutable input positions. Every other node records
    # a primitive instruction and (if applicable) its proposal source.
    nodes=[None]*len(cols)
    origins=[None]*len(cols)
    queue=list(dict.fromkeys(idx.values()))
    def tick(n=1):
        if out['spent']+n>budget:
            return False
        out['spent']+=n
        return True
    def propose(k,i,j,tag=None,enqueue=True):
        if not tick():
            return False
        v=op(k,values[i],values[j])
        if v not in idx:
            idx[v]=len(values)
            values.append(v)
            nodes.append([k,i,j])
            origins.append(tag)
            if enqueue:
                queue.append(idx[v])
        elif enqueue and policy=='replay' and idx[v] not in queue:
            queue.append(idx[v])
        return idx[v]
    def finish(end):
        # Extract the reachable straight-line program iteratively.
        used=set()
        stack=[end]
        while stack:
            i=stack.pop()
            if i not in used:
                used.add(i)
                if nodes[i] is not None:
                    stack.extend(nodes[i][1:])
        internal=sorted(i for i in used if nodes[i] is not None)
        leaves=sorted(i for i in used if nodes[i] is None and i)
        def extract(mapping,base):
            program=[]
            for i in internal:
                k,a,b=nodes[i]
                mapping[i]=base+len(program)
                program.append([k,mapping[a],mapping[b]])
            return program
        code=extract(dict(enumerate(range(len(cols)))),len(cols))
        if not tick(len(code)):
            return dict(out,status='budget')
        if (run(code,cols) if code else cols[end])!=goal:
            raise ArithmeticError('replay failed')
        tags=sorted({origins[i] for i in internal if origins[i] is not None})
        out.update(status='verified',code=code,register=(len(cols)+len(code)-1 if code else end),
                   reused=tags,primitive_length=len(code),admitted=False)
        if policy=='grow' and 2<=len(code)<=16 and len(leaves)==2:
            template=extract({0:0,leaves[0]:1,leaves[1]:2},3)
            # Charge a fresh semantic comparison of the whole bounded library.
            if tick(len(template)+sum(map(len,library))):
                table=run(template,[ONE,X,Y])
                if all(table!=run(old,[ONE,X,Y]) for old in library):
                    out['library']=([template]+library)[:6]
                    out.update(admitted=True,arguments=leaves)
        return out

    if goal in idx:
        return finish(idx[goal])
    if policy!='base':
        for tag,program in enumerate(library):
            for a,b in permutations(range(1,len(cols)),2):
                env=[0,a,b]
                for k,i,j in program:
                    reg=propose(k,env[i],env[j],tag,policy!='replay')
                    if reg is False:
                        return dict(out,status='budget')
                    env.append(reg)
                    if policy!='replay' and values[reg]==goal:
                        return finish(reg)
                if values[env[-1]]==goal:
                    return finish(env[-1])
    # Enumerate distinct table values, reusing each intermediate in later pairs.
    j=0
    while j<len(queue):
        b=queue[j]
        for p in range(j+1):
            a=queue[p]
            for k,u,v in ((0,a,b),(2,a,b),(1,a,b),(1,b,a)):
                reg=propose(k,u,v)
                if reg is False:
                    return dict(out,status='budget')
                if values[reg]==goal:
                    return finish(reg)
        j+=1
    raise ArithmeticError('unexpected closure failure')
