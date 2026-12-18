from pathlib import Path
import sys,zipfile
repo=Path(sys.argv[1])
with zipfile.ZipFile(Path(__file__).with_name('sources.zip'),'w',8) as z:
 for i,p in enumerate([repo,repo/'volume-ii']):
  f=p/'chapters'
  for q in [*f.glob('*.md'),*f.glob('figures/*.svg'),*([repo/'study-guide.md'] if not i else [])]:
   z.write(q,str(i+1)+'/'+q.name)
