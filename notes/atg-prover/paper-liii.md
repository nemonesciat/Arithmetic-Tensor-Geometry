# What is the smallest lesson for a proof ranker?

**Paper LIII · ATG-Prover · provisional theory note for review**

Ben Krueger proposed the research direction and the question of transfer. OpenAI Codex developed the reductions and wrote the note. No training results, priority claim or Lean formalization accompany this draft.

## Abstract

A proof author choosing examples, a learner requesting comparisons and a curator publishing one fixed collection have different information. We compute their minimum comparison counts in an idealized two-feature premise ranker. The geometry is an ordered set of cuts. For complete rational menus an arithmetic bound on the learner and a separate bound on the lessons collapse to the smaller of the two bounds. An incomplete library can destroy that symmetry. We give an exact criterion for this loss, including the minimum cost of a fixed collection under a denominator tariff. The argument combines familiar teaching, ordered search and elementary fraction counting. Whether a curriculum based on such distinctions transfers to new Lean proofs is a separate empirical question.

## 1. What a demonstration can identify

A premise is a previous result available for use in a proof. Suppose a system chooses between premises by trading off two scores, such as local relevance and reuse. For candidate features $(a,b)$ let its score be $a+xb$ with $0\le x\le1$. Pairwise score differences are affine in $x$. After orienting a nonconstant comparison and fixing how ties are handled, our binary lesson has the form

$$
Q_t(x)={\bf 1}\{x\le t\}.
$$

For example, an option worth 2 beats or ties one worth $3x$ precisely up to $t=2/3$. We stipulate that ties always go to the lower-slope option. Drop constant questions. Assume a finite nonempty ordered list of possible parameters and a finite public menu of lessons. The observable object is the vector of answers on that menu. Indistinguishable parameters are one class.

This is a realizable model. A cited Lean lemma is evidence of use. An uncited one can be equally good. Neither fact implies that the author used a single linear ranking. A ranking agreement theorem cannot certify a proof.

## 2. One geometry, three information contracts

**Proposition 1.** If the menu induces $N$ distinct answer vectors, the following counts are sharp.

| Contract | Required binary comparisons |
|---|---:|
| One fixed set identifies every class | $N-1$ |
| Teacher knows the target and must force uniqueness among all consistent classes | 0 for a single class, 1 for either endpoint when $N>1$, 2 for every interior class |
| Learner queries adaptively, worst case | $\lceil\log_2 N\rceil$ |
| Learner has successive batch limits $b_1,\ldots,b_r$ | Feasible exactly when $\prod_i(1+b_i)\ge N$ |

**Proof.** A question cuts the ordered parameters at one gap. Equal cuts give identical columns in the answer matrix. Each distinct nonconstant cut creates a new class, so exactly one cut separates each adjacent pair of classes. Omitting its entire column class merges that pair. Conversely one copy of each cut suffices. To isolate a known target, only the cuts to its immediate neighbors are necessary and sufficient. This teaching rule gives the learner no auxiliary code in the teacher's choice of examples.

In one batch, $b$ thresholds partition any remaining interval into at most $b+1$ intervals. Multiplication gives the bound over rounds. For sufficiency let $P$ be the product of the remaining rounds' capacities. Divide the current interval into consecutive blocks of at most $P$ classes, using at most $b$ cuts. The answers identify the next block. Induction completes the search. Taking one query per round gives the adaptive count. $\square$

The same comparison library can therefore be small to teach from and expensive to print as a universal diagnostic. A teacher need only rule out the two closest rivals. A curator has to provide the boundaries for every possible target.

## 3. Arithmetic resolution and a missing comparison

Let $F_h$ contain the reduced fractions in $[0,1]$ of denominator at most $h$, including both endpoints. Let $B,H\ge1$ be integers. Possible parameters are $F_B$ and the complete comparison menu is $F_H$ excluding 1. Write $\varphi$ for Euler's totient, with $\varphi(1)=1$.

**Proposition 2.** For $m=\min(B,H)$ the number of distinguishable policies is

$$
N=|F_m|=1+\sum_{q=1}^m\varphi(q).
$$

If a comparison costs its reduced denominator, a minimum-cost fixed diagnostic is $F_m$ excluding 1. Its cost is $\sum_{q=1}^m q\varphi(q)$.

**Proof.** When $H\le B$ the possible parameters include every threshold and the final endpoint, so every successive threshold gives a distinct cut. When $B\le H$ the menu contains the left endpoint of every consecutive parameter gap and hence separates all parameters. For a denominator $q>1$ there are $\varphi(q)$ reduced proper fractions. The two endpoints account for the remaining terms.

If $H\le B$ each test is indispensable. Otherwise a question separating adjacent $u<v$ in $F_B$ must lie in $[u,v)$. The left endpoint has denominator at most $B$, while every strictly interior fraction has denominator greater than $B$ by the definition of adjacency. Thus the least-cost test for each gap is its left endpoint. Sum over the disjoint gaps. $\square$

A denominator tariff measures replication when a fraction is implemented as equal unit shares. Binary descriptions would have a different price.

**Incomplete corpus.** For an arbitrary menu $T$, mark a gap $[u,v)$ of $F_B$ precisely when $T$ meets it. Then $N$ is one plus the number of marked gaps. The cheapest fixed diagnostic costs the sum of the least prices in the marked gaps, since no query serves two gaps. This requires neither a dense menu nor uniform prices.

For $B=H=3$ the full list is $0,1/3,1/2,2/3,1$. Four fixed questions, three worst-case adaptive questions and two questions for a known interior target suffice. The fixed tariff is $1+3+2+3=9$. Removing the question at $1/2$ makes $1/2$ and $2/3$ observationally identical. The largest denominator remains three. A nominal precision bound alone does not determine expressive power.

For adaptive prices let $c_j$ be the cheapest cost of the cut between observable classes $j,j+1$. The optimal worst-case remaining cost satisfies $D(i,i)=0$ and

$$
D(i,k)=\min_{i\le j<k}\left(c_j+\max\{D(i,j),D(j+1,k)\}\right).
$$

The first informative question gives the lower bound. Recursing on its two outcomes attains it.

## 4. What survives in higher dimensions?

For a finite menu of comparisons $v\cdot w>0$ with arbitrary real weight vector $w$, exclude ties on all nonzero comparison vectors. Ignore zero rows. A fixed diagnostic preserving the answer to every comparison requires one representative for every distinct line spanned by a comparison vector.

Indeed proportional rows agree up to known orientation. For necessity choose a point on one omitted hyperplane outside all the others. Such a point exists because finitely many proper subspaces cannot cover a real vector space. Small perturbations to opposite sides keep all other answers and reverse the omitted answer. In dimension one there is just one nonzero direction and the same conclusion is immediate. Restricting weights to a cone or a finite set can invalidate the perturbation. The gap test in Section 3 handles the one-parameter restriction directly.

By contrast, if the learner receives exact real score differences, a basis of the row span suffices by linearity. Any missing direction outside that span varies along its orthogonal complement. Counting dimensions is therefore adequate for numeric margins and can badly underestimate the fixed cost of obtaining binary comparisons.

## 5. Relation to existing work and limits

Goldman and Kearns formalized target-dependent teaching, and Liu, Zhu and Ohannessian studied dependence on the linear learner. Brânzei, Paparas and Recker study ordered search in rounds. The fixed diagnostic is a special test cover. The higher-dimensional observation is standard hyperplane geometry. We claim no new general theorem of teaching dimension, ordered search or number theory. The candidate contribution is a common proof-ranking example separating the information contracts, with an explicit arithmetic tariff and an incomplete-menu control. A research paper beyond this expository draft needs a stronger theorem or independently informative evidence.

The [companion protocol](protocol.md) concerns training a statistical ranker. It cannot validate the idealized threshold assumption by construction. In particular, observing a low error on a selected set does not show that a small set forces the remaining rankings.

## References

- S. A. Goldman and M. J. Kearns, [On the Complexity of Teaching](https://www.sciencedirect.com/science/article/pii/S0022000085710033), 1995.
- J. Liu, X. Zhu and H. R. Ohannessian, [The Teaching Dimension of Linear Learners](https://proceedings.mlr.press/v48/liua16.html), 2016.
- R. Crowston et al., [Parameterized Study of the Test Cover Problem](https://arxiv.org/abs/1212.0117).
- S. Brânzei, D. Paparas and N. Recker, [Searching, Sorting, and Cake Cutting in Rounds](https://arxiv.org/abs/2012.00738).
- R. P. Stanley, [An Introduction to Hyperplane Arrangements](https://www-math.mit.edu/~rstan/arrangements/arr.html).
- K. Yang et al., [LeanDojo](https://arxiv.org/abs/2306.15626), 2023.
