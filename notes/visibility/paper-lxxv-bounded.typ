#set page(paper:"a4",margin:(x:22mm,y:21mm),header:context [#set text(size:9pt,fill:rgb("#08655e")); ARITHMETIC TENSOR GEOMETRY    /    LXXV #h(1fr) REVIEW DRAFT    ·    #counter(page).display()])
#set text(font:"Georgia",size:11.6pt,fill:rgb("#142c39"))
#set par(leading:.62em,spacing:.78em)
#show heading: set text(fill:rgb("#08655e"))
#show link: set text(fill:rgb("#08655e"))
#let note(body)=block(width:100%,fill:rgb("#eaf3ef"),inset:11pt,body)
= Bounded tests and the price of a limit
#text(size:13pt)[How many local observations can one response survive?]

#note[*Abstract.* On countable binary translation systems with consistent labels, a uniform bound on expected reads at any fixed error below one, across all finite composition budgets, characterizes exact finite parity solvability. On infinite graphs a single charge gives finite prices at every positive tolerance and finite budget, yet no measurable exact response. We obtain a sharp half-line threshold and a uniform small-error lattice asymptotic. Two charges recover adjacency. Modular labels detect the valuation of total charge. These are results about specified tests and admissible responses.]

== 1. A finite challenge
Number the vertices of a half-line from zero. Put independent fair bits on the edges. A vertex test flips its incident bits. The response must change at vertex zero and stay fixed at the others. The examiner can combine up to $k$ different vertices into one test by applying all flips together and adding the required changes modulo two. The rule sees the configuration alone.

Take $k=2$. Randomly select each of the first two edges independently with probability one half and return the parity read. The table lists the vertices where a single test fails.

#align(center,table(columns:3,stroke:.4pt+gray,inset:6pt,align:center,
[Read],[Failed vertices],[Reads],
[Neither],[0],[0],
[First],[1],[1],
[Second],[0, 1, 2],[1],
[Both],[2],[2]))

Every nonempty subset of these three vertices of size at most two encounters an odd number of failures in exactly two rows. The mean price is one read. A pair can cancel two failures. Keeping just one failure per row, sufficient for the single-test problem of Paper LXXIV, would lose this advantage.

The limit question is precise. At a fixed tolerance below one, can the price remain bounded as $k$ increases? In the half-line example every finite budget is feasible at positive tolerance. Allowing all finite combinations rules out every measurable response at that same tolerance.

#pagebreak()
== 2. A classification by bounded expenditure
Let $X={0,1}^NN$ with fair product measure. A list specifies finite flips $a$ and required differences $b_a$ in the binary field. Assume every finite linear relation among flips holds among labels. Thus the labels define a functional $lambda$ on their span $H$. Let $H_k$ consist of sums of at most $k$ listed flips.

A response procedure reads distinct coordinates adaptively at unit cost and terminates almost surely. We allow a jointly measurable random rule with free randomness and computation. Each test $a in H_k$ compares the answers on $x$ and $x+a$ with the *same seed*. Its probability of error, over input and seed, must be at most $epsilon$. Write $C_k(epsilon)$ for the infimum expected reads on one input, with infeasibility priced at infinity.

*Theorem 1.* Fix $0<=epsilon<1$. The following are equivalent.
+ The prices $C_k(epsilon)$ are uniformly bounded.
+ A finite parity solves the original equations exactly.
+ A measurable randomized response passes all span tests at tolerance $epsilon$.

*Proof.* A finite parity gives both other properties. If no finite parity works, for every finite coordinate set $F$ some $a in H$ vanishes on $F$ and has label one. Otherwise $lambda$ factors through projection to $F$ and extends there by finite linear algebra. Taking successive flips beyond the preceding support gives disjoint odd tests. For any $N$ let $k_N$ suffice to express the first $N$ of them. A correct change requires reading their support on the original input, since transcripts agree until the first such read. Each support is hit with probability at least $1-epsilon$. Therefore
$ C_(k_N)(epsilon) >= N(1-epsilon). $
For any fixed measurable rule the probability of a change tends to zero along those flips, by approximation within $eta$ by a cylinder and the union bound $2 eta$. Average over seeds by bounded convergence. This excludes the last property. $square$

*Logical strength.* In the second case, exact unrestricted existence is equivalent over ZF to an infinite parity function, as in LXXIV. Map bit strings to sums of the disjoint flips, coordinate by coordinate, to pull back a solution. Conversely extend $lambda$ successively along the numbered basis and apply infinite parity after masking by its coefficients. A finite-change transversal suffices. This identifies no equivalence with full choice. The probability proof uses standard measure theory.

#pagebreak()
== 3. Graphs and the half-line threshold
On a numbered infinite connected locally finite simple graph, put bits on edges. The test for a vertex set $A$ flips the cut and asks for change iff $o in A$ for a fixed source $o$. A path from $o$ to a uniformly chosen endpoint among $ceil(k/epsilon)$ vertices gives error at most $epsilon>0$, since only endpoint membership matters. Growing balls have escaping cuts of label one, so Theorem 1 applies.

*Spectral step.* As in LXXIV, for each seed expand $g=(-1)^f$ in Walsh characters of finite edge sets $S$. Parseval gives probability weights $hat(g)(S)^2$. The correlation with translation by $a$ is their average of $(-1)^(S dot a)$ by orthogonality and cylinder density. Thus sampling $S$ and returning its parity preserves every test error. The probability an edge is in $S$ equals the original probability of change on flipping that edge, at most its read probability. Averaging over seeds, the expected size can only fall. Write $D$ for the symmetric difference of the odd vertices of $S$ with the singleton source. A test fails iff $|D inter A|$ is odd.

*Theorem 2.* On the half-line with source zero, for $k>=1$,
$ C_k(epsilon) >= k(1-epsilon)+max(0,1-2epsilon). $
The price equals $k(1-epsilon)$ exactly for $1/2<=epsilon<=1$.

*Proof.* Each of the first $k$ edges alone is a prefix cut requiring change, so each is selected with probability at least $1-epsilon$. If the next edge is absent, the first $k+1$ vertices contain odd defect parity. Pair all nonempty proper subsets of those vertices by complement. Exactly one in each pair fails in that event. Each is legal, so absence has probability at most $2epsilon$.

Select a uniform subset of the first $k$ edges. Any allowed test containing the source must cross one of them and has error one half. Other tests have error at most one half. Mix this rule with the zero rule, using the random subset with probability $2(1-epsilon)$ for the stated interval. $square$

At half error, a single failed vertex $Y$ would obey $Pr(Y>=k)>=1/2$ and $Pr(Y>=1)>=1/2$. Its path costs at least $k/2+(k-1)/2$ in expectation by summing tails through $k$. For $k>1$ this strictly exceeds the optimum. The low-error curve is open here.

#pagebreak()
== 4. A bound uniform in the test budget
Write $B(r)$ for the number of vertices at distance at most $r$ from the source, with unit edge lengths. Put $[x]_+=max(0,x)$.

*Theorem 3.* For all $k>=1$ and $0<epsilon<=1$,
$ sum_(r>=0) [1-epsilon (B(r)+1+2k)/k]_+
<= C_k(epsilon)
<= sum_(r>=0) [1-epsilon B(r)/k]_+ . $

*Upper bound.* Fill endpoint probabilities in order of distance up to $epsilon/k$ per vertex. A test contains at most $k$ possible failures. The right side is the tail sum of the endpoint distance.

*Lower bound.* Fix a ball of size $n$. Draw $k$ times independently and uniformly from its vertices and one blank. Test the vertices drawn an odd number of times. For any fixed nonempty intersection of $D$ with the ball, of size $s$, the conditional probability of detection is
$ (1-(1-2s/(n+1))^k)/2 >= k/(n+1+2k). $
Indeed the absolute base is at most $1-2/(n+1)$, whose $k$th power is at most $(n+1)/(n+1+2k)$ by the binomial inequality (the zero base is immediate). The blank prevents an even number of draws from missing a fully defective ball. Averaging the per-test constraint therefore bounds the probability of any defect in the ball by $epsilon(n+1+2k)/k$.

The selected component containing the source has an even number of odd vertices. It contains a defect, including for an isolated source. If $|S|<=r$, that defect is in the ball. Sum the resulting lower bounds on $Pr(|S|>r)$ and use the spectral step. $square$

*Corollary.* If $B(r) tilde.op A r^d$ with $A,d>0$, then as $epsilon$ tends to zero,
$ C_k(epsilon) tilde.op d/(d+1) (k/(A epsilon))^(1/d) $
uniformly over positive integers $k$. Rescale by $L=(k/(A epsilon))^(1/d)$. Both sums divided by $L$ converge to the integral of $1-x^d$ on the unit interval. Indeed the extra shift is at most $3epsilon$, all terms vanish beyond $2L$ eventually, and the growth estimate is uniform outside any fixed initial fraction of that interval. The omitted fraction contributes at most its length after scaling.

#pagebreak()
== 5. How much geometry can the costs recover?
On the integer lattice of dimension $d$, counting signs, nonzero positions and positive magnitudes gives $B(r)=sum_(i=0)^d 2^i binom(d,i)binom(r,i)$, so $A=2^d/d!$. For any fixed $0<epsilon<1$, the price also has order $k^(1/d)$ as $k$ grows. For the lower bound take the largest radius with $B(r)<=k$. Tests on the nested balls up to that radius have disjoint cut edges, each demanding a read with probability at least $1-epsilon$. The upper bound follows from Theorem 3.

Thus the same infinite parity principle occurs at distinct growth exponents. A numerical price measured along these presentations cannot by itself rank choice principles. As a converse caution, listing every single coordinate flip with label one already has infinite price at $k=1$ for every tolerance below one, by the same packing argument.

*Two sources.* Mark distinct vertices $u,v$. The required change on $A$ is now its intersection parity with the marked pair. Write $P_k(u,v)$ for the corresponding price at fixed $epsilon<1$. One source is inaccessible in the limit. Two admit a finite exact path. More generally, any finite even set can be paired, while an odd set has escaping cuts of label one.

*Theorem 4.* For graph distance $l$ between the marks,
$ P_k(u,v) <= (1-epsilon) l, $
with equality whenever $k$ covers the ball of radius $l-1$ about $u$. Moreover $P_1(u,v)=1-epsilon$ exactly for adjacent marks.

*Proof.* Mix a shortest path parity with the zero response, choosing the path with probability $1-epsilon$. Each ball about $u$ of radius zero through $l-1$ requires change. Their cuts are disjoint, giving the matching lower bound when legal. If the marks are nonadjacent their two stars are disjoint already, giving $P_1>=2(1-epsilon)$. $square$

#note[*Inverse experiment.* Access to labelled pair prices at one known tolerance recovers the entire simple unweighted graph. Even a common unknown tolerance is calibrated by the minimum over pairs. This assumes the ability to change the marks and measure exact optimum prices. The one-source distance profile in LXXIV cannot see added edges within a level.]

*Sharp stability.* With known tolerance, relative measurement error strictly below one third preserves adjacency, since the intervals around $1-epsilon$ and prices at least $2(1-epsilon)$ stay disjoint. At one third take a ray and add an edge joining vertices zero and two. For every marked pair the enlarged graph can ignore the shortcut. Conversely replace the shortcut in each sampled parity by the two old edges, cancelling repeats. This preserves the odd vertices and costs at most twice as much. The two price matrices thus differ entrywise by factors at most two, so their closed one-third error intervals intersect for every entry. The entire noisy matrix can coincide.

#pagebreak()
== 6. A prime-power experiment
Orient each edge of the half-line to the right. Inputs are independent uniform residues modulo $m>=2$. A finite vertex set $A$ adds $1_A(i)-1_A(i+1)$ to edge $i$. The required output increment modulo $m$ is $t 1_A(0)$ for a fixed integer $t$. Tests still use at most $k$ distinct vertices, each with coefficient one. Charge one read per residue.

*Theorem 5.* If $m$ divides $t$, price zero suffices. Otherwise put $r=m/gcd(m,t)$, the order of the target. At every $0<epsilon<1$ the price is finite for finite $k$ and at least $k(1-epsilon)$. For $epsilon>=1-1/r$ it equals that lower bound.

*Proof.* The first $k$ prefix cuts are individual edge increments. Each must change the output with probability at least $1-epsilon$. For finiteness multiply the sum along a random endpoint path by $t$, as before. For the equality choose independent uniform coefficients in the cyclic subgroup generated by $t$ on the first $k$ edges and return the linear form, skipping zero coefficients. Any test crossing one of those edges yields a uniform increment in that subgroup, since the crossing coefficient in the test is a unit. If none cross, the test omits the origin and passes. The expected price is $k(1-1/r)$. Use this rule with probability $(1-epsilon)/(1-1/r)$ and zero otherwise. $square$

For $m=p^a$ and nonzero $t$, the first positive price for $epsilon<1$ occurs at $a=v_p(t)+1$. Thus a valuation can be recovered even with unit read prices. For $t=12$ this first happens at modulus 8 for prime 2 and modulus 9 for prime 3. With natural information prices multiply read counts by $log m$. No converse threshold below $1-1/r$ is asserted for general moduli.

*Several integer marks.* With finitely supported labels $t_i$, let $T$ be their sum. If $T=0$ modulo $m$, edge coefficients $sum_(j=0)^i t_j$ are eventually zero and give an exact rule by telescoping. Otherwise all sufficiently long prefix tests require a nonzero increment at a single remote edge. This forces diverging price and excludes a measurable all-test solution by cylinder approximation. Every finite budget at positive tolerance remains feasible by subtracting $T$ at a random endpoint before taking prefix sums. The detectable valuation belongs to the total charge.

#pagebreak()
== 7. Prior work and evidence
*Foundations.* #link("https://www.math.uni-hamburg.de/home/geschke/papers/Choice_and_the_hat_game6.pdf")[S. Geschke, R. Lubarsky and M. Rahn, Choice and the Hat Game] analyze parity functions, choice between halves of finite-change orbits and regularity. We use that distinction and LXXIV's exact reduction. The added question is whether approximate procedures can stay uniformly cheap as the test language expands. There is no deduction of determinacy or a contradiction in the unrestricted existence assertion.

*Fourier tools.* #link("https://arxiv.org/abs/1102.5761")[C. Garban and J. Steif, Lectures on noise sensitivity and percolation, IX] describe the spectral sample. #link("https://www.wisdom.weizmann.ac.il/~naor/PAPERS/bias.pdf")[J. Naor and M. Naor] study distributions making parities nearly unbiased. Here repeated random draws with a blank supply a lower bound on detection of any nonempty pattern under a test size constraint.

*Parity systems.* Compare #link("https://arxiv.org/abs/0708.1529")[R. Raz and I. Tzameret] on modular Tseitin principles, #link("https://arxiv.org/abs/2005.11589")[Y. Filmus, M. Mahajan, G. Sood and M. Vinyals] on subcube sums, and #link("https://pagesperso.g-scop.grenoble-inp.fr/~seboa/sebo_files/papers/mp86finding.pdf")[A. Sebő] on prescribed odd vertices. Our objective is minimum expected queries for a common response tested under translations. We found no exact prior statement of the half-line transition or uniform comparison in this search. Priority is open.

*Checks.* The #link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/check_lxxv.py")[finite checker] enumerates 697,004 ray rule/test pairs through budget nine, 792 modular tests, 590,490 graph/pair/subset cases on five labelled vertices, and 1,235 detection cases. These check finite identities. The #link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/BoundedTests.lean")[Lean file] verifies eleven supporting lemmas covering transcript necessity, packing, counting, cancellation, amplification arithmetic and valuations. The probability, spectral and limiting arguments remain manuscript proofs.

*Open problems.* Determine the exact curve below half error. Does an optimal rule there require many simultaneous failures? How much pair data suffices if the graph is known to be sparse?

Ben Krueger directed the inquiry and curates the collection. OpenAI Codex developed the arguments, experiments and draft.
