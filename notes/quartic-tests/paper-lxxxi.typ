#set page(width:210mm,height:270mm,margin:(x:23mm,y:23mm),header:context [#set text(size:9pt,fill:rgb("#00675f"))
ARITHMETIC TENSOR GEOMETRY   /   LXXXI #h(1fr) REVIEW DRAFT   ·   #counter(page).display()
#line(length:100%,stroke:.5pt+rgb("#00675f"))])
#set text(font:"Georgia",size:11.4pt,fill:rgb("#142d40"))
#set par(leading:.58em,spacing:.72em)
#show heading: set text(fill:rgb("#00675f"))
#show link: set text(fill:rgb("#00675f"))
#let note(x)=block(width:100%,fill:rgb("#e7f4f1"),inset:10pt,radius:2pt,x)
#let sub(x)=block(above:10pt,below:4pt,text(size:12pt,weight:"bold",fill:rgb("#00675f"),x))
= Conservation on a quartic form
#text(size:13pt)[When countably many exact tests imply a single global state]
#v(3pt)
#text(size:9.5pt)[Ben Krueger · direction and curation #h(1fr) OpenAI Codex · argument, verification and text]

#note[*Abstract.* Over ZF + DC we characterize determinacy by a support-constrained extension principle for one real quartic form. Its real projective singular points and mixed coefficients recover the underlying two-colouring without a marked basis. Every countable panel of tests on a blocker admits a zero–one solution. Even the assertion of a global positive finite load on every test, with no uniform bound, recovers AD. We prove a sharp finite-support estimate, separate existence from query cost, and give a quartic outside the class where extension fails.]

#sub[1   A principle without distinguished coordinates]
Let $Q$ be a real homogeneous quartic, given by a symmetric four-linear form on an algebraic vector space $V$. Its outcomes are lines $[u]$ with $u != 0$ and $d Q_u (v)=0$ for every $v$. For distinct outcomes take the sign of the coefficient of $s^2 t^2$ in $Q(s u + t v)$. Rescaling representatives multiplies this coefficient by a positive square. Call positive pairs red and negative pairs blue. We consider examples without zero pairs.

A test is a maximal pairwise red set. Given allowed outcomes $A$, take a function $w$ from all outcomes to nonnegative reals, zero off $A$. The load $L_w(D)$ is the supremum of finite subsums on a test $D$. A state on a panel of tests gives load one on each test in that panel.

#note[*Extension principle.* For every allowed set, if every countable panel admits a state, there is a state on all tests.]

The local witnesses may differ. No agreement of preassigned numerical data is required. The principle is invariant under arbitrary invertible linear transport of the form and the allowed set. It concerns a normalization of nonnegative masses. It makes no hypothesis about energy or entropy.

#sub[Main theorem]
For the single isomorphism class constructed in §2 on Baire space, the extension principle is equivalent to AD. The same equivalence holds if the conclusion asks only for strictly positive finite load on every test. The proof uses no universal measurability assumption.

#sub[Why a countable panel?]
On the alternating form, even an adversarially chosen countable list of entire tests will pass whenever each individual test contains an allowed point. These are tests on infinite objects. A solution to a panel may place all its mass on points absent from a different panel. The question is whether mass can keep moving indefinitely as constraints accumulate.

#pagebreak()
= Recovering the outcomes
#sub[2   A quartic with integral coefficients]
Let $X = NN^NN$. Set $K_(i j)$ to $+1$ when the first difference of distinct sequences is even (start at zero), and $-1$ otherwise. Put zero on the diagonal. On the space of finitely supported real families let
$ Q(x) = sum_(\{i,j\} subset.eq X, i != j) K_(i j) x_i^2 x_j^2, $
counting unordered pairs once. This presentation constructs the form. We then forget the coordinates. The construction also works for any sign graph in which every finite set of at least two vertices has a bipartition into nonempty parts with constant cross sign. In our example separate one child from the rest at the first split of the finite family.

#note[*Cut estimate.* On a support of size $m >= 2$, set $w_i=x_i^2$, $M=sum_i w_i$ and $r=max_i abs((K w)_i)$, restricting rows to that support. Then $m r >= M$.]

*Proof.* Reverse all signs if necessary to make the cut positive. Write $a,b$ for part sizes and $P,R$ for their total weights. Each row in the first part is at least $R-P+w_i$, since the diagonal vanishes. Summing on each side gives
$ a(R-P)+P <= a r, quad b(P-R)+R <= b r. $
Multiply respectively by $2b-1$ and $2a-1$ and add. Thus $(4a b-m)r >= (2a-1)(2b-1)M$. Now $m(2a-1)(2b-1)-(4a b-m)=(a-b)^2$ and $4a b-m>0$. This proves the bound. Two equal groups, negative within and positive across, with equal masses, give equality for every even size. Use two first digits and distinct second digits within each group.

#sub[Singular lines and equivalence]
The derivative in direction $e_i$ is $2x_i(K w)_i$. Hence only coordinate lines are singular, and each such line is singular. The mixed sign on those lines is exactly $K$. A linear equivalence therefore induces a sign-graph isomorphism. Conversely such an isomorphism gives a linear equivalence by permuting basis vectors. The cut estimate is in the displayed presentation. Its zero-versus-nonzero consequence is intrinsic.

The cut hypothesis matters. On five points take positive cycle edges and negative diagonals of the pentagon. Every row sums to zero, so the all-ones vector gives an extra singular line.

#pagebreak()
= Countable panels and full extension
#sub[3   What already holds in ZF + DC]
We give the argument for the alternating example. A maximal red family consists of all plays consistent with a fixed rule for odd digits. A maximal blue family fixes the even digits as functions of the past. Indeed, on the constrained turns any two members extending the same past must prescribe the same digit. Complete missing prescriptions with zero and use maximality. Opposite maximal families meet once by recursion. This is the classical strategy correspondence of Blass.

Call $A$ a blocker if it meets every test. We need the following lemma from LXXX in either orientation. If a target is covered by countably many outcome families of one side, that side can force it or the other side can avoid it. Here is the proof.

Let $W$ be the positions from which the first side in this assertion can force the target. If the root is outside $W$, start with the first covering rule. From the current position outside $W$ there is a continuation following that rule from now on, staying outside $W$ and missing the target. Otherwise following the rule until entry into $W$ and then switching to a winning witness would force the target. Use countable choice for these continuations and the winning witnesses at finite positions.

The other side follows that continuation until the covered side deviates. This deviation still leaves the position outside $W$, since the covered side could otherwise choose a winning child. Move to the next rule and repeat. Finitely many deviations leave a final continuation missing the target. Infinitely many violate every covering rule. This proves the lemma.

#note[*Panel lemma.* Every blocker admits a zero–one state on any countable panel, supported on at most countably many allowed outcomes.]

For tests $D_n$ in the panel, give the odd side target $(union_n D_n) without A$. It is covered by the listed odd rules. It cannot be forced, since that would give a test disjoint from $A$. By the lemma an even rule avoids it. Keep only its unique intersections with the listed tests, removing duplicates. Each is allowed, and no test sees two of them because they belong to a single blue family. The empty panel is immediate.

Conversely singleton panels require the blocker property. This identifies the precise local hypothesis. In particular the countable result is stronger than checking finite truncations of the kernel.

#pagebreak()
= Where determinacy enters
#sub[4   Global loads]
Under AD, a blocker contains a maximal blue family. Indeed the odd side cannot force its complement. The indicator of this family is a state on all tests.

Conversely suppose every allowed set passing the panel condition admits a common weighting with $0 < L_w(D) < infinity$ for every test. For any blocker the panel lemma now supplies the premise. The positive support meets every test. Label its points by the least natural $k$ with $w(x) >= 2^(-k)$. Each test sees finitely many points of any fixed label.

Fix a point of label $k$. Other points of that label cannot first differ from it at arbitrarily late even indices. Choosing a sequence with strictly increasing such indices gives an infinite red family of that label, extendible to a test. Grouping points by label, least cutoff and prefix before that cutoff gives countably many blue sets. Each extends to an even rule. Apply the covering lemma to the positive support. The odd side cannot avoid it, so an even rule forces it. Every payoff therefore either misses a test or contains a maximal blue family. This proves AD.

#note[*Gap.* For an allowed set define the best uniform error by taking the infimum over supported weights of $sup_D abs(L_w(D)-1)$, with infinite loads assigned infinite error. On this form the answer is zero or one. Error strictly below one yields a maximal blue family by the same proof, hence exactness. Zero weights always attain error one.]

#sub[5   A class of forms]
The principle for all sign forms on full branch sets of nonempty pruned subtrees of finite natural sequences, with a sign at each splitting node determining cross signs, is also equivalent to AD. Section 2 still applies. Under AD assign even-side control to positive nodes, odd-side control to negative nodes. At unary nodes the move is forced. Simulate each level by an ordinary pair of natural moves with only the controlling side’s digit used and the other forced to play zero. First illegal move loses. A winning rule restricts to legal histories by simulating the forced digits. Thus for a blocker the positive-node side wins and supplies a maximal blue family. The reverse direction uses the alternating example alone.

#sub[An intrinsic sufficient class]
One can state a version with no tree supplied. Start with all singular lines and require a nonempty set with every distinct pair coloured. In every nonsingleton block, one colour graph must be disconnected with at most countably many connected components. Split into those components and repeat. Require that each infinite descending chain obtained this way have exactly one common point.

Indeed the other colour connects across components, so the split is unambiguous. Singletons can repeat forever. By DC the countably many levels have countably many blocks in total and children can be numbered. The intersection requirement gives the full branch set, with cross sign opposite the disconnected colour. Thus AD suffices. Conversely the alternating form qualifies, since at each prefix the disconnected colour has exactly the next-digit cylinders as components. Extension for this intrinsic class therefore implies AD.

#pagebreak()
= Failure and search cost
#sub[6   A quartic where even vanishing error is insufficient]
Index two families $X=\{x_i\}$ and $Y=\{y_i\}$ by reals. Colour $X$ red, $Y$ blue and cross pairs red except the blue matching $x_i,y_i$. Use the quartic of §2. Its only singular lines are still the coordinate lines. Within either family alone the assertion follows from constant sign. For mixed finite support let $p_i,q_i$ be squared coordinates with totals $P,R$. At an active $x_i$ the row equation requires $2q_i=P-p_i+R$. Two active $x$’s would each require strictly more than half the $Y$ mass. With one active $x_i$, the matching $y_i$ is active and its row is $-P-R+q_i<0$. This proves the assertion.

Allow only $X$. The tests are $X$ and its single replacements $(X without \{x_i\}) union \{y_i\}$. Every countable panel admits a point mass at an unreplaced index. Global normalization forces total mass one and every individual mass zero, impossible under the finite-subsum convention. Uniform mass on $n$ distinct allowed points gives worst error $1/n$. Thus the infimum is zero and unattained. This counterexample concerns exact extension. Two distinct point masses already give positive finite load everywhere.

#sub[7   What does finding a state cost?]
Use $n$ rows of $m$ points each, blue within and red across, with both sizes positive. A test chooses one point per row. A promised blocker contains a complete row. Comparing tests differing in one row shows that any global state is constant on each row, so a positive row must be complete. With deterministic membership queries, the exact worst-case cost is $(n-1)m$. Check all but one row, using the promise if needed. Against any search, answer yes until the last fresh query in a row, then no while another candidate remains. Until only one candidate remains any candidate can still be spoiled while completing another. No output state can then be guaranteed. Each elimination costs $m$ queries.

On the alternating infinite example, even a fixed countable ordinal budget of adaptive membership queries cannot suffice for arbitrary blockers. Follow all negative answers. Two disjoint even rules starting with 0 and 1 can each avoid the countably many queried paths by fixing their later even digits diagonally. Their outcome sets are disjoint blockers consistent with the same transcript and cannot share a supported state. The budget here is fixed in advance and the output depends only on the replies.

#pagebreak()
= Context and verification
#sub[8   Relation to earlier work]
Blass identifies strategies with maximal cliques by first disagreement. Geschke, Goldstern and Kojman treat the binary parity colouring and Lipschitz coverings. Wilce’s test spaces supply the familiar normalization of weights on overlapping tests. A state here is atomic in the finite-subsum sense even on uncountable tests. There is no appeal to a quantum measurement postulate.

The finite cut condition is the recursive join and union description of finite cographs. Infinite decomposition trees need more care. The full branch hypothesis in §5 specifies exactly which completed paths are present. Encoding discrete structures by forms has precedents in work on algebra isomorphism and equivalence of forms. The feature used here is recovery by real singular lines of a particular signed quartic without new coordinates.

#note[*Interpretation.* The input to the extension principle consists of a form and a support constraint. The locally feasible assignments need not be mutually compatible. Passing from separate countable solutions to one assignment is the axiom. Basis independence removes the need to specify the axes separately. The form itself still contains the branching structure.]

#sub[9   Evidence and review questions]
The companion Lean module verifies the finite cut inequality after orienting the cross sign, and scalar implications used in §6. Paper LXXX verifies part of the thin-cover argument in Lean. Real singular-line recovery, countable avoidance, set theory and query lower bounds here are written proofs. The standalone script checks 119,142 positive mass assignments across 534 labelled cut graphs of sizes two through five, a pentagon failure and four exact decision-tree costs. No priority or peer-review claim.

#text(size:9.7pt)[
#link("https://sites.lsa.umich.edu/ablass/wp-content/uploads/sites/1471/2025/10/sll.pdf")[A. Blass, _Some Semantical Aspects of Linear Logic_, p. 22.] \
#link("https://arxiv.org/abs/math/0205331")[S. Geschke, M. Goldstern and M. Kojman, _Continuous Ramsey theory on Polish spaces and covering the plane by functions_, §3.] \
#link("https://arxiv.org/abs/quant-ph/0405178")[A. Wilce, _Topological Test Spaces_.] \
#link("https://homepages.math.uic.edu/~mht/papers/cographs.pdf")[V. Cipriani, E. Fokina, M. Harrison-Trainor, L. Ko and D. Rossegger, _Dichotomy results for classes of countable graphs_.] \
#link("https://www.cse.iitk.ac.in/users/nitin/papers/stacs06.pdf")[M. Agrawal and N. Saxena, _Equivalence of 𝔽-algebras and cubic forms_.] \
#link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/tree/main/notes/thin-blockers")[ATG LXXX, _Thin blockers and determinacy_, §§2–4.]]

*Open.* Can one recognize the extension class by intrinsic conditions on singular lines weaker than full branch presentation? Can a natural analytic compactness condition yield the desired extension without silently assuming the same support selection?
