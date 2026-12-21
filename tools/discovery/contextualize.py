"""Attach reviewed reading notes by stable ID. Leave source excerpts unchanged."""
from pathlib import Path
from html import escape
import hashlib
import json
import re

here = Path(__file__).resolve().parent
site = here.parents[1]/'docs'
data = site/'data'


def load(path):
    return json.loads(path.read_text(encoding='utf8'))


def save(path, content):
    if not path.exists() or path.read_text(encoding='utf8') != content:
        path.write_text(content, encoding='utf8', newline='\n')


def emit(path, obj):
    save(path,json.dumps(obj,ensure_ascii=False,indent=2)+'\n')


def put(key, body):
    start, end = '<!-- '+key+' -->', '<!-- /'+key+' -->'
    return start+body+end


notes = load(here/'context.json')
manifest = load(data/'manifest.json')
base = manifest['site']
seen = set()
for name in ('theorems','applied'):
    source = data/(name+'.json')
    records = load(source)
    original = name=='theorems'
    index = site/('results' if original else 'applied')/'index.html'
    listing = index.read_text(encoding='utf8')
    listing = re.sub(r'<!-- brief -->.*?<!-- /brief -->','',listing,flags=re.S)
    for rec in records:
        rid = rec['id']
        assert rid not in seen
        seen.add(rid)
        description = notes['description'][rid]
        paragraphs = notes['specific'].get(rid, [notes['setup'][rec['paper']]])
        rec.update(description=description,context=paragraphs)
        if original:
            emit(data/'results'/(rid+'.json'),rec)
        assert rec['url'].startswith(base)
        page = site/rec['url'][len(base):]/'index.html'
        s = page.read_text(encoding='utf8')
        s = re.sub(r'<!-- guide -->.*?<!-- /guide -->','',s,flags=re.S)
        guide = '<section style="max-width:72ch;margin:1.25rem 0 2rem"><h2>What this says</h2>'
        guide += '<p style="font-size:1.13rem;line-height:1.55">'+escape(description)+'</p>'
        guide += '<h2>Setting and notation</h2>'+''.join('<p>'+escape(t)+'</p>' for t in paragraphs)+'</section>'
        if original:
            needle='<section><h2>Statement</h2>' if '<section><h2>Statement</h2>' in s else '<section><h2>Opening passage</h2>'
            s=s.replace('Review draft · Local notation and referenced assumptions follow the paper. Check the source for full context.',
                        'Review draft · The manuscript excerpt preserves the original notation. The reading guide above summarizes its meaning.')
            s=re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*"',lambda m:m[1]+escape(description)+'"',s)
        else:
            needle='<h2>Statement in the manuscript’s TeX notation</h2>'
            if '<meta name="description"' not in s:
                s=s.replace('</head>','<meta name="description" content="'+escape(description)+'"></head>')
        assert needle in s, rid
        save(page,s.replace(needle,put('guide',guide)+needle,1))
        ref='href="'+rec['url']+'"'
        assert listing.count(ref)==1,rid
        pos=listing.index(ref)
        anchor='</strong>' if original else '</a>'
        end=listing.index(anchor,pos)+len(anchor)
        detail='<span class="reading-note" style="display:block;max-width:74ch;line-height:1.5;font-size:1rem;margin:.4rem 0;color:inherit">'+escape(description)+'</span>'
        listing=listing[:end]+put('brief',detail)+listing[end:]
        if not original:
            pos=listing.rindex('<li data-text="',0,pos)+len('<li data-text="')
            if not listing.startswith(escape(description)+' ',pos):
                listing=listing[:pos]+escape(description)+' '+listing[pos:]
    save(index,listing)
    emit(source,records)
    if name in manifest['datasets']:
        manifest['datasets'][name]['sha256']=hashlib.sha256(source.read_bytes()).hexdigest()
assert seen == set(notes['description'])
emit(data/'manifest.json',manifest)
print('Standalone descriptions and context verified for',len(seen),'entries.')
