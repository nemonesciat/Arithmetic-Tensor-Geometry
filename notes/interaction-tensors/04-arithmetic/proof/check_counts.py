"""Exact aggregate profiles, integer tallies and support exclusions. Run in this folder."""
import subprocess,sys
from pathlib import Path
from moments import *
def build(name):
    exe=Path(name+('.exe' if sys.platform=='win32' else '')).resolve()
    subprocess.run(['rustc','-O','-C','overflow-checks=on',name+'.rs','-o',str(exe)],check=True)
    return str(exe)
def main():
    load=build('loads')
    check=build('search')
    for N in range(43,48):
        E={tuple(int(i,16) for i in l.strip()) for l in subprocess.check_output([load,str(N)],text=True).splitlines()}
        assert all(len(e)==16 and sum(e)==6*N-256 for e in E)
        size=len(E)
        A=sorted(orbits(E))
        Y=sorted({get(h) for e in A for h in gen(e,N)})
        assert all(sum(y)==16*N and len(y)==256 for y in Y)
        print(N,'loads',size,'orbits',len(A),'tables',len(Y),flush=True)
        if not Y:continue
        write(Y)
        with open('targets.txt','r') as f:
            log=subprocess.check_output([check],stdin=f,text=True)
        L=log.splitlines()
        if len(L)!=len(Y):
            print([r for r in L if 'candidate' in r][:5])
        assert len(L)==len(Y) and all(r.split()[2]=='combined' and int(r.split()[-1])==0 for r in L)
        print('nodes',sum(int(r.split()[3]) for r in L),'leaves',sum(int(r.split()[4]) for r in L),'survivors 0',flush=True)
if __name__=='__main__':main()
