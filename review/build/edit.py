"""Reader-edition changes. The numbered manuscript leaves remain stable source anchors."""
from refs import *
def lines(name):return (home/name).read_text('utf8').strip().splitlines()
stat=dict(x.split(' ',1) for x in lines('statements.txt'))
formula=dict(x.split('@' if '@' in x else '|',1) for x in lines('formula.txt'))
vocab=dict(x.split(' ',1) for x in lines('vocabulary.txt'))
extras={}
for entry in re.split(r'(?m)^(?=\d+\.\d+\|)',(home/'lessons.txt').read_text('utf8'))[1:]:
 key,body=entry.strip().split('|',1);h,t=body.split('\n',1)
 extras[key]=['### '+h]+t.strip().split('\n\n')
def words_in(s,ch):
 if ch=='67':
  s=s.replace('Give a desk three scores and let it return two answers. Use the rows below.','Give a matrix three input coordinates and let it return two outputs. Use the two rows below.').replace('the desk cannot hear','that the matrix sends to zero').replace('We can change that without giving the desk a single new power.','Can we create a missing direction simply by recording one answer twice?').replace('We have recovered the meaning of the eight tickets.','In Chapter 66, “Eight missing tickets”, the steps two and four left eight residue classes. Here δ counts exactly those classes.').replace('One desk beside another','One matrix beside another').replace('two desks','two matrices')
  s=re.sub(r'\b(?:board|desk)s?\b',lambda m:'matrices' if m[0].endswith('s') else 'matrix',s)
  s=s.replace('matrixs','matrices').replace('a matrix of','a matrix of').replace('message','input').replace('report','output').replace('score','entry').replace('entrys','entries')
 if ch=='93':
  s=s.replace('Start lamps at 100 and 101 pointing together. Give each a unit reading.','Start two rotating unit vectors together, one at frequency log 100 and the other at log 101.').replace('a whole board','a finite Dirichlet polynomial').replace('Suppose a finite polynomial B uses addresses 1 through M, with zeros allowed. Write b(j) for its scores and S for the sum of their squared magnitudes.','Write B(t) = Σ_(j=1)^M b(j) exp(−it log j). This finite sum is a Dirichlet polynomial on the imaginary axis. Its coefficients b(j) may be complex or zero. Write S for the sum of their squared magnitudes.').replace('their hands','the two vectors').replace('two unit lamps','two unit vectors').replace('a particular song','a particular polynomial').replace('pair of drawers','pair of indices').replace('product shelf ends','product has its last possible index').replace('all N hands','all N vectors').replace('shelf grow','index range grow').replace('score','coefficient').replace('δ','ω')
 if ch=='76':s=s.replace('y for the new.','y for the new. Let S be the set of positions left open.')
 if ch=='69':s=s.replace('For r independent rows in','For a matrix M with r independent rows in')
 if ch in ('90','91','92','93','94','95','96','97'):s=s.replace('E(A)','En(A)')
 if ch=='93':
  s=s.replace('unit lamps','unit vectors').replace('two-lamp','two-term').replace('one lamp','one term').replace('adding lamps','adding terms').replace('relative hand','relative phase').replace('shelves','frequency ranges').replace('A faster shelf','A faster expansion').replace('fixed shelf','fixed index range').replace('enlarge the shelf','enlarge the index range').replace('infinitely many addresses while giving each new lamp so little light','infinitely many terms while making the new coefficients so small').replace('A coefficient occurs','A coefficient occurs')
 if ch=='67':s=s.replace('The perpendicular input','A perpendicular input').replace('eight residue classes. Here','eight residue classes. Here')
 s=s.replace('A rule for checking the next pages','A rule for checking the next sections').replace('These three pages give','These three sections give').replace('That page also','That section also').replace('these pages. Define','these sections. Define')
 return s
def revise(v,key,seq):
 ch=key.replace('Chapter ','') if v==2 else 'I'
 out=[]
 for ix,(n,h,blocks) in enumerate(seq):
  sec=keys[v,n];bs=[]
  h=words_in(h,ch)
  for b in blocks:
   if b.startswith('|'):bs.append(b);continue
   if b.startswith('!['):
    alt,img=b.split('](',1)
    bs.append('!['+refs(words_in(alt[2:],ch),v,n)+']('+img);continue
   if b.startswith('> '):
    t=b[2:];t=formula.get(t,t).replace(' times ',' × ').replace(' is at least ',' ≥ ') if '?' not in t and not t.startswith('The coefficient') else t
    b='> '+t
   b=words_in(b,ch)
   if ch=='67' and b.startswith('Repeat with the two Smith'):
    b="""Start with Smith forms U M V = A and X N Y = B. Every change here has an integer inverse. On pairs of coordinates the corresponding changes are U ⊗ X and V ⊗ Y. For example, the inverse of U ⊗ X is the tensor product of their inverses. Apply them to M ⊗ N. The middle factors multiply separately, leaving A ⊗ B.

Why can we compute the gcd there? By Cauchy–Binet each minor of order rs after an integer row change is an integer linear combination of minors of that order before it. The old gcd divides the new one. Apply the integer inverse to get the reverse divisibility. Transposition settles column changes.

Only rs diagonal entries of A ⊗ B are nonzero. Any maximal minor missing one of their rows or columns vanishes. In the surviving one, each positive diagonal entry of A appears s times as a factor, and each of B appears r times. No sorting by divisibility is needed.

> δ(M ⊗ N) = δ(M)^s δ(N)^r.

Try A = diag(1,2) and B = diag(1,3). The four entries are 1,3,2,6. Neither middle one divides the other. Yet their full product is 36, exactly 2² × 3². The gcd calculation did not ask for another Smith reduction."""
   if ch=='67' and b.startswith('Divide the logarithm'):
    b="""Divide (67.7) by (67.8). Taking logs gives s copies of log(V(M)/δ(M)) and r copies of log(V(N)/δ(N)). The new rank is rs. Dividing by it leaves the first logarithm divided by r and the second divided by s. For repeated copies across the same cut the reading therefore grows exactly linearly."""
   if ch=='93' and b.startswith('Averaging their rotating'):
    b="""Write ω = log(k/j). Multiplying one term by the conjugate of the other leaves a rotation at this difference of frequencies. Ignore its coefficient for a moment. Integrate and divide by the length of the interval.

> (1/T) ∫₀ᵀ exp(iωt) dt = [exp(iωT) − 1] / (iωT).

The numerator joins two points on the unit circle. Its length is at most a diameter. Thus the magnitude of the mean is at most 2/(ωT). Insert the lower bound for ω from (93.1). We get at most 2M/[T(k − j)].

Restore the coefficients. The product has magnitude |b(j)| |b(k)|. Its conjugate arises from the reverse ordering. Together the two terms cost at most 4M |b(j)| |b(k)|/[T(k − j)]."""
   if ch=='93' and b.startswith('Let H_j be'):continue
   if ch=='93' and b.startswith('> |V − S|'):
    b+="""

For a fixed gap h the preceding estimate gives at most 4MS/(Th) after all pairs at that gap are counted. Sum from one through M − 1. The diagonal terms contribute exactly S, so it is only the difference V − S that needs this bound. When M = 1 the empty sum is zero, as it should be."""
   if ch=='68' and b.startswith('> L −'):b=b.replace('Σ_p D_p','Σ_p D_p')
   if ch=='97' and ix==0 and b.startswith('> a(1)'):b+='\n\nThese are the coefficients of a Dirichlet polynomial. The term at n is a(n) exp(−it log n).'
   if ch in ('89','90','91','92','94','95','96') and ix==0 and not bs:
    lead={'89':'For a Dirichlet polynomial, multiplying terms adds their frequencies log n. Which indices give the same frequency after multiplication?','90':'In the square of a Dirichlet polynomial, the coefficient at a product counts all ordered ways to make it when the original coefficients are ones.','91':'Take the Dirichlet polynomial with coefficient one at every integer from 1 through N. How much can we learn about its square by counting just one coefficient?','92':'A Dirichlet polynomial is a finite sum of terms a(n) exp(−it log n). The same time t moves every term.','94':'Each finite choice of indices gives a Dirichlet polynomial. To pass to a series we need a bound that knows which indices are still missing.','95':'Squaring the Dirichlet polynomial with coefficients one through a cutoff counts ordered factors. What happens to a fixed coefficient as that cutoff grows?','96':'A Dirichlet polynomial can be evaluated by a finite dot product. How far does this picture extend when we remove the cutoff?'}[ch]
    bs.append(lead)
   if b.startswith('### Result ') and v==2:
    num=b.split()[2]
    if num in stat:
     bs.append(b)
     bs.append(words_in(stat[num],ch))
     continue
   if ch=='4' and b.startswith('For a two-by-two matrix over Z₂ the following'):continue
   if ch=='7' and b.startswith('An integer frame reaches'):continue
   if ch=='20' and b.startswith('At odd primes the minimum'):continue
   if ch=='27' and b.startswith('The 64 by 84 derivative has rank 61'):continue
   if ch=='77' and b.startswith('For any positive t the share'):b=b[b.index('Indeed'):] if 'Indeed' in b else ''
   if ch=='78' and b.startswith('For every fixed nonzero finite real tensor'):continue
   if ch=='82' and b.startswith('A squared error fraction'):b=b[b.index('Take x'):] if 'Take x' in b else ''
   if b:bs.extend(b.split('\n\n'))
  if v==2 and ch in vocab and ix==0:
   if ch in ('67','70','71','72','73','79','81','82','83','85','86','87','88'):bs.insert(0,vocab[ch])
   else:bs.insert(1,vocab[ch])
  if v==2 and sec in extras:bs+=extras[sec]
  out.append((n,h,[refs(b,v,n) for b in bs]))
 return out
