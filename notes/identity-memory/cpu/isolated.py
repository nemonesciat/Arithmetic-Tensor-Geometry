"""Standalone version of the frozen Windows CPU harness. Requires local files."""
import os,sys,json,subprocess,socket,secrets,time,http.client,contextlib
from pathlib import Path
binpath=Path(os.environ['ATG_LLAMA_BIN'])
model=Path(os.environ['ATG_GGUF'])
adapter=Path(os.environ['ATG_ADAPTER'])
out=None
@contextlib.contextmanager
def local(emb):
    with socket.socket() as s:
        s.bind(('127.0.0.1',0))
        port=s.getsockname()[1]
    key=secrets.token_hex(24)
    def req(route,data=None):
        c=http.client.HTTPConnection('127.0.0.1',port,timeout=120)
        try:
            c.request('GET' if data is None else 'POST','/'+route,body=json.dumps(data) if data is not None else None,headers={'Authorization':'Bearer '+key,'Content-Type':'application/json'})
            r=c.getresponse();b=r.read()
            if r.status!=200:raise ValueError((r.status,b[:250]))
            return json.loads(b)
        finally:c.close()
    cmd=[str(binpath/'llama-server.exe'),'-m',str(model),'--lora',str(adapter),'--device','none','-ngl','0','--no-mmproj','--no-warmup','--fit','off','--lazy-mode','on','--parallel','1','--cache-ram','0','-c','1536','-t','4','-tb','4','--host','127.0.0.1','--port',str(port),'--no-webui']
    with (out/('emb.log' if emb else 'gen.log')).open('wb') as log:
        proc=subprocess.Popen(cmd,env=dict(os.environ,LLAMA_API_KEY=key),stdout=log,stderr=subprocess.STDOUT,creationflags=subprocess.CREATE_NO_WINDOW|subprocess.BELOW_NORMAL_PRIORITY_CLASS)
        try:
            for _ in range(600):
                if proc.poll()!=None:raise RuntimeError('server exited')
                try:req('health');break
                except (OSError,ValueError):time.sleep(.5)
            else:raise RuntimeError('timeout')
            yield req
        finally:
            if proc.poll() is None:
                proc.terminate()
                proc.wait(15)


