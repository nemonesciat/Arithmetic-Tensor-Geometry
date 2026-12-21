"""Offline retrieval. Requires numpy, onnxruntime and the model files in README.md."""
from pathlib import Path
import json, os, re, sys, unicodedata
import numpy as np
import onnxruntime as ort

HERE = Path(__file__).resolve().parent
REV = '1110a243fdf4706b3f48f1d95db1a4f5529b4d41'
MODEL = 'sentence-transformers/all-MiniLM-L6-v2'
root = Path(os.environ.get('ATG_MODEL', Path.home()/'.cache/huggingface/hub/models--sentence-transformers--all-MiniLM-L6-v2/snapshots'/REV))
vocab = {s:i for i,s in enumerate((root/'vocab.txt').read_text('utf8').splitlines())}
options = ort.SessionOptions()
options.intra_op_num_threads = 3
session = ort.InferenceSession(str(root/'onnx/model.onnx'), options, providers=['CPUExecutionProvider'])

def pieces(word):
    """Greedy uncased WordPiece for the English question collection."""
    out = []
    i = 0
    while i < len(word):
        for j in range(len(word), i, -1):
            part = ('##' if i else '') + word[i:j]
            if part in vocab:
                out.append(vocab[part])
                i = j
                break
        else:
            return [vocab['[UNK]']]
    return out

def encode(text):
    text = ''.join(c for c in unicodedata.normalize('NFD',text.lower()) if not unicodedata.combining(c))
    tokens = [i for word in re.findall(r'[^\W_]+|[^\w\s]|_',text) for i in pieces(word)]
    ids = np.array([[101]+tokens[:254]+[102]],dtype=np.int64)
    states = session.run(None,dict(input_ids=ids,attention_mask=np.ones_like(ids),token_type_ids=np.zeros_like(ids)))[0]
    v = states[0].mean(axis=0)
    return v / np.linalg.norm(v)

def read(name):
    return json.loads((HERE/name).read_text('utf8'))

if sys.argv[1:2] == ['--tools']:
    if len(sys.argv)==4:
        records=[]
        for name,folder,filename in zip(['TensorScript','Tensor Space'],['TensorScript','Tensor-Space'],sys.argv[2:]):
            for row in json.loads(Path(filename).read_text('utf8')):
                assert row['url'].startswith('https://nemonesciat.github.io/'+folder+'/')
                doc={k:row[k] for k in ('title','summary','url','group','source')}
                text=doc['title']+' '+doc['summary']
                records.append(dict(**doc,collection=name,model=MODEL,revision=REV,vector=encode(text).astype(float).round(6).tolist()))
        (HERE/'tool-index.json').write_text(json.dumps(records,ensure_ascii=False,separators=(',',':'))+'\n',encoding='utf8',newline='\n')
        print(len(records),'tool records')
    else:
        raise SystemExit('Pass TensorScript and Tensor Space catalogue files in that order')
    sys.exit()
if sys.argv[1:2] == ['--find']:
    records=read('tool-index.json')
    scores=np.array([r['vector'] for r in records]) @ encode(' '.join(sys.argv[2:]))
    for i in np.argsort(-scores)[:6]:
        print(records[i]['title'],records[i]['url'])
    sys.exit()
qs = read('questions.json')
if sys.argv[1:] == ['--build']:
    payload = [dict(question=q['question'],vector=encode(q['question']).round(6).astype(float).round(6).tolist()) for q in qs]
    (HERE/'vectors.json').write_text(json.dumps(payload,ensure_ascii=False,separators=(',',':'))+'\n',encoding='utf8',newline='\n')
vectors = read('vectors.json')
assert [x['question'] for x in vectors]==[q['question'] for q in qs]
matrix = np.array([x['vector'] for x in vectors])

def rank(query):
    scores = matrix @ encode(query)
    return list(dict.fromkeys(qs[i]['paper'] for i in np.argsort(-scores)))

if sys.argv[1:] == ['--build']:
    report = [dict(**q,semantic=rank(q['query'])) for q in read('benchmark.json')]
    (HERE/'semantic-ranks.json').write_text(json.dumps(report,indent=1,ensure_ascii=False)+'\n',encoding='utf8',newline='\n')
    print('Top 1 misses', [(r['expected'],r['semantic'][:3]) for r in report if r['expected']!=r['semantic'][0]])
elif sys.argv[1:]:
    for paper in rank(' '.join(sys.argv[1:]))[:5]:
        print(paper,'https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/questions/'+paper.lower()+'/')
else:
    raise SystemExit('Pass a question or --build')
