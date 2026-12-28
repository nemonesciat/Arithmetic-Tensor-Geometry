#let ink=rgb("#122d3c")
#let teal=rgb("#00675f")
#let rust=rgb("#a24922")
#set page(width:210mm,height:248mm,margin:(x:22mm,y:19mm),header:context [#set text(size:9pt,fill:teal)
ARITHMETIC TENSOR GEOMETRY    /    LXXVI #h(1fr) REVIEW DRAFT    ·    #counter(page).display()
#line(length:100%,stroke:.55pt+teal)])
#set text(font:"Georgia",size:11.6pt,fill:ink)
#set par(leading:.59em,spacing:.76em)
#show heading: set text(fill:teal)
#show link: set text(fill:teal)
#let note(x)=block(width:100%,fill:rgb("#eaf3f1"),inset:10pt,radius:2pt,x)
#let sub(x)=block(above:10pt,below:5pt,text(size:12.6pt,weight:"bold",fill:teal,x))
#let end=box(text(fill:teal)[□])
#let tag(x)=text(fill:rust,weight:"bold",x)
#let SO = math.op("SO")
#let PSO = math.op("PSO")
#let Pf = math.op("Pf")
#let Tr = math.op("Tr")
#let F = math.bb("F")
#let Z = math.bb("Z")
#let C = math.bb("C")
#let Q = math.bb("Q")
= Joint conjugacy and the number of excursion legs
#text(size:12.4pt)[Observation order in even orthogonal groups]
#v(2pt)
#text(size:9.7pt)[Ben Krueger · direction and curation #h(1fr) OpenAI Codex · proofs and exposition]
#note[*Abstract.* Two representations can agree on each small tuple up to a change of frame that depends on the tuple. For a finite abelian source, the least dimension of a special orthogonal pair first distinguished by $d>=2$ arguments is $2(2^d-1)$. We give finite-centralizer examples in the same dimensions, also in the adjoint quotient. They yield everywhere unramified parameters over varying function fields. Their excursion characters first differ on $d+1$ legs. Occurrence in cusp forms is conditional on Hu’s Theorem A. The arithmetic and invariant-theoretic constructions are independent of that assumption.]

== 1. A common frame
A rotation of the plane carries an orientation. A reflection changes a quarter turn into its inverse. For a half turn the two senses agree. This elementary distinction permits a family of rotations to conceal a reversal of orientation on every cyclic subgroup.

Let $J=mat(0,1;-1,0)$ and $S="diag"(-1,1)$, so $S J S=J^(-1)$. In three ordered planes consider Weidner’s example #box[\[1, §4\]], up to the order of the planes,
$ rho(a,b)=J^a ⊕ J^b ⊕ J^(a+b), quad (a,b) in (Z\/4)^2. $
Let $R$ act by $S$ in the first plane and by the identity elsewhere. Compare $rho$ with $rho'=R rho R^(-1)$. An isometry of determinant one taking one action to the other must compensate for the sign of $R$.

#align(center)[
#set text(size:10pt)
#table(columns:(1fr,1fr,1fr,1.6fr),inset:5pt,align:center,stroke:0.35pt+white,
fill:(x,y)=>if y==0 {teal} else if x==3 {rgb("#f7e8db")} else {rgb("#ebf3f3")},
..("Plane 1","Plane 2","Plane 3","Scalar plane").map(x=>text(fill:white,x)),
[$J$],[$I$],[$J$],[2],[$I$],[$J$],[$J$],[1],[$J$],[$J$],[$-I$],[3])
]
The rows give the two generators and their product. For any element, at least one of $a,b,a+b$ is even. Reflection in that plane commutes with the whole cyclic action. Composing it with $R$ supplies a determinant-one conjugator. The choice of plane depends on the element. We shall determine exactly how many elements can force this choice to fail.
#pagebreak()
== 2. The invariant and the observation
Take $A=rho(1,0)$ and $B=rho(0,1)$. For a skew matrix $M$ of size $2n$, the Pfaffian is the coefficient of the ordered volume form in the $n$th exterior power of its alternating form divided by $n!$. Thus $Pf(J)=1$ and
$ Pf(C_0 M C_0^t)=det(C_0) Pf(M). $
Orthogonal conjugation is congruence. For the two generators we obtain
$ Pf(A-A^t+B-B^t)=Pf(2J ⊕ 2J ⊕ 4J)=16. $
For the reflected pair the answer is $-16$. In particular the two generators admit no common special orthogonal conjugator. Traces of all words agree, since each word is evaluated at another group element. The additional tensor is the chosen volume form.

#sub[Definition 2.1 · Observation order]
Work over an algebraically closed field of characteristic zero, initially $C$. Let $rho,rho'$ be nonconjugate homomorphisms from a finite group $Gamma$ to a group $H$. Their order is the least positive $d$ for which there are $g_1,...,g_d$ in $Gamma$ such that
$ forall h in H quad exists i <= d quad h rho(g_i)h^(-1) != rho'(g_i). $
Equivalently it is the smallest number of generators of a subgroup on which the homomorphisms cease to be conjugate. The same frame is required on every word in the chosen elements. The order counts independent arguments of a test. Polynomial degree, matrix dimension and number of excursion legs are separate quantities.

In Paper LXII #box[\[2\]] the frame is a labeling of a finite set. A matching of actions on every cyclic subgroup gives equal permutation characters. Passing directly to complex linear representations would therefore identify the actions. Here the distinction survives because the allowed frame changes preserve both the quadratic and the volume tensors.

#note[*Theorem 2.2.* For $d>=2$, among finite abelian sources and pairs with target $SO_(2n)(C)$ of observation order $d$, the least $2n$ is $2(2^d-1)$.]
Sections 3 and 4 prove the two inequalities. Section 5 changes the source to make the centralizer finite. Section 6 treats the centre of the target. Sections 7 and 8 concern global fields and excursion characters. No lower bound for arbitrary nonabelian sources is asserted.
#pagebreak()
== 3. A plane for each binary linear form
Let $V=F_2^d$, $n=2^d-1$, and $Gamma=(Z\/4)^d$. Index the planes by the nonzero rows $a$ of the dual of $V$. Lift the entries to $0,1$ and use these integers in the exponent
$ rho(g)=⨁_(a!=0) J^(a dot g). $
The coordinate rows make this a faithful representation. Reflect once as in §1. The parity of the rotation in the plane $a$ is $a dot overline(g)$, where the bar denotes reduction modulo two. These parities form the binary simplex code.

#sub[Example · Seven planes]
#let cells=("100","010","001","110","101","011","111")
#let chip(x)=box(width:100%,height:24pt,fill:if x=="1" {teal} else {rgb("#e6efee")},align(center+horizon,text(fill:if x=="1" {white} else {ink},size:10pt,x)))
#grid(columns:(1.1fr,)+(1fr,)*7,gutter:2pt,
[],..cells.map(a=>align(center,text(size:10pt,a))),
..range(3).map(i=>(align(center+horizon,[$e_#(i+1)$]),)+cells.map(a=>chip(a.at(i)))).flatten())
#text(size:10pt)[An entry of one denotes an odd quarter turn. The first two rows leave the plane 001 scalar. The third row removes the last such plane.]

For any list whose reductions fail to span $V$, a nonzero row vanishes on the list. On that plane every listed matrix is scalar. Its reflection commutes with the generated subgroup and corrects the determinant of $R$. In particular every list of fewer than $d$ arguments admits a common frame.

For $A_i=rho(e_i)$ consider the polynomial
$ Pf(sum_(i=1)^d t_i (A_i-A_i^t)) = 2^n product_(a!=0) (sum_(i:a_i=1) t_i). $
Indeed the skew block in plane $a$ is $2(sum_(i:a_i=1) t_i) J$. At all ones the product is strictly positive over the rationals. Reflection negates it. Hence the order is exactly $d$. Every spanning list separates, since an odd determinant is a unit modulo four and a spanning list contains a basis after reduction. #end

#sub[The frequency of separation]
For $k>=d$ independent uniform elements the probability of separation is $product_(j=0)^(d-1) (1-2^(j-k))$, provided the elements are sampled with replacement. Indeed the $d$ columns of the reduced $k$ by $d$ matrix must be independent. After $j$ independent columns their span contains $2^j$ of the $2^k$ possible next columns.

For the grid above, exactly $7 dot 6 dot 4=168$ of the $8^3$ ordered binary triples distinguish the frames. Among triples without order or repetition there are 28 bases. Lifting each entry to a residue modulo four leaves the separation test unchanged.

#pagebreak()
== 4. The lower bound
Let the source be finite abelian and suppose the order is $d>=2$. Elementwise conjugacy gives equality of complex characters. The underlying representations are equivalent. They are also orthogonally equivalent. Indeed a symmetric invariant form pairs each character space with its inverse space. A perfect pairing between two different spaces is unique up to independent changes of bases. On each self-dual space all nonsingular symmetric forms are equivalent over $C$. Applying these changes on the isotypic spaces supplies an orthogonal conjugator. It has determinant $-1$ by global nonconjugacy.

#sub[Lemma 4.1 · Restriction]
On a subgroup $B$ the two actions become conjugate in $SO$ if and only if a character of order dividing two occurs on restriction to $B$.

*Proof.* The determinant of the conjugator can be corrected exactly when the orthogonal centralizer contains an element of determinant $-1$. On a self-dual character space a reflection in a nonisotropic vector suffices. Otherwise each commuting isometry acts on each pair of inverse spaces by a matrix and its inverse transpose in paired bases. The determinants cancel. #end

#sub[Proof of Theorem 2.2]
Take a separating tuple of length $d$ and write $D$ for its generated group. On $D$ the weights occur in $n$ inverse pairs, with multiplicities, and none is self-dual. For each pair choose one character $chi$. Write $m$ for the order of $chi^2$, so $m>1$. Choose a prime $ell$ dividing $m$. The character $(chi^2)^(m \/ ell)$ has order $ell$. Evaluated on the $d$ generators, it gives a nonzero linear form on $F_ell^d$ after identifying the roots of unity of order dividing $ell$ with the additive field. If $chi$ becomes self-dual on elements expressed by integer rows of exponents, those rows must lie in this kernel modulo $ell$.

Suppose $n<2^d-1$. For each chosen prime there are
$ (ell^d-1)/(ell-1) >= 2^d-1 $
hyperplanes. Choose a hyperplane different from every kernel assigned to that prime. Take a basis in each chosen hyperplane. By the Chinese remainder theorem lift the bases simultaneously, entry by entry, to $d-1$ integer rows. For each character pair, some row avoids its assigned kernel, since distinct hyperplanes cannot contain each other. No character becomes self-dual on the subgroup generated by these rows. Lemma 4.1 gives separation with $d-1$ arguments, a contradiction. Section 3 attains the bound. #end

*Equality.* On $D$ every $chi^2$ must have order two. Indeed any choice of an odd prime would leave a missing hyperplane at every prime. The binary kernels must occur once each. If a square has order divisible by four, lift a basis of its kernel and adjust one row by twice a coordinate on which the square has full order. One of the two lifts avoids the kernel of the square itself. The other pairs are already excluded modulo two. This again gives separation with $d-1$ rows.
#pagebreak()
== 5. Finite centralizers
The rotations alone admit independent changes of phase. The centralizer thus contains a torus. To obtain finite centralizers, enlarge the source by simultaneous reflections in pairs of planes.

#note[*Theorem 5.1.* For every $d>=2$ and $n=2^d-1$ a finite 2-group admits a pair of observation order $d$ into $SO_(2n)$ with finite centralizers. The same holds for their projections to $PSO_(2n)=SO_(2n) \/ {plus.minus I}$.]

*Proof.* Let $Delta$ be generated by the rotations of §3 and all pair reflections. Its plane blocks lie in the dihedral group of order eight generated by $J,S$. Each generator preserves total orientation. Compare the inclusion with its conjugate by $R$. In each plane the product is
$ (J^m S^b)(J^u S^c)=J^(m+(-1)^b u) S^(b+c). $
Consequently the parities of the rotation exponents add, and the whole parity vector has the form $(a dot v)_(a!=0)$ for some $v in V$. For fewer than $d$ elements choose a nonzero row annihilating all their vectors. The blocks there belong to ${plus.minus I,plus.minus S}$. Reflection on that single plane commutes with the entire list. The original $d$ rotations still separate in $SO$.

The weights on the rotation subgroup are $plus.minus a$ modulo four. They are distinct, since reduction modulo two distinguishes the planes and the two signs differ on any nonzero coordinate. A commuting isometry acts on the two eigenlines in a plane by $(z,z^(-1))$. A pair reflection involving that plane exchanges the lines and forces $z=z^(-1)$. The centralizer consists exactly of the $2^n$ choices of block signs. A lift of a projectively centralizing element commutes with each generator up to a sign. Each sign pattern gives at most one coset of the finite centralizer.

If the projected rotation tuples were conjugate, a lift would match the original tuples up to a sign on each generator. Writing these signs as $(-1)^(b_i)$ translates the multiset of weights by $2b$ modulo four. Each inverse pair must be preserved since its reduction identifies it. Thus $a+2b=plus.minus a$ modulo four for every nonzero $a$. Equivalently $b in {0,a}$ for every such $a$, forcing $b=0$. This contradicts separation in $SO$. Conjugacies on shorter lists descend. #end

The dimension bound of §4 concerned abelian sources. Here the same dimension is sufficient with the additional centralizer requirement.
#pagebreak()
== 6. An invariant on the adjoint quotient
A Pfaffian can change under a change of lift. Squaring it also removes the orientation sign. The reference tuple provides a means of selecting a lift by traces before taking the alternating contraction.

Write $A=(A_1,...,A_d)$ for the rotations in §3. For an arbitrary tuple $X$ of special orthogonal matrices set $X^m=X_1^(m_1) dots.c X_d^(m_d)$ in this order. Define
$ f(X)=Pf(sum_i (X_i-X_i^t)), $
$ q_0 (X)=frac(1,4^d) sum_(m in {0,1,2,3}^d) Tr(X^m) Tr(A^(-m)). $
On a signed tuple $epsilon A$, the second expression is the inner product of its character with the original character of $(Z\/4)^d$. All weights have multiplicity one. The overlap is $2n$ for the trivial sign. For a nonzero sign vector $b$ the translated weights can coincide with original weights only in the plane $a=b$, where the translation interchanges both weights. Hence the overlap is exactly two. The same values hold for reflected tuples.

#sub[Proposition 6.1 · Projection by character overlap]
Put $L(t)=(t-2)/(2n-2)$. A simultaneous regular invariant on the adjoint tuples separating the two reference images is
$ Phi_0 (X)=sum_(epsilon in {plus.minus 1}^d) L(q_0 (epsilon X)) f(epsilon X). $

*Proof.* The sum is unchanged by independent sign changes and descends along the finite central quotient in each variable. Each summand is invariant under simultaneous special orthogonal conjugation. At the reference tuple only the trivial sign contributes. At its reflection the same summand survives with opposite Pfaffian. #end

#align(center)[#table(columns:(auto,auto,auto,auto),align:center,inset:6pt,stroke:none,fill:(x,y)=>if calc.even(y){rgb("#eaf3f1")},
[$d$],[Dimension],[Sign overlaps with multiplicity],[$f(A)$],
[2],[6],[$6 times 1$, $2 times 3$],[16],
[3],[14],[$14 times 1$, $2 times 7$],[3,072],
[4],[30],[$30 times 1$, $2 times 15$],[679,477,248])]
For instance, in the first row there are four choices of lift. Their overlaps are 6, 2, 2 and 2. The affine polynomial $L$ takes the respective values 1, 0, 0 and 0. Thus a test using the volume form is recovered even after the quotient has discarded the signs of the lifts.

The character calculation uses commutativity only at the reference images. The invariant is defined on all tuples. This distinction permits its application to independent group arguments even when the ambient group is nonabelian.
#pagebreak()
== 7. Global realizations
Inflation along a surjection preserves the order. Every short tuple maps to a short tuple, and every separating tuple lifts. On cyclic decomposition groups the actions are conjugate on the entire local group, by a conjugator that may depend on the place.

#sub[Number fields]
The locally cyclic realization theorem of Shafarevich, in the form of Kim and König #box[\[3, Theorem 5.1\]], applies to every finite solvable group. Apply it to $Delta$ over $Q$. The resulting finite-image representations agree up to conjugacy on all decomposition groups. The same reasoning applies to the abelian example.

For §1 take the compositum of $Q(zeta_5)$ and the cyclic quartic subfield of $Q(zeta_101)$. The Chinese remainder theorem gives the product of the two quartic groups. At 5 the second factor splits since $5^25 equiv 1 mod 101$. At 101 the first factor splits since $101 equiv 1 mod 5$. All decomposition groups are cyclic, including the one at infinity. The residue of 2 generates both quartic quotients. In these coordinates, arithmetic Frobenius at 37 and 11 has images $(1,0)$ and $(0,1)$ respectively. Thus these two primes give the Pfaffian calculation of §2 when the global frame is retained.

#sub[Everywhere unramified realizations over curves]
*Proposition 7.1.* In every odd characteristic, for some finite field and some smooth projective geometrically connected curve over it, $Delta$ is a quotient of the geometric fundamental group extending to a quotient of the arithmetic fundamental group.

*Proof.* Choose a sufficiently large finite field $k$ containing a primitive fourth root $i$. The rational function $z^4+z^(-4)$ gives a degree-eight Galois cover with transformations $z mapsto i z$ and $z mapsto 1/z$. Its three branch values are $2,-2,infinity$, by differentiation and the orders of the poles. Choose $2n$ copies with pairwise disjoint branch triples using fractional linear transformations on the target. Over the algebraic closure each successive intersection with the preceding compositum is everywhere unramified over the projective line, hence trivial by Riemann–Hurwitz. The geometric product has full group $D_8^(2n)$, where $D_8$ has order eight. The arithmetic group lies in the same product and therefore coincides with it.

Embed $Delta subset.eq D_8^n$ diagonally into the two halves. Inertia acts in at most one coordinate and hence intersects this diagonal trivially. The fixed field of the diagonal copy of $Delta$ gives the required base curve. The constants remain $k$ and the cover remains geometrically connected. #end



#pagebreak()
== 8. Excursion characters
A single Satake class is measured up to conjugacy. An excursion with several legs can retain the relative positions of the classes. In the split case let $H$ be the dual group over an algebraic closure of the $ell$-adic field, with $ell$ distinct from the curve characteristic. For a parameter $sigma$ and an invariant regular function $u$ on $H^I$ under simultaneous left and right translations, the associated scalar is
$ nu_(sigma) (I,u,gamma)=u((sigma(gamma_i))_(i in I)). $
Here $gamma$ is a tuple in the absolute Galois group. In the tensor description the same kind of function is a matrix coefficient with a diagonal invariant vector and covector. The invariant tensors create and contract the legs in the excursion construction #box[\[4, §1.3\]]. The scalar formula already makes sense before determining occurrence.

#note[*Theorem 8.1.* Let $H=PSO_(2n)$, $n=2^d-1$. For the two parameters constructed in §§5–7 the least cardinality of $I$ distinguishing their excursion scalars is $d+1$.]
*Proof.* For nonempty $I$ fix a reference index 0. Simultaneous right translation replaces $h_i$ by $h_i h_0^(-1)$. The remaining ambiguity is simultaneous conjugation. When $|I|<=d$, at most $d-1$ relative group elements remain. The two lists are conjugate by Theorem 5.1. For the reverse inequality take $gamma_0=1$ and lift the $d$ rotations to Galois elements. Use
$ u(h_0,...,h_d)=Phi_0 (h_1 h_0^(-1),...,h_d h_0^(-1)). $
This is regular and invariant under both translations, and gives opposite nonzero values by Proposition 6.1. Empty data are constant. #end

#sub[Conditional corollary · Automorphic occurrence]
Assume Hu’s Theorem A #box[\[5\]]. Take the split simply connected group of type $D_n$ with dual $H$ (for $n=3$, $D_3=A_3$). Both parameters are continuous with finite image, unramified everywhere, semisimple and elliptic by their finite centralizers. The characteristic bound for classical groups is satisfied. The cited theorem supplies nonzero cusp forms with these excursion eigencharacters. Intersect the two compact open levels to work in one space. The first distinguishing size remains $d+1$.

When $d=2$, two legs give one relative element. All such observations agree. Three legs can record the identity and the two quarter-turn generators, giving the values 16 and $-16$.

This conclusion concerns eigencharacters. It asserts neither a common irreducible representation nor hyperspecial invariance everywhere. Both the curve and the target may vary. The argument uses no realization theorem of Liu.
#pagebreak()
== 9. Arithmetic cohomology and orientation
Return to the quartic example of §7. Reduce its integral matrices modulo three and call the two resulting Galois modules $V,W$. Both have specified forms and volume elements. Give $M="Hom"(V,W)$ the action $g dot T=rho'(g)T rho(g)^(-1)$. The zeroth cohomology is the space of global intertwiners. Its restriction maps take a global matrix to the same matrix considered locally.

#sub[Proposition 9.1]
Over $F_3$ the space $H^0 (Q,M)$ has 729 elements. Exactly 64 are isometries. All 64 reverse orientation, although oriented isometries exist at every completion.

*Proof.* The three planes are irreducible because $x^2+1$ is irreducible over $F_3$ and each action contains a quarter turn. Their kernels differ, so there are no intertwiners between distinct planes. On one plane the centralizer algebra is $F_3[J]$, of dimension two. Every intertwiner is $R$ times a block diagonal matrix with blocks $a I+b J$. Thus the dimension is six. Isometry on a block requires
$ a^2+b^2=1. $
There are four choices, all of determinant one. Multiplication by $R$ reverses the orientation of each resulting global isometry. Every decomposition group is cyclic, so the integral reflection argument of §1 reduces to a local oriented isometry. #end

For the conjugation action through $rho$ on $SO_6 (F_3)$, put $c(g)=rho'(g)rho(g)^(-1)$. Direct multiplication gives
$ c(g h)=c(g) rho(g)c(h)rho(g)^(-1). $
Its class in nonabelian first cohomology is trivial precisely when the two representations admit an oriented intertwining isometry. It is locally trivial everywhere and globally nontrivial.

#sub[The comparison question]
A derived comparison for finite additive modules such as the one proposed in #box[\[6\]] does not directly compute this nonabelian pointed set. Even the degree-zero calculation requires evaluation, contraction, the two forms and the induced map on top exterior powers. One can ask whether a synthetic realization preserves those diagrams and their localization maps coherently. The example supplies a test with a known answer. The proof above uses ordinary invariants only.
#pagebreak()
== 10. Prior work and scope
Elementwise conjugacy has a substantial history. Larsen studied when it implies conjugacy of homomorphisms. Lafforgue #box[\[4, §2.3\]] identifies the corresponding limitation of Hecke data and discusses a possible common representation in different summands. The latter assertion would be stronger than our conditional corollary in §8. Yu #box[\[7\]] distinguishes separation of classes from generation of invariant rings. We study separation.

Weidner #box[\[1, pp. 14–16\]] gives the example of §1 and a Pfaffian criterion. His higher-dimensional examples retain two generators. The construction here varies the number of arguments by taking all nonzero binary linear forms. The lower bound permits arbitrary finite abelian sources. The pair reflections, the sign projection and the two-copy construction allow the distinction to persist for elliptic adjoint parameters over a curve.

The review concerns the exact order, its dimension cost and the resulting family of excursion tests. Priority for these statements remains open. In particular, a general theorem in another language about restrictions to subgroups of bounded generator number could subsume part of the argument.

#sub[References and accompanying calculations]
#set text(size:10.3pt)
#set par(leading:.49em,spacing:.64em)
#let ref(n,u,t)=[#tag([#n.]) #link(u)[#t]]
#ref(1,"https://arxiv.org/abs/1809.03644",[M. Weidner, _Pseudocharacters of Classical Groups_, arXiv:1809.03644, §4.])

#ref(2,"https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-lxii-order.pdf",[Arithmetic Tensor Geometry, Paper LXII, _How many transformations must be observed together?_ Review draft.])

#ref(3,"https://arxiv.org/pdf/1911.08742#page=13",[K.-S. Kim and J. König, _On Galois extensions with prescribed decomposition groups_, Theorem 5.1, attributed to Shafarevich.])

#ref(4,"https://arxiv.org/abs/1404.6416",[V. Lafforgue, _Introduction to chtoucas for reductive groups and to the global Langlands parameterization_, §§1.3, 2.3 and Proposition 5.7.])

#ref(5,"https://hexagonmath.org/pdf/2611.00398v1#page=4",[B. Hu, _Automorphic realization of Langlands parameters for split groups over global function fields I_, November 2026 preprint, Definition 1.1 and Theorem A.])

#ref(6,"https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L27831-L27845",[OpenAI, _Synthetic arithmetic cohomology II_, December 2026 preprint, derived recovery theorem.])

#ref(7,"https://arxiv.org/abs/1806.06316",[J. Yu, _Acceptable compact Lie groups_, arXiv:1806.06316, especially Example 2.1.])

#ref(8,"https://jihaoliu.org/abs/2612.0205v1/",[J. Liu, _Global Langlands functoriality over function fields_, liuXiv 2612.0205v1, §§1–4. Motivation for the distinction between realization and descent.])

#link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/check_lxxvi.py")[Exact checks] cover small cases and the finite intertwiner calculation. No formal verification is claimed.
