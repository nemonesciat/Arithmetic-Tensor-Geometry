"""Edition-specific reference and notation pass. A source section has a permanent key."""
import csv,re,collections
from pathlib import Path
home=Path(__file__).parent
keys={};titles={};origins={}
for vol in [1,2]:
 counts=collections.Counter()
 for _,p,a,b,k,h in csv.reader(open(home/f'basemap{vol}.csv',encoding='utf-8-sig')):
  counts[k]+=1
  ch=k.replace('Chapter ','').replace('Interlude ','I·').replace('Workshop II','W').replace('Epilogue','E').replace('Review','R')
  keys[vol,int(p)]=f'{ch}.{counts[k]}'
  origins[vol,keys[vol,int(p)]]=int(p)
  titles[vol,int(p)]=h
def refs(s,v,n):
 if s.startswith(('![','|')):return s
 if v==1 and n==546 and 'of the paper' in s:s=s.replace('page 117','p. 117').replace('page 119','p. 119').replace('page 639','p. 639')
 s=re.sub(r'([Pp]ages \d+) to (\d+)',r'\1–\2',s)
 s=re.sub(r'\[([Pp]ages? [0-9–-]+) \((?:interlude after )?Chapter [0-9]+\)\]\([^)]+\.md\)',r'\1',s)
 def sub(m):
  a=m[2];w=1 if m[3] else v
  def number(d):
   j=int(d[0])
   if (w,j) in keys:return '§'+keys[w,j]
   return ('“'+{853:'What the ruler leaves undecided',854:'Which array pays the cost?',856:'The small fact behind cancellation',858:'What the area argument assumes',861:'From agreement to exclusion',862:'Sources I',864:'Sources III',866:'What we import',867:'A circle before the general law',868:'Which bounds do we quote?'}[j]+'”') if w==1 and 816<=j<=869 else d[0]
  if s[m.end():].startswith(' of the paper'):return m[0]
  t=re.sub(r'\d+',number,a)
  if t==a:return m[0]
  if m[3]:t=t.replace('§','I·§')
  return t.replace('-', '–')
 s=re.sub(r'\b([Pp]ages?) (\d+(?:[–-]\d+)?(?:(?:, |, and | and | or )\d+(?:[–-]\d+)?)?)( of Volume I\b)?',sub,s)
 s=re.sub(r'\b([Tt]he )?(next|previous|preceding|following|last|facing|opposite) page\b',lambda m:(m[1] or '')+m[2]+' section',s)
 s=re.sub(r'\b([Tt]he (?:next|last|following) (?:two|three|few)) pages',r'\1 sections',s)
 s=re.sub(r'\b(this|that|opening|first|second|preceding) page\b',r'\1 section',s)
 s=re.sub(r'\b([Oo])n (?=(?:I·)?§)',lambda m:'In ' if m[1]=='O' else 'in ',s)
 return s
