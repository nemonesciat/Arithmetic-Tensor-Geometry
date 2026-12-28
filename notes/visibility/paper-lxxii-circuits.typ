#set page(paper:"a4", margin:(x:22mm,y:21mm),header:context [#set text(size:9pt,fill:rgb("#08655e")); ARITHMETIC TENSOR GEOMETRY    /    LXXII #h(1fr) REVIEW DRAFT    ·    #counter(page).display()])
#set text(font:"Georgia",size:11.8pt,fill:rgb("#142c39"))
#set par(leading:.64em,spacing:.84em)
#show heading: set text(fill:rgb("#08655e"))
#show link: set text(fill:rgb("#08655e"))
#let note(body)=block(width:100%,fill:rgb("#eaf3ef"),inset:11pt,body)
= Which nonlinear gates can we afford to omit?
#text(size:13pt)[An exact approximation curve for Boolean circuits on disjoint products]

#note[*Abstract.* Form independent bit products, then report arbitrary parities of them. Under uniform inputs and weighted Hamming loss, an optimal circuit with a limited number of nonlinear binary gates can simply keep a fixed subset of the products. We prove this even against arbitrary depth, reuse and nonlinear intermediate encodings. The optimum equals the best affine fit on a section of bounded codimension. We obtain a formula for whole-word error, an NP-complete allocation problem, and different costs for reporting and testing graph cohomology classes. The bounds concern the stated circuit model.]

== 1. A question about sharing
Let $x_i,y_i$ for $1<=i<=n$ be independent uniform bits. Write $z_i=x_i y_i$ over $FF_2$. For an $m times n$ binary matrix $M$ the target is $F=M z$. Given $k$ nonlinear gates, how well can we reproduce this report? The circuit may compute completely different intermediate functions.

For three products take $F=(z_1+z_2,z_2+z_3)$. A single gate computing $z_2$ serves both outputs. Omitting a single product toggles a report containing it with probability $1/4$. Omitting two toggles that report with probability $3/8$, because two errors can cancel.
#align(center,table(columns:3,align:center,inset:7pt,stroke:.4pt+gray,
[Gate budget],[One optimal retained set],[Expected wrong bits],
[0],[None],[$3/4$],[1],[Middle],[$1/2$],[2],[Middle and left],[$1/4$],[3],[All],[$0$]))
Could an intricate circuit beat this strategy? Our answer comes from restricting an arbitrary first gate while keeping the untouched products independent.

*Model.* Use finite acyclic circuits with constants, affine maps over $FF_2$, and fan-out free of charge. Count binary ANDs. Every binary Boolean operation has the form $a+b x+c y+d x y$, so the minimum equals the minimum count of nonaffine binary gates with free affine wiring. Write $C(F)$ for exact cost. We charge the entire computation from raw inputs to required outputs. Advice depending on the input, arbitrary lookup gates and free nonlinear decoders are excluded.

*Attribution.* Ben Krueger proposed the circuit, cohomology and resource questions and curates the project. OpenAI Codex developed the analysis, proofs, checks and draft. Independent review pending.

#pagebreak()
== 2. The exact error curve
Let $R_j$ be the support of row $j$, and let $w_j >= 0$ price an incorrect bit. Write $D_k$ for the minimum expected sum of prices of wrong bits among circuits of cost at most $k$. For a set $S$ of omitted coordinates define
$ P(S) = sum_(j=1)^m w_j (1-2^(-abs(R_j ∩ S)))/2. $
#note[*Theorem 1.* For $0<=k<=n$,
$ D_k = min_(abs(S)=n-k) P(S). $
A single fixed choice of retained products attains the minimum for the specified weights. The optimal choice can change with the weights.]

*Upper bound.* Compute all $z_i$ outside $S$ and put zeros in the other positions. For a single omitted product $E[(-1)^(z_i)]=1/2$. Independence multiplies the signs in each row, giving the formula.

*Affine endpoint.* Suppose the circuit is affine. For each row its agreement minus disagreement with the target is the mean sign of a quadratic plus an affine function. For independent bits $x,y$,
$ 1/4 sum_(x,y in {0,1}) (-1)^(x y + a x + b y) = (-1)^(a b)/2. $
Each active pair therefore contributes absolute bias $1/2$. An inactive pair contributes at most one. The constant term affects only the sign. Each error probability is at least its term in $P$ before weighting. Zero outputs attain all these minima simultaneously.

*Elimination.* Discard any AND with a constant operand by affine simplification. At the first remaining AND, an operand $L$ is a nonconstant affine function of the original inputs. Choose a bit occurring in $L$, say $x_i$ after interchanging partners if necessary. Partition the cube by fixing $L$ and $y_i$ to each of their four possible joint values.

In each part $x_i$ is an affine function of the other $2n-2$ bits, which remain independent and uniform. The gate is affine and can be removed. The contribution of $z_i$ to every target is also affine, because its partner is fixed. Correct the outputs by this known affine vector without changing a single error event.

*Induction.* Each branch is now the problem on the remaining pairs with at most $k-1$ gates. Its minimum is bounded below by the least $P(S)$ over sets of size $n-k$ avoiding $i$. This is at least the unrestricted minimum. Average the four bounds. Circuits stopping early satisfy the same lower bound by monotonicity of $P$. This proves the theorem. $square$

#pagebreak()
== 3. An intrinsic formulation by affine sections
For any vector Boolean function $f$ on $N$ bits define $A_k(f)$ as follows. Choose a nonempty affine subspace of codimension at most $k$, give it the uniform distribution, and find the least expected weighted Hamming error of an affine report there. Take the minimum over all these subspaces. A small value means that at least one large affine section admits a good fit. The definition uses the truth table, the affine input structure and the output loss. It requires no circuit description.

#note[*Theorem 2.* Every circuit of cost at most $k$ has expected error at least $A_k(f)$ on uniform inputs. For the functions of Theorem 1 the bound is exact:
$ A_k(M z)= D_k = min_(abs(S)=n-k) P(S). $]

*General bound.* At the first nonlinear gate fix one nonconstant affine operand, partitioning into two affine halves. On each half the circuit needs one fewer gate. Repeat in affine coordinates on that half. Each final cell has codimension at most $k$ and an affine report. Every cell therefore has conditional error at least $A_k(f)$. Average with the actual cell probabilities. This is the affine restriction argument applied to error on a partition.

*Sharpness.* Fix any nonempty affine section described by $t<=k$ independent affine equations. Consider any affine report on it, extended affinely to the cube. We show its error is at least $D_t$. With no equations this is the affine endpoint. Otherwise solve a first equation for some $x_i$, interchanging the two bits of its pair if needed. Within the section further condition on the value of $y_i$, skipping empty parts.

Each part projects bijectively onto a nonempty affine section in the other pairs. Its codimension there is at most $t-1$ because only the other equations remain. Both the restricted report and the removed contribution are affine there. The conditional distribution is uniform. By induction the error is bounded below by the least price of omitting at least $n-t$ of the other pairs. This is at least $D_t$. Averaging proves the lower bound for every section. For equality, fix to zero one input in each retained pair of an optimal choice and report zero on the resulting section. $square$

*Why the qualification matters.* The AND of three independent bits vanishes on a hyperplane, so $A_1=0$. Its degree is three, so one AND cannot compute it. Equality is special to our family. The affine-section lower bound itself survives every invertible affine recoding of the inputs.

#pagebreak()
== 4. What survives a change of representation?
Call a column active if it is nonzero. Remove inactive pairs when counting $a$, the number of active columns. With positive row weights, Theorem 1 gives
$ C(F)=a. $
The rank of $M$ alone can miss this lower bound by an arbitrary factor. A single parity of all $n$ products has output dimension one and costs $n$ ANDs. For this parity $D_k=(1-2^(-(n-k)))/2$. For the identity matrix and unit weights $D_k=(n-k)/4$. One omitted AND costs a quarter of an expected wrong bit in the latter task.

*Changing coordinates.* Composing with invertible affine input and output maps preserves exact cost by using their inverses for free. Uniform inputs are invariant under affine input bijections. General output mixing can change Hamming loss. For example, one gate on two products leaves cost $1/4$ for the identity. After the invertible change to $(z_1+z_2,z_2)$ the same optimum is possible, but omitting the second product now costs $1/2$. To change the optimum itself, compare the three-bit identity at one gate with the invertible rows $110,011,111$. The first has error $1/2$, the second $7/8$ by Theorem 1.

*Whole-word error.* For $e in FF_2^m$,
$ bold(1)_(e != 0) = 2^(1-m) sum_(b in FF_2^m) bold(1)_(b^top e != 0). $
If $e != 0$, exactly half the masks detect it. Apply Theorem 1 to all linear combinations of reports. A circuit answering the original reports can form these combinations freely. Conversely the optimal retained products supply all combinations through the original output, giving equality. Hence the exact minimum failure probability is
$ min_(abs(S)=n-k) (1-2^(-m) sum_(b in FF_2^m) 2^(-abs("supp"(b^top M) ∩ S))). $
This loss is unchanged by invertible output mixing. The same argument handles any nonnegative weighted list of parity tests on the error.

#note[*Resource accounting.* Let an encoder, processor and decoder use $e,g,d$ charged gates. At expected loss $epsilon$, their combined count obeys
$ e+g+d >= min {k : D_k <= epsilon}. $
Compose the three circuits to prove it. The unrestricted total is sharp by putting every gate in the processor. Imposed interfaces may cost more. Fixed-length wire descriptions, elapsed time and energy are separate resources.]

*Boundary.* With shared raw variables $x y+x z=x(y+z)$ costs one gate. Disjointness is essential. A biased input distribution also changes the affine endpoint.

#pagebreak()
== 5. Discovering a cohomological obstruction
Let $G$ be a finite graph, with edge labels $b$ over $FF_2$. A consistent vertex assignment satisfies $b_(u v)=s_u+s_v$. In graph cohomology the obstruction is the class of $b$ modulo vertex differences. A spanning forest gives coordinates by summing edge labels around each fundamental cycle. Vanishing of all these sums suffices because one propagates vertex labels along the forest and checks the remaining edges.

Let $H$ be this cycle matrix. If edge labels are $b=B z$, then the class in these coordinates is $M z$ with $M=H B$. Computing the whole class therefore costs exactly the number $a$ of nonzero columns of $M$. Changing the forest preserves this number. For one independent product on each edge, $a$ counts exactly the edges on cycles. A single cycle of length $n$ thus gives a one-dimensional obstruction costing $n$ ANDs.

*Decision instead of reconstruction.* Put $r="rank"(M)>0$ and let $J$ be one when the class vanishes. Then
$ max(a,2r-1) <= C(J) <= a+r-1. $

*Proof.* The upper bound computes all active products, applies $r$ independent rows and multiplies the complements. For the first lower bound use the elimination in Section 2, always choosing the branch $L=y_i=0$. The removed product vanishes. If fewer than $a$ gates suffice, the remaining affine circuit would, after zeroing all other pairs, compute $1+x_i y_i$ for a surviving active column. This is impossible.

For the second bound, row reduction gives $r$ pivot coordinates. The product of complements of the independent equations has degree at most $r$ in the $z_i$. Setting all nonpivot coordinates to zero leaves a product of $r$ complements, of degree $r$. Substitution of disjoint bit products doubles that degree. A circuit with $k$ ANDs has Boolean degree at most $k+1$. Indeed replace the first gate by a fresh bit, apply induction, and substitute its quadratic value into the multilinear polynomial, increasing degree by at most one. Thus $k>=2r-1$. $square$

#note[*Same dimension, different costs.* On $r$ triangles use a single product per triangle on one edge, with zeros elsewhere. Class recovery costs $r$ and the vanishing test costs exactly $2r-1$. Alternatively put independent products on every edge. The same graph and cohomology now cost $3r$ gates for recovery. The input map matters.]

The graph test is classically easy. These are exact gate counts for producing and testing the class from its nonlinear raw data. They do not measure general satisfiability or the cost of finding an arbitrary proof of inconsistency.

#pagebreak()
== 6. The optimization problem
*Theorem 3.* Given an explicit binary matrix, a budget and a rational threshold, deciding whether the optimum expected Hamming error is at most the threshold is NP-complete. Unit weights and rows of size at most two suffice. Repeated rows are allowed.

*Proof.* A set $S$ certifies the upper bound by the formula in Section 2. The dyadic numbers have polynomial bit length. For hardness start with a simple graph on $n$ vertices and the CLIQUE parameter $s$. Use one product per vertex, one parity of the two endpoint products per edge, and $n-1-"deg"(i)$ copies of the singleton row at vertex $i$. Every product now occurs $n-1$ times. Set $k=n-s$.

An edge with just one omitted endpoint contributes $1/4$. With both omitted it contributes $3/8$, a saving of $1/8$ relative to two separate incidences. Writing $E(S)$ for the induced edges, the total is
$ P(S) = ((n-1)s)/4 - abs(E(S))/8. $
It is at most $(n-1)s/4 - binom(s,2)/8$ exactly when the omitted vertices form a clique. $square$

Evaluation of the given map and computation of its exact gate count are easy. The hard problem is to allocate a smaller gate budget optimally. The reduction uses the classical densest-subgraph objective. It gives no separation of P from NP.

== 7. Scope and evidence
The gate model, degree bound and affine restriction method have extensive prior art. Our candidate contribution is the simultaneous, weighted, exact approximation formula for these vector outputs, together with the allocation reduction. We found no identical theorem in the targeted search. Priority remains open.

The companion checker enumerates the one-gate possibilities modulo affine terms on six inputs for all 127 nonempty subsets of seven nonzero row masks. For each gate it optimizes each affine readout independently. The same optimum is checked separately over all 126 affine hyperplanes and the full six-bit cube. On four inputs it enumerates joint word errors for the three pairs of distinct nonzero rows. It checks the graph calculation for all 1,024 labelled graphs on five vertices and six budgets. These checks cannot replace the induction.

The Lean companion checks the pivot identities, a pairwise sign sum, its product bound and attainment, then proves that any certified four-way restriction tree is dominated in signed score by a fixed surviving set within budget. Rows may be repeated. Circuit-to-tree reduction, the affine-section theorem, real weights, the cohomology application and hardness are manuscript arguments.

#pagebreak()
== 8. Related work and further tests
- #link("https://arxiv.org/abs/1407.6169")[M. G. Find and J. Boyar, Multiplicative Complexity of Vector Valued Boolean Functions]. Sections 2–3 discuss affine restrictions, nonlinearity, coding bounds for restricted circuits and the degree bound. Their distance questions motivate the present choice of benchmark.
- #link("https://arxiv.org/abs/2612.22834")[G. Braulov et al., Explicit Lower Bounds on Multiplicative Complexity] (preprint). Directional affine dispersers yield stronger exact lower bounds for other explicit functions. We ask for an entire approximation curve for a structured family.
- #link("https://arxiv.org/abs/1403.0417")[M. G. Find, On the Complexity of Computing Two Nonlinearity Measures]. Related computational questions about distances and complexity. Our input is the explicit support matrix of a particular quadratic family.
- #link("https://arxiv.org/abs/1405.7375")[J. D. Biamonte, J. Morton and J. W. Turner, Tensor Network Contractions for \#SAT]. Boolean constraint networks as tensor contractions.
- #link("https://arxiv.org/abs/cs/0604024")[J. Friedman, Cohomology in Grothendieck Topologies and Lower Bounds in Boolean Complexity II]. A restricted example of cohomology applied to lower bounds. Our use of ordinary graph cohomology specifies the output to compute.
- R. M. Karp, #link("https://doi.org/10.1007/978-1-4684-2001-2_9")[Reducibility Among Combinatorial Problems] (1972), for CLIQUE. See also #link("https://arxiv.org/abs/2303.17506")[C. Jones, A. Potechin, G. Rajendran and J. Xu] on Densest $k$-Subgraph.
- K. Adler, #link("https://github.com/keithadler/lean-gct")[lean-gct]. The circuit visualizations prompted this inquiry. We use truth-table semantics. Changing polynomial lifts away from the Boolean cube cannot change our target.

*Tensor and arithmetic interpretation.* A gate is a three-index indicator of its truth table. Contraction over internal indices sums compatible assignments. The copy tensor implements fan-out. In a deterministic acyclic network with inputs fixed, exactly one assignment extends to all wires. Gate counts can change if arithmetic primitives change. For instance XOR is affine over $FF_2$ and has real multilinear lift $x+y-2x y$. A different lift can add $(x^2-x)g$ without changing a Boolean value. Our model fixes the operations that are free.

*Open directions.* Can one characterize overlapping products for which a fixed subset still suffices? What is the exact decision cost between the bounds of Section 5? Which losses besides nonnegative combinations of parity tests admit the same reduction? A change of basis preserves the whole-word test, while a change of the cost of observing individual coordinates may change the best design.
