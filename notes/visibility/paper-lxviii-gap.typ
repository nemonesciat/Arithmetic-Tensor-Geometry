#set page(paper:"a4", margin:(x:23mm,y:22mm),header:context [#set text(size:9pt,fill:rgb("#08655e")); ARITHMETIC TENSOR GEOMETRY    /    LXVIII #h(1fr) REVIEW DRAFT    ·    #counter(page).display()])
#set text(font:"Georgia",size:11.7pt,fill:rgb("#142c39"))
#set par(leading:.62em,spacing:.84em)
#show heading: set text(fill:rgb("#08655e"))
#show link: set text(fill:rgb("#08655e"))
#let boxnote(body)=block(width:100%,fill:rgb("#eaf3ef"),inset:11pt,body)
= The cost of global compatibility
#text(size:13pt)[Cohomological obstructions and observable Galois capacity]

#boxnote[*Abstract.* For a finite linear localization problem the loss of log cardinality is the log size of its cokernel. We compute a positive loss for square classes with restricted ramification, derive the exact count after forgetting the ramified unit, and derive two sharp rates on a single nested sequence of prime probes. We compare odd cyclic characters, central twists and coupled systems.]

== 1. Count answers before taking limits
Use base-two logs. At level $k$ fix a list of places. Compare all locally permitted records with the records extending to one allowed global class. Capacity means log cardinality per place in the limit. Unlike LXVII [5], we fix the probes and constrain ramification outside them. We do not optimize over query trees or charge for finding the primes.

Let $V$ be a finite-dimensional space of allowed global cohomology classes over $FF_q$, $L$ the product of local spaces, and $f:V -> L$ linear localization. A linear observer $pi$ sees the following loss in bits.

#boxnote[*Proposition 1.* Put $O=L/f(V)$. Then
$ log_2 (abs(pi L)/abs(pi f(V))) =
log_2 abs(L/(f(V)+ker pi)) . $
For full observation the gap per place is $dim O dot log_2(q)/k$.]

Indeed, mapping $L$ onto the observed quotient has kernel $f(V)+ker pi$. Thus only the obstruction surviving the observer contributes. A fixed nonzero obstruction group can rule out global realizations at every level and still have zero rate. The kernel of localization instead counts ambiguity among global witnesses.

*Which cohomology?* The cokernel is degree one of the two-term complex with $V$ in degree zero. When $V$ and the factors of $L$ themselves come from Galois cohomology this is a localization obstruction. Identifying it with another arithmetic group requires a separate exact sequence. In particular it is not automatically a Tate–Shafarevich group. Compare Poitou–Tate duality [1].

#pagebreak()
= 2. A missing bit at every prime
Take distinct $p_i equiv 1 mod 8$, $1<=i<=k$. In $H^1(QQ,mu_2)=QQ^times \/ (QQ^times)^2$ allow the positive square classes
$ d=product_i p_i^(x_i), quad x in FF_2^k. $
This is the positive part of the square classes unramified outside these places and split at two. Include the trivial class, interpreted as the split quadratic algebra. Omitting it changes the counts by at most one.

A local square class at $p_i$ has two bits. Write $x_i$ for valuation parity and $y_i$ for the Legendre bit of the unit after stripping the valuation. Let $M$ have zero diagonal and entry $M_(i j)$ the nonsquare bit of $p_j$ modulo $p_i$ off the diagonal.

#boxnote[*Theorem 2.* The localization image is the graph $(x,M x)$. The obstruction is $y-M x$. Exactly $2^k$ of $4^k$ local records lift, for a loss of one bit per place.]

*Proof.* Unit signs multiply, so their bits add. Conversely the given product realizes each graph point. Every residual vector occurs locally by taking $x=0$. Thus the residual map identifies the cokernel with $FF_2^k$. If each row of $M$ is nonzero, each individual prime sees all four pairs. The loss then comes entirely from joint compatibility.

== A reciprocity interpretation
Quadratic reciprocity makes $M$ symmetric. The exponent of the local Hilbert symbol on two pairs at these primes is $x_i y'_i + y_i x'_i$. Summing gives the nondegenerate alternating pairing on the local product. Pairing $(x,y)$ against $(z,M z)$ gives $z^T(y-M x)$ in characteristic two. Hence the graph is its own orthogonal complement. Vanishing against all these global tests is both necessary and sufficient here.

This is a concrete instance of the connection between Hilbert symbols and self-dual codes studied by Chinburg and Zhang [2]. Residue matrix realizations have an extensive history [3]. The graph calculation is elementary. Our focus is the change in the count under different observations and external budgets.
#pagebreak()
= 3. What the observer forgets
Permit additional positive squarefree factors $m$ prime to the probe product and odd. Let $T$ be the set of distinct vectors of their Legendre bits at the probes. It need not be linear. Now $y=M x+t$ for $t in T$. Full observation therefore gives $2^k abs(T)$ records. If $T$ is a subspace then the remaining obstruction is $FF_2^k/T$.

An ordinary splitting report keeps the unit bit only where $x_i=0$. Else it says R for ramification. For $U$ a subset of the indices let $pi_U$ retain coordinates in $U$.

#boxnote[*Theorem 3.* With a formal weight $z$ per R, the polynomial counting distinct ordinary records is
$ W_T(z)=sum_(U subset.eq [k]) z^(k-abs(U)) abs(pi_U T). $
Here $[k]$ denotes the probe indices. In particular the exact count is $W_T(1)$.]

*Proof.* Fix the unramified set $U$. It determines $x$. The visible unit vectors form a translate of $pi_U T$. Different sets have different ramification symbols. Sum over all sets. For a linear $T$ the projection size is two to the rank of the corresponding generator columns. This is a specialization of a matroid rank sum.

No auxiliary factor gives $(1+z)^k$, while all offsets give $(2+z)^k$. Thus under strict support the ordinary gap is $log_2(3/2)$ bits per place. For one extra nonzero offset of Hamming weight $w$, precisely $2^(k-w)$ subsets miss its support. The ordinary count is $2^(k+1)-2^(k-w)$.

*Erasure interpretation.* Send a uniform member of $T$ through independent fair erasures. Conditional on the surviving set $U$, an optimal decoder recovers exactly one member per projection fiber. Thus its success probability is $W_T(1)/(2^k abs(T))$ after averaging. See [6] for random-code precedents.

== Six primes
Use 17, 41, 73, 89, 97 and 113. Every row is nonzero. Allow all squarefree products of the named auxiliary primes, including the empty product.

#align(center)[#table(columns:4,inset:(x:10pt,y:4pt),stroke:none,fill:(x,y)=>if y==0 {rgb("#c9e7e2")} else {rgb("#edf6f3")},
[Auxiliary primes],[Offsets],[Full records],[Ordinary],
[None],[1],[64],[64],
[29],[2],[128],[127],
[61],[2],[128],[112],
[5, 13, 29, 37],[16],[1024],[511],
[5, 13, 29, 37, 61, 149],[64],[4096],[729])]
#pagebreak()
= 4. A sharp external budget on one sequence
For a fixed infinite sequence of probes take its first $k$. Allow all odd squarefree $m<=2^(beta k)$ coprime to those probes, including 1. This budget measures only the auxiliary factor, not the support product or prime discovery. Put $b=min(beta,1)$ for fixed $beta>=0$.

#boxnote[*Theorem 4.* There is one increasing sequence working for every $beta$ simultaneously. Its full and ordinary limiting bits per place are respectively
$ 1+b, quad 1+b log_2(3/2). $
The full rate is maximal for this budget. We make no corresponding optimality claim for the ordinary rate.]

*Construction.* Enumerate all odd primes $q_j$ starting at index one. At stage $i$ select $p_i equiv 1 mod 8$ larger than every earlier probe and $2^(i^2)$. For each odd prime $q_j<=2^(i^2)$ other than earlier probes, prescribe its Legendre bit modulo $p_i$ to be bit $i$ of $j$, counting from the least significant bit. Prescribe a nonsquare for the preceding probe when present. Reciprocity turns these into nonzero residue conditions on $p_i$. CRT and Dirichlet give the prime. Consecutive edges ensure nonzero rows for $k>=2$.

*Upper bound.* The number of offsets is at most $min(2^k,2^(beta k))$ on any sequence. When $beta<1$, for $i>beta k+1$ and large $k$, every allowed prime factor has index below $2^(i-1)$ and is below the stage cutoff. Thus all offsets vanish there. At most $b k+O(1)$ coordinates have three possible ordinary replies and the rest have two.

*Lower bound.* For $b>0$ set $l=floor(b k-3 log_2 k)$. By the prime number theorem all odd primes of index at most $2^l$ are below $2^(beta k)$ eventually. Discard the at most $k$ probes. On coordinates from $ceil(sqrt(k))+1$ through $l$, every binary pattern occurs among the remaining prime offsets. Indeed the stage cutoff exceeds these primes, and each pattern had more than $k$ indices by the unused low bits.

There are $s=b k-o(k)$ such coordinates. Full count is at least $2^(k+s)$ and Theorem 3 gives ordinary count at least $3^s 2^(k-s)$. At zero use $m=1$. This proves both limits. The probes may be extremely large.
#pagebreak()
= 5. Optimal capacity after merging replies
The preceding sequence makes the useful offsets concentrate on a block. Spreading them changes the rate. Write $h$ for binary entropy with $0 log_2 0=0$.

#boxnote[*Theorem 5.* For any probe sequence the ordinary upper rate is at most
$ F(beta)=max_(0<=u<=1) (h(u)+min(u,beta)). $
One increasing sequence attains this and the optimal full rate simultaneously for all $beta>=0$. The ordinary rate equals $1+beta$ through $1/2$, then $h(beta)+beta$ through $2/3$, then $log_2 3$.]

*Upper bound.* Each projection in Theorem 3 has size at most $2^min(abs(U),beta k)$. Grouping by size and applying the usual binomial entropy estimate proves the bound. On the two intervals cut by $beta$ the unconstrained maxima of $h(u)$ and $h(u)+u$ occur at $1/2$ and $2/3$ respectively. This gives the formula.

*Simultaneous construction.* At stage $i$ use the same cutoff and CRT as before. For primes congruent to 5 modulo 8 below the cutoff prescribe independent fair bits, independent across stages too. These primes can never be probes. Retain the consecutive edge rule and fill other unspecified bits arbitrarily.

Fix rational $0<beta<=1$. Use just the $N=2^(beta k-o(k))$ auxiliary primes congruent to 5 modulo 8 up to the budget (prime number theorem in progressions). On the last $n=k-ceil(sqrt(k))$ rows all their bits have been prescribed. They form an independent fair array. For a set of $j$ such rows the expected number of ordered column pairs agreeing there is $N+N(N-1)2^(-j)$, including the diagonal.

Average the collision count over all $j$-sets. By Markov’s inequality the chance that this average exceeds $k^4$ times the displayed expectation is at most $k^(-4)$. Sum over $j$ and $k$. By Borel–Cantelli almost surely all these bounds hold eventually. At least half the sets at each size then have at most twice that ceiling. Cauchy–Schwarz gives each such projection at least $min(N,2^j)/(4k^4)$ distinct values.

Take $j/n$ tending to a maximizing $u$ in Theorem 3, summing only over those tail sets. Taking $j=n$ gives the full rate too. Intersect the probability-one events for rational budgets, then use monotonicity and continuity. At zero use the trivial offset and above one use saturation. This proves existence without a uniform bound on probe size.
#pagebreak()
= 6. Other groups and composition
== Odd cyclic characters
Fix an odd prime $ell$ and $k$ distinct primes congruent to 1 modulo $ell$. Consider marked homomorphisms from the absolute Galois group of $QQ$ to $FF_ell$ unramified at all other finite places. Kronecker–Weber [4] and CRT give exactly $ell^k$ choices. Indeed higher units at each allowed prime are pro-$p$, so each contributes a single inertia coordinate. All characters are even.

Local class field theory gives two coordinates per place, one on units and one on a uniformizer. Inertia reads the global coefficients directly. The uniformizer values are linear functions of these coefficients. The full obstruction thus has dimension $k$ over $FF_ell$ and costs $log_2 ell$ bits per place. The trivial character is included. These are marked characters, not a count of distinct cyclic fields.

== A nonabelian family
Fix a surjection onto the dihedral group of order eight from the splitting field of $X^4-2$. Choose probes splitting completely there and congruent to 1 modulo 8, possible by Chebotarev in the compositum. Multiply the surjection by the central quadratic character of each supported square class in Section 2. Every twist is a homomorphism. Every image still surjects onto the quotient by the center and is therefore the whole group, since every subgroup of order four contains the center.

At each probe the original restriction is trivial, so local twists are exactly central quadratic data. Allow all local central twists as the comparison space. The graph and one-bit loss persist. This tests a central family inside a nonabelian problem. It does not compute capacity for unrestricted dihedral extensions.

== Shared information
Independent systems multiply counts. If two systems each have $k$ free bits and can draw offsets from the same set $T$ but must choose the same offset, their joint full count falls from $2^(2k) abs(T)^2$ to $2^(2k) abs(T)$. The loss is $log_2 abs(T)$.

For a literal tensor product of linear maps with local dimensions $m,n$ and obstruction dimensions $r,s$, the obstruction dimension is
$ m n-(m-r)(n-s)=r n+s m-r s. $
This follows by tensoring bases of the two images over a field. It is a different composition law from observing two systems side by side.
#pagebreak()
= 7. When the gap survives
For any finite local space with positive weights, let $Z_L$ sum all local weights and $Z_I$ sum just those on the realizable image. Normalize the local weights to a probability measure $mu$. Then
$ log_2 Z_L - log_2 Z_I = -log_2 mu(I). $
With uniform weights and linear data this is Proposition 1. For biased data the location of the image also matters. For example in two bits with independent probabilities of one equal to $p$, the lines $x=0$ and $x=y$ have masses $1-p$ and $(1-p)^2+p^2$. Their dimensions coincide.

== Multiple thresholds
Take two independent copies of Theorem 4 on the same probes with separate external budgets $beta k$ and $beta k/2$ bits. Their full joint rate is
$ 2+min(beta,1)+min(beta/2,1). $
The two changes of slope at 1 and 2 come from the specified budgets. Theorem 5 instead derives its transition points from the observation map. They do not imply a phase transition for the distribution of random number fields.

== What remains open
The sparse sequence buys control by choosing huge primes. Determine the external budget law for the first $k$ primes congruent to 1 modulo 8, under an actual charge for the probes. In particular, can the optimal full rate be attained with these fixed small primes? Compare LXVII [5], where auxiliary ramification is permitted under a total discriminant budget. Positive loss here does not contradict that result.

== Evidence and references
#text(size:9.9pt)[
The script #raw("check_local_gap.py") computes local pairs and ordinary replies from square classes and checks the graph and projection formulas. #raw("ATG.LocalGap") proves the abstract full-record bijection and count, and the shared-offset bijection and count. The arithmetic results and limiting law are manuscript proofs. The coding argument has classical precedents. Priority of the simultaneous arithmetic realization remains open.

1. T. Geisser and A. Schmidt, #link("https://arxiv.org/abs/1709.06913")[Poitou–Tate duality for arithmetic schemes].
2. T. Chinburg and Y. Zhang, #link("https://arxiv.org/abs/1204.3115")[Every Binary Self-Dual Code Arises From Hilbert Symbols].
3. D. Dummit, E. Dummit and H. Kisilevsky, #link("https://arxiv.org/abs/1512.06480")[Characterizations of quadratic, cubic, and quartic residue matrices].
4. A. Sutherland, #link("https://math.mit.edu/classes/18.785/2015fa/LectureNotes19.pdf")[The Kronecker–Weber theorem], MIT 18.785.
5. ATG, #link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-lxvii-galois.pdf")[A Galois partition function for discovery], review draft.
6. C. H. Chan, #link("https://arxiv.org/abs/2609.04688")[Decoding Error Probability of the Random Code Ensemble over the Erasure Channel].

Ben Krueger directed the inquiry and curates the project. OpenAI Codex developed arguments, text, Lean and checks. Independent review pending.]
