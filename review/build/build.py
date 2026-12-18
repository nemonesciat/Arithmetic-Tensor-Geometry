"""Run with Python on Windows from a checkout with both reader PDFs."""
from pathlib import Path
import csv, shutil, subprocess, sys, tempfile
from refs import keys

def publish(stage, review):
    rows = []
    for v in (1, 2):
        with (stage/f'map{v}.csv').open(encoding='utf-8-sig', newline='') as f:
            for row in csv.reader(f):
                rows.append(row+[keys[v,int(row[1])]])
    assert len(rows)==len(keys)
    with (stage/'Page-Map.csv').open('w',encoding='utf-8-sig',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['Volume','Original page','Review start','Review end','Chapter','Section','Section number'])
        out.writerows(rows)
    for name in ['ATG-Volume-I-Math.pdf','ATG-Volume-II-Math.pdf','Page-Map.csv']:
        shutil.copyfile(stage/name, review/name)

if __name__=='__main__':
    here=Path(__file__).resolve().parent
    review=here.parent
    repo=review.parent
    with tempfile.TemporaryDirectory() as tmp:
        stage=Path(tmp)/'work'
        shutil.copytree(here,stage)
        def run(name,*args):
            subprocess.run([sys.executable,'-X','utf8',name+'.py',*map(str,args)],
                           cwd=stage,check=True)
        run('refresh',repo)
        for v in (1,2):
            run('convert',repo,v)
        for name in ('covers','references','parts','restore','spacing','supplement'):
            run(name,repo)
        for v in (1,2):
            run('finalize',v,repo)
        publish(stage,review)
