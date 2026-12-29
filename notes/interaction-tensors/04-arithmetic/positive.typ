#let ink=rgb("#142f40")
#let sea=rgb("#006965")
#let rust=rgb("#a54020")
#set page(width: 179mm,height: 248mm, margin:(x:17mm,top:19mm,bottom:19mm),header:context [
#set text(font:"Arial",size:8pt,fill:sea)
ARITHMETIC TENSOR GEOMETRY #h(1fr) INTERACTION TENSORS    /    STUDY 4
#v(-4pt)
#line(length:100%,stroke:0.5pt+sea)
],footer:context [
#set text(font:"Arial",size:8pt,fill:ink)
Research draft    ·    28 December 2026 #h(1fr) Positive realization     /     #counter(page).display()
])
#set text(font:"Libertinus Serif",size:11pt,fill:ink,lang:"en")
#set par(justify:true,leading:0.56em,spacing:0.76em)
#set heading(numbering:"1.")
#show heading.where(level:1):set text(size:16pt,fill:sea)
#show heading.where(level:2):set text(size:12pt,fill:ink)
#show link:set text(fill:sea)
#let tag(s)=text(fill:sea,weight:"bold",s)
#let shade(body)=block(width:100%,inset:9pt,fill:rgb("#edf4f1"),body)
#text(size:22.8pt,weight:"bold")[The Arithmetic of Positive Realization]
#v(3pt)
#text(size:13pt,fill:sea)[Replication, divisibility and the four-party clique]
#v(4pt)
#text(size:9pt)[Ben Krueger proposed the questions and directed the investigation. OpenAI Codex developed the arguments, exposition and computations. Mathematical review draft.]

At the threshold of Bell locality the four-party complete graph assigns probability $3/64$ or $5/64$ to each outcome. Sixty-four equally likely deterministic assignments suffice. If the probabilities of the assignments may differ, forty-seven suffice. If the four parties also have independent private randomness, the common source needs just twenty-four states.

#image("weights.svg",width:100%)
#text(size:9.4pt)[*Figure 1.* Two exact representations of the same table. Each column has mass four in the indicated units. Rows enumerate the eight permitted offsets in increasing binary order within each slope. The realizations optimize different costs. The pairing on the right is between columns.]

This paper proves the three minima. The lower bound of forty-seven is computer-assisted. It applies to arbitrary real probabilities. A counting device makes the computation finite without imposing any precision on the unknown weights. The argument is supplied with integer certificates, an exhaustive checker and the two positive witnesses.

The distinction between a number of states and a number of equally likely samples extends beyond this example. We first determine which divisibility conditions survive unrestricted replication, then show how the order of an interaction can change those conditions while preserving all pair observations. The final sections return to the clique and the finite proof.

= Samples on a rational ray

A finite family of contexts specifies the measurements observed together. Let $M$ be the marginal matrix. Its columns are deterministic global assignments, its rows are context-outcome events, and $M_(i j)=1$ when assignment $j$ gives event $i$, zero otherwise. Summing a vector of event counts over a single context recovers the total number of assignments, counted with multiplicity.

For a rational table $p$ of compatible probabilities write $b=d p$, with $d$ the least positive common denominator. The following sets distinguish physical sample size from replication of the integral record:
$ S(p)={N>=0 : exists z in bb(Z)_(>=0)^m, M z=N p}, quad R(b)={k>=0 : M z=k b " for some integral " z>=0}. $
All sample and replication indices are integers. Since $N p$ must be integral, $S(p)=d R(b)$. We include zero as the additive identity and write $U$ for the first positive sample size, infinite if there is none. The other two costs are
- $D$, the least number of positive coordinates of a real probability vector $w$ satisfying $M w=p$,
- $K$, in a Bell experiment, the least number of shared states in a mixture of product responses with arbitrary local probabilities.

All settings are independent of the shared source. Each party sees its own setting and the shared state, and may use independent private randomness. A deterministic assignment prescribes an output for every setting at every party. Consequently $K<=D<=U$. The inequality concerns cardinality. No claim about minimum Shannon entropy is implicit.

A positive realization means a nonnegative one. The real fibre $P_b={z>=0:M z=b}$ is bounded because its coordinate sum is $d$. If it is empty there is no positive sample. Otherwise it contains a rational point, and clearing denominators gives a nonzero member of $R(b)$.

== The lattice on the active face

Some assignments may be impossible even if every observable event has positive probability. Write $J$ for the set of coordinates positive at some point of $P_b$ and put
$ Λ_J=M_J bb(Z)^J, quad g="ord"([b] " in " bb(Z)^("rows") / Λ_J). $
The order means the least positive $k$ with $k b in Λ_J$. It is finite when $P_b$ is nonempty. In geometric language these columns lie on the minimal face of the marginal cone containing $b$. To see this, any column occurring positively must lie on that face by the face property. Conversely a sufficiently small positive multiple of any column on the face can be subtracted from its relative interior point $b$ while remaining on the face.

#shade[*Theorem 1 · Persistent divisibility.* If $P_b$ is nonempty, the gcd of the positive elements of $R(b)$ is $g$. Every sufficiently large multiple of $g$ occurs. The gcd of the physical sample sizes is $d g$.]

*Proof.* Every nonnegative representation uses only columns in $J$, so its multiplier is divisible by $g$. For each active coordinate choose a rational witness making it positive. Averaging these witnesses and clearing denominators gives an integral $u$ positive on $J$ with $M_J u=r b$. Choose a signed integral $v$ with $M_J v=g b$. Put $l=r/g$. For $j=0,...,l-1$ choose an integer $t_j>=0$ large enough that $j v+t_j u>=0$. Then $j g+t_j r$ and every subsequent member of that residue class modulo $r$ belong to $R(b)$. These classes exhaust the multiples of $g$. This proves both claims. $square$

The proof gives an effective bound. For example take $t_j=max(0,max_(i in J) ceil(-j v_i/u_i))$. When a Smith reduction of $M_J$ has nonzero invariant factors $s_i$ and transforms $b$ to coordinates $b'_i$, one has
$ g="lcm"_i (s_i/gcd(s_i,b'_i)). $
The remaining coordinates of the transformed right side vanish by rational feasibility. A calculation with the full marginal matrix can miss this index. In the binary examples of Study 3 compatible integral data always had signed global lifts, including assignments forbidden to positive solutions.

== Gaps, conductor and support restrictions

Put $T=R(b)/g$ and let $a$ be its least positive member. For each $j$ modulo $a$ let $w_j$ be the least member in that class, with $w_0=0$. These are the Apéry representatives. As $a$ itself is available,
$ T=⋃_(j=0)^(a-1) (w_j+a bb(Z)_(>=0)), quad c=max_j w_j-a+1. $
Here $c$ is the conductor, the least nonnegative integer after which every integer occurs. Indeed the final missing integer in a nonempty gap class is $w_j-a$. This separates permanent congruence conditions from the finitely many remaining failures. The description is classical numerical semigroup theory applied to the observation ray [1,2].

There is a finer question. Let $D_k$ be the least support of an integral realization of $k b$, with value infinity on a gap. For each subset $I$ of columns admitting a positive real solution supported inside $I$, apply Theorem 1 to the restricted matrix, using its own active subset. Denote the index by $g_I$.

#tag[Corollary 1.1.] For all sufficiently large $k$,
$ D_k=min {abs(I) : g_I ∣ k}, $
where only feasible subsets enter the minimum and the empty minimum is infinite. Hence the optimal support is eventually periodic as a function of replication. The minimum over all positive $k$ equals $D$.

*Proof.* There are only finitely many column subsets, so a common threshold suffices for all their eventual divisibility tests. A rational point exists in any nonempty restricted real fibre. Clearing its denominator realizes its support or a smaller one. $square$

This formulation allows the smallest supported realization to require a larger denominator than some denser competitor. Feasibility and the cost of a support restriction are separate questions even on one ray.

= Pair observations and a third observer

Fix a prime $p$, an integer $l>=3$ and a vector space $V=bb(F)_p^l$. Use one specified nonzero representative $v$ of each one-dimensional subspace as a setting. There are $m=(p^l-1)/(p-1)$ settings. A uniform hidden vector $Z in V$ returns $v dot Z$ at setting $v$. Ask two parties, or three parties, to use this same rule, allowing repeated settings. Denote the resulting probability tables by $P_2$ and $P_3$.

Every pair of different settings gives independent uniform outputs. Equal settings always agree. In any positive local model such synchrony forces a deterministic common answer at each setting. Indeed a product of two distributions supported on the diagonal must consist of two identical point masses. Zero disagreement persists in every positive summand. The same reasoning applies to three parties by taking pair marginals.

#shade[*Theorem 2 · A divisibility change invisible to all pairs.* Both tables have $K=D=U=p^l$. For the pair table $d=p^2$ and $g=1$. For the triple table $d=p^3$ and $g=p^(l-3)$. Its feasible sample sizes are precisely the multiples of $p^l$. Every two-party marginal of the triple table is the pair table.]

*Proof for pairs.* On a hidden support of size $r$ the constant functions and the $p-1$ dimensional spaces of centred functions of each answer are mutually orthogonal for the probability inner product. Pair independence gives the orthogonality and uniformity gives the dimensions. Therefore $r>=1+m(p-1)=p^l$. The vector construction attains this with equal weights.

For the divisibility assertion, the independent uniform distribution on all answer strings is strictly positive and gives the same pair table. An integral signed realization at total $p^2$ can be written explicitly. For every pair of settings and every pair of nonzero answers give weight one to the string with those entries and zero elsewhere. For each singleton and nonzero answer give its singleton string weight $p-(m-1)(p-1)$. Adjust the weight of the zero string to make the total $p^2$. Every specified nonzero answer now occurs with marginal count $p$, and two specified nonzero answers occur together once. Subtraction recovers the pairs involving zero. All these strings are active. Thus $g=1$.

*Proof for triples.* A positive assignment must respect every linear relation on at most three settings, since any violation has probability zero. Extend the assignment $F$ from representatives by $F(c v)=c F(v)$ and $F(0)=0$. For independent vectors $u,v$ the triple of lines through $u,v,u+v$ enforces additivity after the appropriate scalar rescalings. For dependent vectors additivity follows from homogeneity. Hence every allowed assignment is a linear functional, represented by a unique vector $Z$.

The one-setting marginals force that vector to be uniform. For every nonzero frequency $w$ the expectation of $exp(2 pi "i" w dot Z/p)$ vanishes by uniformity on its line. Finite Fourier inversion gives mass $p^(-l)$ to each vector. The unique common assignment distribution therefore requires a multiple of $p^l$ rows. An independent triple has denominator $p^3$, and every triple has rank at most three. The remaining claims follow. $square$

At fixed prime the pair table has a conductor growing at least as fast as $p^(l-2)$ when $l>2$, since this is its least positive replication and the preceding integer is absent. Thus bounded observable denominators permit arbitrarily long finite gaps. The third observer converts the constraint from an eventual freedom of sample size to an exact divisibility law.

#image("sizes.svg",width:100%)
#text(size:9.3pt)[*Figure 2.* Seven binary settings, $l=3$. Pair observations admit every multiple of four starting at eight. Triple observations admit exactly the multiples of eight. For $l>3$ the latter restriction also exceeds the raw triple denominator.]

For completeness, the twelve-row pair example in Figure 2 uses the eleven cyclic translates modulo eleven of ${1,3,4,5,9}$ as binary columns of length eleven, with a final row of ones appended. Every nonzero difference occurs twice among ordered differences in the set. Distinct columns therefore meet in three ones after appending the row, and each column contains six ones. Take any seven columns. The eight-row vector model and this twelve-row sample generate every claimed size by concatenation.





= The four-party clique

Take four parties with binary settings $x$ and outcomes $a$, viewed as vectors of length four. Define
$ q(x)=sum_(i<j) x_i x_j quad ("mod " 2), quad g(x)=(-1)^(q(x)), quad chi_s (x)=(-1)^(s dot x). $
The table at issue in _Admissible contraction_ is
$ P(a|x)=(4+g(x)(-1)^(sum_i a_i))/64. $
Call the cells of count three low and those of count five high. Exactly eight of each occur at a setting. All proper marginals are uniform. A deterministic response has slope $s$, offset $b$ and returns $a_i=b_i+s_i x_i$.

#shade[*Theorem 3 · Four-party costs.* For this table the three exact minimum costs are
$ D=47, quad K=24, quad U=64. $
The lower bound on $D$ uses the finite proof in §§4–6. The other lower bounds and all realizations use short direct arguments.]

== The allowed assignments

The unnormalized Walsh coefficient $W_s=sum_x g(x) chi_s (x)$ equals $4 sigma_s$ with $sigma_s=-g(s)(-1)^(sum s_i)$. One may check the sixteen coefficients directly. Indeed $W_0=-4$ by grouping inputs by weight. Translation by $u=s+(sum s_i) bold(1)$ polarizes $q$ to the linear term $s dot x$, giving $W_s=(-1)^(q(u)) W_0$. This gives the stated signs.

The full outcome correlator is $g(x)/4$. At slope $s$ its normalized Walsh coefficient is $sigma_s/16$. This coefficient equals the weight of even offsets minus that of odd offsets at that slope. The sixteen absolute values already sum to one. Hence every realization has total weight $1/16$ per slope and may use only the eight offsets satisfying $(-1)^(sum b_i)=sigma_s$. This is the equality case of the full-correlation criterion [5].

Scale all weights by 64. There are 128 allowed atoms, in sixteen groups of mass four. Let $M$ now denote the 256 by 128 incidence matrix on just these columns, and $v$ the vector of cell counts three and five. A solution is a nonnegative real vector with $M w=v$. Each column meets six low cells and ten high cells since the signed correlation sum on it is four. In particular $w_i<=3$, and every slope uses at least two atoms.

== Upper witnesses and private randomness

Use integer order $0,...,15$ for bit strings, with the first party in the least significant bit. Sort the allowed offsets within each slope. The strings below list the eight scaled weights in that order. Each line of the table encodes eight successive slopes.

#align(center)[#text(size:8.4pt,font:"Consolas")[
#raw("D   10000300 01201000 11010100 10000003 00002200 02000020 01210000 01010020")\
#raw("    10000102 00012010 00100120 00101011 20020000 01101001 10120000 11001001")\
#raw("K   10011001 00200200 10100101 20000002 01011010 01100110 00022000 02000020")\
#raw("    00022000 02000020 01100110 10100101 20000002 10100101 00022000 01100110")
]]
The first witness has 32 ones, 13 twos and two threes. The second has 32 ones and 16 twos. Direct accumulation at the sixteen settings gives $M w=v$ for each. Both realize the table with 64 equally likely copies. A cell of probability $3/64$ forces $64$ to divide any uniform sample size. Hence $U=64$, and all its multiples work.

A private product response can be refined by sampling each of its eight potential local outputs independently in advance. All resulting assignments of positive probability must be allowed. Randomizing both settings at one site would permit the offset parity to change without a slope change. Randomizing settings at two different sites would give a square of slopes with sign product positive, because each change contributes independently to the offset. But the mixed derivative of the sign exponent on any two bits is one, so every such square has negative sign product. A shared state therefore refines to at most two atoms. In particular $K>=ceil(D/2)$.

Conversely, two atoms differing at only one local setting can be merged by a private biased coin. In the second witness the graph joining such pairs has a matching of size 24. The matching routine in the accompanying verifier uses alternating paths on the two slope parities. Its returned pairs can be checked individually. Thus $K<=24$ and it remains to prove $D>=47$. The two witnesses need not optimize the same objective.

= A reduction to incidence counts

The proposed lower bound must exclude arbitrary real weights. It would be insufficient to enumerate integral decompositions of the 64-row table. The following device retains a necessary condition on the support of every real solution.

Call an atom saturated if its scaled weight is three. Write $d_0$ for the number of positive atoms and $m_0$ for the number saturated. Count each positive atom once and each saturated atom once more. In symbols,
$ c_i=1_(w_i>0)+1_(w_i=3), quad N=sum_i c_i=d_0+m_0, quad y=M c. $
Each low cell either contains a saturated atom alone or contains at least two positive atoms. Every high cell requires at least two atoms as well. Thus $y>=2$. At every low cell containing a saturated atom $y$ equals two exactly. Since each atom meets six low cells,
$ 6 N>=128 dot 2, quad N>=43. $
The vector $y$ records incidence counts. It is not a sample of the original probability table.

The argument extends to any constant-incidence family with minimum event mass $a$, maximum permitted atom mass $a$, and exactly $l$ selected minimum events met per atom. If there are $B$ selected events, the same doubling gives $l(d_0+m_0)>=2 B$. It converts a continuous support problem into a count problem when saturation can be controlled.

== Symmetry and certificates for saturation

Let $L$ be the 128 low rows of $M$, so $L w=3 bold(1)$. Coordinate permutations, and the substitutions
$ s mapsto s+u, quad b mapsto b+((A u) ⊙ s)+z, $
act on allowed atoms. Here $A$ is the binary off-diagonal all-ones matrix, $⊙$ denotes coordinatewise product, and $z$ has parity $q(u)+sum u_i$. These operations relabel settings and outcomes, as is also checked directly on the low incidence rows. They act transitively on atoms. The order of the columns throughout is the order in §3, indexed from zero.

For a proposed saturated set $I$ of size $k$, a signed integer vector $a$ on low events and integer $h>0$ satisfying
$ L^⊤ a>=h bold(1)_I, quad 3 sum_j a_j<3 k h $
rule out that set by pairing with $w$. The file #raw("certs.json") contains these inequalities. The checker constructs the orbit representatives directly. Of 15 pair orbits only $(0,9),(0,26),(0,30)$ survive. Extending those pairs by one column gives 118 triple orbits to test, all excluded. This proves $m_0<=2$.

For each surviving pair the same dual argument, now imposing the two weights equal to three, forces a set $Z$ of coordinates to vanish. Explicitly, with $r=L^⊤ a-h bold(1)_Z$, one checks $r_i>=0$ off $I$ and $3 sum a_j-3 sum_(i in I) r_i=0$. Then $h sum_(i in Z) w_i<=0$. Nothing requires a floating-point assessment of equality.

== The three faces with two saturated atoms

Keep just the low equations, the forced zeros and the two equalities. This is a relaxation, which suffices for a lower bound. A minimum support occurs at a vertex, since the face fixing the zero coordinates of any point has a vertex with no larger support. Boundedness follows from the low equations. The exact enumeration gives

#align(center)[#table(columns:4,align:center,inset:(x:8pt,y:4pt),stroke:none,fill:(x,y)=>if y==0 {rgb("#e6f0ed")},
[Pair], [Forced zeros], [Vertices], [Least support],
[$(0,9)$],[62],[6],[52],
[$(0,26)$],[45],[1,527],[47],
[$(0,30)$],[60],[18],[50])]

For reproducibility, homogenize the right hand side with $t$, solve the equalities by integer row operations and choose free atom coordinates. Their nonnegative orthant gives the initial simplicial cone. Impose the remaining coordinate inequalities one at a time. Keep nonnegative rays and intersect every adjacent positive-negative pair with the cutting hyperplane. Two extreme rays are adjacent exactly when no third ray contains all their common active facets in its active set. The reason is that their smallest common face is the intersection of those tight inequalities. A two-dimensional pointed face has exactly two extreme rays. Redundant inequalities may be omitted. This is the double-description algorithm [6]. All rays are stored as primitive integers. The final nonzero rays have $t>0$ because a nonnegative vector with zero low incidence must be zero. Thus the table exhausts the required faces.


= The remaining cases through moment inversion

Suppose $d_0<=46$. We have excluded $m_0>=2$. Thus $43<=N<=47$, and at 47 one atom must be saturated. We first enumerate possible tables $y$ of incidence counts and only afterwards attempt to recover their columns. This separation is what makes the search tractable.

== Slope loads and excess at a setting

Let $lambda_s$ be the sum of $c$ at slope $s$. It is at least two. For a setting $x$ let $B_x$ be the six slopes with $sigma_s chi_s (x)=-g(x)$. Each such slope contributes only to low outcomes. Subtract the mandatory count two from each of the eight low cells. The nonnegative residual at that setting has total
$ e_x=sum_(s in B_x) lambda_s-16=sum_(s in B_x)(lambda_s-2)-4. $
Summing over settings gives $sum_x e_x=6 N-256$.
The program enumerates multisets of $N-32$ additional slope labels. In the packed implementation the sum in each four-bit position is at most 15, so no carry crosses a boundary. Negative excesses are rejected. Permutations of sites and translations of setting vectors reduce the remaining profiles. A setting translation changes the quadratic phase by an affine function, which can be absorbed by local outcome flips. It preserves support size and saturation.

== Reconstruction within two parity fibres

At each $x$ the low residual and the original high counts have totals $e_x$ and $N-16-e_x$. In either parity fibre the first three outcome bits determine the fourth. Thus seven further Walsh moments on these bits determine each of the two eight-entry vectors.

Take a nonempty proper subset $T$ of sites. Write $x=(u,v)$ on $T$ and its complement. Since $y$ comes from a sum of deterministic assignments, its outcome moment on $T$ depends only on $u$. Call it $A(u)$, and call the complementary moment $B(v)$. Splitting by parity, the low and high Walsh coefficients are
$ l_T (x)=(A(u)-g(x) B(v))/2, quad h_T (x)=(A(u)+g(x) B(v))/2. $
Subtracting two from every low cell leaves each nonconstant coefficient unchanged. In particular
$ abs(A(u)-g(x) B(v))<=2 e_x, quad A(u)-g(x) B(v) ≡ 2 e_x mod 4. $
Both moments have the parity of $N$. The code starts with every possible $A(0)$ between $-N$ and $N$ of that parity. Each row of the setting grid restricts the possible $B(v)$ to intervals in a single residue class modulo four. Their endpoints give bounds on the next $A(u)$, also in a single residue class. Intersecting these lists recursively enumerates a superset of the required moments. For the three-bit subset one may enumerate the complementary single-bit moment first, restoring the two signs on the parity fibres afterwards.

For clarity, fix one parity fibre at one setting, with total $m$ and moments $C_T$. The quantity $(m-C_T)/2$ counts outcomes with odd parity on $T$. Its reduction modulo two is additive under symmetric difference of subsets. This identity permits a join of the seven lists by their binary signatures. Nonnegative two-bit marginals are necessary. Finally the inverse Walsh transform must be integral and nonnegative, with every high count at least two. If $e_x=1$ at a selected setting, an even constant flip of the four outputs can move its single residual unit to first-three-bit label zero. These tests retain at least one representative of any possible solution.

#align(center)[#table(columns:4,align:center,stroke:none,inset:(x:8pt,y:4pt),fill:(x,y)=>if y==0 {rgb("#e6f0ed")},
[$N$],[Excess profiles],[Setting orbits],[Retained tables],
[43],[0],[0],[0],
[44],[196],[7],[0],
[45],[3,136],[29],[0],
[46],[92,952],[470],[22],
[47],[879,552],[3,211],[1,863])]

The final column counts distinct retained tables after the indicated reductions. They need not correspond to realizable supports.

= Excluding the remaining supports

For each retained table choose either no saturated atom or one specified atom $j$. The former choice is excluded at $N=47$. A saturated atom requires count two at each of its six low cells and excludes all other atoms meeting those cells. Subtract twice its column from $y$. Each remaining candidate column is now either selected once or absent.

The search uses the following exhaustive rules. In any cell let $r$ be the remaining required count and $k$ the number of undecided incident columns. Reject $r<0$ or $r>k$. When $r=0$ omit the remaining columns there. When $r=k$ include all of them. Repeat after each change. If undecided columns remain, choose one and take both branches. The branching score affects only the order.

At a completed support, the question returns to the original unknown *real* weights. The checker doubles the scaled weights, so they must lie in $(0,6]$ and satisfy cell equations with right sides six or ten. Start each selected coordinate as an independent variable. Maintain expressions of the form $±z+c$ in remaining representatives, with integer translations $c$. After substitution in each cell and collection of like terms, apply three implications.

+ A nonzero constant discrepancy is impossible.
+ A single variable with an exactly divisible integer equation is fixed to that value. A forced value outside $(0,6]$ is impossible.
+ Two distinct representatives with coefficients of magnitude one give an exact signed translation. Eliminate one of the two.

The second rule deliberately leaves nonintegral quotients unresolved. No rational or irrational solution is discarded on the ground of its denominator. If any support survived these implications, a further feasibility check would be needed. In the computation none did.

#align(center)[#table(columns:4,align:center,stroke:none,inset:(x:10pt,y:4pt),fill:(x,y)=>if y==0 {rgb("#e6f0ed")},
[$N$],[Search nodes],[Completed supports tested],[Unresolved],
[46],[1,390,682],[582,660],[0],
[47],[7,883,632],[3,115,030],[0])]

Together with the pair faces, these exclusions prove $D>=47$. The two witnesses and the private-refinement argument complete Theorem 3. $square$

== What the computation establishes

The integer search acts only on a support indicator with a second mark at each saturated coordinate. It is legitimate because the inequalities on real weights imply the counting constraints, in that direction. An integer-only search for the scaled weights themselves would leave a gap in the proof. Here integer weights enter the upper witnesses, while the lower certificate needs no such assumption.

The three costs obey two different arithmetic restrictions. The raw denominator forces the full sample size $U$. The lower bound for $D$ arises from the incidence of rare events and from the restrictions joining complementary moments. Finally the negative sign on each elementary slope square limits private randomization to a pair, giving the sharp rounding $K=ceil(D/2)$ in this instance. The witness used for $K$ expands to 48 assignments. We make no simultaneous optimality claim for the two witnesses.

= Consequences for interaction geometry

A complete description of replication on a rational ray needs the observable denominator, the lattice on the active face and the finite gaps after removing their common period. The pair and triple experiments show that the third observer can change the active lattice while preserving the entire two-party data. In the clique, the sample semigroup is as simple as possible at denominator 64, yet a separate support obstruction survives.

In the transport formulation of _Admissible contraction_, each feasible size gives a trivial permutation class among the admissible matchings. Theorem 1 determines exactly which sufficiently large sizes can admit that class. It does so from the active lattice without enumerating the permutations. This connects a finite cohomological existence test to arithmetic on the observation ray. It supplies no comparison theorem with synthetic arithmetic cohomology.

The next question is whether the two levels of the clique calculation extend to larger sign systems. A useful general bound would need to account for rare-event incidence and for simultaneous compatibility of projected moments. Even when the signed graphs of Study 3 have nonzero cycle spaces, those spaces describe real directions rather than admissible supports. The clique shows how the distinction affects exact costs.

= Sources and computational record

#let ref(n,url,title,body) = block(breakable:false,[
#text(size:10pt)[#strong(n) #link(url,title) #body]
])
#ref("[1]","https://arxiv.org/abs/math/0607599",[R. Hemmecke, A. Takemura and R. Yoshida, _Computing holes in semi-groups and its applications to transportation problems_ (2006).],[Affine semigroups, saturation and holes. Theorem 1 is an elementary ray argument in that setting.])
#ref("[2]","https://arxiv.org/abs/0906.1784",[S. Sullivant, _Normal binary graph models_ (2010).],[Normality of binary graph marginal semigroups. The full semigroup and a single ray have different quantifiers.])
#ref("[3]","https://arxiv.org/abs/2405.08787",[N. Harvey and A. Sahami, _Explicit Orthogonal Arrays and Universal Hashing with Arbitrary Parameters_ (2024).],[Background on uniform strength-two designs.])
#ref("[4]","https://arxiv.org/abs/1503.08154",[D. Gavinsky and P. Pudlák, _On the Joint Entropy of d-Wise-Independent Variables_ (2015).],[Background on limited independence. The costs here count states or equal rows.])
#ref("[5]","https://arxiv.org/abs/quant-ph/0102024",[R. F. Werner and M. M. Wolf, _All multipartite Bell correlation inequalities for two dichotomic observables per site_ (2001).],[Full-correlation Fourier criterion.])
#ref("[6]","https://people.inf.ethz.ch/fukudak/lect/pclect/notes2014/PolyComp2014.pdf",[K. Fukuda, _Polyhedral Computation_, lecture notes (2014).],[Polyhedral computation context. The particular edge-intersection step used here is proved in §4.])

#text(size:10pt)[*Provenance.* Study 4 of the interaction-tensor series, following _Interaction tensors and cohomological lifting_, _Adjacency, interaction and locality_ and _Admissible contraction_. It has no assigned number in the main ATG register. No priority claim is made.]

#text(size:10pt)[*Replay.* The proof directory includes the two weight vectors, integer dual certificates, Python and Rust sources, control tests and logs. Run #raw("check_faces.py") and #raw("check_counts.py") with Python assertions enabled. The latter compiles the Rust kernels with overflow checks. Run #raw("control.py") separately. The proof uses no floating-point optimization in replay. Preliminary searches used numerical optimization and symmetry to locate witnesses and dual candidates. This is a computer-assisted mathematical argument pending independent review. No formal verification in Lean is claimed.]




#text(size:11.5pt,weight:"bold",fill:sea)[Short certificate for the private realization]

#text(size:10pt)[Number the columns from zero as on page 6. The following pairs cover precisely the positive entries of the second witness. Every pair agrees on seven of the eight local responses. Its shared weight is the sum of the two entries divided by 64. At the unique differing setting choose between the two responses in proportion to their entries.]
#align(center)[#text(font:"Consolas",size:9pt)[
#raw("( 10, 42)   ( 13, 45)   ( 16, 24)   ( 18,  3)")\
#raw("( 21,  4)   ( 23, 31)   ( 33, 41)   ( 35, 51)")\
#raw("( 36, 52)   ( 38, 46)   ( 57,121)   ( 62,126)")\
#raw("( 67,  7)   ( 68,  0)   ( 88, 73)   ( 90, 82)")\
#raw("( 93, 85)   ( 95, 78)   (104, 96)   (106,122)")\
#raw("(109,125)   (111,103)   (115, 81)   (116, 86)")
]]
#text(size:10pt)[The separate script #raw("check_examples.py") verifies these pairs and all 256 cells of both tables without the exclusion code.]
