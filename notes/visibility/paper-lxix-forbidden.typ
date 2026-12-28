#set page(paper:"a4", margin:(x:23mm,y:22mm),header:context [#set text(size:9pt,fill:rgb("#08655e")); ARITHMETIC TENSOR GEOMETRY    /    LXIX #h(1fr) REVIEW DRAFT    ·    #counter(page).display()])
#set text(font:"Georgia",size:11.7pt,fill:rgb("#142c39"))
#set par(leading:.62em,spacing:.84em)
#show heading: set text(fill:rgb("#08655e"))
#show link: set text(fill:rgb("#08655e"))
#let boxnote(body)=block(width:100%,fill:rgb("#eaf3ef"),inset:11pt,body)
= What forbidden observations determine
#text(size:13pt)[Quadratic residue matrices, the cost of recovery and triple symbols]

#boxnote[*Abstract.* For a restricted family of quadratic observations we determine exactly which symmetric residue matrices have identical forbidden records. We count the ambiguity for linear auxiliary information and price its removal. Even when the entire matrix is recovered, every assignment of Rédei signs on distinct triples can coexist with the same zero matrix. This separates the information in a complete list of forbidden splitting records from that in a higher cohomological operation.]

== 1. What does the observer know?
Give the observer $n$ labelled places and the complete list of impossible words in a specified finite alphabet. Taking the complement recovers the attainable words. Our inverse problem asks which underlying parameters give that same list. We compare hidden presentations with the same labels. Supplying the actual prime values would permit direct arithmetic computation.

Take distinct primes $p_i equiv 1 mod 8$. Put $M_(i j)=1$ if $p_j$ is a nonsquare modulo $p_i$ for distinct indices, and zero otherwise. Reciprocity makes $M$ symmetric with zero diagonal. Every such binary matrix occurs. Choose primes successively by CRT and Dirichlet, prescribing signs against earlier primes [1].

For each subset of primes take its product times an allowed positive odd squarefree auxiliary factor coprime to the probes. Include the split algebra for radicand one. Write $x$ for the indicator of the subset and $T$ for the nonempty set of sign vectors of auxiliary factors. Then
$ y=M x+t, quad t in T, quad x in FF_2^n. $
Here $y$ records the unit nonsquare bit after removing the local valuation. Ordinary reports give R when $x_i=1$, otherwise S or I according as $y_i=0$ or 1. All offsets are available for every support. Any desired offset can be supplied by an auxiliary prime using CRT. A linear $T$ can be realized by products of primes for a basis.

*Preview.* With only the trivial offset, placing a single R at $j$ exposes column $j$ except its known diagonal. For a zero matrix every ordinary word consists only of S and R, and all such words occur. Sections 5–6 ask how much arithmetic this simple language can hide.
#pagebreak()
= 2. Reconstructing the visible matrix
Write $pi_U$ for restriction to coordinates in $U$. The fiber of records whose R positions are exactly $J$ is
$ pi_(J^c) (T + sum_(j in J) M_j), $
where $M_j$ denotes a column. The empty support recovers $T$ as a set. In particular no information on the multiplicities of the auxiliary witnesses is assumed.

#boxnote[*Theorem 1 (singleton test).* Two models give identical forbidden words exactly when they have the same empty and singleton support fibers. Equivalently $T$ agrees and, for every $j$, the difference of columns off $j$ stabilizes the projection of $T$ off $j$ by translation.]

*Proof.* Necessity follows by restriction. For each $j in J$ the singleton translation identity projects further to $J^c$. Translations preserving a set are closed under composition. Adding these identities proves equality for $J$. This works even for nonlinear $T$. Each fiber is a set of answers, potentially large. The theorem does not count a fiber as a single yes-or-no question.

== Exact ambiguity for linear offsets
Let $T$ have dimension $t$, let $e$ be the number of coordinate unit vectors in $T$, and let $G$ be an $n$ by $t$ full column rank generator. Write $"off"$ for setting the diagonal to zero.

#boxnote[*Theorem 2.* The undetectable differences are precisely
$ "off"(G A G^T), quad A=A^T in FF_2^(t times t). $
Each observed language has $2^h$ compatible labelled residue matrices, where $h=t(t+1)/2-e$.]

*Proof.* By Theorem 1, each column of a difference can be corrected at its own diagonal entry to belong to $T$. Thus the corrected matrix $B$ is symmetric and has image in $T$. Choose a left inverse $L$ of $G$. Then $G L B=B$ and, by symmetry, $B L^T G^T=B$. Hence $B=G A G^T$ with $A=L B L^T$ unique. Conversely each such matrix satisfies the column test after removing the diagonal. The kernel consists of diagonal matrices with image in $T$, of dimension $e$. This proves the formula.

For the even-weight space of dimension $n-1$ with $n>=2$, every edge is hidden. Even all forbidden records then reveal no entry of $M$ beyond symmetry and the diagonal.
#pagebreak()
= 3. How much extra information suffices?
A pair probe reports whether the quaternion class $(p_i,p_j)$ vanishes in the 2-torsion Brauer group of the rationals. This is the ∪ of the two Kummer classes. The only possibly nontrivial local symbols are at the two endpoints, where they are both given by the edge sign. At two the primes are squares and at infinity both are positive. By the local-global theorem for quaternion algebras this measures precisely one entry of $M$.

*Separate charges.* After the forbidden language is known, exactly $h$ pair probes suffice in the worst case. A basis of edge functionals on the difference space separates it. Fewer binary answers cannot distinguish $2^h$ possibilities. With positive per-edge prices a minimum weight basis is optimal even for adaptive protocols. Along every successful path the queried functionals must span, or a nonzero undetectable difference follows that path. Greedy basis selection is the standard matroid algorithm.

== Pay for a place once
Suppose buying a set $S$ gives every edge within $S$. Prices are externally assigned weights on labels. If $h=0$ buy nothing.

#boxnote[*Theorem 3.* When $h>0$, $S$ suffices exactly when every nonzero word of $T$ has at least two ones in $S$, except that a word of total weight one must have its one in $S$.]

*Proof.* A word $v$ of weight at least two meeting $S$ in at most one coordinate hides the nonzero difference $"off"(v v^T)$. If a unit vector $v$ is missed, choose an independent $w in T$ and use $v w^T+w v^T$. Such a $w$ exists because otherwise $h=0$.

Conversely the condition makes restriction injective on $T$. Hence $G_S$ still has full column rank. If $G_S A G_S^T$ is diagonal, each of its nonzero columns is a unit vector in the restricted code. Its unique lift is the same unit vector in the full code by the condition. The corresponding full diagonal matrix supported on those units therefore has the same restriction. Injectivity of the symmetric parametrization with $G_S$ forces equality on the full set. Its off-diagonal part vanishes. $square$

The price with shared places is thus an exact weighted covering problem. The answer can differ from pricing pairs independently.
#pagebreak()
= 4. Six natural primes
Use the first six primes congruent to 1 modulo 8 and price a label by the natural log of its prime. This is a retrospective design calculation on a known instance. In a hidden-instance game the observer receives opaque labels and the matrix of costs cannot itself encode the missing edges. The formulas of Section 3 concern a fixed tariff across candidate matrices.

$ (17,41,73,89,97,113). $

Successively allow all squarefree products of the auxiliary primes congruent to 5 modulo 8 in the list below. The sign vectors generate $T$. We report the minimum product of purchased labels so its logarithm is the shared-place price.

#align(center)[#table(columns:4,inset:(x:10pt,y:5pt),stroke:none,fill:(x,y)=>if y==0 {rgb("#c9e7e2")} else {rgb("#edf6f3")},
[Last added],[$t$],[Hidden bits],[Minimum product],
[5],[1],[1],[1,241],
[13],[2],[3],[50,881],
[29],[3],[6],[49,635,891,049],
[37],[4],[10],[49,635,891,049],
[53],[4],[10],[49,635,891,049],
[61],[5],[15],[49,635,891,049],
[149],[6],[15],[49,635,891,049])]

At the first stage the offset from 5 has support on four places. The two least expensive in its support are 17 and 73. At the third stage only six of fifteen bits are hidden, yet all six places must be purchased. At the sixth stage every matrix is compatible. Enlarging $T$ once more cannot hide additional edges.

*Enumeration.* The accompanying script tests every binary subspace through length five against every symmetric zero-diagonal matrix as a difference from zero. At length five this is 374 spaces times 1024 matrices. It checks Theorem 3 against direct restriction of the difference space for all vertex masks. Through length four it also compares the complete projected languages directly.

== A fixed auxiliary list and growing initial segments
Fix $m>=1$ distinct odd auxiliary primes outside the progression 1 modulo 8. Include all their products. As the initial segment grows, each of the $2^m$ possible rows of $G$ occurs infinitely often by reciprocity, CRT and Dirichlet. Eventually $t=m$, $e=0$ and $h=m(m+1)/2$. The minimum number of purchased places is then exactly $m+1$. Indeed Theorem 3 requires an injective restriction with no weight-one word, impossible in length $m$. The $m$ basis rows and the all-ones row give an even-weight code of length $m+1$, using two distinct occurrences if $m=1$.

The minimum product also stabilizes. Once such a design of product $B$ exists, no better one can use a prime above $B$, and the row criterion stops changing. This does not address growing auxiliary budgets.
#pagebreak()
= 5. What pair data cannot recover
Suppose all the pairwise Legendre symbols are positive, so $M=0$. For distinct indices there is a further sign, the Rédei symbol $[p_i,p_j,p_l]$. Use the classical minimally ramified dihedral extension $F_(i j)$ for the first pair [2]. Its group has order eight, with center of order two and fixed field of the center $QQ(sqrt(p_i),sqrt(p_j))$. At the third prime Frobenius is central. Its identity or nonidentity gives the two signs. For the present congruences the sign is independent of the permitted twist. We use one ordering per unordered triple.

#boxnote[*Theorem 4 (invisible triple data).* For every assignment of signs to the $binom(n,3)$ distinct unordered triples, some increasing sequence of primes congruent to 1 modulo 8 realizes it with $M=0$. Consequently a single forbidden language with $T={0}$ leaves $binom(n,3)$ freely prescribable binary choices of this kind.]

*Proof.* Suppose $m$ primes have been chosen. Form the compositum of the pair fields and
$ E=QQ(zeta_8,sqrt(p_1),...,sqrt(p_m)). $
For each index take an automorphism $g_i$ of the compositum lifting the independent sign flip of $sqrt(p_i)$ in $E$, fixing the other roots and $zeta_8$. Such flips exist by square-class independence and lift by Galois restriction.

The commutator of $g_i$ and $g_j$ fixes $E$. On the field for that pair the two images are independent modulo the center, so their commutator is the nonidentity central element. On every other pair field at least one image is central. Its commutator there is trivial. Thus products of the commutators prescribe arbitrary central restrictions, and are central globally since restrictions to the generating fields are jointly faithful.

Chebotarev supplies a larger unramified prime with this Frobenius. It splits in $E$, so preserves the congruences and positive pairwise signs. Its new triple signs are exactly the choices made above. Starting with the empty set proves the assertion. No bound on the primes is claimed. $square$

*An arithmetic lower bound.* Since the primes are increasing, unique factorization recovers the list from its product. Thus some table needs a product at least $2^binom(n,3)$. More sharply for a fixed prefix of length $m$, every assignment to its $binom(m,2)$ new triples is possible, but each next prime supplies only one assignment. Some extension therefore requires a next prime at least $2^binom(m,2)$. These are worst-case counting bounds. No uniform upper estimate follows from our argument.
#pagebreak()
= 6. Higher operations and a test case
There is a direct cohomological reading. Allow ramification at the selected primes, two and infinity. Use the corresponding Galois group and trivial binary coefficients. The dihedral group is the upper unitriangular three-by-three binary group. Its first superdiagonal entries give the pair of quadratic characters $chi_i,chi_j$ and the corner cochain $b_(i j)$ satisfies
$ delta b_(i j)=chi_i ∪ chi_j. $
Indeed the group multiplication adds the cross term. In the classical pair field the cyclic subgroup of order four fixes the product quadratic subfield, which permits this ordered choice of entries.

For three distinct indices the defining cochains give the triple Massey representative
$ chi_i ∪ b_(j l)+ b_(i j) ∪ chi_l. $
Its differential is zero by cancellation. At $p_l$ the first two characters vanish locally. The corner $b_(i j)$ there is unramified with the prescribed Frobenius bit. Pairing it with the ramified $chi_l$ gives exactly that bit under the local invariant. Changing the defining cochains adds a ∪ with a global character. Every allowed quadratic character restricts at $p_l$ to zero or $chi_l$, since the other primes, $-1$ and 2 are squares there. The self-cup vanishes as $-1$ is a square. Thus this local reading survives the indeterminacy.

This is an operation of arity three taking values in degree two. It is not an assertion about degree-three cohomology or unrestricted absolute Galois Massey products. Compare Gärtner [3, Theorem 4.7] with its own real-place hypotheses, and Kim–Morishita [4].

== Two identical pair matrices
Take 17 and 89. The element $a=-19+4 sqrt(17)$ has norm 89 and is 1 modulo 4. Adjoining $sqrt(a)$ to the biquadratic field gives the dihedral lift. Its conjugate has product 89 with $a$, and the two conjugate prime ideals over 89 show independence of their square classes over the first quadratic field. The lift adds no finite ramification over the biquadratic field. Away from two its valuations there are even, and at two the congruence gives an integral quadratic generator with unit discriminant.

At 257 the roots of 17 are 70 and 187. Both values of $a$ are squares. At 409 the roots are 81 and 328. Both values are nonsquares. Thus the same zero pair matrix and identical ordinary forbidden words accompany opposite triple signs.
#pagebreak()
= 7. What is determined?
For supported quadratic classes with only the trivial offset the language determines every edge. With linear offsets, the hidden dimension $h$ is the exact worst-case number of additional binary edge tests. It is possible to recover every edge and still know none of the distinct-index Rédei signs from the language. Even adaptive binary higher probes require at least $binom(n,3)$ bits in the worst case to recover this table on the zero-matrix family. Reading the signs separately attains that bound if each is a unit-cost query.

#boxnote[*Two different questions.* The number of missing local records in LXVIII measures failure of global realization within a model. The number of indistinguishable matrices here measures failure to identify the model itself. As auxiliary information grows, the first loss can decrease while the second increases.]

*Next problems.* Price the primes needed to prescribe the higher array. Compare natural initial segments with the unrestricted Chebotarev construction. For higher operations account for the lower defining systems and their indeterminacies before assigning a bit count.

== Evidence and precedents
The script #raw("check_forbidden.py") supplies the finite checks, cost table and residue calculations. Lean module #raw("ATG.Forbidden") verifies both directions of singleton reconstruction for the same arbitrary offset set over an additive commutative group. The dimension, pricing and arithmetic proofs remain on paper.

Quadratic residue matrix realization, dihedral symbols and connections to higher operations are established. The proposed synthesis is the inverse problem, its price under lost coordinates and the comparison with the size of the higher fiber. We make no priority claim for the simultaneous prescription argument.

#text(size:9.8pt)[
1. D. Dummit, E. Dummit and H. Kisilevsky, #link("https://arxiv.org/abs/1512.06480")[Characterizations of quadratic, cubic, and quartic residue matrices].
2. P. Stevenhagen, #link("https://arxiv.org/abs/1806.06250")[Rédei reciprocity, governing fields, and negative Pell].
3. J. Gärtner, #link("https://arxiv.org/abs/1303.2608")[Rédei symbols and arithmetical mild pro-2-groups].
4. D. Kim and M. Morishita, #link("https://arxiv.org/abs/2407.02063")[Triple symbols in arithmetic].
5. ATG, #link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-lxviii-gap.pdf")[The cost of global compatibility], review draft.

Ben Krueger directed the inquiry and curates the project. OpenAI Codex developed the arguments, text, Lean and checks. Independent review pending.]
