#let ink=rgb("#142f40")
#let sea=rgb("#006965")
#let rust=rgb("#a54020")
#set page(width: 179mm,height: 248mm, margin:(x:17mm,top:19mm,bottom:19mm),header:context [
#set text(font:"Arial",size:8pt,fill:sea)
ARITHMETIC TENSOR GEOMETRY #h(1fr) INTERACTION TENSORS    /    III
#v(-4pt)
#line(length:100%,stroke:0.5pt+sea)
],footer:context [
#set text(font:"Arial",size:8pt,fill:ink)
Research draft    ·    28 December 2026 #h(1fr) Admissible contraction     /     #counter(page).display()
])
#set text(font:"Libertinus Serif",size:11pt,fill:ink,lang:"en")
#set par(justify:true,leading:0.56em,spacing:0.76em)
#set heading(numbering:"1.")
#show heading.where(level:1):set text(size:16pt,fill:sea)
#show heading.where(level:2):set text(size:12pt,fill:ink)
#show link:set text(fill:sea)
#let tag(s)=text(fill:sea,weight:"bold",s)
#let shade(body)=block(width:100%,inset:9pt,fill:rgb("#edf4f1"),body)
#text(size:25pt,weight:"bold")[Admissible contraction]
#v(2pt)
#text(size:13.3pt,fill:sea)[Positive realization costs and the cohomology of compatible samples]
#v(4pt)
#text(size:9pt)[Ben Krueger proposed the questions and directed the investigation. OpenAI Codex developed the arguments, exposition and computations. Research draft for review.]

Three measurements $A,B,C$ are observed in pairs. Each pair is recorded twice. Where two records overlap, their lists of observed values agree up to permutation. Follow a row of the first record through the second and third, and then back to the first. It may return to a different row.

#image("holonomy.svg",width:100%)
#text(size:9.4pt)[*Figure 1.* Columns list joint outcomes in the indicated order. A line identifies equal values on the shared measurement. In the second system $A=B$ and $B=C$ while $C!=A$. Each overlap determines a unique bijection. The last column repeats the first.]

The distinction survives after all three individual distributions have been made identical. In a larger sample the bijections themselves need no longer be unique. The question is whether they can be chosen simultaneously so that every row returns to itself around every loop.

This paper treats the common random variable of a positive contraction as a collection of such rows. Its first result identifies the maximum number of rows fixed by transport with an integer packing problem. On replication, the fixed proportion converges to the noncontextual fraction. At a specified denominator an additional arithmetic obstruction remains.

The second part determines when the deterministic realization of a binary correlation is unique. Signed graphs on the Fourier support give the dimension of its space of realizations. When that dimension vanishes, a matching calculates the saving permitted by private randomness. Finally, for complete-graph interactions, a cyclic assignment of parities attains the smallest possible uniform sample even when deterministic weights are far from unique.

= Positive realizations

Let $V$ be a finite set of measurements with finite outcome sets. A cover $cal(C)$ specifies the jointly observable subsets, or contexts. Write $Omega$ for the Cartesian product of all outcome sets, $Omega_C$ for the product on $C$, and $p_C$ for the observed probability distribution on $Omega_C$. The family is compatible when the distributions agree upon restriction to every overlap. A global assignment $omega$ supplies one outcome for every measurement. Its restriction to $C$ is written $omega|_C$.

The marginal matrix $M$ has a column for each assignment and a row for each event $(C,a)$. Its entry is one if $omega|_C=a$ and zero otherwise. In a global probability model
$ M w=p, quad w>=0. $
Summation over any context gives $sum_omega w_omega=1$. In a Bell experiment the measurements are the individual setting choices at the separated sites, and a context chooses one setting per site. A column of $M$ specifies the entire deterministic response table. Thus feasibility is exactly Bell locality under a common random source independent of the settings and no communication between parties [1].

#tag[Three costs.] Let $D(p)$ be the smallest support of such a weight vector. Let $U(p)$ be the least positive integer $N$ such that $M z=N p$ with nonnegative integer $z$. Rows may repeat. Write $K(p)$ for the fewest shared states in a Bell realization with independent private randomness conditional on the shared state,
$ p(a|x)=sum_(j=1)^K w_j product_i P_(i,j) (a_i|x_i). $
The weights are arbitrary probabilities here. Impossible costs are infinite. Then $K<=D<=U$. Private randomness can be sampled in advance for every local setting, proving equivalence of the two real feasibility problems. It may increase the shared alphabet. The notation $U$ always charges for uniform deterministic rows, with no private randomness. It does not require the sample size to be a power of two.

A local rational table has finite $U$, since a nonempty rational probability polytope has a rational vertex. A vertex uses at most $"rank"(M)$ columns, giving a bound for $D$. A fixed denominator need not work. Even for one biased bit, arbitrary weights and equally likely rows have different costs.

#tag[Ordinary linear obstruction.] A signed solution requires $p$ to vanish in the cokernel of $M$. For the compatible tables here a signed lift always exists. To see this integrally for counts, choose a baseline outcome at every measurement. For each partial pattern of specified nonbaseline outcomes lying in a context, record the marginal count of that pattern, including the total for the empty pattern. Compatibility makes these numbers well defined. Fill unspecified pattern counts by zero. Möbius inversion on extensions of patterns gives signed weights for assignments whose remaining entries are baseline. Summing reverses the inversion and recovers the prescribed measurements. Thus the unrestricted additive test also succeeds modulo every integer.

= Transport of positive samples

Suppose $N p$ is integral. At each context list its $N$ observed rows, including repetitions, in any order. Join pairs of contexts having nonempty overlap. For simplicity take this graph connected. One can add edges with empty overlap between components, along which every matching is allowed. An admissible oriented edge $C -> D$ carries a bijection of the lists preserving their restrictions to $C ∩ D$. Reverse edges carry inverse bijections. Compatibility ensures that each edge has choices.

Choose numberings by $1,...,N$ at the vertices. With $S_N$ the symmetric group the edge labels now lie in $S_N$. A renumbering $h_C$ changes a label by
$ g_(D C) mapsto h_D g_(D C) h_C^(-1). $
As the base is a graph with no filled triangles, every edge system is a nonabelian degree-one cocycle. The quotient by vertex changes of frame is the pointed set $H^1(G;S_N)$. Here the labels represent permutations of samples. They do not act on the underlying measurement names.

Let $cal(H)_N (p)$ denote the subset of classes obtained by admissible choices. Reordering a list also reorders its outcome labels. Consequently the subset is independent of the initial lists. It need not be a singleton. The distinguished class is represented by identity permutations.

#shade[*Theorem 1 · Positive lifting.* A realization by $N$ equally likely deterministic rows exists if and only if $cal(H)_N (p)$ contains the distinguished class. A rational model has a positive real realization if and only if this occurs at some multiple of its least common denominator.]

*Proof.* Given global rows, order the context lists by their common row labels and take identity permutations. Conversely, triviality permits consistent row numbers throughout the graph. To construct them, transport a numbering along a spanning tree. Every remaining edge closes a loop, whose product is identity. Every row then agrees on each shared measurement. Its context entries therefore glue to a global assignment. The second assertion follows by clearing denominators of a rational solution. $square$

The obstruction is the exclusion of a point from a *set* of admissible classes. A nontrivial loop for one arbitrary matching is insufficient. If all measurements are constant, even a concealed permutation of identical copies may produce nontrivial transport. The identity matching remains available.

In §1 an abelian quotient allowed negative weights. Here the symmetric group retains the identities and multiplicities of actual copies. The use of a graph is deliberate. Filling the loops before testing them would impose part of the desired conclusion by definition. This construction concerns finite empirical samples and is distinct from transport on spaces of outcome distributions [4–6].

== Quantifying the obstruction

For a chosen root let $F(g)$ be the number of rows fixed individually by every based loop product. This is the number of common fixed points of the holonomy group, independent of root. A family of permutations may have individual fixed points without a common one. Define
$ H_N (p)=max_(g " admissible") F(g). $
The following equality eliminates the search over permutations.

#tag[Theorem 2 · Fixed rows and positive packing.]
$ H_N (p)=max {sum_omega z_omega ∣ z in bb(Z)_(>=0)^Omega, M z<=N p}. $
*Proof.* Each common fixed point transports independently of the path. Its images give a single global row. Bijectivity keeps distinct starting copies distinct at every context, producing a packing. Conversely remove the chosen global rows from all the lists. Their copies can be matched consistently along every edge. The remainders have equal multiplicities on each overlap, because the same global rows were removed on both sides. Complete each matching independently on those remainders. This fixes at least the prescribed number of rows. $square$

Let $alpha$ be the maximum of $sum w_omega$ for real $w>=0$ with $M w<=p$. This is the noncontextual fraction of Abramsky, Barbosa and Mansfield [2]. Its complement is the contextual fraction. In the dual problem one minimizes $p^⊤ y$ subject to $y>=0$ and $M^⊤ y>=bold(1)$. A dual price system must charge at least one to every global assignment. This provides a certificate independent of any choice of matching.

#tag[Corollary 2.1 · Replication.] For admissible sample sizes $N$,
$ 0<=N alpha-H_N (p)<s, $
where $s$ is the support size of any positive-mass optimal packing. If $alpha=0$ the gap is zero. For rational data the gap vanishes on an infinite arithmetic progression and is eventually periodic over multiples of the table denominator.

*Proof.* Round down each entry of $N w$ for an optimal packing. This preserves feasibility and loses less than one per positive entry. For rational data choose a common multiple $L$ of the table denominator and the denominators of an optimal rational packing. Then $H_L=L alpha$. Juxtaposing lists gives $H_(N+L)>=H_N+H_L$. Along each residue class modulo $L$ the gap decreases weakly, and any strict decrease is at least one because $L alpha$ is integral. Thus the gap stabilizes in each class. $square$

It follows that $H_N/N -> alpha$. At fixed sample size the lost proportion decomposes exactly as
$ 1-H_N/N=(1-alpha)+(N alpha-H_N)/N. $
The first term survives replication. The second is a finite arithmetic deficit. A trivial limiting obstruction need not give a trivial class on the smallest lists.

= An arithmetic obstruction which disappears

Consider four possible settings at each of two sites. Identical settings always give identical fair bits. Distinct settings give two independent fair bits. In a local product response at a given shared state let the two probabilities of one at the same setting be $u,v$. Zero probability of disagreement forces $u(1-v)+(1-u)v=0$, hence $u=v in {0,1}$. Thus private randomness cannot help. Every shared state carries one common four-bit string.

At denominator four, each distinct pair must display all four outcomes once. Any two global rows in a packing must differ in at least three positions, since agreement on two repeats a pair. Three strings would require at least nine total pairwise differences. A binary coordinate contributes at most two, giving at most eight. Two complementary rows fit, so $H_4=2$.

At denominator eight, take all even-parity strings. Each pair appears twice in each configuration. At denominator twelve use all strings of weights one and two, with two copies of $1111$. Each coordinate then has six ones and every pair has three joint ones. These samples concatenate. The exact feasible sizes are all multiples of four starting at eight, since each integer at least two is a sum of twos and threes. This is the four-variable pair-marginal phenomenon familiar from nonnormal binary graph models [7].

#tag[Arbitrary positive weights.] In sign coordinates $z_i=±1$, uniform means and pairwise independence imply by Fourier inversion that every joint density has the form
$ 16 p(z)=1+(product_i z_i)(b+sum_i a_i z_i). $
On a fixed parity $e=±1$, antipodal pairs $z,-z$ have combined scaled mass $2(1+e b)$. If $abs(b)<1$ all eight pairs over the two parities contribute. If $abs(b)=1$, the four pairs on the vanishing side force $a dot z=0$ there. That parity half spans $bb(R)^4$ since its coordinate columns are orthogonal. Hence $a=0$ and all eight strings on the other side contribute. Nonnegativity excludes larger $abs(b)$. Therefore
$ K=D=U=8, quad H_4/4=1/2, quad alpha=1. $
The deficit at four is entirely arithmetic. The obstruction is present even though the conditional probabilities themselves require only two binary digits.



= From interaction tensors to a signed graph

Return to the family in Paper II. At each of $n>=2$ sites the setting and the outcome are bits. A phase $f:bb(F)_2^n -> bb(F)_2$ has sign $g=(-1)^f$. The observed table and normalized Walsh coefficients are
$ p(a|x)=2^(-n)(1+t g(x)(-1)^(sum_i a_i)), quad hat(g)(s)=2^(-n) sum_x g(x) (-1)^(s dot x). $
The mixed Boolean coefficients of orders at least two specify the interaction up to an affine addition. Such additions change local outcome labels. The sign spectrum is translated and possibly reversed. These operations preserve the three costs.

Set $L=sum_s abs(hat(g)(s))$. A deterministic global assignment has slope $s$, offset $b$, and returns $a_i=b_i+s_i x_i$. Its product of signs is $(-1)^(sum b_i) (-1)^(s dot x)$. Thus locality requires $t L<=1$. Conversely a convex combination of signed characters can be extended to the full probability table by choosing the offsets uniformly at fixed parity. This is the full-correlation criterion [3]. We work at its boundary $t=1/L$.

Let $S$ be the support of the Walsh transform. Write $sigma_s="sgn"(hat(g)(s))$ and $p_s=abs(hat(g)(s))/L$. Equality in the triangle inequality forces every global realization to use exactly these slope masses, and only offsets satisfying $(-1)^(sum b_i)=sigma_s$. The remaining question is how to distribute the mass within each parity fibre. The uniform choice, assigning $p_s/2^(n-1)$ to each permitted offset, is strictly positive on the entire allowed set.

== A dimension formula

For a nonempty proper set $T$ of sites define
$ u_T (s)=sum_b w_(s,b) (-1)^(sum_(i in T)b_i). $
The proper output correlators vanish. Fourier inversion in the settings indexed by $T$ therefore requires
$ sum_(s : s_T = a) u_T (s)=0 quad "for every " a. $
On the allowed offsets $u_(T^c) (s)=sigma_s u_T (s)$. Its marginal condition is
$ sum_(s : s_(T^c)=b) sigma_s u_T (s)=0 quad "for every " b. $
Construct a bipartite graph $G_T$ with vertex sets the occurring restrictions $s_T$ and $s_(T^c)$. Each slope supplies an edge with sign $sigma_s$. The two equations are its signed incidence equations, up to a choice of vertex signs. Call a component balanced when the product of signs around every cycle is positive. A tree is balanced.

#shade[*Theorem 3 · Rigidity.* Let $b_T$ count balanced components and $v_T$ count vertices. The affine dimension of the polytope of deterministic weight vectors at the threshold is
$ sum_(T | T^c) (abs(S)-v_T+b_T), $
with one representative of each unordered proper bipartition. The realization is unique exactly when every component in every such graph is a tree or a single cycle with negative sign product and possibly attached trees.]

*Proof.* A dependence between the incidence rows assigns vertex scalars satisfying $l_a+sigma_s r_b=0$ on every edge. A spanning tree determines all values from a single scalar. A negative cycle forces that scalar to vanish over the reals. Hence the dimension of the edge kernel is $abs(S)-v_T+b_T$, the usual signed incidence rank calculation [8].

On a fixed parity fibre, the characters indexed by complementary subsets agree up to $sigma_s$. Choosing one per complementary pair gives a basis of functions on that fibre. Indeed products of distinct chosen characters have zero average there. The constant coefficient is fixed by the slope mass. All other coordinates occur in precisely the independent blocks above. Output moments determine the entire distribution by Fourier inversion. Since the uniform solution is strictly positive on its support, all sufficiently small perturbations in these kernels are feasible. The dimension formula follows. A connected component has zero kernel exactly in the two stated cases. $square$

A useful consequence is that a balanced square on two freely varying slope bits rules out rigidity. Choose a cut separating these bits. The square then carries a nonzero incidence flow. A component containing that square may have other cycles of either sign.

= Exact costs when the weights are rigid

Form a second graph $Q$ on $S$ by joining slopes at Hamming distance one. Let $nu$ be the size of a maximum matching, and $B$ the least common multiple of the reduced denominators of the $p_s$. The threshold table is rational since $g$ is a sign vector.

#tag[Theorem 4 · Three costs.] If Theorem 3 gives dimension zero, then
$ D=2^(n-1) abs(S), quad U=2^(n-1) B, quad K=2^(n-1)(abs(S)-nu). $

*Proof.* The unique vector is the uniform choice within each slope. Its support gives $D$. If a uniform sample of size $N$ represents it, all $N p_s / 2^(n-1)$ are integers. Summing first shows $2^(n-1)$ divides $N$, and then $B$ divides the quotient. The converse follows by repetition.

For the private-randomness cost, refine each product response by sampling the two potential outputs at every site independently according to its local probabilities. Every resulting assignment of positive weight must be allowed by the threshold face. At one site both settings cannot be random, since varying both could change its offset without changing its slope, violating the prescribed parity. If two sites each had a random setting, varying the two bits independently would produce a square of slopes whose four signs have product positive. This contradicts rigidity. Each shared state therefore covers at most two deterministic atoms.

Two atoms can be combined precisely when they differ at just one local setting. This requires adjacent slopes, and for each such pair of slopes there is a perfect pairing of their parity fibres. Keep all other offsets fixed and choose the remaining one to give the required parity. The two deterministic responses at the changed site differ at exactly one setting. Any desired positive weights can be merged by a biased coin there.

The minimum number of edges and singletons covering the atoms is their count minus the maximum matching size. Indeed one can assign each covered vertex to one chosen set and discard unused entries, leaving disjoint pairs and singletons. A matching on $Q$ lifts to $2^(n-1)$ times as many disjoint pairs. Conversely $Q$ is bipartite by slope parity. By the bipartite matching theorem it has a vertex cover of size $nu$. Taking all atoms above that cover meets every atom edge. These bounds coincide. $square$

The costs distinguish the multiplicity of a contraction, the denominator needed to sample it and the part of its randomness that must be shared. In the rigid case private randomness saves at most a factor of two.

== Two families at visibility one half

Split the sites into two nonempty blocks $A,B$ and take the phase
$ f(x)=(sum_(i in A)x_i)(sum_(j in B)x_j). $
The four slopes are $0,1_A,1_B,1_(A union B)$ with equal masses and signs $+,+,+,-$. If a cut splits a block, one side of the cut sees both slope labels whenever the other block is wholly on that side. More generally every cut except $A|B$ has a side meeting both blocks, hence an injective projection on slopes. Its graph is a forest. The exceptional cut gives one negative square. Thus the weights are rigid.

#image("signs.svg",width:100%)
#text(size:9.4pt)[*Figure 2.* The first two graphs are the exceptional cuts for a star and a complete bipartite graph on two pairs. Red marks a negative entry. The third is a balanced square within the four-site clique spectrum, shown after sign changes at vertices. Its nonzero flow permits different deterministic weights.]

In both families $D=U=2^(n+1)$. If either block is a singleton, the slope graph has a perfect matching and $K=2^n$. If both blocks have size at least two, there are no adjacent slopes and $K=2^(n+1)$. Thus equal interaction order, Bell threshold, deterministic cost and uniform cost still allow different private-randomness savings. The star with four sites needs 16 shared states. The two-pair graph needs 32.


= The complete graph at its local threshold

Let $q(x)=sum_(i<j)x_i x_j$, $h=floor(n/2)$, and $g=(-1)^q$. The incidence calculation for four parties gives dimension 48. Indeed all sixteen slopes occur. At each of the seven cuts the signed graph is complete bipartite and unbalanced, since the two bits on opposite sides give a negative square. The four singleton cuts each contribute $16-2-8=6$ and the other three cuts contribute $16-4-4=8$.

#tag[Theorem 5 · Optimal uniform realization.] At visibility $t=2^(-h)$ the complete-graph table satisfies
$ U=2^(n+h). $
The construction uses distinct rows. When $n$ is even it also gives $K<=2^(n+h-1)$. When $n$ is odd, $K=D$.

*Lower bound and spectrum.* The normalized cells are $(2^h ± 1)/2^(n+h)$, so the denominator is necessary. Write $r(s)=sum s_i$ in the binary field. The polarization matrix of $q$ sends $u$ to $u+r(u) bold(1)$. Its kernel is trivial for even $n$ and generated by the all-one vector for odd $n$. Squaring the normalized Walsh transform gives
$ hat(g)(s)^2=2^(-n) sum_(u in ker A) (-1)^(q(u)+s dot u). $
This follows by grouping the double sum according to the difference of the two inputs. Consequently the supported slopes are all slopes for even $n$ and those of parity $h$ modulo two for odd $n$. In either case there are $2^(2h)$ equally weighted slopes, with Walsh magnitudes $2^(-h)$.

For every even-weight vector $u$, changing variables by $u$ in the Walsh sum gives
$ hat(g)(s+u)=(-1)^(q(u)+s dot u) hat(g)(s). $
The same multiplier relates $(-1)^(q(s+u))$ to $(-1)^(q(s))$. Therefore on the support
$ sigma_s=(-1)^(q(s)+k_(r(s))) $
for a constant bit per supported parity. Each bit is determined by one representative Walsh coefficient. One must allow both constants in even dimension. At four sites they differ.

== A cyclic parity construction

Partition the $n$ sites into $h$ blocks, all pairs except for one triple when $n$ is odd. Draw a supported slope $s$ uniformly. In each block $j$ let $r_j$ be its slope parity, $a_j$ its first slope bit and $q_j$ its internal quadratic phase. Conditional on the block parities the $a_j$ are independent fair bits. Interpret $j+1$ cyclically. Set
$ c_j=q_j+a_j+a_(j+1)+1_(j=1) (k_(r(s))+sum_(i<l)r_i r_l). $
In block $j$ draw the offset vector uniformly with parity $c_j$, independently between blocks given $s$. Summing the $c_j$ cancels each distinguished bit twice and includes every quadratic term once. Thus the full parity is correct.

To check the proper marginals consider the output sign product over a nonempty proper set of sites. If it cuts a block, averaging its offsets gives zero. Otherwise the set is a union of whole blocks, indexed by a nonempty proper set $J$. Choose $j in J$ with $j+1$ outside $J$. Conditional on all block parities and all slopes inside $J$, the bit $a_(j+1)$ is still fair. It enters the selected parity exactly once. All other outside distinguished bits can be fixed. The selected output moment again vanishes. For $h=1$ only the first case occurs.

There are $2^(2h)$ choices of slope and $2^(n-h)$ choices of offset given each slope. They give distinct deterministic assignments and the required uniform sample. For even $n$ toggle the second slope bit of the first pair. Only $c_1$ can change, since all distinguished bits stay fixed and all cross terms are assigned to the first pair. Adjust the second offset bit accordingly. The resulting involution pairs atoms differing at one local setting. This gives the stated bound for $K$. For odd $n$ all slopes have the same parity. A private random setting would produce adjacent supported slopes upon deterministic refinement, which is impossible. $square$

#align(center)[#table(columns:5,stroke:none,align:center,inset:(x:8pt,y:4pt),fill:(x,y)=>if y==0 {rgb("#e6f0ed")},
[Sites], [Threshold], [Uniform offsets], [Optimal $U$], [Saving],
[4], [$1/4$], [128], [64], [2],
[5], [$1/4$], [256], [128], [2],
[6], [$1/8$], [2,048], [512], [4],
[8], [$1/16$], [32,768], [4,096], [8])]
The uniform-offset construction spends $2^(n-1)$ choices at each slope. Here the block equations save a factor $2^(h-1)$. This is an exact statement about uniform samples. An unequal collection of positive weights need not obey the same denominator bound.

== Bounds without uniqueness

Every supported slope needs an atom. Moreover each deterministic atom disagrees with the preferred phase for some setting, since $q$ is nonaffine. Its mass is at most the probability of a less likely cell, $(2^h-1)/2^(n+h)$. As the slope mass is $2^(-2h)$ this yields
$ D>=2^(2h) ceil(2^(n-h)/(2^h-1)). $
For even $n$ a product state refining into multiple slopes must allow a coordinate square if it randomizes at two sites. Such a square has negative sign product in the clique when the dual quadratic coefficient on that pair is one. The parity-dependent correction $k_(r(s))$ is affine on the two possible parities and cannot change the product. Hence each state refines to at most two atoms and $K>=D/2$. At four sites these arguments give $32<=D<=64$ and $16<=K<=32$. The exact unequal-weight minima for this example are left open here.

== A support formula for nonrigid cliques

For the clique one can retain an exact optimization formula for $K$ even when the weights move. Let $W$ be the deterministic polytope at the threshold. For $w in W$ form a graph $R_w$ on its positive atoms by joining those whose response tables differ at exactly one setting of one site. Then
$ K=min_(w in W) (abs("supp" w)-nu(R_w)). $
Indeed the negative-square argument above applies to any refined product response. Every such refinement gives a cover by edges and singletons of the support of its own weight vector. Conversely a matching lets one merge the matched pairs with their actual weights, leaving the remaining atoms unchanged. This argument does not depend on equal weights.

The minimum need only be sought at vertices of $W$. To prove this, constrain every zero coordinate of $w$ to remain zero. The resulting nonempty face contains a vertex. As vertices of the support graph are deleted, each deletion can reduce the matching size by at most one. Consequently the objective cannot increase. The same face argument reduces the computation of $D$ to vertices. Uniform cost $U$ involves denominators and does not follow from this monotonicity.

In particular, a finite exact procedure is to solve the two sets of incidence equations at each complementary pair as a single stacked system, reconstruct the offset weights by Fourier inversion and intersect the affine fibre with the nonnegative orthant. At dimension $d$, choose $d$ independent active zero constraints, solve and reject negative candidates. Evaluate the matching at each remaining vertex. This procedure may be expensive even for small graphs. It separates the linear incidence calculation from the discrete choice of a support.

#shade[*A distinction between objectives.* The existence of a positive contraction is a convex feasibility question. At fixed weights a private-randomness saving for the clique is a graph matching question. Choosing the weights as well requires a search over faces. Minimizing the denominator instead asks when a dilation contains a lattice point.]


= A quantitative obstruction beyond the local threshold

For the four-party clique let $t=1/2$. The normalized Bell functional $2^(-4) sum_x g(x) E(x)$, with $E$ the product expectation, is at most $1/4$ on local tables and at most one on all tables. A packing of mass $alpha$ leaves a nonnegative remainder of mass $1-alpha$ per context. The functional therefore gives
$ 1/2<=alpha/4+1-alpha, quad alpha<=2/3. $
The table at one half is exactly two thirds of the threshold table and one third of the unit-visibility table. Thus $alpha=2/3$. The second term serves as a nonnegative remainder. It need not be quantum realizable.

At denominator 96 use the 64 threshold rows of Theorem 5 and 32 residual rows per context. Within each residual context the eight outcomes of preferred parity each occur four times. By Theorem 2 precisely 64 rows can simultaneously return around every loop. This is the smallest denominator attaining the limiting fraction, since all sample sizes are multiples of 32 and $2N/3$ must be integral.

For comparison the additive equations admit signed integer weights already at 32. Their feasibility persists modulo every integer. The transition from signed sums to consistent positive copies changes the obstruction. On the other hand the signed representation still gives a useful bound on negative mass. At one half the minimum signed absolute mass is two by the Fourier calculation in Paper II, so the minimum negative mass is one half. The contextual fraction is one third. They measure different optimizations.

= Transport for arbitrary real probabilities

A list of equally likely rows exists only for rational frequencies. The same geometry admits an exact real version. Replace an $N$-element list by the half-open unit interval. At context $C$, partition it into intervals of lengths $p_C (a)$ labelled by $a$, omitting zero lengths. Allow a finite subdivision into half-open intervals at any stage.

Let $Gamma$ be the group of interval exchanges, bijections of $[0,1)$ that are translations on finitely many half-open subintervals. The inverse is obtained by exchanging the image pieces back. To compose two elements, cut the first partition at the preimages of the second partition's endpoints. This also proves that every product preserves length. For an edge choose an element of $Gamma$ carrying each point to a point with the same observed overlap. Such exchanges exist, since unions of intervals of equal total length can be split and matched in order.

As before, write $cal(H)_Gamma (p) subset.eq H^1(G;Gamma)$ for all admissible classes. Reframing a vertex transports the labels and their possibly subdivided intervals. All presentations with the same label lengths are equivalent by such a change of frame.

#shade[*Theorem 6 · Real positive lifting.* The maximum length of the simultaneous fixed set of the loop transports is exactly $alpha$. In particular a real positive global distribution exists if and only if the distinguished class belongs to $cal(H)_Gamma (p)$.]

*Proof.* It suffices to take the finitely many fundamental loops of a spanning tree. Each loop product fixes exactly the pieces on which its translation is zero. Their common fixed set is a finite union of half-open intervals. Subdivide this set further at every change of the transported context labels along the tree paths. On each piece the labels glue to a particular global assignment. Give that assignment the length of the piece, adding lengths when assignments recur. The transport into each context is injective and preserves length, so this is a feasible packing.

Conversely, for each assignment of an optimal real packing reserve in every context a subinterval of its weight inside the appropriate outcome interval. The capacity inequalities make this possible. Match these pieces on every edge by translation in the common internal coordinate. Every loop acts identically on each reserved piece. Match the remaining intervals independently by overlap, as their residual lengths still agree. This proves attainment. A finite union of half-open pieces with total length one leaves no nonempty complementary piece. Thus full fixed length is equivalent to triviality. $square$

When the class is trivial, take a frame in which all edge maps are identity. The common refinement of the transported context partitions then labels points by global assignments. Merge all pieces with the same assignment. The least number of positive-length labels over such frames is $D$, by this construction and its converse from a probability vector. With equal grid cells and only permutations of these cells, the least feasible grid size is $U$.

This provides two levels of the same obstruction. The bijections permuting $N$ equal intervals by translation form a subgroup isomorphic to $S_N$. Subdivision admits additional transports, since pieces of formerly identical rows may be matched separately. For the pair example this strictly enlarges the feasible set. For the nonlocal clique at one half, even arbitrary real subdivisions leave at least one third of the interval outside the common fixed set.


= Interpretation and remaining problems

The three papers have successively imposed additional requirements on a contraction. The first considered free arithmetic channels and reduction at finite precision. The second retained the boundary labels of separated observers. Here a positive coefficient at finite sample size has an individual identity as a row. The freedom to permute copies changes additive compatibility into a problem of simultaneous transport.

The interval construction gives a complete criterion for real probabilities. For rational data the permutation criterion is complete after replication. Its numerical refinement converges to the linear-programming measure of contextuality. The gain is interpretive and arithmetic. Enumerating the allowed matchings can be far more expensive than solving the linear program. No claim of an efficient general algorithm follows.

The weakest point of the cost theory is the passage from rigid to nonrigid weights. In the signed graphs, cycle flows describe all infinitesimal changes inside the deterministic fibre. Positivity limits how far one can move before a weight reaches zero. Minimizing support requires several such boundary conditions at once. The four-party clique already separates this problem from the uniform one. Its 48-dimensional affine fibre and its explicit 64-row sample supply a finite test for subsequent work.

There is an earlier cohomological answer to the extension problem. Roumen [6, Theorem 10.5] characterizes extension of a state along an injective effect-algebra morphism by membership in the precone of an order-cohomology connecting map. Here the coefficient groups instead record rearrangements of observed copies, and one optimizes over admissible classes. The proof includes no equivalence of those cohomology theories and no comparison with synthetic arithmetic cohomology.

= Sources and verification

#let ref(n,url,title,body) = block(breakable:false,[
#text(size:10pt)[#strong(n) #link(url,title) #body]
])
#ref("[1]","https://arxiv.org/abs/1102.0264",[S. Abramsky and A. Brandenburger, _The Sheaf-Theoretic Structure of Non-Locality and Contextuality_ (2011).],[Global sections, no-signalling and signed extensions.])
#ref("[2]","https://arxiv.org/abs/1705.07918",[S. Abramsky, R. S. Barbosa and S. Mansfield, _The contextual fraction as a measure of contextuality_ (2017).],[The real positive packing and dual witness are established results. The finite-row problem retains integrality.])
#ref("[3]","https://arxiv.org/abs/quant-ph/0102024",[R. F. Werner and M. M. Wolf, _All multipartite Bell correlation inequalities for two dichotomic observables per site_ (2001).],[Full-correlation polytope in Fourier coordinates.])
#ref("[4]","https://arxiv.org/abs/2105.14132",[S. B. Montanhano, _Contextuality in the Bundle Approach, n-Contextuality, and the Role of Holonomy_ (2021).],[Prior work on contextuality and transport. Theorem 1 here varies the matching of labelled empirical copies and tests every loop simultaneously.])
#ref("[5]","https://arxiv.org/abs/2104.11411",[S. B. Montanhano, _Characterization of Contextuality with Semi-Module Čech Cohomology and its Relation with Cohomology of Effect Algebras_ (2021).],[Cohomological extension with restricted coefficients.])
#ref("[6]","https://arxiv.org/abs/1602.00567",[F. Roumen, _Cohomology of Effect Algebras_ (2016).],[Order-sensitive extension of states. The pointed set used here is a different construction.])
#ref("[7]","https://arxiv.org/abs/0906.1784",[S. Sullivant, _Normal binary graph models_ (2010).],[Nonnormality for graphs with a complete four-vertex minor. Section 3 gives the sample calculation explicitly.])
#ref("[8]","https://arxiv.org/abs/1303.3083",[T. Zaslavsky, _Matrices in the Theory of Signed Simple Graphs_ (2013).],[Signed incidence ranks. We apply this calculation to complementary Fourier moments.])
#ref("[9]","https://arxiv.org/abs/1506.01119",[J. M. Donohue and E. Wolfe, _Identifying Nonconvexity in the Sets of Limited-Dimension Quantum Correlations_ (2015).],[Background on restricted classical resources.])
#ref("[10]","https://arxiv.org/abs/cs/0512078",[P. O. Vontobel and R. Koetter, _Graph-Cover Decoding and Finite-Length Analysis of Message-Passing Iterative Decoding of LDPC Codes_ (2005).],[Related finite-cover constructions with locally matched copies.])

#text(size:10pt)[*Scope.* The first two studies are _Interaction tensors and cohomological lifting_ and _Adjacency, interaction and locality_. The proofs in this paper are independent of any formalization in the ATG catalogue. The cited literature covers several constituent ideas. Priority for the exact finite-sample, rigidity and cost formulations remains open.]

#text(size:10pt)[*Exact checks.* Run #raw("python verify.py") and #raw("python clique.py") on Python 3.10 or later with assertions enabled. The first program enumerates phase classes modulo affine functions through four sites and compares the signed-graph dimension with direct rational elimination in selected cases. It also checks the pair-marginal example, triangle transport, and the four-party Bell bound. The second constructs the optimal uniform samples and compares every output cell through nine sites. The finite checks supplement the arguments. No Lean verification is claimed.]
