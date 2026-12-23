"""Paper LI. Run with python -I feedback_price.py. Output files beside this file."""
import os
for key in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS'):
    os.environ[key]='1'
from pathlib import Path
import csv, time
import numpy as np
import sklearn
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

ROOT=Path(__file__).resolve().parent
X,Y=load_digits(return_X_y=True)
X=X/16
n=2368
steps=200
eta=0.2
unit=1/512
eyes=np.eye(10)

def split(seed):
    train,test=train_test_split(np.arange(len(X)),test_size=.25,random_state=seed,stratify=Y)
    rng=np.random.default_rng(seed+240)
    init=np.r_[rng.normal(size=2048)/8,rng.normal(size=320)/np.sqrt(32)]
    batches=rng.choice(train,(steps,64),replace=True)
    return init,batches,test

def forward(w,idx):
    h=np.tanh(X[idx]@w[:2048].reshape(64,32))
    z=h@w[2048:].reshape(32,10)
    p=np.exp(z-z.max(1,keepdims=True))
    return h,p/p.sum(1,keepdims=True)

def stats(w,idx,curved):
    x=X[idx]
    v=w[2048:].reshape(32,10)
    h,p=forward(w,idx)
    d=(p-eyes[Y[idx]])/len(idx)
    g=np.r_[(x.T@((d@v.T)*(1-h*h))).ravel(),(h.T@d).ravel()]
    if not curved:
        return g,None
    var=np.maximum(p@(v*v).T-(p@v.T)**2,0)
    diag=np.r_[((x*x).T@((1-h*h)**2*var)).ravel(),((h*h).T@(p*(1-p))).ravel()]
    return g,diag/len(idx)

def evaluate(w,test):
    _,p=forward(w,test)
    return dict(accuracy=float(np.mean(p.argmax(1)==Y[test])),
                nll=float(-np.log(p[np.arange(len(test)),Y[test]]).mean()))

def pack(a,bits):
    offset=1<<(bits-1)
    data=np.array(a+offset,dtype=np.uint8)
    return np.packbits(np.unpackbits(data[:,None],axis=1)[:,-bits:]).tobytes()

def unpack(payload,bits):
    raw=np.unpackbits(np.frombuffer(payload,dtype=np.uint8)).reshape(-1,bits)
    return (raw@(1<<np.arange(bits-1,-1,-1)))-(1<<(bits-1))

def quant(g,bits=4):
    step=unit*(4 if bits==2 else 1)
    m=(1<<(bits-1))-1
    return np.clip(np.rint(eta*g/step),-m,m).astype(int),step

def sparse_packet(ids,q):
    return ((ids<<4)+(q[ids]+8)).astype('>u2').tobytes()

def decode(payload,dense,b):
    if dense:
        return unpack(payload,b)*unit*(4 if b==2 else 1)
    code=np.frombuffer(payload,dtype='>u2').astype(int)
    u=np.zeros(n)
    u[code>>4]=((code&15)-8)*unit
    return u

def train(seed,b,method):
    w,batches,test=split(seed)
    rng=np.random.default_rng(4200+seed)
    memory=np.zeros(n)
    nonzero=0
    bits=0
    t=time.process_time()
    for j,idx in enumerate(batches):
        g,h=stats(w,idx,method in 'EF')
        if method=='A':
            q,step=quant(g,b)
            payload=pack(q,b)
        else:
            k=b*n//16
            target=g+memory if method=='D' else g
            q,step=quant(target)
            if method=='C':
                ids=rng.choice(n,k,replace=False)
            else:
                if method in 'BD':
                    score=np.abs(target)
                elif method=='E':
                    u=eta*g
                    score=g*u-.5*h*u*u
                elif method=='F':
                    u=step*q
                    memory=.9*memory+.1*g
                    score=g*u-.5*h*u*u
                    if j+1<steps:
                        score+=.5*np.maximum(memory*u-.5*h*u*u,0)
                else:
                    raise ValueError(method)
                ids=np.argsort(-score,kind='stable')[:k]
            payload=sparse_packet(ids,q)
        assert len(payload)*8==b*n
        update=decode(payload,method=='A',b)
        bits+=len(payload)*8
        nonzero+=np.count_nonzero(update)
        w-=update
        if method=='D':
            memory=target-update/eta
    cpu=time.process_time()-t
    return dict(seed=seed,b=b,policy=method,bits=bits,nonzero=nonzero,
                cpu=round(cpu,6),**evaluate(w,test))

# One persistent slot layout. Half the hidden units have a longer return route.
def mask_for(score,tariff):
    cheap=np.flatnonzero(tariff==1)
    dear=np.flatnonzero(tariff==2)
    a=cheap[np.argsort(-score[cheap],kind='stable')]
    z=dear[np.argsort(-score[dear],kind='stable')]
    j=np.arange(257)
    utility=np.r_[0.,score[a].cumsum()][512-2*j]+np.r_[0.,score[z].cumsum()][j]
    i=utility.argmax()
    active=np.r_[a[:512-2*i],z[:i]]
    assert tariff[active].sum()==512
    return active

def architecture(seed,regime):
    w,batches,test=split(seed)
    w[:2048]=0
    g,h=stats(w,batches[0],True)
    q,step=quant(g)
    u=q*step
    score=(g*u-.5*h*u*u)[:2048]
    left=np.arange(2048)%32<16
    tariff=1+(left if regime.endswith('R') else ~left).astype(int)
    active=mask_for(score,tariff)
    if regime.startswith('random'):
        rng=np.random.default_rng(5200+seed)
        active=np.concatenate([rng.choice(np.flatnonzero(tariff==v),
                               (tariff[active]==v).sum(),replace=False) for v in [1,2]])
    mask=np.zeros(2048,dtype=np.uint8)
    mask[active]=1
    header=np.packbits(mask).tobytes()
    ids=np.flatnonzero(np.unpackbits(np.frombuffer(header,dtype=np.uint8)))
    assert np.array_equal(ids,np.sort(active))
    # Route cost counts transmitted bits on each hop. The header is a
    # one-time broadcast on a separate, unit-cost setup link.
    bill=8*len(header)
    weights=np.r_[tariff[ids],np.ones(320,dtype=int)]
    allids=np.r_[ids,np.arange(2048,n)]
    for idx in batches:
        g,_=stats(w,idx,False)
        q,step=quant(g)
        # Reserve one single-hop nibble. For odd widths this absorbs
        # byte padding. For even widths it is a four-bit idle slot.
        payload=pack(q[allids],4)
        pad=len(payload)*8-4*len(weights)
        assert pad in (0,4)
        bill+=len(payload)*8+4*int((weights-1).sum())+(4-pad)
        w[allids]-=step*unpack(payload,4)[:len(weights)]
    assert bill==2048+steps*4*(512+320+1)
    assert not w[:2048][mask==0].any()
    return dict(seed=seed,policy=regime,bit_hops=bill,active=len(ids),
                left=int(left[ids].sum()),live=int(np.count_nonzero(w[ids])),
                left_live=int(np.count_nonzero(w[ids[left[ids]]])),**evaluate(w,test))

def write(name,rows):
    with (ROOT/name).open('w',newline='',encoding='utf8') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

if __name__=='__main__':
    print('numpy',np.__version__,'sklearn',sklearn.__version__,flush=True)
    for b in (2,4):
        q=np.arange(n)%(2**b)-(1<<(b-1))
        assert np.array_equal(q,unpack(pack(q,b),b))
    main=[]; layouts=[]
    for seed in range(12):
        for b in (2,4):
            for tag in np.roll(list('ABCDEF'),seed%6):
                main.append(train(seed,b,tag))
        for name in ('priceL','priceR','randomL','randomR'):
            layouts.append(architecture(seed,name))
        write('feedback_trials.csv',main)
        write('feedback_layouts.csv',layouts)
        print(seed,flush=True)
