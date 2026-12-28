#set page(paper:"a4", margin:(x:23mm,y:22mm),header:context [#set text(size:9pt,fill:rgb("#08655e")); ARITHMETIC TENSOR GEOMETRY    /    LXIII #h(1fr) REVIEW DRAFT    ·    #counter(page).display()])
#set text(font:"Georgia",size:11.7pt,fill:rgb("#142c39"))
#set par(leading:.62em,spacing:.84em)
#show heading: set text(fill:rgb("#08655e"))
#show link: set text(fill:rgb("#08655e"))
#let boxnote(body)=block(width:100%,fill:rgb("#eaf3ef"),inset:11pt,body)
= Reading p-adic dimension from the cost of identifying a cyclic action
#text(size:13pt)[Adaptive probes, lifting obstructions and prime splitting]

#boxnote[*Abstract.* A hidden cyclic quotient acts transitively on $p^h$ labels. We ask for the cycle type of one named element at a time. On a free rank-$d$ register over $ZZ \/ p^h ZZ$, for $d>=2$, the optimal deterministic worst-case number of questions is $1+(p-1)h(d-1)$. This recovers analytic dimension in sufficiently deep uniform groups. With one known full cycle we obtain an exact formula for mixed exponents as well. First differences of that cost count liftable characters. We separate observations on a fixed group from observations made deeper in its filtration.]

== 1. One transformation per question
A transitive finite action of an abelian group is determined by a stabilizer. Individual fixed counts for *all* elements therefore suffice. How many must we actually ask for? In Paper LXII [1] we bounded the number of transformations in a question. Here we fix that number at one and optimize the number of questions. We also allow a finer reply than a fixed count.

Let $p$ be prime, $h>=1$, $R=ZZ \/ p^h ZZ$. The unknown is a surjection $a:G arrow.r R$ modulo multiplication by a unit. For profinite $G$ require continuity. This specifies an action by translations on $R$, up to equivariant relabeling. Indeed its kernel is the stabilizer, and two maps with that kernel differ by an automorphism of the cyclic target. Equivalently we ask for a permutation action on the primitive idempotents of the split algebra $QQ^(p^h)$ with coordinatewise multiplication.
$ "reply"(x)=v(a(x)), quad v(y)=max {j<=h : y in p^j R}. $
Here $v(0)=h$. A reply $j$ means $p^j$ cycles of length $p^(h-j)$. The observer knows the group, coordinates and promise, and can choose any element. Computation between queries is free. We do not charge the bit size of a query, nor attempt to infer the group from an unmarked action.

*Precedents.* At precision one the dual problem is projective point search [2]. Our lower bound combines a minimum-answer path with a classical coset-cover theorem [3,4]. The group-theoretic input is standard uniform group theory [5]. The contribution proposed for review is the exact precision-dependent search cost and the interpretation of its increments. No priority claim is made.

#boxnote[*Reading the experiment.* The smallest nontrivial transitive action of a pro-$p$ group has $p$ labels when one exists. At that size a single unknown stabilizer is a hyperplane in the elementary abelian quotient. Increasing the labels to $p^h$ lets us ask which hyperplanes lift to cyclic quotients. We study only these cyclic actions for $h>1$.]
#pagebreak()
= 2. One full cycle as a reference
Write $C_(p^s)$ for a cyclic group of order $p^s$. Suppose the topological abelianization is
$ G^"ab" = ZZ_p e ⊕ ZZ_p^r ⊕ ⨁_i C_(p^(s_i)), $
with finitely many positive $s_i$. We promise that $a(e)$ is a unit, where a lift of $e$ is understood. Thus each class has a unique representative with $a(e)=1$. The same argument works with finite cyclic factors in place of free factors if their exponents are at least $h$.

#boxnote[*Theorem 1.* With the reference promised, the exact cost is
$ C_h=(p-1)(h r+sum_i min(h,s_i)). $
No query is charged for the promise.]

*Upper bound.* Each free coordinate gives an arbitrary value in $R$. A coordinate of order $p^s$ has value $p^(h-b)y$ with $b=min(s,h)$ and $y$ arbitrary modulo $p^b$. Take $b=h$ for a free coordinate. If $y$ is known modulo $p^j$, choose a candidate $t$ for its residue modulo $p^(j+1)$. Probe the generator minus $p^(h-b)t e$ in the abelianization. The reply is at least $h-b+j+1$ exactly on a match. Test at most $p-1$ candidates, inferring the last if necessary. Sum over the digits.

*Lower bound.* The normalized candidate space is an affine copy of an abelian $p$-group $B$ with $log_p abs(B)=h r+sum_i min(h,s_i)$. On each query follow the smallest attainable reply $j$ among current candidates. Every rival discarded at this step lies in the set
$ {b in B : a_b(x)=0 " modulo " p^(j+1)}. $
For $j=h$ discard nothing and use the empty set. Otherwise the condition is an affine homomorphism equation, so the set is empty or a coset of a subgroup of $B$. It misses the eventual survivor. Across the entire path these cosets cover all other candidates, including candidates discarded earlier. The coset statement is on the original chart, regardless of the shape of later candidate sets.

Append the singleton survivor. It is irredundant in the resulting cover. Lettl and Sun [3] give at least $1+(p-1)log_p abs(B)$ cosets counting that singleton. Remove it to obtain the lower bound. The singleton chart itself takes zero questions.

*Why several possible replies do not spoil the bound.* Along the minimum path every strictly larger valuation belongs to a single nested threshold. Counting answer symbols alone would miss this constraint.
#pagebreak()
= 3. Buying the reference
#boxnote[*Theorem 2.* For $G=R^d$, $d>=2$, with no promised unit coordinate, the exact cost of learning a surjective row up to units is
$ Q_h(d)=1+(p-1)h(d-1). $
For $d=1$ there is just one action and the cost is zero.]

*Upper bound.* Probe successive coordinate vectors until a unit occurs. After $d-1$ failures the last is a unit by surjectivity. If the first unit occurs at position $i$, normalize there. Each of the $i-1$ preceding values is known to be zero modulo $p$, so at most $h-1$ digits remain for each. The $d-i$ later coordinates need at most $h$ digits. With $a=i-1$ this costs at most
$ a+1+(p-1)(h(d-1)-a) <= 1+(p-1)h(d-1). $
For the last position the displayed count even allows a redundant query.

*Lower bound.* For any nonzero first probe $x$, write $x=p^s u$ with $u$ primitive. A unit entry lets us complete $u$ to a basis by elementary operations. Answer $s$. All normalized rows with $a(u)=1$ survive. In that basis Theorem 1 requires another $(p-1)h(d-1)$ questions. A zero query also leaves such a chart. At least one query is necessary because there are multiple actions.

#boxnote[*A small case.* A binary rank-three register at precision two has $(4^3-2^3)/2=28$ primitive rows up to units. A query has three possible replies. Four ternary questions could encode 81 words, yet four permitted probes cannot identify the action. The chart forces a fifth question.]

== Field comparison
Over $FF_q$ at precision one, identification of a projective point by subspace membership has the same answer $1+(q-1)(d-1)$ for $d>=2$. The upper strategy uses hyperplanes only [2, Theorem 1.3]. For the lower bound answer no whenever possible. Forced yes answers lose no candidates. Enlarge each rejected proper subspace to a hyperplane missing the final point. These hyperplanes cover all other points. Use the first as infinity. In the resulting affine chart the remaining hyperplanes cover everything except a single point.

For completeness, multiply their affine equations. Reduce modulo $X_i^q-X_i$ without increasing degree. The function is supported at a single point, moved to zero by translation. Its unique reduced polynomial is a nonzero multiple of $product_i (1-X_i^(q-1))$ by one-variable interpolation successively in every variable. This costs degree $(d-1)(q-1)$ in addition to the hyperplane at infinity. This is the classical punctured-grid argument. Here the equations are field-linear. The mixed-precision proof on page 2 instead permits arbitrary subgroup cosets.
#pagebreak()
= 4. Dimension and depth
Let $U$ be a uniform pro-$p$ group of analytic dimension $d>=1$. Put $U_n=U^(p^n)$ for $n>=0$. For the lower $p$-series $P_i$ we have $U_n=P_(n+1)$, successive indices $p^d$, and $[P_i,P_j] subset.eq P_(i+j)$ [5]. Thus
$ [U_n,U_n] subset.eq U_(2n+1) subset.eq U_(n+h) quad (1<=h<=n+1). $
In this range $U_n \/ U_(n+h)$ is abelian, generated by $d$ elements, killed by $p^h$ and of size $p^(d h)$. It is therefore $R^d$. Every continuous cyclic action in our model on $U_n$ factors through it. Any query on the quotient lifts.

#boxnote[*Corollary 3.* For $d>=2$ and $h<=n+1$, the optimal query cost on $U_n$ recovers
$ d=1+(Q_h-1)\/((p-1)h). $
In particular $h=1$ suffices on $U$ itself. Zero cost means dimension one under the positive-dimensional uniform promise. Every compact p-adic analytic group contains an open uniform pro-p subgroup [5].]

The observer must be working on the specified subgroup. The formula for a group of unknown type at its original scale need not measure dimension. For example $ZZ_p^2$ and $ZZ_p times C_p$ have identical order-$p$ quotient searches, although their analytic dimensions are two and one. A finite group can even have the same first reading. The value measured here is an optimal worst-case cost, not the length of one transcript.

== Why deeper questions can give a different answer
Take $p$ odd and $s>=1$. On $ZZ_p^3$ use
$ (x,y,z)(u,v,w)=(x+u,y+v,z+w+p^s x v). $
Bilinearity gives associativity. Commutators fill the central $p^s ZZ_p$ and the three coordinate generators topologically generate. The $p$th power has coordinates $(p x,p y,p z+binom(p,2)p^s x y)$, so the group is powerful, torsion-free and uniform. Its power subgroups are $p^n ZZ_p^3$ with the induced law. Dividing all coordinates by $p^n$ replaces $s$ by $s+n$. The abelianization is therefore two free factors and one cyclic factor of exponent $p^(s+n)$. This example realizes the boundary exactly when $s=1$.
#pagebreak()
= 5. A cohomological cost curve
Fix the group and reference of Theorem 1. Set $C_0=0$. With trivial coefficients let $I_h$ be the image of continuous $H^1(G,ZZ \/ p^h ZZ)$ in $H^1(G,FF_p)$ under reduction. These are spaces of characters that lift to precision $h$. A cyclic factor contributes a nonzero reduced character precisely when its exponent is at least $p^h$. Free factors always contribute.

#boxnote[*Proposition 4.* Under the stated free-reference assumption,
$ dim I_h=1+(C_h-C_(h-1))\/(p-1). $
Moreover $(2 C_h-C_(h-1)-C_(h+1))\/(p-1)$ counts the cyclic factors of exact order $p^h$ in the abelianization.]

This follows by differencing the formula of Theorem 1. The extra one is the normalized reference. The eventual slope recovers the free rank minus one, in units of $p-1$. Thus the entire curve determines the finitely generated abelianization up to isomorphism. Groups with the same abelianization and reference can have identical curves and different commutator laws.

*Where higher cohomology enters.* For $h>=2$, the coefficient sequence
$ 0 arrow.r ZZ \/ p^(h-1) ZZ arrow.r^p ZZ \/ p^h ZZ arrow.r FF_p arrow.r 0 $
gives a connecting map from $H^1(G,FF_p)$ to $H^2(G,ZZ \/ p^(h-1) ZZ)$ [6]. Its kernel is $I_h$. Consequently the measured slope loss from the first step equals the dimension of the image of this specific obstruction map after division by $p-1$. It need not determine all of $H^2$.

== A moving breakpoint
For the group of Section 4, promise a full cycle on the first coordinate and take $p=3$, $s=1$. The price is $2(h+min(h,1+n))$.
#align(center,table(columns:6,inset:6pt,stroke:none,fill:(x,y)=>if y==0 {rgb("#d8ebe6")},[Depth],[h = 1],[2],[3],[4],[5],[0],[4],[6],[8],[10],[12],[1],[4],[8],[10],[12],[14],[2],[4],[8],[12],[14],[16],[Free rank 3],[4],[8],[12],[16],[20]))
Holding the subgroup fixed and increasing precision eventually sees just the two free directions. Moving to deeper subgroups first preserves all three directions at any fixed precision. These are distinct experiments, even though both use only cyclic actions.

*Failure at fixed depth.* Compare this three-dimensional group at depth zero with $ZZ_p^2 times C_(p^s)$ of dimension two. They have identical abelianizations, so every cyclic query problem factors through precisely the same data at every precision. On taking $p^n$ powers the finite cyclic factor of the abelian example instead has length $max(s-n,0)$. Once $n>=s$, the first-step reference costs are $p-1$ versus $2(p-1)$.
#pagebreak()
= 6. Paying with primes
Inside the cyclotomic field of conductor $19 dot 37$ take the quotient obtained by discrete exponent coordinates to base two modulo 19 and 37, reducing each exponent modulo nine. Here this means a lookup table on 18 and 36 residues respectively. The residue of 2 generates both unit groups. The Chinese remainder theorem gives a known Galois quotient $(ZZ \/ 9 ZZ)^2$. An unramified prime acts on roots of unity by raising to its own power. The two residue coordinates thus name a probe without any conjugacy choice.

Let the hidden degree-nine subfield be the fixed field of the kernel of $(1,5)$. We observe the common residue degree, i.e. cycle length. In this example it is nine for a unit, three for a nonzero multiple of three and one for zero.

#align(center,table(columns:4,inset:6pt,stroke:none,fill:(x,y)=>if y==0 {rgb("#d8ebe6")},[Prime],[Probe],[Length],[Deduction],[401],[$(1,0)$],[9],[Normalize the first entry],[113],[$(0,1)$],[9],[Second entry is a unit],[257],[$(-1,1)$],[9],[Second entry is 2 mod 3],[109],[$(-2,1)$],[3],[Exclude 2 mod 9],[839],[$(-5,1)$],[1],[Second entry is 5 mod 9]))
Theorem 2 gives five as the worst-case optimum for the full family. Dirichlet’s theorem supplies unramified primes for every desired pair of residue coordinates [7]. The model charges one per splitting observation and assumes known ambient coordinates. It makes no claim about least prime size, cost of finding primes, or constructing a field from an abstract group. This is an arithmetic instantiation of the finite quotient experiment.

== What remains open here
With a known full cycle we have the mixed-exponent optimum. Without one, suppose there are $m>=2$ factors of length at least $h$ and remaining lengths $b_i<h$. Restricting to the first normalized chart gives a lower bound $(p-1)(h(m-1)+sum b_i)$. Seeking a pivot among the long coordinates as in Section 3 costs at most one more. Does the extra question always persist? For a unique long factor the promise is automatic.

Other open targets include the minimum degree of general transitive pairs from Paper LXII, joint optimization of prime heights and query count, and detection of genuinely nonabelian invariants using noncyclic targets. Neither the reference price nor the unit-free formula settles the general transitive problem.
#pagebreak()
= 7. Reproduction and attribution
#align(center,table(columns:5,inset:6pt,stroke:none,fill:(x,y)=>if y==0 {rgb("#d8ebe6")},[p],[Precision],[Rank],[Candidates],[Optimum],[2],[1],[3],[7],[3],[3],[1],[3],[13],[5],[2],[2],[3],[28],[5],[3],[2],[2],[12],[5],[3],[2],[1],[1],[0]))
The #link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/check_dimension.py")[exact checker] enumerates primitive rows modulo unit scaling and all probe vectors, including imprimitive ones. For each candidate set it searches increasing depth, retaining a query if every nonempty answer block admits the remaining depth. It skips unsplit sets and uses the elementary leaf-count bound. Eight free and four normalized mixed cases are included. The five prime probes are calculated independently from the finite residue tables.

The #link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/DimensionSearch.lean")[Lean module] formalizes minimum-answer paths in arbitrary adaptive trees, the extra first query under a chart lower-bound hypothesis, injectivity of the cost expression for ranks at least two, and cost increments for lists of cyclic lengths. The coset theorem, construction of the specific charts, matching algorithm, cohomology and analytic-group input remain manuscript arguments.

*Scope.* The field search strategy comes from [2]. Its Theorem 1.3 gives bounds. We include the covering reduction rather than infer priority from those bounds. Punctured covers, uniform group coordinates and the long exact sequence are established tools. The prime-power formulation, lifting-cost interpretation and depth comparison are proposed for review. An independent literature check for equivalent search models is desirable.

== References
#text(size:9.7pt)[
1. ATG project, #link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-lxii-order.pdf")[How many transformations must be observed together?], Paper LXII, review draft.
2. T. Héger, B. Patkós and M. Takáts, #link("https://arxiv.org/abs/1309.6731")[Search problems in vector spaces], §3.
3. G. Lettl and Z.-W. Sun, #link("https://arxiv.org/abs/math/0411144")[On covers of abelian groups by cosets].
4. B. Szegedy, #link("https://arxiv.org/abs/math/0411244")[Coverings of abelian groups and vector spaces].
5. J. D. Dixon, M. P. F. du Sautoy, A. Mann and D. Segal, #link("https://www.cambridge.org/core/books/abs/analytic-prop-groups/uniformly-powerful-groups/BBBE7BB2656587E512519720CB328695")[Analytic pro-p groups], chapters 1, 4 and 8.
6. J. Neukirch, A. Schmidt and K. Wingberg, Cohomology of Number Fields, chapter I, continuous cohomology.
7. J.-P. Serre, A Course in Arithmetic, chapter VI, Dirichlet’s theorem.

Ben Krueger directed the inquiry and curates the project. OpenAI Codex developed the arguments, text, Lean and checks. Independent review pending.]
