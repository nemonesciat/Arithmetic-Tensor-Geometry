#set page(paper:"a4", margin:(x:23mm,y:22mm),header:context [#set text(size:9pt,fill:rgb("#08655e")); ARITHMETIC TENSOR GEOMETRY    /    LXIV #h(1fr) REVIEW DRAFT    ·    #counter(page).display()])
#set text(font:"Georgia",size:11.7pt,fill:rgb("#142c39"))
#set par(leading:.62em,spacing:.84em)
#show heading: set text(fill:rgb("#08655e"))
#show link: set text(fill:rgb("#08655e"))
#let boxnote(body)=block(width:100%,fill:rgb("#eaf3ef"),inset:11pt,body)
= The price of a distinguishing set of primes
#text(size:13pt)[Fixed and adaptive splitting tests for cyclic subfields]

#boxnote[*Abstract.* Charge $log ell$ for observing the splitting of an unramified rational prime $ell$. For cyclic quotients of a rank-two register modulo $p^h$, we give an exact rule for the cheapest fixed set. In a cyclotomic family of fixed rank $d>=2$ with fixed $p$, the best fixed price has order $h p^h$, while the optimal adaptive worst-case price has order $h^2$. We compute both prices for twelve fields of degree nine. Additional results concern an unweighted mixed-exponent search and a class-two observation that survives independent conjugation.]

== 1. Specify what the primes must distinguish
Fix a known finite Galois extension of the rationals with group $G$. The unknown is one of a stated list of intermediate fields up to rational isomorphism. A test at a prime unramified in the ambient extension reads the residue degrees, equivalently the cycle list of its Frobenius on the embeddings. Our cost is the finite arithmetic degree of the reduced divisor of tested primes. It excludes computing a Frobenius class, constructing the ambient field and finding primes. We use natural logarithms.

A fixed set works precisely when the pairs separated by its members cover all distinct candidate pairs. This is a weighted test cover [1]. If one pair always agrees, no price suffices [2]. Otherwise retain only the cheapest prime per answer partition. There are finitely many partitions. Chebotarev ensures occurrence of each conjugacy class [3]. This reduction gives a finite optimization, without a general efficiency claim.

For adaptive identification let $F(S)$ be the smallest possible worst product of primes on a path for candidates $S$. With $F(S)=1$ on sets of size at most one,
$ F(S)=min_ell ell max_b F(S_(ell,b)), $
over splitting tests with at least two nonempty blocks, where $b$ ranges over replies. An empty minimum is infinite. Condition on the first test to obtain the lower bound and attach optimal subtrees to attain it. A repeated query on one path has no value.

*Choice of target.* Write $R=ZZ \/ p^h ZZ$, with $p$ prime and $h>=1$. For $G=R^d$ take all surjections $a:G arrow.r R$ up to multiplication by units. They give distinct cyclic subfields by their distinct kernels. A probe with Frobenius $x$ returns the capped valuation of $a x$, since the common cycle length is $p^(h-v(a x))$. Use $v(0)=h$. The probe price depends on the ambient arithmetic, even when the possible partitions agree.

#boxnote[*Two primes can cost less than one.* Observing 2 and 3 costs $log 6$, less than $log 7$. A strategy that minimizes the number of probes may buy an expensive direction that two smaller primes already separate. The price of any set is the log of its squarefree product.]
#pagebreak()
= 2. A prime chooses a branch
For $d=2$ the primitive rows modulo unit scaling form a projective line over $R$. Reducing them successively modulo $p,p^2,...,p^h$ gives a tree with $p+1$ initial choices and $p$ children at each later level. Indeed representatives are $(1,b)$ for arbitrary $b$ and $(b,1)$ for $b$ divisible by $p$. There are $(p+1)p^(h-1)$ leaves.

If $x=p^s u$ with $u=(u_1,u_2)$ primitive, write $c(u)=[-u_2:u_1]$. Then
$ v(a x)=s+min(h-s,L(a,c(u))), $
where $L$ counts shared initial levels. To see this, extend $u$ to a basis. Modulo $p^j$ the primitive rows killing $u$ form precisely the unit multiples of its perpendicular row. The zero probe is constant. Thus a primitive prime tests distance to a leaf and a nonprimitive one truncates the reading. This is related to sequential metric dimension [4].

#boxnote[*Theorem 1.* Give each leaf the price of the least prime with primitive probe centered there. Within each sibling block at the final level buy every leaf except the most expensive. This gives a minimum fixed set. For $h=1$ the one block contains all $p+1$ leaves.]

*Proof.* Two siblings have identical distance readings from every other leaf and identical readings under every truncated test. Omitting two siblings is impossible. Conversely if two leaves in different blocks were both omitted, a purchased leaf in the first block agrees with the first for at least $h-1$ levels and with the second for fewer. For a sibling pair one endpoint itself is purchased. The necessary block constraints are therefore sufficient and can be optimized independently.

== Exact count and the role of precision
For $h>=2$ the required fixed count is $(p-1)(p+1)p^(h-2)$. In contrast, $1+(p-1)h$ tests suffice adaptively by the unit-price theorem in [5]. That comparison alone does not bound the log price. A single chosen direction might require a very large prime.

In higher rank the same sibling argument on a two-coordinate slice still gives a lower bound. A simple fixed upper design uses coordinate tests and tests of the form $e_j-t e_i$ for all $t in R$ and $i!=j$. Once a unit pivot $i$ is recognized, the tests giving zero determine every ratio to that pivot.

#boxnote[*Example of a truncated probe.* Modulo nine, restrict to rows $(1,t)$. At $(0,3)$ the value is $3t$. Its valuation tells whether $t$ is a multiple of three. The primitive probe $(0,1)$ also distinguishes $t=0$ from $t=3,6$. A block test may be useful for navigation but it cannot replace an endpoint test among siblings.]
#pagebreak()
= 3. Twelve fields of degree nine
Use the quotient $(ZZ \/ 9 ZZ)^2$ of the cyclotomic group of conductor $19 dot 37$ from [5]. Take powers of 2 in each residue group, reducing the exponents modulo nine. The table gives the least prime centered on each leaf, in the displayed order, and the least prime testing membership of the entire block only.

#align(center,table(columns:4,inset:5pt,stroke:none,fill:(x,y)=>if y==0 {rgb("#d8ebe6")},[Block],[Rows],[Leaf primes],[Block only],[A],[$(1,b), b=0,3,6$],[113, 83, 7],[569],[B],[$(1,b), b=1,4,7$],[79, 3, 41],[467],[C],[$(1,b), b=2,5,8$],[13, 17, 2],[11],[D],[$(b,1), b=0,3,6$],[43, 29, 23],[31]))
These sixteen types exhaust the nonconstant partitions. The checker generates all 81 probes and scans primes in increasing order until each partition occurs. Theorem 1 selects
$ {2,3,7,13,23,29,41,83}, quad product ell = 1239311346. $

== The adaptive policy
Within each block sort the leaf primes. Write $a$ and $b$ for the smallest two. A block-only prime costs more than $a$ in each row. Enter a block by probing $a$. A miss on the block costs factor $a$. A hit either identifies the leaf immediately or leaves two siblings, separable at additional factor $b$.

This policy loses nothing. Before the first block hit each still possible block is intact. A query centered in one block leaves all other blocks together on a miss. On a hit the worst internal product must include two distinct leaf tests, costing at least $a b$ together. The last block also costs $a b$ even if its membership is known. The second-cheapest price is unavoidable in the worst case because two leaf tests are needed on the path that misses the first two leaves. Thus an order of blocks has optimal worst product
$ max_i (product_(j<=i) a_j) b_i. $
Sort by decreasing $b$. For adjacent entries with $b_i>=b_j$ the two contributions in this order are both at most $a_j a_i b_i$, which occurs in the reverse order. Later products are unchanged. This is the earliest-due-date exchange [6] in log coordinates.

#boxnote[Order A, B, D, C has worst branch products 581, 861, 14007 and 12558. The optimum is $log(14007) approx 9.5473$, against $log(1239311346) approx 20.9378$ fixed. The first probe is 7. Starting with 3 also attains the optimum. The five primes in [5] illustrated a different, unit-price problem.]
#pagebreak()
= 4. An exponential gap in arithmetic degree
#boxnote[*Theorem 2.* Fix $d>=2$ and $p$. For every $h$ there exists a cyclotomic quotient $G_h=(ZZ \/ p^h ZZ)^d$ such that identifying its cyclic quotients of order $p^h$ costs
$ "fixed"=Theta_(p,d)(h p^h), quad "adaptive"=Theta_(p,d)(h^2). $
The lower bounds hold for every such ambient Galois realization over the rationals. The upper bounds use the construction below.]

*Supply of probes.* Linnik's theorem [7] bounds the least prime in a reduced class modulo $m$ by $C m^L$ for absolute constants. Choose $d$ distinct primes congruent to one modulo $p^h$. At step $i$ take the modulus $p^h$ times the product of earlier choices and residue one. Each new prime is larger than every earlier one and its logarithm is $O_(p,d)(h)$ by induction. The compositum has conductor dividing their product. Each cyclic unit group has a quotient of order $p^h$. By the Chinese remainder theorem and another use of Linnik, every probe has a representative prime of cost $O_(p,d)(h)$. The fixed design of Section 2 and the adaptive coordinate strategy of [5] give the upper bounds.

*Fixed lower bound.* Restrict to rows supported on the first two coordinates. Projecting a test to these coordinates gives exactly a rank-two probe. At least $N=(p-1)(p+1)p^(h-2)$ distinct primes are necessary for $h>=2$. Their product is at least $N!$, so the log price is $Omega_p (h p^h)$.

*Adaptive lower bound.* In the same slice use only $(1,t)$ and put $r=floor(h/2)$. Partition by $t$ modulo $p^r$. A test $(u,v)$ varies inside at most one block. Indeed differences in the tested value within a block are divisible by $p^(r+v_p (v))$. If this exponent reaches $h$ nothing varies. Otherwise a varying block must solve $u+v t=0$ modulo that power, which after dividing gives at most one residue for $t$ modulo $p^r$.

There are fewer than $p^r$ primes below $p^r$. Some block therefore has every cheaper test constant. On this block $t=t_0+p^r y$ with $y$ modulo $p^(h-r)$. Each test is either constant or, after removing $p^r$, an affine valuation query in $y$. The normalized chart bound of [5] needs at least $(p-1)(h-r)$ nonconstant questions on some path. Prune constant nodes first. Thus the worst price is at least $(p-1)(h-r) r log p$. This proves the claim.

The fixed-to-adaptive price ratio in the constructed family is therefore of order $p^h slash h$. This comparison lets the conductor vary with precision. It does not require independent or random Frobenius elements.
#pagebreak()
= 5. What a pair of transformations reveals
A different observer can measure a central commutator. This section is a group experiment with a stronger interface than prime splitting alone. On triples over $R$ for odd $p$, use
$ (x,y,z)(u,v,w)=(x+u,y+v,z+w+c x v) $
with $c=p^s$ and $0<=s<=h$. In the regular permutation action, the order of each named triple is independent of $s$. Indeed the $m$th power has central term $m z+binom(m,2)c x y$. For $m$ a power of the odd prime, if $m x=m y=0$ the correction vanishes. The group is a finite $p$-group, so only such powers are needed to test the order.

*Proposition 3.* The commutator has central coordinate $c(x v-y u)$. Independent conjugation of either input leaves both horizontal projections unchanged. A pair independent modulo $p$ therefore reads $h-s$ as the base-$p$ logarithm of its commutator order. If a menu of priced inputs offers a spanning pair, take the cheapest nonzero projection modulo $p$, then the cheapest outside its span. This minimizes the sum among spanning pairs, since at least one member of any basis is outside the first span. A dependent pair cannot separate $s=h-1$ from $s=h$.

The central term $c x v$ is the standard two-cocycle from a scaled cup product of coordinate characters. Its antisymmetrization is the displayed determinant. This supplies one example of a second-order observation, not a recovery theorem for all second cohomology. See [8] for the classical upper triangular lifting problem. A joint group operation on Frobenius representatives is additional access, even though its value here is independent of representative choices.

== 6. A mixed-length case from Paper LXIII
For unit prices take $G=(ZZ \/ 2^h ZZ)^m times C_2^t$, $m>=2$, $h>=2$. The exact number of cycle queries is $1+h(m-1)+t$. The pivot algorithm in [5] gives the upper bound. Induct on $t$, starting with the free case. Ignore zero queries. If the first long vector has content $2^j$ with $j<h-1$, the short part cannot affect the minimum reply $j$. Normalize at the primitive long direction. The entire normalized chart survives, costing $h(m-1)+t$ more.

Otherwise the first probe has order two. If its short component is nonzero, answer zero image, that is valuation $h$. Quotienting by this probe eliminates one short generator, leaving the long part unchanged. The induction hypothesis applies. With zero short component the long part is $2^(h-1)$ times a primitive vector. The same chart argument applies. This settles the extra question for this family.
#pagebreak()
= 7. Evidence, prior work and open cases
#boxnote[*Reproducible finite optimum.* Run #raw("python check_prime_cost.py") in the manuscript directory. The computation compares all 65,536 fixed subsets of the sixteen cheapest partition representatives and solves the adaptive recurrence on candidate subsets using integer products. It also checks the sorted schedule and the class-two formulas for moduli three and nine. The checker uses no prime sampling assumption.]

The separate #link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/check_mixed.py")[mixed-length checker] searches four cases. Three binary examples agree with Section 6. The ternary group with two length-two coordinates and one length-one coordinate costs seven queries. That instance does not resolve the odd-prime family.

The #link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/PrimePrice.lean")[Lean module] proves a reduction from expensive adaptive trees to ordinary query depth on a hard chart under a locality hypothesis, the two-job exchange inequality, exact feasibility checks at 14006 and 14007 for the four jobs, and the central polynomial identity. It does not formalize the reduction to the four jobs, the prime search, the asymptotics or the mixed-length theorem.

*Scope and attribution.* The cover and decision models, distance search, scheduling rule, cup-product construction and prime supply are established tools. We propose the arithmetic separation in Theorem 2 and the mixed-length argument for review. Priority is open. The lower bound is uniform over ambient realizations. Very large conductors can change the upper price. Finding sharper constants, extending the mixed result to longer torsion and classifying useful joint probes for noncentral commutators remain open here.

== References
#text(size:9.6pt)[
1. D. Chakraborty, F. Foucaud, D. Majumdar and P. Tale, #link("https://arxiv.org/abs/2411.17948")[Structural parameterization of locating-dominating set and test cover].
2. ATG project, #link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-lxii-order.pdf")[How many transformations must be observed together?], review draft.
3. A. Zaman, #link("https://arxiv.org/abs/1508.00287")[Bounding the least prime ideal in the Chebotarev density theorem].
4. G. Ódor and P. Thiran, #link("https://arxiv.org/abs/1910.10116")[Sequential metric dimension for random graphs].
5. ATG project, #link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-lxiii-dimension.pdf")[Reading p-adic dimension from the cost of identifying a cyclic action], review draft.
6. #link("https://web-static.stern.nyu.edu/om/faculty/pinedo/scheduling/shakhlevich/handout04.pdf")[Single machine problems, due date scheduling], handout on Jackson’s rule.
7. T. Xylouris, #link("https://arxiv.org/abs/0906.2749")[On Linnik’s constant].
8. R. Sharifi, #link("https://arxiv.org/abs/math/0308165")[Massey products and ideal class groups].

Ben Krueger directed the inquiry and curates the project. OpenAI Codex developed the arguments, text, Lean and checks. Independent review pending.]
