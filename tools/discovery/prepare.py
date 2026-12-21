"""Stage review materials outside the published tree. Never submits anything."""
import json, shutil, sys, zipfile
from pathlib import Path

site=Path(__file__).resolve().parents[2]/'docs'
dest=Path(sys.argv[1]).resolve()
if dest.is_relative_to(site.parent):
    raise ValueError('Choose a staging location outside the public repository.')
papers=json.loads((site/'data/papers.json').read_text(encoding='utf8'))
for p in papers:
    if p['id'] not in ('I','XX','XXXII'): continue
    key=p['id'].lower()
    source=site/'papers'/key
    out=dest/('paper-'+key)
    out.mkdir(parents=True,exist_ok=True)
    for f in ('paper.pdf','citation.bib','source.zip'):
        shutil.copyfile(source/f,out/f)
    with zipfile.ZipFile(out/'source.zip') as z:
        assert all((out/'tex'/n).resolve().is_relative_to(out/'tex') for n in z.namelist())
        z.extractall(out/'tex')
    record=dict(title=p['title'],description=p['abstract'],keywords=p['keywords'],
                resource_type='Preprint',related_url=p['url'],draft_date=p['source_revision_date'],
                proposed_license='CC BY 4.0',creators=[],pdf_sha256=p['pdf_sha256'])
    (out/'zenodo-draft.json').write_text(json.dumps(record,indent=2,ensure_ascii=False),encoding='utf8')
    (out/'arxiv-draft.txt').write_text('Title\n'+p['title']+'\n\nAbstract\n'+p['abstract']+
        '\n\nRelated project\n'+p['url']+'\n\nSource archive\nsource.zip\n\nReview required\nConfirm responsible authors, AI disclosure, subject, version, permissions, references and current submission rules before uploading. No submission or DOI is implied.\n',encoding='utf8')
    print('Prepared',key,p['title'])
