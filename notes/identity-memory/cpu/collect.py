def wrap(q):return '<|im_start|>user\n'+q+' Reply A or B.<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n'
def ask(req):
 ids=[req('tokenize',dict(content=c,add_special=False))['tokens'][0] for c in 'AB']
 def choice(text):
  r=req('completion',dict(prompt=text,n_predict=1,temperature=1.,seed=739,samplers=['temperature'],logit_bias=[[a,60] for a in ids],n_probs=2,post_sampling_probs=True,cache_prompt=False))
  ps={z['id']:z['prob'] for z in r['completion_probabilities'][0]['top_probs']}
  assert set(ps)==set(ids) and abs(sum(ps.values())-1)<1e-4
  return dict(p=ps[ids[1]],n=r['tokens_evaluated'])
 return choice
