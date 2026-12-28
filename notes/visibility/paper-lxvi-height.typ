#set page(paper:"a4", margin:(x:23mm,y:22mm),header:context [#set text(size:9pt,fill:rgb("#08655e")); ARITHMETIC TENSOR GEOMETRY    /    LXVI #h(1fr) REVIEW DRAFT    ·    #counter(page).display()])
#set text(font:"Georgia",size:11.7pt,fill:rgb("#142c39"))
#set par(leading:.62em,spacing:.84em)
#show heading: set text(fill:rgb("#08655e"))
#show link: set text(fill:rgb("#08655e"))
#let boxnote(body)=block(width:100%,fill:rgb("#eaf3ef"),inset:11pt,body)
= The discriminant price of cheap discovery
#text(size:13pt)[Prime budgets for families of real quadratic fields]

#boxnote[*Abstract.* In a known family of $n=2^k$ distinct real quadratic fields, pay $ln p$ to observe splitting at a prime unramified throughout the family. We minimize the largest field discriminant subject to a worst-case discovery budget. The binary price floor forces all $k$-bit signatures at the first $k$ primes. Even bounded additive slack forces the largest discriminant to grow at least as $n ln k$. We give a quantitative slack bound, a nested tower construction and exact minima through $k=14$. Sections 7–10 allow ramification as an answer. We prove a weighted bound and nested optimal families, then give a conditional capacity formula.]

== 1. Two resources in the binary model
Let $p_j$ be the $j$th prime and $P_k=product_(j=1)^k p_j$. Label each field by its positive fundamental discriminant $D>1$. At $p$ we observe its quadratic character, split $(+1)$ or inert $(-1)$. A prime dividing any candidate discriminant is unavailable even after eliminating candidates. Logarithms are natural unless otherwise indicated.

For a family $S$, write $H(S)=max_(D in S) D$. This measures the size of the largest arithmetic presentation. Its logarithm measures description length up to a change of base and rounding. Neither quantity counts construction time or the discriminant of the compositum. Let $A(S)$ be minimum worst-case path cost over exact deterministic adaptive trees and $F(S)$ the minimum fixed list cost. Repeated questions can be deleted.

#boxnote[*Theorem 1 (rigidity).* $F(S)>=A(S)>=ln P_k$. Equality at the second inequality holds exactly when all first $k$ primes are available and the fields give all binary words on them. Then both prices coincide.]

*Proof.* A binary identifying tree needs a path of at least $k$ questions. Its product is at least $P_k$. At equality no path can have more than $k$ queries. Since there are $2^k$ leaves after pruning impossible branches, every path must have length $k$. On each path the unique cheapest set of $k$ distinct primes is the first $k$. Equal signatures would follow the same path, so the signatures exhaust all words. Conversely query those primes in order. $square$

*Attainability.* Prescribe a prime radicand congruent to 1 or 5 modulo 8 according to the first sign and to any nonzero square or nonsquare modulo each odd test prime. CRT and Dirichlet give a positive prime discriminant with these signs. Repeat for every word. Linnik [4] gives a coarse upper bound $ln H=O(ln P_k)$ for this choice.
#pagebreak()
= 2. A lower bound with slack
Let $B>=0$ and suppose $A(S)<=ln P_k+B$. Call $r$ the number of globally unavailable primes among the first $m=floor(k/2)$. A long path must replace each such prime by a prime larger than $p_k$. The bound follows by comparing the cheapest $k$ available primes to the first $k$ primes.

$ B >= sum_(j<=m, p_j " unavailable") ln(p_(k+1)/p_j) >= r ln(p_(k+1)/p_m). $

Here and below take $k>=2$. Write $V(t)=product_(j=1)^t (1-1/p_j)$, with $V(0)=1$.

#boxnote[*Theorem 2 (price and height).* For $n=2^k$,
$ H(S) >= (n-2^m) V(r)/V(m). $
Consequently $H(S) >= c n ln k / ln(2+B)$ for an absolute $c>0$. If $B$ stays bounded then $H(S)>=(2 exp(gamma)-o(1)) n ln k$, where $gamma$ is Euler’s constant.]

*Proof.* Every candidate avoids divisibility by the available primes in the first $m$. Inclusion-exclusion through these primes counts at most $H$ times their product of factors $1-1/p$, plus $2^m$ from floors. Omitting $r$ factors increases the product most when the smallest primes are omitted. Hence $n<=H V(m)/V(r)+2^m$.

By the prime number theorem $p_(k+1)/p_m -> 2$, so $r=O(B)$. Mertens’ product theorem [3] gives $V(t) ∼ exp(-gamma)/ln p_t$ as $t$ grows. This proves the uniform estimate, using $V(t)$ comparable to $1/ln(2+t)$ also at small indices.

For bounded slack each omitted prime is at least $p_(k+1) exp(-B)$ and only boundedly many are omitted. Their product correction tends to one. Eventually 2 is available, so every discriminant is 1 modulo 4. In the inclusion-exclusion over available odd primes impose this progression as well. CRT yields a main term $H V(m)(1+o(1))/2$ with the same error bound. Rearranging proves the stated constant. $square$

*Comparison.* Without a budget, $n$ prime or composite positive fundamental discriminants fit below $O(n)$. Indeed among integers 1 modulo 4 through $X$, deleting multiples of odd squares removes at most $X/4 sum_(j>=3) j^(-2)+O(sqrt X)$ by CRT, with sum less than one. Thus $H<=C n$ forces additive slack at least a positive power of $k$ for each fixed $C$ and large $k$. This argument does not give a matching upper bound.
#pagebreak()
= 3. Which word is most expensive?
For each word $w$ let $d(w)$ be its least positive fundamental discriminant above 1 on the first $k$ primes. The smallest height at exact floor price is
$ H_k^* = max_w d(w). $
Indeed every word is compulsory and the least representatives are distinct. For the all-split word this is the least $p_k$-pseudosquare for $k>=2$ [1]. Removing a square factor preserves all signs and the class 1 modulo 8. Conversely an all-split positive fundamental discriminant is a nonsquare with the prescribed residues. Other columns lead to simultaneous sign problems as in [2].

#align(center)[#table(columns:5,inset:(x:9pt,y:5pt),stroke:none,fill:(x,y)=>if y==0 {rgb("#c9e7e2")} else if y==5 or y==7 {rgb("#f7e6cc")} else {rgb("#edf6f3")},
[$k$],[Unrestricted],[Unramified],[All split],[$H_k^*$],
[2],[13],[29],[73],[73],
[4],[56],[157],[1009],[1009],
[6],[209],[709],[8089],[8089],
[8],[849],[3137],[53881],[53881],
[10],[3356],[13289],[117049],[132001],
[12],[13484],[55553],[1083289],[1083289],
[14],[53909],[232069],[3818929],[4435729])]

The first two numeric columns give the $2^k$th discriminant, first without restrictions and then excluding ramification at the first $k$ primes. The third is a single word. The final column requires all words. At 10 and 14 the last word has its only inert prime at 19. In the remaining twelve levels through 14 the all-split word comes last. This is a finite observation.

#boxnote[*Reading the price at level 14.* The exact optimum multiplies maximum discriminant by about 82.3 compared with unrestricted choice. The extra maximum log base two is about 6.36 bits. It would be misleading to report an 82-fold computational slowdown.]

*Reproduction.* Run #raw("check_height.py") to enumerate positive fundamental discriminants by a squarefree sieve, evaluating odd signs by Euler’s criterion and the first sign modulo 8. Record the first occurrence of each word. The stopping rule is complete coverage at level 14, which also covers every prefix. The saved #raw("height.csv") includes intermediate levels. Run #raw("verify_height.py") to check the last word and all-split thresholds separately by direct residue sets and nonsquare enumeration. This second check does not recompute all columns.
#pagebreak()
= 4. One tower and the cost of keeping old fields
Require $S_k subset S_(k+1)$ with $2^k$ labels at level $k$. Query eligibility is recomputed for the entire current level. Put $B_k=A(S_k)-ln P_k$.

#boxnote[*Theorem 3.* Every such chain has $B_k/ln k -> infinity$. For every nondecreasing integer function $f(k)->infinity$ there is a chain with even $F(S_k)-ln P_k=O(f(k) ln k)$. The upper construction allows unrestricted height.]

*Lower bound.* Infinitely many primes must ramify in the union. A finite support permits only finitely many squarefree radicands. Any fixed $r$ ramified primes are eventually permanently unavailable, each costing at least $ln p_(k+1)-ln p$ in replacement once below $p_k$. Divide by $ln k$ and let $r$ grow.

*Construction.* Begin with prime radicand $q_0=5$. At step $i>=1$ take $t_i$ to be the least prime neither previously queried nor used as a radicand. Choose a fresh prime $q_i>t_i$, 1 modulo 4, split as a radicand at all earlier tests and inert at $t_i$, by the residue prescription of Section 1. Make its prime index $a_i$ so large that $f(floor(a_i/2))>=i$ and $a_i>=4i+4$. Future radicands avoid all earlier tests.

Take the fields with radicands $q_0 product_(i in I) q_i$ for all subsets $I$ of the first $k$ indices starting at one. These fields are nested as families, and their composita form a tower. Encoding inertia by one, the signature is a fixed translation of a triangular binary matrix with diagonal ones applied to the subset vector. It identifies all fields.

The first $k$ tests skip only radicand primes. The sparsity condition puts $t_k$ among the first $2k$ primes for large $k$, with at most $1+f(k)$ skipped there. Each replacement adds at most $ln p_(2k)$. This proves the upper bound. $square$

== The first three steps
Take $q_0=5$ and use 13, 17 and 73 as the next radicands. This illustrates triangularity without imposing the asymptotic spacing condition. With columns for those three choices, the reading on 2, 3 and 7 is
$ vec(1,1,1) + mat(1,0,0; 0,1,0; 1,1,1) vec(x_1,x_2,x_3) quad "over" quad FF_2. $
The first two answers recover the first two bits. The third then recovers the last. Prime 5 was lost at the outset, forcing product 42 in place of 30.

*Interpretation.* Even an arbitrarily slowly growing multiple of $ln k$ is enough as overhead when height is free. Exact reoptimization at each level can discard old fields. A nested library loses that freedom.
#pagebreak()
= 5. What the product formula can certify
For a nonzero rational $z$ with the usual normalizations,
$ ln abs(z)_infinity = sum_p v_p (z) ln p. $
For an integer difference $z=a-b!=0$, the finite terms are nonnegative. If $a,b$ agree modulo $p^(e_p)$ at finitely many primes, the product formula gives
$ sum_p e_p ln p <= ln abs(a-b). $
The Archimedean separation bounds the weight of their local agreements. For two positive discriminants at most $H$, the right side is strictly smaller than $ln H$.

#boxnote[*Exact residue threshold.* On the integers in $[-R,R]$ for integer $R>=0$, full residues of combined modulus $M=product p^(e_p)$ identify every element exactly when $M>2R$. Sufficiency follows from the difference bound. If $M<=2R$, take $-R$ and $-R+M$. Translation gives the Lean interval statement.]

== Why splitting is different
At five, discriminants 13 and 17 both give inertia, since 3 and 2 are nonsquares. Yet five does not divide their difference. An equal sign usually identifies a class of residues. The product formula applied to the difference cannot charge the full weight of that prime. In Theorem 2, the mechanism is exclusion of ramified candidates across the entire family. Allowing ramification as a third reply or relaxing eligibility along a branch changes the problem.

== From one pair to the whole family
A sign still restricts which residues can occur. For an odd available prime $p$, let $u_p$ of the $n$ fields split and let $w_p=n-u_p$ be inert. Each sign occupies at most $s_p=(p-1)/2$ residue classes. If $t=s a+b$ with $0<=b < s$, put
$ J(t,s)=s a(a-1)/2+b a. $
This counts pairs forced into common boxes when $t$ objects are balanced over $s$ boxes. Moving one object from a box to a box smaller by at least two reduces the collision count, proving minimality.
#pagebreak()
= 6. An adelic bound from observed signs
#boxnote[*Proposition 4.* For any finite set $T$ of odd available primes,
$ sum_(p in T) (J(u_p,s_p)+J(w_p,s_p)) ln p <= binom(n,2) ln H. $]

*Proof.* Apply the product formula to the nonzero integer
$ Delta = product_(i < j) (D_j-D_i). $
At each prime, every colliding residue pair contributes at least one to the valuation. Split and inert residues are disjoint, so the preceding counts add. At infinity every factor has magnitude at most $H$. All unused finite valuations are nonnegative. $square$

This is a direct use of Gallagher’s larger sieve argument [6]. Retaining the two occupancies makes the estimate computable from sign counts alone. At exact price the two groups each have size $n/2$, minimizing the bound at each prime. Thus the collision estimate alone gives little leverage on the price of perfect balance. The stronger exclusion argument of Section 2 uses the requirement that no field ramify there.

*Example.* At five with eight labels, four of each sign force at least four equal-residue pairs. Eight of one sign force twelve. A single sign match carries no such guarantee, but a crowd of matches can certify an Archimedean size constraint.

== Scope and precedents
The product formula, sign prescriptions, binary counting and sieve estimates are classical. The proposed contribution is the joint cost formulation, slack bound and nested-family comparison. Priority is open. The Lean module #raw("ATG.HeightPrice") proves binary saturation, strict product comparison and the residue threshold on an interval. The arithmetic theorems remain manuscript proofs.

#text(size:9.7pt)[
1. C. Pomerance and I. E. Shparlinski, #link("https://arxiv.org/abs/0712.1081")[On Pseudosquares and Pseudopowers].
2. B. Hanson, R. C. Vaughan and R. Zhang, #link("https://arxiv.org/abs/1605.05584")[The Least Number with Prescribed Legendre Symbols].
3. S. R. Garcia and E. S. Lee, #link("https://arxiv.org/abs/2007.10313")[Unconditional Explicit Mertens’ Theorems for Number Fields and Dedekind Zeta Residue Bounds].
4. T. Xylouris, #link("https://arxiv.org/abs/0906.2749")[On Linnik’s constant].
5. ATG, #link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-lxv-discovery.pdf")[What determines the price of discovery?], review draft LXV.
6. P. X. Gallagher, #link("https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/18/0/97714/a-larger-sieve")[A larger sieve], Acta Arithmetica 18 (1971).

Ben Krueger directed the inquiry and curates the project. OpenAI Codex developed arguments, text, Lean and checks. Independent review pending.]
#pagebreak()
= 7. Let ramification be an answer
Now every prime is available and gives exactly one symbol S, I or R (split, inert or ramified). Keep the same prices and positive fundamental discriminants. Write $P_0=1$. Remove repeated tests on each path. Let $C$ bound the log price of every path, $H$ bound the discriminants, and put
$ k=max {j : ln P_j <= C}, quad r=max {j : P_j <= H}. $

#boxnote[*Theorem 5 (transcript bounds).* Any adaptive identification of $n$ fields satisfies
$ n <= sum_(j=0)^min(k,r) binom(k,j) 2^(k-j). $
For every real $s>=0$ there is also a weighted bound
$ n H^(-s) <= sum_(D in S) D^(-s) <= product_(i=1)^k (2+p_i^(-s)). $]

*Counting proof.* A path has at most $k$ tests. The product of primes returning R divides its discriminant, so there are at most $r$ such answers. Transcripts are prefix-free because the previous answers determine the next question or the decision to stop. Pad every transcript to length $k$ with S. The displayed sum counts all possible padded strings by their R positions. Abstractly the bound is exact by taking all these strings. Arithmetic attainment at a specified height is a separate issue.

*Weighted proof.* Start with mass one. At a query $p$, divide incoming mass among S, I, R in proportions $1,1,p^(-s)$. Unused branches may lose mass. At a leaf the numerator is the product of $p^(-s)$ over ramified replies, at least $D^(-s)$. Its denominator is at most the displayed product since the factors decrease with prime size. Sum over leaves. $square$

*Beyond quadratic fields.* The proof needs a finite deterministic test tree, a price bound, and a multiplicative charge on replies whose path product is bounded by a label budget. Normalize the inverse $s$th powers of those charges at each node. The same inequality holds with the largest path product of these normalizers on the right. This is a weighted prefix-code argument. Without a justified charge bound there is no general conservation claim.

*Example.* Three questions can distinguish 27 unrestricted words. With at most one R per path the limit is $8+12=20$. The Lean development proves the equivalent recurrence and constructs abstract extremizers.
#pagebreak()
= 8. Cheapest discovery now forces a primorial
For $3^k$ fields the price floor is $ln P_k$. The full-tree proof of Theorem 1 works with three branches. Equality requires every ternary word on the first $k$ primes and suffices by a fixed list. Let $T_k$ be the least possible maximum discriminant at this price.

#boxnote[*Theorem 6.* For $k>=1$, with absolute implied constant,
$ P_k p_(k+1)/2 <= T_k <= O(P_k p_k^2). $
Thus $ln T_k=ln P_k + O(ln p_k)$. The minima at every level can be attained by a single nested sequence of families.]

*Lower bound.* Put $Q=P_k/2$. Consider the two words ramified at every odd test and unramified at two. Their odd discriminants are $Q t$, with $t$ coprime to $P_k$ by squarefreeness. At most one has $t=1$. The other needs $t>=p_(k+1)$. Requiring all primes ramified would give a weaker lower bound.

*Upper bound.* Let $a$ multiply the odd primes marked R and $b=Q/a$. Seek an odd squarefree radicand $a t$. At two prescribe $a t$ modulo eight to be 1, 5 or 3 for S, I or R respectively. At each prime dividing $b$ prescribe a nonzero residue for $t$ giving the desired sign after multiplication by $a$. CRT fixes a progression $t=t_0+8b j$ with $1<=t_0<=8b$.

We must avoid factors of $a$ in $t$. For each such prime one residue of $j$ is forbidden. CRT translates these to avoiding a single shift modulo every prime dividing $a$. A block of $O(p_k^2)$ consecutive indices suffices by the Jacobsthal bound for the full primorial [7,8], which also suffices for its divisors. Removing square factors from $t$ preserves the class modulo eight and every required sign, and leaves $a$ intact. The discriminant is at most $4a t=O(P_k p_k^2)$.

Only the all-split word risks radicand one. For it choose a nonsquare among $1+8Q j$ for $j=1,2,3$. Otherwise these together with 1 would be four distinct squares in arithmetic progression [9]. Strip square factors as before.

*Slack.* For $3^k$ candidates, even a price strictly below $ln P_(k+1)$ forces $H>=P_k$. Every path still has length at most $k$, so saturation forces an all-R path of length $k$. Its distinct primes divide the corresponding discriminant. They need not be the first $k$ primes.

*Persistence.* Select the least discriminant for each word. Its next symbol extends the word, and no smaller representative of that extension can exist. The families are nested, and so are their composita. The binary obstruction in Section 4 has disappeared.
#pagebreak()
= 9. How much of the third answer can we use?
Section 7 bounds the number of labels even if the observer chooses later primes adaptively. There is a conditional matching result at exponential scale. Write $N(k,H)$ for the largest identifiable family with price at most $ln P_k$ and discriminants at most $H$.

#boxnote[*Theorem 7 (conditional on GRH for Dirichlet L-functions).* Fix $0<alpha<=1$ and let $H=P_k^alpha$. With $x=min(alpha,1/3)$,
$ lim_(k->infinity) (ln N(k,H))/k = -x ln x-(1-x)ln(1-x)+(1-x)ln 2. $
The upper bound is unconditional. Fixed tests attain the conditional rate.]

*Upper bound.* The prime number theorem gives $ln P_k ∼ k ln k$, so $r/k -> alpha$ in Section 7. Stirling’s formula gives the displayed exponent for terms at proportion $x$ of R replies. This function increases up to $1/3$ and decreases thereafter, by differentiation. Taking the largest admissible term changes the log sum by at most $ln(k+1)$.

*Lower bound under GRH.* Fix $0<beta<alpha$. Realize each word with at most $floor(beta k)$ ramified positions as in Section 8, replacing $t$ by a prime $q$ coprime to $8Q$. Prescribe its exact odd class modulo eight and its quadratic signs at unramified odd tests. Leave the remaining odd unit coordinates free. By CRT this is one coset in the unit group modulo $8Q$ of index at most $4 dot 2^(k-1)$. The least-prime-in-a-coset bound of Lamzouri, Li and Soundararajan [10, Theorem 1.4] gives $ln q=O(k)$ uniformly for large $k$.

The distinct prime factor $q$ ensures a nontrivial squarefree radicand. Since $a<=p_k^(beta k)$, the resulting discriminant satisfies
$ ln D <= ln 4+beta k ln p_k + O(k) <= alpha ln P_k $
eventually. One field per such word and the first $k$ primes give the same sum with cutoff $floor(beta k)$. Let $beta$ increase to $alpha$. $square$

*Two thresholds.* A third of the primorial log height already permits the full exponential rate $ln 3$ conditionally. Exact coverage of every word requires more than the primorial itself unconditionally. Equal exponential rates can conceal missing exceptional words. The endpoint $alpha=0$ is excluded.
#pagebreak()
= 10. Computation and evidence
Each positive squarefree radicand has the form $a t$ or $2a t$, where $a$ specifies the odd R positions and $t$ is positive, odd and coprime to $Q$. For each support scan these multipliers in increasing order, ignoring square radicands. A nonsquare with a repeated factor in $t$ cannot improve a minimum since removing that square gives the same signature earlier. Convert $d$ to $D=d$ for $d equiv 1 mod 4$ and $4d$ otherwise. Once all words for a support occur and the next $a t$ exceeds the largest recorded minimum, the support is complete.

#align(center)[#table(columns:5,inset:(x:7pt,y:5pt),stroke:none,fill:(x,y)=>if y==0 {rgb("#c9e7e2")} else {rgb("#edf6f3")},
[$k$],[Fields],[$P_k$],[$T_k$],[Last word],
[2],[9],[6],[73],[SS],
[4],[81],[210],[1365],[IRRR],
[6],[729],[30030],[380380],[RSRRRR],
[8],[6561],[9699690],[140645505],[SRRRRRRR],
[10],[59049],[6469693230],[139098404445],[IRRRRRRRRR])]

At ten tests the odd ramification product is 3234846615. Multiplication by 43 gives the final discriminant. The all-ramified minimum is only 12939386460. Compare columns within this model. The binary table uses different family sizes. For a matched comparison take just the two discriminants 5 and 8. At two their replies are I and R. This cheapest pair costs no extra height once R is allowed, unlike the binary minimum of 17.

*Checks.* Run #raw("check_ternary.py") for #raw("ternary.csv"). The companion #raw("verify_ternary.py") regenerates the witnesses, checks fundamental discriminants and residues separately, and searches smaller multiples of the required ramification product for the final word. #raw("ATG.Ramification") checks the abstract capacity recursion, its attainment, both endpoints and a rational path-mass bound. The real-weight specialization and arithmetic proofs remain on paper. The proposed synthesis concerns the height bounds, nested minima and rate comparison. Priority is open.

== Further references
#text(size:9.6pt)[
7. H. Iwaniec, #link("https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/19/1/97719/on-the-error-term-in-the-linear-sieve")[On the error term in the linear sieve].
8. W. Banks, K. Ford and T. Tao, #link("https://arxiv.org/abs/1908.08613")[Large prime gaps and probabilistic models], discussion of Jacobsthal’s function.
9. A. van der Poorten, #link("https://arxiv.org/abs/0712.3850")[Fermat’s Four Squares Theorem].
10. Y. Lamzouri, X. Li and K. Soundararajan, #link("https://arxiv.org/abs/1309.3595")[Conditional bounds for the least quadratic non-residue and related problems].]
