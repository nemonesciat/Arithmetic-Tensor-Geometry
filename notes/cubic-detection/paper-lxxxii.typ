#set page(width:210mm,height:270mm,margin:(x:23mm,y:23mm),header:context [#set text(size:9pt,fill:rgb("#00675f"))
ARITHMETIC TENSOR GEOMETRY   /   LXXXII #h(1fr) REVIEW DRAFT   ·   #counter(page).display()
#line(length:100%,stroke:.5pt+rgb("#00675f"))])
#set text(font:"Georgia",size:11.4pt,fill:rgb("#142d40"))
#set par(leading:.58em,spacing:.72em)
#show heading: set text(fill:rgb("#00675f"))
#show link: set text(fill:rgb("#00675f"))
#let note(x)=block(width:100%,fill:rgb("#e7f4f1"),inset:10pt,radius:2pt,x)
#let sub(x)=block(above:10pt,below:4pt,text(size:12pt,weight:"bold",fill:rgb("#00675f"),x))
= Countable detection on a cubic form
#text(size:13pt)[Conserved probabilities, commuting projections and determinacy]
#v(3pt)
#text(size:9.5pt)[Ben Krueger · direction and curation #h(1fr) OpenAI Codex · argument, verification and text]

#note[*Abstract.* A symmetric cubic recovers the alternating first-difference graph on a canonical quotient. We construct a family of commuting measurements from the graph. Each measurement conserves total probability in ZF + DC. For this family, the assertion that unavoidable loss can always be detected by countably many tests is equivalent to AD. We prove a restricted degree lower bound and exhibit a normalized law with exact finite realizations but worst-test total variation one from every countable mixture.]

#sub[1   Two statements about lost mass]
Work over ZF with dependent choice. Let $X$ be an outcome set. A row $r$ and a test $D$ are subsets of $X$ meeting in exactly one point $o(r,D)$. A set $A subset.eq X$ specifies which outcomes are allowed. A row loses on a test when this point lies outside $A$. One set $A$ governs all tests.

On $H=ell^2(R)$, where $R$ is the set of rows, let $P_x$ keep precisely those coordinates indexed by rows containing $x$. For each test these orthogonal projections sum strongly to the identity, with finite subsums directed by inclusion. Each coordinate is retained exactly once. Approximate any vector by a finite truncation to see strong convergence. All projections commute, even across tests.

#note[*Conservation.* For every unit vector $v$ and every test $D$,
$ sum_(x in D) norm(P_x v)^2 = 1. $
*Countable detection.* For every $A$, if the loss projections $L_D = sum_(x in D without A) P_x$ have zero common kernel, some countable subfamily already has zero common kernel.]

Here zero common kernel means that every nonzero vector has a positive loss on at least one test. The countable list must work for all vectors. Both statements use the same apparatus. The second makes a substantially stronger demand.

*Main result.* For the row and test system recovered below, countable detection is equivalent to the axiom of determinacy. The projection identity alone is a theorem of the base theory.

#pagebreak()
= Lowering the degree
#sub[2   The cubic and its quotient]
Let $X=NN^NN$. Join distinct sequences when their first unequal digit has even index, starting at zero. Write $E$ for these red edges. Other distinct pairs are blue. On the algebraic direct sum of real vertex and edge coordinates use the cubic
$ F(x,y) = sum_(\{i,j\} in E) x_i x_j y_(i j). $
Each vector has finite support. The finite polynomial is familiar from graph optimization (Lim, Theorem 3.2). We recover its infinite graph after forgetting the coordinate labels and the two summands.

Let $T$ be its symmetric polar form. The edge subspace $Y$ is exactly the locus of vectors $u$ for which the bilinear contraction $T(u,-,-)$ has finite rank. A pure edge vector uses finitely many coordinates. If $x_i != 0$, choose arbitrarily many distinct neighbours $j$ of $i$ outside the vertex support. On vertex rows $j$ and edge columns $\{i,j\}$ the contraction contains a diagonal minor with nonzero diagonal proportional to $x_i$. Every vertex has infinitely many neighbours. This proves the claim.

On $V/Y$ the forms $B_y(u,v)=T(y,u,v)$ for $y in Y$ are well-defined because two edge arguments give zero. Call a nonzero class $u$ null if $B_y(u,u)=0$ for all $y$. Its support $S$ is independent. Define its link to be the common kernel of $B_y(u,-)$ over $Y$.

#note[*Reconstruction.* The null lines with inclusion-maximal links are exactly the vertex lines. Two such lines form an edge exactly when some $B_y$ pairs them nontrivially.]

Indeed the link is spanned by the vertices adjacent to no member of $S$. In the coefficient $u_i v_j+u_j v_i$ at most one summand can be nonzero. For any distinct $i,j$ there is a neighbour of $j$ not adjacent to $i$. Take $i$ for a red pair. For a blue pair, copy $j$ through the first difference and alter its next digit. Thus singleton links are incomparable and a larger independent support has strictly smaller link than each of its singleton links. The construction is invariant under invertible linear transport. It uses auxiliary coordinates and recovers lines in a quotient.

#pagebreak()
= What degree three buys
#sub[3   A lower bound with an explicit interface]
Require a single real homogeneous form on a free vector space, with no extra marking. The output must be an infinite linearly independent family of projective points in a subquotient $W/U$ of the input space. Both subspaces and the family must be invariant under every linear symmetry of the form. Independence means independence of each finite choice of representatives.

#note[*Proposition.* Degree three is minimal in this interface. The lower bound does not address nonlinear parameter spaces, marked bases, systems of forms or nonsymmetric tensors.]

Let $B$ be the symmetric form of a quadratic and $N$ its radical. Every invariant subspace is zero, $N$ or the whole space. To see this, an invariant subspace containing nonradical $x$ contains every $z$ with $B(z,z) B(x,z) != 0$, by reflecting $x$ in $z$. These directions span. Choose one such $z$ by avoiding the finitely many roots along a line between a nonisotropic vector and one pairing nontrivially with $x$. For any $v$, the same conditions hold for $z+t v$ outside finitely many $t$.

Within the radical, given independent $x,y$ there is an ambient coordinate functional combination $f$ with $f(x)=1$ and $f(y)=0$, by a two-coordinate minor. The shear $v arrow.r v+t f(v)y$ preserves $B$. This gives the remaining invariant-subspace assertion and rules out an infinite independent invariant family in $N$. A radical line in such a family would have infinitely many images in a plane if $N$ has dimension at least two.

In the whole space or its quotient by $N$, a nonradical line cannot belong to such a family in infinite dimension. Choose $z$ as above off the line and pick $v$ outside the span of $x,z$. Reflect $x$ in $z+t v$ for all but finitely many $t$. The images project modulo the line of $x$ to distinct directions in a fixed plane, giving infinitely many lines in a three-dimensional space. In the quotient, perform the construction there and lift the reflecting vectors. In finite dimension the conclusion is immediate.

For a linear form use its square. A symmetry of the square preserves the form up to sign, and global negation acts trivially on subspaces and lines. Constants have all linear symmetries. This completes the lower bound.

#pagebreak()
= When detection is countable
#sub[4   The two panel lemmas]
Take rows to be maximal blue families and tests maximal red families in the recovered graph. Under the alternating interpretation a row fixes the even digits as functions of the past, a test the odd digits. For example, two members of a blue family sharing a past cannot prescribe different even digits. Complete unspecified prescriptions by zero and use maximality. Conversely a complete rule gives a maximal family since every violating path conflicts at its first violation. Opposite rules meet exactly once by recursion (Blass).

*Cover lemma.* If one side’s target is contained in the union of the outcome sets of countably many rules for that side, either it can force the target or the other side can avoid it. We recall the argument of Paper LXXX.

Outside the positions where the covered side can force the target, fix the first covering rule. There is a continuation following it from now on, missing the target and never entering a winning position for the covered side. Otherwise follow the rule and switch to a winning witness on first entry, contradicting the starting position. Use countable choice for the relevant finite positions and rule indices. The opponent follows that continuation until the covered side deviates. The deviation cannot enter its winning region, since it could have chosen that child. Advance to the next rule and repeat. Finitely many deviations leave a final path missing the target. Infinitely many violate every covering rule.

#note[*Two consequences.* If no test defeats every row, any countable list of tests is escaped by one row. If no row escapes every test, any countable list of rows is defeated by one test.]

For the first assertion give the odd side the target consisting of the union of the listed tests minus $A$. It cannot force this target. An avoiding row wins against all listed tests. For the second give the even side the intersection of $A$ with the union of the listed rows. A test avoiding this target defeats them all.

#sub[5   Equivalence]
A common nonzero kernel vector exists exactly when some row escapes all the relevant tests. Take a nonzero coordinate, or conversely a row vector. Under AD either there is such a row for all tests or one test has loss projection equal to the identity. Conversely, if neither side wins, the full common kernel vanishes but every countable panel has a surviving row by the first consequence. This contradicts countable detection.

#pagebreak()
= What approximation detects
#sub[6   A maximal gap for countable mixtures]
For a unit vector the loss is $norm(L_D v)^2$. Each vector has countable support by taking the union of its finite magnitude slices. If no row escapes all tests, the second panel lemma gives a single test with loss one for every vector in any prescribed countable collection. This includes any countably supported randomization of rows.

For an undetermined $A$, every countable list of tests can therefore be defeated by a point mass with zero loss, while every countable list of unit vectors suffers total loss on a common test. Random phases cannot change this calculation. In particular, for the loss function on unit vectors and tests, the supremum of the infima is zero and the infimum of the suprema is one.

For a determined set both values are zero if a row escapes, and both are one if a test defeats every row. Thus AD is also equivalent, for this system, to the following identity for all $A$, with $v$ ranging over unit vectors:
$ sup_D inf_v norm(L_D v)^2 = inf_v sup_D norm(L_D v)^2. $
No convex compactness assumption licenses this exchange in advance.

#sub[7   Exact conservation does not fix a representation]
Now prescribe numerical outcome probabilities rather than an allowed set. Give weight $2^(-j)$ to each path beginning $0,j,k$ with $0 <= k < 2^j$ and all later even digits zero. Other paths have zero weight. Every test chooses exactly one $j$ after the opening zero, and contains precisely one such path per $k$. Its total is one.

Take a uniform seed $t in [0,1)$ and prescribe even digits zero except at index two, where the digit is $floor(2^j t)$ after $0,j$. Set unused choices to zero. This realizes all test laws by measurable intervals. For any finite panel with maximum responding index $J$, the uniform grid of $2^J$ left endpoints realizes that panel exactly by a finite mixture of rows.

#note[*Separation.* Every unit vector in the row space has supremum total variation distance one from this law over all tests, despite exact finite-panel agreement being possible.]

Indeed put at least $1-epsilon$ of the row mass on $K$ rows for some finite $K$. Take a test responding with $j$ so large that $K slash 2^j < epsilon$. The outcomes of those rows have target mass at most $K slash 2^j$. Their actual mass gives distance at least $1-2 epsilon$. Let $epsilon$ decrease to zero. This is a supremum and need not be attained.

The continuous model also has a commuting realization on $L^2[0,1)$ with constant unit vector and multiplication by the interval indicators for outcomes (empty for zero weights). Thus the obstruction concerns the particular atomic row representation. It is compatible with an ordinary classical random seed.

#pagebreak()
= A boundary for conservation
#sub[8   Why the additional law is substantial]
On a separable Hilbert space, countable detection for arbitrary projection families is elementary. The open sets of unit vectors with positive loss cover the sphere if the common kernel is zero. A countable base and countable choice give a countable subcover. A related countable supremum argument for projections under a faithful normal state appears in Jenčová and Petz.

The row space here is nonseparable. There are at least continuum many rows, for example by fixing the even digits to a binary sequence. On a general uncountable coordinate space the individual one-coordinate projections already refute unrestricted countable detection. Our principle applies only to the particular families generated by one common allowance $A$ on the recovered graph.

For a direct separation under full choice, well-order the rows and tests, each of cardinality continuum. Each family is coded by a rule on countably many finite histories, and fixed digit sequences give the lower bound. Enumerate both lists in parallel through the initial ordinal of that cardinality. At each stage select a fresh point from the current row to exclude and another fresh point from the current test to include. Each has continuum many paths and fewer have been used. This gives an undetermined set while the projection identity still holds.

Another formulation uses finite unions of loss events. If loss is unavoidable, the projections onto these unions converge strongly to the identity as finite panels increase. Countable detection asks for a sequence of finite panels doing the same. Covering the support of a finite truncation proves net convergence. Increasing finite unions of a countable cover give the sequence. Conversely convergence on each basis vector implies coverage by the sequence.

#note[*Scope.* The extra law is a sequential witness requirement. Ordinary conservation follows from a partition and holds even when determinacy fails. No noncommuting measurements, physical selection rule or quantum advantage is needed.]

#sub[9   Sources and checks]
#text(size:9.6pt)[
#link("https://doi.org/10.1515/9781400881970-014")[D. Gale and F. M. Stewart, _Infinite Games with Perfect Information_ (1953), classical background for §§4 and 8.] \
#link("https://arxiv.org/abs/1303.7455")[L.-H. Lim, _Self-concordance is NP-hard_, Theorem 3.2, equation (3.2), after Nesterov.] \
#link("https://sites.lsa.umich.edu/ablass/wp-content/uploads/sites/1471/2025/10/sll.pdf")[A. Blass, _Some Semantical Aspects of Linear Logic_, p. 22.] \
#link("https://arxiv.org/abs/quant-ph/0405178")[A. Wilce, _Topological Test Spaces_.] \
#link("https://arxiv.org/abs/math-ph/0412093")[A. Jenčová and D. Petz, _Sufficiency in quantum statistical inference_, Lemma 2 and proof.] \
#link("https://arxiv.org/abs/1102.0264")[S. Abramsky and A. Brandenburger, _The sheaf-theoretic structure of non-locality and contextuality_.] Their global-section question motivates comparison. Here all projections commute and finite families have a classical model. \
#link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/tree/main/notes/thin-blockers")[ATG LXXX, §§2–4] and #link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/tree/main/notes/quartic-tests")[LXXXI, §§3–5] supply the earlier covering and load arguments.]

#text(size:9.5pt)[The companion Lean module checks the link criterion, coefficient calculation, conditional detection equivalence, mask identities and final variation inequality. The cubic quotient, degree lower bound, panel lemmas and analytic reductions are written arguments. Review draft. No priority claim.]
