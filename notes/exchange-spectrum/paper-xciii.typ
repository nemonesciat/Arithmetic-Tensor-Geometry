#let ink=rgb("#122d3c")
#let teal=rgb("#00675f")
#let rust=rgb("#a24922")
#set page(width:210mm,height:248mm,margin:(x:22mm,y:19mm),header:context [#set text(size:9pt,fill:teal)
ARITHMETIC TENSOR GEOMETRY    /    XCIII #h(1fr) REVIEW DRAFT    ·    #counter(page).display()
#line(length:100%,stroke:.55pt+teal)])
#set text(font:"Georgia",size:11.6pt,fill:ink)
#set par(leading:.59em,spacing:.76em)
#show heading: set text(fill:teal)
#show link: set text(fill:teal)
#let note(x)=block(width:100%,fill:rgb("#eaf3f1"),inset:10pt,radius:2pt,x)
#let sub(x)=block(above:10pt,below:5pt,text(size:12.6pt,weight:"bold",fill:teal,x))
#let end=box(text(fill:teal)[□])
#let tag(x)=text(fill:rust,weight:"bold",x)

#tag[Paper XCIII / Exchange and arithmetic]
= Which exchanges recover the integer spectrum?
Ben Krueger · research question and direction \
OpenAI Codex · proofs, experiments, formalization and manuscript

Imagine a space in which signals can be added, reversed and sent through any continuous channel preserving addition. We want an operation that has the same effect before or after every channel. What arithmetic do these universally compatible operations carry?

#note[*Answer.* On a nontrivial compact connected abelian Lie group, the ring of such operations is canonically the integers. Its prime spectrum, including its local rings, can be described using the operations themselves. In dimension $n≥2$, exactly $n$ rank-one tests suffice in an optimal design. Even a design that succeeds globally may admit extra solutions on finite torsion.]

We first reconstruct the whole ring. Then we ask what an observer can certify by testing a few exchanges. The distinction matters. The same torus supports tests that miss no primes and tests whose exceptional primes form any prescribed finite set.

#sub[What is assumed?]
The input is a topological group in the indicated class. It comes without coordinates, integer coefficients, a designated loop or a list of primes. We assume access to the full continuous endomorphism ring, including equality, pointwise addition and composition. We later restrict the tests of commutation, keeping that candidate space fixed.

The argument takes place in ordinary mathematics. It uses finite dimension, counting and covering theory in the proof. It reconstructs an object from specified data and makes no foundational claim to construct counting from nothing.

#pagebreak()
#tag[01 / Addition and multiplication]
= Why winding becomes arithmetic
Write $E$ for the ring of continuous group endomorphisms of $G$. Its center $C$ consists of maps commuting with every member of $E$. Addition combines outputs at the same input. Multiplication is sequential execution. Both distributive laws hold because each map preserves addition. The identity channel is the unit.

*Proposition 1.* For the groups on page 1, the unique unital ring map $ZZ → C$ is an isomorphism.

*Proof.* The exponential map from the real Lie algebra is a homomorphism and a local isomorphism at zero. Its image is an open subgroup, hence all of the connected group. Its kernel is discrete, and compactness makes this kernel a full lattice $Lambda$. Every endomorphism lifts uniquely fixing zero. The failure of its lift to be additive would be a continuous lattice-valued function of two vectors, zero at the origin, hence identically zero. Continuity gives real linearity. Conversely a linear map preserving $Lambda$ descends.

After choosing a lattice basis we obtain $E ≃ M_n(ZZ)$. Commuting with coordinate projections forces a diagonal matrix. Commuting with transfers between coordinates equates the diagonal entries. Thus $C$ consists exactly of the maps $[a]$ given by repeated addition, with inversion for negative integers. These maps are independent of the chosen basis. #end

#note[On a circle a signal may wind twice or three times. Adding the outputs winds five times. Passing through both channels in sequence winds six times. On a torus the same winding must apply in every direction to commute with arbitrary exchanges.]

No division by a winding is automatic. The map doubling a circle is surjective but has two possible preimages per point. It has no inverse in $E$.

#pagebreak()
#tag[02 / From transformations to points]
= Prime channels and local rings
Restrict attention to nonzero central channels. Identify two when they differ by an invertible central channel. Call a nonunit *irreducible* if each factorization inside the center uses a unit. Under Proposition 1 these are precisely the ordinary primes up to sign, by integer factorization. In a general ring irreducibility alone need not imply primality.

*Construction.* Form a point for each irreducible class and one generic point $eta$. The basic open $D(f)$ of a nonzero central channel contains $eta$ and the classes which do not divide $f$. Put $D(0)=∅$. On $D(f)$ allow formal fractions
$ a / f^r, quad a ∈ C, quad r ≥ 0. $
Identify fractions by cross multiplication. Restriction to smaller nonempty basic opens makes the previous denominators invertible, since each prime factor of $f$ divides the new denominator base. The empty open gets the zero ring.

*Proposition 2.* This ringed space is canonically isomorphic to $op("Spec")(ZZ)$ with its structure sheaf.

Indeed the ideals of $C$ correspond to those of the integers and every nonzero prime ideal is generated by one of the irreducibles. The basic opens and their rings above are precisely the standard localizations. The affine structure sheaf theorem supplies gluing. At the generic point one gets $QQ$. At a prime one gets fractions with denominators prime to that prime. These stalks are localizations, before completion.

#sub[Why centrality matters]
On a two-torus doubling is a product of two noninvertible maps, doubling first one coordinate and then the other. It is irreducible among the central maps. The same geometry gives different factorization questions depending on which intermediates are admissible.

#pagebreak()
#tag[03 / Geometric price]
= What the fibers measure
For a nonzero central channel $f$ define the price
$ L(f)= log |ker f| / dim G. $
The kernel is finite. In lattice coordinates each of the $n$ circles contributes $|a|$ choices for $f=[a]$, so $L([a])=log |a|$. This normalization removes dependence on the dimension.

For nonzero central maps $f,g$, restriction of $g$ takes $ker(f g)$ onto $ker f$ because $g$ is surjective. Its kernel is $ker g$. Counting gives
$ L(f g)=L(f)+L(g), quad L(f)=sum_p v_p(f) log p. $
Here $v_p$ counts the multiplicity of a prime channel in a factorization. The logarithmic price is a chosen measure of preimage ambiguity. It is not a physical energy or an execution time.

#sub[When the answer changes]
On a real vector group the center consists of all real scalars. Compactness matters. Even among compact connected abelian groups consider the inverse limit of circles under doubling. Its character group is the direct limit of integer winding groups under multiplication by two, namely the dyadic rationals. By Pontryagin duality its endomorphism ring is the opposite of the additive endomorphism ring of this group. Every such additive map is fixed by the image of one, since halving is unique. Thus the center is $ZZ[1/2]$.

Doubling now has an inverse, the shift to the next coordinate in the inverse limit. The point over two disappears. A finite product of circles and this solenoid therefore give different answers to the same rule for extracting the center. The Lie assumption rules out this example.

#note[A prime can disappear because its channel is invertible. Below, a different effect occurs when the measuring apparatus loses a constraint at a prime that still exists.]

#pagebreak()
#tag[04 / The cost of testing]
= A sharp rank budget
For $n≥2$, charge a test channel the dimension of its image. Ask for a family such that any continuous endomorphism commuting with the family is central. This is a universal implication with exact commutation tests. The cost excludes producing candidate maps and checking equality.

*Theorem 3.* The least total rank is $n$. This is attained by $n$ rank-one idempotents. The same design certifies scalars after reduction modulo every positive integer.

*Lower bound.* If total rank is less than $n$, the sum of the images in rational lattice coordinates is proper. Choose a nonzero rational functional vanishing on that sum. The intersection of the kernels likewise contains a nonzero rational vector. Their outer product is rank one and kills every test on either side. Clear denominators. This gives a nonscalar integral endomorphism passing the tests. #end

*Construction.* Choose a lattice basis. For each coordinate $i$ use a matrix $P_i$ whose only nonzero row is row $i$, a row $w_i$ with $w_(i i)=1$. Thus $P_i^2=P_i$. For a simple optimal design take $w_i x=x_i+x_(i+1)$ for $i<n$, and $w_n x=x_n$.

Over any commutative ring with identity, compare column $i$ in $A P_i=P_i A$. The left column is column $i$ of $A$, the right is supported at $i$. Thus all passing matrices are diagonal. Substitution gives the exact remaining equations
$ w_(i j)(a_i-a_j)=0 quad (A=op("diag")(a)). $
In the displayed design these enforce equality along a path over every ring. This proves attainment. #end

The budget applies to a chosen test design. The center itself is canonical. Supplying the tests requires deciding which coordinates to mix.

#pagebreak()
#tag[05 / A cut test with zero divisors]
= Exactly when does one scalar survive?
Regard each ordered pair as a directed edge labelled by its weight. A cut separates the vertices into two nonempty sides. Count all edges crossing either way. A common annihilator is an element $r$ with $w_(i j) r=0$ on every crossing edge.

#note[*Theorem 4.* For a finite graph over any commutative ring with identity, every compatible assignment is constant if and only if every cut has only zero as a common annihilator of its crossing weights.]

*Proof.* A nonzero common annihilator gives a passing assignment with that value on one side and zero on the other.

Conversely suppose that $a_x≠a_y$. Subtract $a_x$ everywhere. Among scalar multiples of this assignment that stay nonzero at $y$, choose one with smallest support, say $b$. This is possible since the vertex set is finite. The support excludes $x$.

Each crossing weight kills the value at its endpoint inside the support by compatibility. Multiplying all of $b$ by this weight preserves compatibility and strictly decreases support. By minimality it must kill $b_y$. This holds for every crossing edge, making $b_y$ the required nonzero common annihilator. #end

#sub[Relation to generalized splines]
The allowed differences on an edge form the ideal $op("Ann")(w_(i j))$. Anders and coauthors give a cut criterion for a class of coefficient rings and a counterexample for unrestricted ideal labels. Our proof uses the annihilator form of the labels to allow arbitrary rings. The same proof works with an arbitrary set of weights per edge, applying one weight at a time. No extension to arbitrary ideals follows.

For an explicit boundary take the ring over the binary field on $u,v$ with all degree-two monomials zero. The three lines generated by $u,v,u+v$ meet pairwise in zero, but the triangle with these successive difference ideals admits values $0,u,u+v$.

#pagebreak()
#tag[06 / Detecting exceptional primes]
= When a test loses resolution
A nonzero integer weight may vanish on finite torsion. On the subgroup killed by $m≥2$ the matrices act modulo $m$. All matrices over this residue ring lift entrywise. Commuting after restriction can therefore admit maps that failed before restriction.

For each cut take the nonnegative gcd of the crossing weights, allowing zero for an all-zero cut. Over the integers scalar recovery means that no such gcd is zero. Modulo $m$, recovery means that each gcd is coprime to $m$. Indeed a common factor $p$ with $m$ makes $m/p$ a common annihilator. Conversely Bézout gives a combination equal to one modulo $m$.

#sub[One integer summarizing all bad primes]
Forget directions but keep parallel edges. Let $D$ be the gcd of the absolute products of weights over spanning trees. A prime divides $D$ exactly when deleting its divisible edges leaves no spanning tree, equivalently when it divides every crossing weight on some cut. Thus universal recovery holds exactly for $D=1$. No individual tree needs unit product. With triangle weights $2,3,5$ the products are $6,10,15$.

More generally fix one vertex value to zero and stack the weighted edge differences in a matrix. Deleting the fixed column of the incidence matrix leaves maximal minors equal up to sign to the tree products or zero. A cycle gives dependence before weighting, and a tree reduces by expanding at a leaf other than the fixed vertex. For connected nonzero support the Smith factors $s_i$ thus have product $D$. Invertible row and column operations remain invertible modulo $m$, so the number of assignments modulo constants is
$ product_(i=1)^(n-1) gcd(m,s_i). $

Any finite exceptional set occurs already in dimension two. Use one off-diagonal weight equal to the product of the selected primes and set the other to zero. This controls the tests without changing the underlying torus.

#pagebreak()
#tag[07 / Checks and limits]
= Counting extra answers
The table counts compatible diagonals after fixing one entry to zero. The weights go around a triangle, with the reverse edges zero.

#table(columns:7,align:center,inset:5pt,stroke:.4pt+teal,
[Weights],[Smith],[mod 2],[mod 3],[mod 4],[mod 8],[mod 30],
[2, 3, 5],[1, 1],[1],[1],[1],[1],[1],
[2, 6, 15],[1, 6],[2],[3],[2],[2],[6],
[4, 8, 12],[4, 4],[4],[1],[16],[16],[4])

At modulus four the last triangle has lost every edge. At modulus eight some constraints return. There are still sixteen answers out of a larger set of candidates. The set of bad primes alone cannot describe this behavior at prime powers.

The #link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/tree/main/notes/exchange-spectrum")[companion script] independently multiplies all two-dimensional candidate matrices against every normalized pair of row tests for moduli two through six. It then checks the triangle count by enumeration at nine moduli. Use #raw("python -I check.py") and compare with #raw("counts.csv").

#sub[Proof boundary]
In #raw("ATG.ExchangeSpectrum"), #raw("classify") proves the entrywise commutation criterion for a finite index type. #raw("cutCriterion") proves the full cut equivalence for those scalar equations, including zero divisors. Both are Lean theorems over a commutative ring. The lift to lattices, spectrum, rank optimum and Smith calculations are manuscript proofs.

#sub[What remains open here?]
The torus reconstruction is classical algebra and Lie theory. The finite testing formulation, its combined resource bound and its relation to annihilator splines are the focus of this note. Priority is open. One next question is whether a low-cost family can be selected intrinsically from a restricted collection of physical channels, without being given a splitting of the torus.

#pagebreak()
#tag[08 / Sources and dependencies]
= How the arguments fit together
+ Compact abelian Lie groups. See #link("https://mathweb.ucsd.edu/~hwenzl/torus.pdf")[Tori, Weights and Roots, Theorem 5.1]. The lattice argument on page 2 explains exactly where finite dimension and compactness enter.
+ The Stacks Project, #link("https://stacks.math.columbia.edu/tag/01HR")[Affine schemes, §26.5]. We use its standard construction of the structure sheaf from rings on distinguished opens.
+ Maria Sabitova, #link("https://arxiv.org/abs/2411.11634")[Endomorphism rings of toroidal solenoids]. Background on the arithmetic of dual groups. Our counterexample uses only the one-dimensional doubling system and standard Pontryagin duality.
+ Katie Anders, Alissa Crans, Briana Foster-Greenwood, Blake Mellor and Julianna Tymoczko, #link("https://arxiv.org/abs/1807.11515")[Graphs admitting only constant splines], especially Theorem 3.5 and the following counterexample. The difference between restrictions on the ring and restrictions on edge labels matters here.
+ Nealy Bowden and Julianna Tymoczko, #link("https://arxiv.org/abs/1501.02027")[Splines mod m]. Background on modular vertex labels. Our edge ideal is the annihilator of the test coefficient.
+ Steven Klee and Matthew T. Stamps, #link("https://arxiv.org/abs/1903.03575")[Linear algebraic techniques for weighted spanning tree enumeration]. The incidence calculation here takes a gcd of individual minors in place of an enumerating sum.
+ For comparison with the classical McCoy criterion for matrix kernels over rings, see Hüttemann and Zhang, #link("https://arxiv.org/abs/1703.04687")[Algebraic jump loci over Laurent polynomial rings]. Our cut proof works directly with vertex labels.

#note[Paper XXXII used repeated probability experiments to generate visible fields. Paper XCII counted hidden signs at interfaces. Here the observable is commutation and the candidate space is the full ring of continuous group endomorphisms.]
