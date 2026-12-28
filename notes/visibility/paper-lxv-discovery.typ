#set page(paper:"a4", margin:(x:23mm,y:22mm),header:context [#set text(size:9pt,fill:rgb("#08655e")); ARITHMETIC TENSOR GEOMETRY    /    LXV #h(1fr) REVIEW DRAFT    ·    #counter(page).display()])
#set text(font:"Georgia",size:11.7pt,fill:rgb("#142c39"))
#set par(leading:.62em,spacing:.84em)
#show heading: set text(fill:rgb("#08655e"))
#show link: set text(fill:rgb("#08655e"))
#let boxnote(body)=block(width:100%,fill:rgb("#eaf3ef"),inset:11pt,body)
= What determines the price of discovery?
#text(size:13pt)[Quadratic splitting tests and weighted decision trees]

#boxnote[*Abstract.* We realize any finite separating binary test system with positive integral prices by splitting observations on independent quadratic fields. After rescaling, both fixed and adaptive minimax prices are approximated simultaneously on every subfamily. Every optimal arithmetic plan reduces to an optimal original plan. Even two families exchanged by an automorphism of a single abstract Galois group can have arbitrarily different prices.]

== 1. Three levels of data
Let $L$ be a known finite Galois extension of $QQ$ with group $G$. One of finitely many labelled intermediate fields $L^(H_i)$ is hidden. A query buys the residue degrees of a rational prime $ell$ unramified in $L$, at cost $log_2 ell$. Multiply by $ln 2$ for the convention of LXIV. We exclude field construction, searching for primes and computing answers. Labels whose answers always coincide cannot be recovered, even in principle.

*Symmetry.* Each $g in G$ partitions the labels by the cycle type of $g$ on $G/H_i$. Conjugates give the same partition. The Frobenius splitting rule and Chebotarev ensure that these are exactly the partitions available. Thus the actions determine identifiability. Gassmann equivalence explains why distinct fields can fail this test [1].

*Arithmetic.* Give each partition the log price of its least realizing prime. A more expensive copy is redundant since the observer knows the answer table and can relabel the outcomes. In particular the size of a conjugacy class alone gives no first occurrence.

*Protocol.* For a subset $S$ of labels, let $F(S)$ minimize the sum of prices of a separating set. Let $A(S)$ minimize the largest root-to-leaf sum of an identifying tree. Both vanish on singletons and the empty set. For larger sets,
$ A(S)=min_P (c(P)+ max_(B in P, B ∩ S != emptyset) A(B ∩ S)), $
where only partitions splitting $S$ enter and an empty minimum is infinite. This follows by taking the first test, then optimizing each child independently [2].

#boxnote[*Consequence.* The priced partitions suffice for both costs. The next construction varies their prices while preserving the abstract group and the arrangement of stabilizers.]
#pagebreak()
= 2. Realizing a finite experiment
Take $n>=2$ labels, $m$ binary columns separating them, positive integral weights $w_j$, and $W=sum_j w_j$. Let $F_0,A_0$ be their costs. Fix an integer $M>m W$, and put $B=(M+m)W$.

#boxnote[*Theorem 1.* There are distinct primes $q_i equiv 1 mod 4$ such that the fields $QQ(sqrt(q_i))$ have compositum group $C_2^n$. For every label subset $S$ and either cost $D in {F,A}$,
$ M D_0(S) <= D(S) <= (M+m) D_0(S). $
After pruning constant tests on the current candidates, every optimal arithmetic plan maps to an original optimum.]

*Proof.* For column $j$, choose a prime $ell_j$ strictly between $2^(M w_j+j-1)$ and $2^(M w_j+j)$ by Bertrand’s postulate, numbering from one. The intervals are disjoint since $M>m$. All selected primes lie below $2^B$. Prescribe their inertness bits by the columns. At every other prime up to $2^B$ prescribe splitting everywhere.

For each row choose the radicand prime above $2^B$. At odd primes in the window prescribe a nonzero square or nonsquare residue as required. At two choose 1 modulo 8 for splitting and 5 for inertia. The Chinese remainder theorem gives a unit class and Dirichlet gives infinitely many primes in it. Choose distinct representatives. The resulting square classes are independent by their valuations at the chosen primes. This proves the group assertion and realizes the whole table. Compare the broader local specification theory in [3].

Each selected price lies between $M w_j$ and $(M+m) w_j$. Simulating an optimal original plan proves the upper bound, at most $B$. No optimal path can buy a prime beyond the window, even once. Prune useless queries. Replacing the remaining primes by their columns now proves the lower bound path by path, also for fixed lists.

If the translated plan has original cost at least $k+1$ where $k=D_0(S)$, its price is at least $M(k+1)>(M+m)k$, since $k<=W$. This contradicts optimality. The same window works for all subsets. #h(1fr) $square$

*Precision.* Increasing $M$ makes relative distortion at most $m/M$. Ties among original optima may break. The window can be enormous. This is an existence theorem with no claim of an efficient reduction.
#pagebreak()
= 3. One extension, two prices
Here is a smaller direct specification. Each entry is the bit for inertia in $QQ(sqrt(q))$. All primes from 7 through 29 split in every row. The verification script checks primality, constructs the rows and optimizes over the complete relevant prime window.

#align(center)[#table(columns:(auto,auto,auto,auto,auto),inset:(x:13pt,y:4pt),stroke:none,fill:(x,y)=>if y==0 {rgb("#c9e7e2")} else if y < 5 {rgb("#edf6f3")} else {rgb("#f6efdf")},
[Family],[$q$],[2],[3],[5],
[A1],[483289],[0],[0],[0],
[A2],[489449],[0],[1],[0],
[A3],[511109],[1],[1],[0],
[A4],[526373],[1],[1],[1],
[B1],[561961],[0],[0],[0],
[B2],[564041],[0],[1],[0],
[B3],[602221],[1],[0],[0],
[B4],[603989],[1],[1],[0])]

*Family A.* Every consecutive pair requires its own cut among the displayed primes. The fixed product is $2 dot 3 dot 5=30$. Ask 2 first, then 3 on the split branch and 5 on the inert branch. The worst product is 10. Any correct tree must separate A3 from A4. The path using 5 needs at least one more query on some branch containing that test, since 5 alone leaves three labels together. This costs at least 10.

*Family B.* Both fixed and adaptive products are 6. Two binary questions suffice and some path needs two distinct questions. Larger primes than 30 cannot improve any optimum in either example.

#boxnote[*Same symmetry.* Inside the compositum the group is $C_2^8$. Swapping the four pairs of coordinates exchanges the two stabilizer families. This abstract group automorphism does not preserve the Frobenius data at the named primes. It is not a field automorphism exchanging the quadratic fields.]

== Arbitrarily large distortion
For any bound $R>3$, take four independent rows. Make the first pair differ at 2 and the second agree at every prime through $R$. The same residue construction realizes this, prescribing 1 and 5 modulo 8 for the first pair. The respective costs are 1 and greater than $log_2 R$, even with the ambient group fixed at $C_2^4$. The compositum varies with $R$.
#pagebreak()
= 4. What is intrinsic?
*Corollary 2.* On $n=2^h$ ordered labels use every initial segment cut with unit weight. Each adjacent pair forces a distinct cut in a fixed list. Bisection has depth $h$, optimal by leaf counting. Hence Theorem 1 gives independent quadratic fields with
$ F/A >= M/(M+m) dot (2^h-1)/h. $
The gap in LXIV arose from nested cyclic quotients. Here each candidate has degree two. The growing resources are the number of candidates, the ambient degree and the size of the arithmetic presentation.

*Corollary 3 (profile closure).* Fix $n$. Record both costs for all subsets as one vector. Up to common positive scaling, the closures of the following sets of vectors agree.
+ Finite separating binary tests of arbitrary positive real weights.
+ Splitting tests on $n$ independent quadratic fields over $QQ$.

Indeed the second gives a finite binary system by keeping the least prime for each partition. Conversely approximate the weights by positive rationals and clear denominators before Theorem 1. For continuity, every weight can change by a factor between $1-epsilon$ and $1+epsilon$ for arbitrarily small positive $epsilon$. The same bounds hold for every path, maximum and minimum. Rescale back and let the distortion tend to zero.

#boxnote[*Boundary.* Prime costs become constrained again if one bounds the conductor or insists on a fixed tower. A next question is how much of the profile survives a bound on discriminant. Nothing here estimates the distribution of prices for typical fields.]

== Evidence and precedents
The decision recursion, elementary residue prescription and binary search are standard. The simultaneous realization and profile comparison are the proposed synthesis. Priority remains open. The Lean module #raw("ATG.Discovery") proves integer transcript bounds, optimality transfer under a gap, and cut necessity. The integer bounds apply also to rounded-down log prices in this construction. The arithmetic and real-price proofs are on paper.

#text(size:9.6pt)[
1. G. Mantilla-Soler, #link("https://arxiv.org/abs/1807.03243")[On a question of Perlis and Stuart regarding arithmetic equivalence].
2. F. Cicalese, E. Laber and A. M. Saettler, #link("https://proceedings.mlr.press/v32/cicalese14.html")[Diagnosis determination], ICML 2014.
3. M. M. Wood, #link("https://arxiv.org/abs/0811.3774")[On the probabilities of local behaviors in abelian field extensions].

Ben Krueger directed the inquiry and curates the project. OpenAI Codex developed the arguments, text, Lean and checks. Independent review pending.]
