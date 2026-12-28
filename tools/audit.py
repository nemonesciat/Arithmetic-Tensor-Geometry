"""Reader-draft checks. Run from the project root after tools/build.py."""
import re
from pathlib import Path
from itertools import combinations
from pypdf import PdfReader

root=Path(__file__).resolve().parents[1]
r=PdfReader(root/'First-Course.pdf')
pages=[None]+list(r.pages)
assert len(pages)==870
ids={p.indirect_reference.idnum:n for n,p in enumerate(pages) if n}
targets=[[] for _ in pages]
uris=set()
def read(p):return p.read_text('utf-8-sig')
def blocks(p):return read(p).split('\n## ')[1:]
files=sorted((root/'chapters').glob('*.md'))
# The rank insert is separate from the numbered pages of reader draft 0.55a.
files.remove(root/'chapters'/'06a-rank-and-iteration.md')
chapters=[p for p in files if p.stem[2]=='-' and int(p.stem[:2])<=44]
assert [int(p.stem[:2]) for p in chapters]==list(range(1,45))
titles={};n=4
for p in files:
    if n==292:n+=len(blocks(root/'study-guide.md'))
    titles[n]=p
    n+=len(blocks(p))
assert n==816
collisions=[]
for n,page in enumerate(pages[1:],1):
    assert (page.mediabox.width,page.mediabox.height)==(500,780),n
    boxes=[]
    for a in page.get('/Annots',[]):
        obj=a.get_object()
        if '/Dest' in obj:
            dest=ids[obj['/Dest'][0].idnum]
            targets[n].append(dest)
        else:
            dest=str(obj['/A']['/URI'])
            assert dest.startswith('https://')
            uris.add(dest)
        x,y,u,v=map(float,obj['/Rect'])
        assert 0<=x<u<=page.mediabox.width and 0<=y<v<=page.mediabox.height,(n,x,y,u,v)
        boxes.append((x,y,u,v,dest))
    for a,b in combinations(boxes,2):
        if a[4]!=b[4] and min(a[2],b[2])-max(a[0],b[0])>1 and min(a[3],b[3])-max(a[1],b[1])>1:
            collisions.append((n,a[4],b[4]))
print('Internal links',sum(map(len,targets)),'distinct external URLs',len(uris))
print('Link overlaps',len(collisions),collisions[:10])
for start,p in titles.items():
    assert start in targets[2 if start<332 else 3],p
    if p in chapters:
        guide=817+sum(start>=x for x in (45,111,197,296,332,473,571,679))
        assert start in targets[guide] and guide in targets[start],p
assert {797,814,816,826,831,851,852,865}<=set(targets[3])
assert all(831 in row for row in targets[4:816])
assert all(805 in row for row in targets[797:805])
assert all(798 in row for row in targets[805:814])
assert set(range(853,869))<=set(targets[852])
assert sum(len(row)-3 for row in targets[832:851])==156
missing=[]
for n,p in enumerate(pages[1:],1):
    s=p.extract_text()
    assert s.strip() and not re.search(r'\\n|\^|\ufffd|\x00|\*\*|##',s),(n,s[:65])
    if n in titles:
        assert ' '.join(blocks(titles[n])[0].splitlines()[0].split()) in ' '.join(s.split()),(n,s[:120])
    if 4<=n<=815 or n>=852:
        for line in s.splitlines():
            for link in re.findall(r'\b[Pp]age (\d+)\b',line):
                if n==546 and int(link) in (639,117,119):continue
                if int(link) not in targets[n]:missing.append((n,link,line))
assert not missing, missing[:15]
print('All pages, section starts, singular page references and guide links checked.')
assert not collisions
assert 869 in targets[1] and targets[869] == [2]
assert 'Acknowledgements and rights' in pages[869].extract_text()

# Test the handoffs between the manuscript and the curriculum as well.
readme=read(root/'README.md')
for start,p in titles.items():
    end=start+len(blocks(p))-1
    entry=next(l for l in readme.splitlines() if p.name in l)
    assert f'{start}–{end}' in entry,(p.name,entry)
first,second=read(root/'CURRICULUM.md').split('## Volume II',1)
rows=[l.split('|') for l in first.splitlines() if re.match(r'^\| \d+ \|',l)]
assert len(rows)==44
for k,(row,p) in enumerate(zip(rows,chapters),1):
    assert int(row[1])==k
    start=next(key for key,value in titles.items() if value==p)
    for col in row[2:5]:
        for number in re.findall(r'\d+',col):
            assert start<=int(number)<start+len(blocks(p)),(k,number)
# Volume II has ranges and singletons and its own printed folios.
directory=read(root/'volume-ii'/'README.md')
workshops={int(a):int(b) for a,b in re.findall(r'chapters/(\d+)-[^)]+\.md\) \| \d+ \| (\d+) \|',directory)}
assert sorted(workshops)==list(range(1,98))
covered=[]
for span,pageno in re.findall(r'^\| ([0-9\u2013]+) \| .*? \| (\d+) \|$',second,re.M):
    pair=[int(n) for n in re.findall(r'\d+',span)]
    unit=list(range(pair[0],pair[-1]+1))
    assert int(pageno) in [workshops[n] for n in unit],(span,pageno)
    covered.extend(unit)
assert covered==list(range(1,98)),covered
for doc in root.glob('*.md'):
    for link in re.findall(r'\]\(([^)]+)\)',read(doc)):
        if link.startswith(('http:','https:','#')):continue
        name,_,anchor=link.partition('#')
        assert (root/name).is_file(),(doc,name)
        if anchor and name.endswith('.pdf'):
            assert re.fullmatch(r'page=[1-9][0-9]*', anchor), (name, anchor)
            reader = PdfReader(root/name)
            assert int(anchor[5:]) <= len(reader.pages), (name, anchor)
        elif anchor and name.endswith('.lean'):
            assert re.fullmatch(r'L[1-9][0-9]*', anchor), (name, anchor)
            assert int(anchor[1:]) <= len(read(root/name).splitlines()), (name, anchor)
        elif anchor:
            headings=re.findall(r'^#+ (.+)$',read(root/name),re.M)
            assert anchor in [re.sub(r'[^\w -]','',h.lower()).replace(' ','-') for h in headings],(name,anchor)
print('Chapter ranges, curriculum rows and repository document links passed.')
