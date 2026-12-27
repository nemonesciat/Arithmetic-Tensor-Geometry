# From the smallest lesson to minimum adapter rank

**Paper LIII · ATG-Prover · theory draft 2 for review**

Ben Krueger proposed the research direction and the question of transfer. OpenAI Codex developed the reductions and wrote the note. No training results, priority claim or Lean formalization accompany this draft.

## Abstract

How many examples identify a policy, and how many independent directions must a model change to implement it? We give exact counts for a threshold model of premise ranking. Identical minimum teaching inputs can accompany every possible update rank. For a fixed linear layer the missing quantity is the rank of the required output changes, subject to compatibility with protected inputs. For scalar lessons on an identity block we characterize which finite weighted measurements optimally expose low-rank errors. We then derive a centered log-probability criterion for a frozen language-model head. No claim about the rank needed for general mathematical reasoning follows without a link to that behavior.

**Reading guide.** Sections 1–4 treat identification. Sections 5–7 treat implementation and measurement. Section 8 gives the next-token calculation. Section 9 separates prior results and the proposed extension.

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

## 5. Does the smallest lesson predict adapter rank?

**Three different jobs.** A lesson can identify a policy, specify an edit, or certify that cheaper edits fail. The first four sections address identification. Here a teacher can measure internal real vectors. This is a stronger oracle than showing a proof text. We first disprove a prediction from lesson count, then give one setting where the geometry predicts an exact rank.

Freeze one real linear layer $W$. A rank budget $k$ allows $W+E$ with $E=BA$ and inner dimension $k$, equivalently $\operatorname{rank} E\le k$. Ignore a nonzero scalar multiplier, which can be absorbed into a factor. The teacher supplies activations $X$, required output **changes** $D$ and protected activations $P$, all by columns. Require $EX=D$ and $EP=0$. Define $U=[X\ P]$ and $V=[D\ 0]$.

**Proposition 3 (fixed-activation edit).** Feasibility is equivalent to $\ker U\subseteq\ker V$. When feasible, the smallest adapter rank is $\operatorname{rank}D$.

**Proof.** Necessity follows from $EU=V$. Conversely $Ua\mapsto Va$ is well defined by kernel containment. Extend by zero on a complementary subspace. Its image is exactly the column span of $D$, which every solution must contain. A rank factorization gives the adapter. $\square$

**Same minimum lesson inputs, every rank.** Let the task be identifying an arbitrary linear map on $\mathbb R^d$ by full output examples on vectors. Every basis suffices. On any nonspanning list one can add a nonzero rank-one map vanishing on the list. Thus the entire family of minimum input sets is identical for all targets. With zero base and output dimension $d$, the targets $\operatorname{diag}(I_j,0)$ need ranks $j=0,\ldots,d$. Even fixing the *labeled* target $I_d$, changing the base from zero to $I_d$ changes the required rank from $d$ to zero. Any prediction must account for the frozen model.

**A positive result for a known teaching set.** Let a set of vector examples force all required outputs among unrestricted linear edits satisfying the protection constraints. If the task is feasible, Proposition 3 applied to just these examples gives the exact global minimum. Indeed its minimum-rank interpolant must solve the entire task by the forcing assumption. Consequently *every* such teaching set has the same rank of residual labels even if the sets differ in size. If a teacher relies on a narrower hypothesis class, this inference requires the interpolant to belong to that class.

For intuition, teach two inputs $e_1,e_2$ the corrections $v,2v$ with $v\ne0$. A single row reading $x_1+2x_2$ and a single column writing $v$ suffice. Two independent corrections require rank two. Protecting $e_1+e_2$ in the first example makes the request inconsistent at every rank.

## 6. How expensive is evidence that a direction is needed?

Let the desired change on a $d$-dimensional block be the identity. A scalar lesson specifies $a^\top E b=a^\top b$ for unit vectors $a,b$. We count answers and treat the directions as public. The learner may return an arbitrary real matrix, without symmetry or positivity.

**Proposition 4 (exact certificate, classical bound).** The fewest scalar lessons forcing every consistent matrix to have rank $d$ is $d(d+1)/2$.

**Proof.** With fewer lessons a nonzero symmetric $S$ lies in their common homogeneous kernel by dimension. For any nonzero eigenvalue $\lambda$ of $S$, the singular edit $I-S/\lambda$ passes. Conversely reading the diagonal and one triangular half forces triangularity and ones on the diagonal. $\square$

This is the square full-rank case of the affine lower-rank bound associated with de Seguins Pazzis. Here is the danger of interpreting the minimum too quickly. In dimension two, fixing both diagonal entries to one and the upper off-diagonal to zero excludes singular matrices exactly. Yet

$$
\begin{pmatrix}1&\delta\\1/\delta&1\end{pmatrix}
$$

is singular and has arbitrarily small measured error. Unmeasured entries are unbounded in this model. Reading only the diagonal is weaker still. The all-ones matrix passes exactly at rank one. We next ask which scalar lessons remain informative under error.

## 7. A sharp noisy certificate for a single block

Fix $d\ge2$. A teacher selects any finite list of unit-vector pairs $(a_i,b_i)$ with positive weights summing to one. For an integer $0\le k\le d$, define

$$
L_\mu(E)=\sum_i p_i [a_i^\top(I_d-E)b_i]^2,\qquad
G_k(\mu)=\inf_{\operatorname{rank}E\le k} L_\mu(E).
$$

The teacher announces the list before the learner chooses the edit. The lesson set may be large. We optimize **weighted mean squared scalar error**, not the number of prompts or a loss on generated text.

**Theorem 5 (finite bilinear lesson design).**

$$
\max_{\mu} G_k(\mu)=\frac{2(d-k)}{d(k+2)}.
$$

The same finite list attains this maximum simultaneously for all ranks. For $0<k<d$, a list is optimal exactly when $a_i=\pm b_i$ and the directions reproduce the fourth moments of the uniform real unit sphere. Precisely, for every $z\in\mathbb R^d$,

$$
\sum_i p_i(a_i^\top z)^4=\frac{3\|z\|^4}{d(d+2)}.
$$

For the aligned optimal list, the minimum rank that achieves root mean squared error at most $\epsilon$, for $0\le\epsilon\le1$, is therefore

$$
k_{\min}(\epsilon)=
\left\lceil\frac{2d(1-\epsilon^2)}{2+d\epsilon^2}\right\rceil.
$$

This inverts a worst-case teaching design for one prescribed correction. It does not give a general transformer rank formula.

### Proof of the upper bound

The endpoints follow by taking $E=0$ at rank zero and $E=I$ at full rank, using aligned probes to attain one at rank zero. Assume $0<k<d$. Let $P$ be a uniformly rotated rank-$k$ orthogonal projection and $c=(d+2)/(k+2)$. Use $E=cP$ as a random candidate. For unit $a$, put $q=a^\top Pa$. Then

$$
\mathbb E q=k/d,\qquad \mathbb E q^2=k(k+2)/[d(d+2)].
$$

Indeed $q$ is distributed as the sum of the first $k$ squared coordinates of a uniform unit vector. The fourth moment of one coordinate is three times the mixed square moment of two distinct coordinates by a 45-degree rotation and sign symmetry. Squaring the sum of squared coordinates gives the mixed moment $1/[d(d+2)]$.

For $b=a$ the expected squared error is $A=1-2c\,\mathbb E q+c^2\mathbb E q^2=2(d-k)/[d(k+2)]$. For a unit $b$ orthogonal to $a$, it is

$$
B=\frac{c^2(\mathbb E q-\mathbb E q^2)}{d-1}
=\frac{k(d-k)(d+2)}{d(d-1)(k+2)^2}.
$$

Here the squared length of the part of $Pa$ perpendicular to $a$ is $q-q^2$. Reflection cancels the cross term for a general pair. Its expected error is $s^2 A+(1-s^2)B$ with $s=a^\top b$. Since $B/A=k(d+2)/[2(d-1)(k+2)]<1$, averaging over lessons proves the upper bound and forces alignment at equality.

### A finite teacher and the lower bound

Use aligned pairs. With total probability $2/(d+2)$ choose a uniform coordinate axis. Otherwise choose a uniform vector of independent signs divided by $\sqrt d$. This is a finite distribution. Expanding the sign average gives $(3\|z\|^4-2\sum_j z_j^4)/d^2$. The axis term cancels the unwanted fourth powers, giving the stated fourth-moment identity. Opposite directions can be merged.

Put $S=(E+E^\top)/2$. For any list obeying the moment identity, comparing polynomial coefficients yields

$$
L_\mu(E)=\frac{(\operatorname{tr}(I-S))^2+2\|I-S\|_F^2}{d(d+2)}.
$$

Although $S$ can have rank greater than $k$, it has at most $k$ positive eigenvalues. A larger positive subspace would meet $\ker E$ nontrivially, where its quadratic form vanishes. For $t=\operatorname{tr}S>0$, Cauchy–Schwarz on the positive eigenvalues gives $\|S\|_F^2\ge t^2/k$. For $t\le0$ the loss is at least one by expansion. For positive $t$ we minimize

$$
\frac{d(d+2)-2(d+2)t+(1+2/k)t^2}{d(d+2)}.
$$

The minimum occurs at $t=ck$ and equals $A$. Every $cP$ above realizes equality. This proves sufficiency, including against nonsymmetric edits.

### Why optimality forces the fourth moments

At equality all pairs align up to sign. Every $cP$ attains the infimum, since its mean loss over the rotations equals that infimum and the loss is continuous on a compact space with full-support rotation measure. For fixed $P$ let $m_j=\sum_i p_i(a_i^\top Pa_i)^j$. Differentiation along $E=tP$ at $t=c$ gives $m_1=cm_2$. Since $1-2cm_1+c^2m_2=A$, both moments agree with the uniform sphere for every $P$.

Fix a unit vector $v$ and average over $k$-planes containing $v$. For a fixed unit $a$, the projected squared length has distribution $s+(1-s)Z$, with $s=(a^\top v)^2$ and $Z$ the squared projection of a fixed unit vector onto a uniform $(k-1)$-plane in dimension $d-1$. This holds also for $s=1$. Since $k<d$, $\mathbb E(1-Z)$ and $\mathbb E[(1-Z)^2]$ are positive. Matching first moments therefore determines the mean of $s$, and matching second moments determines the mean of $s^2$. These are exactly the spherical values. Homogeneity finishes the proof. $\square$

**Size versus robustness.** The moment formula gives strictly positive loss on any nonzero symmetric residual. Hence the matrices $a_i a_i^\top$ span the symmetric matrices, requiring at least $d(d+1)/2$ distinct lines. The construction uses at most $d+2^{d-1}$ lines. We do not claim this upper bound is minimal. In dimension two the three lines at angles 0, 60 and 120 degrees already match the fourth moments by the double- and quadruple-angle expansion of $\cos^4$. They force a rank-one edit to incur mean squared error at least $1/3$. The triangular design in Section 6 has the same number of readings and zero infimum. The difference is geometry.

## 8. A language-model case with an exact answer

Freeze all hidden states and change only an untied final linear head, keeping its bias fixed. At each selected context let $p_j$ be the base next-token distribution and $q_j$ a specified teacher distribution. Assume a common vocabulary of size $V$, strictly positive probabilities and ordinary softmax at temperature one, before any sampling filter. Form columns

$$
d_j=C(\log q_j-\log p_j),\qquad
C=I-\mathbf1\mathbf1^\top/V.
$$

Here $C$ subtracts the mean log change across tokens. Stack these columns into $D$, the corresponding last hidden states into $X$, and use $P$ for hidden states whose distributions must remain fixed.

**Corollary 6 (output head).** Exact distribution matching with protection is possible precisely when $\ker[X\ P]\subseteq\ker[D\ 0]$. If possible, the minimum rank is $\operatorname{rank}D$.

**Proof.** Softmax logits for a distribution differ by an arbitrary column constant. Thus any solution satisfies $CEX=D$ and $CEP=0$. Left multiplication by $C$ cannot increase rank. Apply Proposition 3 to $CE$ for the lower bound. Its construction gives a centered edit attaining it, since the image is spanned by columns of $D$. $\square$

**Approximation with protected outputs.** Let $\Pi$ be orthogonal projection off the span of the protected hidden states. Let $R$ project onto the row space of $\Pi X$. For rank budget $k$, the least squared Frobenius error in centered log changes, with protection exact, is

$$
\|D(I-R)\|_F^2+\sum_{j>k}\sigma_j(DR)^2.
$$

Indeed a protected centered edit factors through $\Pi$, so its predictions have rows in the range of $R$. The first summand is an orthogonal residual. The best rank-$k$ approximation of $DR$ by singular value truncation is still centered, with rows in the allowed space. Proposition 3 realizes it with no extra rank. The second summand follows from the Eckart–Young theorem. The first term persists even with unlimited rank at this head. This is a squared log-space criterion, not cross-entropy or proof success.

**A two-context calculation.** Assume independent hidden vectors and no protection. With three tokens and uniform base probabilities, prescribe teacher distributions proportional to $(2,1,1)$ and $(4,1,1)$. The second centered log change is twice the first. Rank one suffices. Replacing the second target by the distribution proportional to $(1,2,1)$ makes the changes independent, forcing rank two. The two input vectors have stayed fixed.

A proof demonstration gives selected tokens, not these distributions. One-hot targets even violate strict positivity. Smoothing or using a teacher's logits introduces an additional choice. A tied embedding, updates inside attention, quantization or changed earlier layers also alter the model. A successful rank in a training run supplies an upper bound for its particular criterion. Failure to optimize supplies no general lower bound.

## 9. Literature, scope and status

**Identification.** Goldman and Kearns formalized target-dependent teaching. Liu, Zhu and Ohannessian studied its dependence on the learner. Brânzei, Paparas and Recker study ordered search in rounds. Section 2 also specializes test cover. The fraction counts and hyperplane observation are elementary.

**Adapter geometry.** Hu et al. introduce low-rank adaptation. Zeng and Lee give expressivity results for networks. GeLoRA uses intrinsic dimensions of hidden representations for allocation. Zhang et al. study data-dependent conditioning and sufficient overparameterization for optimization. AlphaEdit uses the null space of preserved knowledge. These works address related questions with different objectives. Section 8 combines elementary linear interpolation with the softmax shift ambiguity familiar from Yang et al.

**Certificate geometry.** The scalar count in Section 6 follows established affine rank theory. The numerical constant in Theorem 5 already occurs in Skorski, Theorem 1, equation (4), for mean squared length distortion. For aligned spherical probes and $E=A^\top A$, our loss is exactly that distortion. We make no priority claim for the value, projection construction or fourth-moment designs. The narrower candidate for scrutiny is the finite teacher's optimization over arbitrary unit bilinear pairs against arbitrary nonsymmetric edits, including the necessity of alignment and moment matching for every intermediate rank. The literature check did not establish priority for this combination.

**Evidence.** This is a theory draft. No neural training, empirical rank estimation, independent review or Lean formalization of these results has been performed. The [companion protocol](protocol.md) distinguishes premise retrieval, output-head interpolation and proof generation. Their endpoints are different.

## References

- S. A. Goldman and M. J. Kearns, [On the Complexity of Teaching](https://www.sciencedirect.com/science/article/pii/S0022000085710033), 1995.
- J. Liu, X. Zhu and H. R. Ohannessian, [The Teaching Dimension of Linear Learners](https://proceedings.mlr.press/v48/liua16.html), 2016.
- R. Crowston et al., [Parameterized Study of the Test Cover Problem](https://arxiv.org/abs/1212.0117).
- S. Brânzei, D. Paparas and N. Recker, [Searching, Sorting, and Cake Cutting in Rounds](https://arxiv.org/abs/2012.00738).
- R. P. Stanley, [An Introduction to Hyperplane Arrangements](https://www-math.mit.edu/~rstan/arrangements/arr.html).
- K. Yang et al., [LeanDojo](https://arxiv.org/abs/2306.15626), 2023.
- E. J. Hu et al., [LoRA](https://arxiv.org/abs/2106.09685).
- Y. Zeng and K. Lee, [The Expressive Power of Low-Rank Adaptation](https://arxiv.org/abs/2310.17513).
- A. Ed-dib, Z. Datbayev and A. M. Aboussalah, [GeLoRA](https://arxiv.org/abs/2412.09250).
- B. Zhang et al., [A Fine-Grained Analysis of the LoRA Fine-Tuning Landscape with Implications for Data Selection](https://arxiv.org/abs/2610.06542).
- J. Fang et al., [AlphaEdit](https://arxiv.org/abs/2410.02355).
- Z. Yang et al., [Breaking the Softmax Bottleneck](https://arxiv.org/abs/1711.03953).
- C. Eckart and G. Young, [The approximation of one matrix by another of lower rank](https://doi.org/10.1007/BF02288367).
- C. de Seguins Pazzis, [Large affine spaces of matrices with rank bounded below](https://arxiv.org/abs/1102.4027).
- M. Skorski, [Random Embeddings with Optimal Accuracy](https://arxiv.org/abs/2101.00029), Theorem 1.
- A. Elzenaar and S. Waldron, [Putatively optimal projective spherical designs with little apparent symmetry](https://arxiv.org/abs/2405.19353), for context on finite moment designs.
