#set page(paper:"a4", margin:(x:23mm,y:22mm),header:context [#set text(size:9pt,fill:rgb("#08655e")); ARITHMETIC TENSOR GEOMETRY    /    LXI #h(1fr) REVIEW DRAFT    ·    #counter(page).display()])
#set text(font:"Georgia",size:11pt,fill:rgb("#142c39"))
#set par(leading:.62em,spacing:.84em)
#show heading: set text(fill:rgb("#08655e"))
#show link: set text(fill:rgb("#08655e"))
#let boxnote(body)=block(width:100%,fill:rgb("#eaf3ef"),inset:11pt,body)
= What Frobenius cycles forget
#text(size:14pt)[Point–line duality and the cost of comparing marked actions]

#boxnote[*Abstract.* Two permutation actions can agree on the cycles of every group element and disagree on the number of labels fixed by a pair. For the points and lines of a projective plane we compute the frequency of a separating pair of transvections. For independent flags and any preassigned graph of comparisons we bound the error of the independent-trials formula. At fixed success probability the required comparisons have order $q^2$, while the samples needed with full reuse have order $q$. The sampling law is an assumption, separate from any assertion about rational primes.]

== 1. What is the reconstruction target?
Let $L \/ QQ$ be finite Galois with specified group $G$. Invert a finite set of primes containing the ramified ones. The resulting cover of an open subscheme of $op("Spec") ZZ$ and its intermediate covers give finite $G$-sets $X$ on the geometric generic fiber [1]. An unramified prime gives a Frobenius conjugacy class. Its cycles on $G/H$ record the residue degrees in $L^H$.

For a finite $G$-set write $V_X=QQ^X$ and equip it with the multiplication tensor
$ m_X(e_i,e_j)=delta_(i j)e_i. $
The trace of $g$ is its fixed count. Knowing almost all prime cycle lists (outside a finite exceptional set) recovers the character by Chebotarev, since each class occurs infinitely often. Equal characters give isomorphic rational representations by semisimplicity and character theory [2]. Alternatively, an invertible complex intertwiner implies a rational one since the linear equations are rational and the determinant is a nonzero polynomial on their solution space.

*What changes with multiplication?* Idempotents in $QQ^X$ have entries zero or one. The nonzero ones that cannot split into two orthogonal nonzero idempotents are precisely the individual coordinate vectors. An equivariant algebra isomorphism therefore induces a $G$-bijection, and conversely. A linear isomorphism need not respect these atoms.

The same argument recovers a marked finite set from all subgroup fixed counts. Choose a subgroup maximal by inclusion among stabilizers up to conjugacy. Its fixed count sees only its own orbit type among the remaining types, with multiplier $|N_G(H)|/|H|$. Subtract that orbit contribution and descend. This is the classical table of marks argument. Ordinary prime cycles see the cyclic subgroups.

== A cohomological formulation
Label $n$ atoms. With trivial action on the coefficient group, the pointed set $H^1(G,S_n)$ consists of homomorphisms to the symmetric group modulo conjugation. Indeed the cocycle rule becomes multiplication, and changing the labeling conjugates every value at once. Restrict to all cyclic subgroups. Two classes have the same image exactly when the permutations agree in cycle type element by element. Section 2 exhibits a fiber with at least two classes. This is a failure of injectivity for a finite-group restriction map. It says nothing about restriction to all decomposition groups at ramified places.
#pagebreak()
= 2. Two actions in one frame
Take $V=FF_q^3$ for a prime power $q$, and $G="GL"(V)$. Write $X$ for its projective points, $Y$ for its projective lines and $N=q^2+q+1$ for their common size. The point–line incidence matrix $A$ intertwines the permutation actions. Each row has $q+1$ ones and two distinct rows meet in one position. Thus
$ A A^top=q I+J, quad |det A|=(q+1) q^((N-1)/2), $
where $J$ is all ones. The rational actions agree. For each $g$, fixed counts of all powers recover the cycles since $|"Fix"(g^k)|=sum_(d mid k)d c_d$ for $c_d$ cycles of length $d$. In particular even knowing the cycle list of every word in named generators leaves the ambiguity intact.

*Proposition 1 (the paired test).* A transvection $g=I+u phi$ has nonzero vector $u$, nonzero covector $phi$ and $phi(u)=0$. Its flag consists of the center $C=[u]$ and axis $L=op("ker") phi$. For two transvections the difference of their common fixed counts on points and lines is
$ D=q (bold(1)_(L=L')-bold(1)_(C=C')). $
*Proof.* The only eigenvalue is one, so fixed points are exactly the points of the axis. Invariant lines are precisely those containing the center, by applying the dual action or inspecting the image of $g-I$. Intersect the two axes and the two pencils respectively. Each intersection has size one unless the relevant objects coincide, when its size is $q+1$. Subtraction proves the formula.

#boxnote[*A concrete pair.* Over $FF_2$ use $(x,y,z) mapsto (x+z,y,z)$ and $(x,y,z) mapsto (x,y+z,z)$. Their common axis $z=0$ has three points. Just one line contains both centers. Thus no single relabeling intertwines the actions. One chosen action never suffices and two chosen actions do.]

For $q=2$ this classical Gassmann example occurs for number fields defined by $x^7-7x+3$ and $x^7+14x^4-42x^2-21x+9$ [3]. Chebotarev gives primes for the class, without a preferred simultaneous choice of representatives. Choosing primes above them in a common splitting field can specify representatives. Independently conjugating one input can change $D$.

*Calibration matters.* Naming the two flags up to a common change of basis allows the predicted counts to be compared with the measured joint count. Without such information the point and line answers alone under uniform anonymous sampling have identical laws, even jointly for all joint fixed-count comparisons. A polarity exchanges centers and axes and preserves the uniform flag law. No unmarked sample size solves that statistical problem.

*Integral cost.* Every integral intertwiner from lines to points has form $a A+b J$ for integers $a,b$, by transitivity on incident and on nonincident pairs (choose adapted bases). On the constant direction its factor is $a(q+1)+b N$. On the orthogonal complement all singular values are $abs(a) sqrt(q)$. The least finite index of an injective intertwiner is therefore $(q+1)q^((N-1)/2)$. Indeed $abs(a)=1$ gives minimum constant factor $q+1$ since $N>=2(q+1)$, while $abs(a)>=2$ costs at least $2^(N-1)>q+1$ before the common power of $q$. In particular the Fano minimum is 24. This index differs from the gcd of all such determinants used in local comparisons [2].
#pagebreak()
= 3. A bound for any comparison schedule
Sample independent uniform flags, with replacement. This is equivalent to sampling uniform transvections and keeping their flags since each flag supports $q-1$ choices. Compare only the pairs in a fixed simple graph $H$ on sample indices. A hit means the two predictions differ. The sample is calibrated as in Section 2. The graph must be chosen independently of the flags.

There are $M=N(q+1)$ flags. For any first flag exactly $q$ others share just its axis and $q$ share just its center. The single-edge probability is
$ p=2q/M. $
Hit indicators on distinct edges are pairwise independent, even at a common vertex, by conditioning on its flag. They need not be jointly independent.

#boxnote[*Theorem 2 (deletion estimate).* Let independent uniform labels on a finite set carry a symmetric binary test with the same hit proportion $p$ in every row. Write $U(H)$ for the probability of no hits. Delete the $m$ edges one at a time. At deletion $i$ choose an endpoint of current degree $d_i$. Then
$ abs(U(H)-(1-p)^m) <= p^2 sum_i (d_i-1). $
One can always obtain an upper bound $p^2 m sqrt(2m)$. On a forest the error is zero.]

*Proof.* Consider an edge $e=u v$ at the moment of deletion, with chosen endpoint $u$ of degree $d$. Let $B$ be no hits on edges avoiding $u$, and $C$ no hits on the remaining edges other than $e$ (including those avoiding $u$). Conditional on all labels except that at $u$, the chance of a hit $E$ on $e$ is $p$. Hence $Pr(B mid E)=Pr(B)$ for $p>0$.

Since $C subset.eq B$, both $Pr(C)$ and $Pr(C mid E)$ lie between $Pr(B)-(d-1)p$ and $Pr(B)$. Indeed the union bound charges each other edge at $u$ at most $p$, also under $E$ by pairwise independence. Thus
$ abs(U(H)-(1-p) U(H-e)) = p abs(Pr(C)-Pr(C mid E)) <= (d-1)p^2. $
For $p=0$ the claim is immediate. Iterate, using $0<=1-p<=1$. Choosing a vertex of minimum positive degree $d$ leaves at least $d+1$ nonisolated vertices before the deletion, hence $d(d+1)<=2m$. Forests admit successive leaf deletions. #h(1fr) $square$

*Exact finite alternative.* For $s$ samples compared in all pairs, let $a_j$ count size-$j$ matchings in the point–line incidence graph. The no-hit probability is $M^(-s) sum_j a_j j! S(s,j)$, with $S$ a Stirling number of the second kind. Indeed distinct sampled flags must form a matching. Assign sample positions onto these flags, allowing repetitions.
#pagebreak()
= 4. Two budgets for one distinction
*Corollary 3.* As $q$ tends to infinity through prime powers, for any fixed-in-advance schedules with $m/q^2 arrow.r a$ finite, the probability of at least one separating pair tends to $1-exp(-2a)$. With $s/q arrow.r c$ and every pair compared it tends to $1-exp(-c^2)$.

*Proof.* We have $q^2 p arrow.r 2$. The error in Theorem 2 is $O(1/q)$ for bounded $m/q^2$, and $m log(1-p) arrow.r -2a$. Substitute $m=s(s-1)/2$ for the second claim.

#boxnote[*Half success.* The leading comparison budget is $(log 2)q^2/2$. All-pairs reuse needs about $sqrt(log 2) q$ sampled flags. Disjoint comparisons need about $(log 2) q^2$ sampled flags. The number of samples and the number of comparisons are different resources.]

For the stated hit criterion all pairs maximize success at fixed sample size by inclusion. If the flags are available for inspection, one can group them by center and axis before requesting a single informative joint count. That changes the cost model. The estimate for preset schedules does not lower-bound the running time of such a search. No prediction of the least rational prime, independence across primes, or realization of every group over $QQ$ is assumed.

== Reproducibility and scope
The companion #link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/check_flags.py")[Python check] enumerates the 168 Fano symmetries and tests paired counts for $q=2,3,5,7$. It checks the deletion estimate for all 64 schedules on four Fano flags. The complete graph misses with probability $2609/9261$, different from $(17/21)^6$. The #link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/FrobeniusFlags.lean")[Lean file] checks transport of iterates and fixed sets, the conditional endpoint criterion, partner counting and accumulation of scalar errors. The one-edge probability estimate, arithmetic input and limits are manuscript arguments.

The point–line example and character criterion are classical. Universal birthday limits for equality of colors on graph edges have substantial precedent [4]. The contribution proposed for review is the regular-test deletion bound and its application to marked actions. Priority remains open.

#text(size:9.3pt)[
1. #link("https://stacks.math.columbia.edu/tag/0BND")[Stacks Project, Fundamental groups of schemes, Theorem 58.6.2].
2. A. V. Sutherland, #link("https://arxiv.org/abs/2104.01956")[Stronger arithmetic equivalence].
3. H. Kammeyer and S. Kionke, #link("https://arxiv.org/abs/2309.10715")[Gassmann triples with special cycle types and applications].
4. B. B. Bhattacharya, P. Diaconis and S. Mukherjee, #link("https://arxiv.org/abs/1310.2336")[Universal limit theorems in graph coloring problems with connections to extremal combinatorics].

Ben Krueger directed the inquiry and curates the project. OpenAI Codex developed the arguments, text, checks and Lean proofs. Independent review pending.]
