# Three ways arithmetic tensor geometry enters number theory

[Applied ATG](README.md) · [Three-site laboratory](triangle.md) · [Source and verification register](#source-and-verification-register)

These are guided readings of external theorems. Each lesson isolates a calculation the reader can prove, then identifies the additional mathematical work needed in the manuscript. The examples are not independent proofs of the headline results.

## 1. Riemann hypothesis · How often can a prime count?

**External theorem.** The [Dedekind zeta manuscript](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L104-L112) states that every zero in the open critical strip has real part one half for every number field. Taking the rational field gives ordinary RH.

**First obstruction.** Conjugation and reflection alone allow a quartet of zeros off the line. [Volume I, Chapter 43](../../chapters/43-zeros.md) gives the polynomial. The proof needs a quantitative inequality.

**Lemma.** For a nonzero integer $D$ and any finite set of primes $S$,

$$
\sum_{p\in S}v_p(D)\log p\le \log |D|.
$$

Indeed the product of the indicated prime powers divides $D$. Equality holds when no other prime divides $D$. For $D=\prod_{i<j}(x_j-x_i)$ with distinct integers, each congruent pair modulo $p^a$ contributes one unit to the count at level $a$. Summing over levels gives exactly $v_p(D)$.

**Example.** For inputs 0, 2, 4, 6 the six differences give $D=768=2^8\cdot3$. Modulo two all six pairs coincide. Modulo four two pairs still coincide. No pair survives modulo eight. These eight charges and the one at three exhaust the budget. Squaring the determinant doubles both the local charges and the global budget.

**How the paper goes further.** In the [sketch over the rationals](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L319-L345), a hypothetical zero off the line gives a persistent excess in a weighted prime sum over a union of intervals. The weight is $(\log p)/p$. The excess may shrink. A single determinant bound lacks the required precision. The task is to amplify the contribution of the selected primes while keeping a second source of rank visible.

The [tensor step](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L450-L517) places indices in a plane. Their positions select contributions that count one prime with high multiplicity while retaining information in another digit. In the sketch, $A$ additional digits force a gain of at least $c_0 A$ per integer in a geometric analogue of log rank. The prime excess would force that gain toward zero. Both bounds concern the same normalized quantity. Establishing the prime excess, constructing the tensor and controlling auxiliary residues do the work that the elementary lemma leaves open.

**Test the argument.** Where would a loss proportional to $A$ matter? Without comparing its coefficient to $c_0$, a linear error could erase the contradiction.

## 2. The abc inequality · Who knows which position changed?

**External theorem.** The [abc manuscript](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L116-L165) treats the classical inequality and stronger variants. In its classical form, for each $\varepsilon>0$ there is a constant $K_\varepsilon$ such that coprime positive integers $a+b=c$ satisfy

$$
c\le K_\varepsilon\,\mathrm{rad}(abc)^{1+\varepsilon}.
$$

Here the radical multiplies the distinct prime divisors once. For $1+8=9$ the radical is 6. This illustrates the loss of multiplicity. One example says nothing about the existence of a uniform constant.

**Lemma.** Let $U,C$ be independent vectors. Let $X_k$ be the product of $m$ factors with $C$ in slot $k$ and $U$ elsewhere. The tensor $\sum_k e_k\otimes X_k$ has matrix rank $m$ across the label versus product cut.

**Proof.** Choose functionals $u,c$ dual to $U,C$ on their span. Test slot $j$ with $c$ and every other slot with $u$. The answer on $X_k$ is one if $j=k$ and zero otherwise. The resulting matrix is the identity. Its rank gives the lower bound and the displayed sum gives the upper bound.

**Example.** At three slots the candidates are CUU, UCU and UUC. The three tests recover the three coordinate vectors. With binary logarithms the log rank is $\log_2 3$. If the position is announced for free to both parties, they can choose the appropriate local operation in advance. That changes the resource being priced.

**How the paper goes further.** In the [distinguished-position construction](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L589-L650), failure of the classical bound supplies exceptional triples at widely separated heights. A transport construction records the summand choice at one point. A simultaneous estimate over the possible positions bounds the cost above the baseline by a constant independent of $m$. Bounding the positions separately can spend the entire logarithmic gain.

The [residue-field decoder](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L653-L672) turns a matching test into a shared index. The geometric gain after paying for the test and the copy is at least a positive multiple of $\log m$ up to controlled losses. The contradiction is between bounded overhead and growing overhead. Our lemma supplies an exact matching table. It does not supply the arithmetic transports, the separation of heights, the geometric placement or the estimates for decoder errors.

**Test the argument.** If the upper error were $C\log m$, what inequality between constants would be needed? Compare this with the linear error in the RH exercise.

## 3. Birch and Swinnerton-Dyer · Recovering independent directions

**External theorem over the rationals.** For an elliptic curve $E/\mathbb Q$ the [rank manuscript](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/build/main.tex#L265-L295) gives equality of the rank of the rational points modulo torsion and the order of vanishing at one of its L-function. Write $c_j$ for its Taylor coefficients there.

| Input | Required conclusion |
|---|---|
| $m$ independent rational points modulo torsion | All $c_j$ for $0\le j<m$ vanish |
| All $c_j$ for $0\le j<m$ vanish | There are $m$ independent rational points modulo torsion |

For example, if $c_0=c_1=0$ and $c_2\ne0$, the second direction gives two points and the first rules out three independent ones. This logical calculation assumes both directions. The rank calculation alone leaves the leading coefficient undetermined. The [25 December follow-up](synthetic-arithmetic-cohomology.md) treats the separate leading coefficient formula over number fields and the new comparison machinery.

**Why a mean can mislead.** Choose a sign vector uniformly from $(1,1)$ and $(1,-1)$. Each outer product has rank one. Their mean is the identity of rank two. A full-rank average cannot certify even one full-rank realization.

**Lemma.** Let a random positive semidefinite matrix have rank at most $k$, with its largest $k$ eigenvalues listed including zeros. If $a>0$ and

$$
\mathbb E\sum_{i=1}^{k}(\lambda_i-a)^2<a^2,
$$

then rank $k$ occurs with positive probability. Otherwise at least one eigenvalue would vanish almost surely, contributing $a^2$ by itself.

**How the paper goes further.** The [points-from-vanishing sketch](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/build/main.tex#L993-L1042) couples variations on the same tensor spaces to obtain inner products. For positive requested rank $r$, its normalized Gram calculation has $k=4r$ and $a=1/4$. A missing direction costs at least $1/16$, while the expected sum is bounded by a constant times $1/n$. The resulting real directions still require compatibility and geometric reconstruction before they give rational points.

The [dependency paragraph](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/build/main.tex#L1166-L1176) traces ATG to the restriction families in companion work, citing Theorem 5.8 of *Arithmetic tensor geometry* and Theorem 1.3 of *Simultaneous adelic comparison and arithmetic tensor geometry*. The Gram lemma is elementary. The ATG input lies upstream of it. The authors also distinguish using those constructions from assuming finiteness of the Tate–Shafarevich group.

### A separate theorem in positive characteristic

The [Tate manuscript](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Tate-conjecture-for-divisors-in-positive-characteristic-December-19-2026/build/main.tex#L237-L283) states a full leading coefficient formula and finiteness for abelian varieties over global function fields. Its [register argument](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Tate-conjecture-for-divisors-in-positive-characteristic-December-19-2026/build/main.tex#L498-L535) illustrates amplification. For nonempty square matrices define rank fraction as rank divided by dimension. This fraction multiplies under tensor products because rank and dimension both multiply. With one perfect candidate and four wrong candidates of fraction $1/2$, five copies leave the perfect one at 1 and reduce the sum of the others to $4/32=1/8$. With correct fraction at least $1-\eta$, the retained fraction after $s$ copies is at least $1-s\eta$ by Bernoulli's inequality. Amplification needs control of both sides.

The communication model, the construction from a hypothetical geometric obstruction and the lower bound are additional ingredients. Do not substitute this calculation for either rational rank implication.

## Source and verification register

The source links pin OpenAI's [release revision](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/README.md). The relevant author scope documents are [384 for RH](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/docs/384.md), [383 for abc](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/docs/383.md) and [386 for BSD and Tate](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/docs/386.md).

Andrew Sutherland reports passing checks for the formal challenges in [RH](https://math.mit.edu/~drew/erh/), [abc](https://math.mit.edu/~drew/abc/) and [BSD](https://math.mit.edu/~drew/openai-bsd/). The check reports identify the revisions tested. They concern specific formal statements. This reading guide does not claim to have rerun those builds, checked every identification between a challenge and a manuscript, or verified the full ATG machinery independently.
