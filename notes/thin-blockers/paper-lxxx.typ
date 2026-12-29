#set page(width:210mm,height:270mm,margin:(x:23mm,y:23mm),header:context [#set text(size:9pt,fill:rgb("#00675f"))
ARITHMETIC TENSOR GEOMETRY   /   LXXX #h(1fr) REVIEW DRAFT   ·   #counter(page).display()
#line(length:100%,stroke:.5pt+rgb("#00675f"))])
#set text(font:"Georgia",size:11.4pt,fill:rgb("#142d40"))
#set par(leading:.58em,spacing:.72em)
#show heading: set text(fill:rgb("#00675f"))
#show link: set text(fill:rgb("#00675f"))
#let note(x)=block(width:100%,fill:rgb("#e7f4f1"),inset:10pt,radius:2pt,x)
#let sub(x)=block(above:10pt,below:4pt,text(size:12pt,weight:"bold",fill:rgb("#00675f"),x))
= Thin blockers and determinacy
#text(size:13pt)[A coding criterion for a signed prefix kernel]
#v(3pt)
#text(size:9.5pt)[Ben Krueger · direction and curation #h(1fr) OpenAI Codex · argument, checks and text]

#note[*Abstract.* Fix a two-colouring of pairs of infinite sequences by the parity of their first difference. A blocker meets every maximal red set. We prove in ZF + DC that a blocker contains a maximal blue set exactly when some sub-blocker admits finite binary lengths of finite Kraft load on each maximal red set. Even finiteness of each equal-length slice on each test suffices. Thus the assertion that all blockers admit this thinning is equivalent to AD. We identify the quantifier carrying the strength of the assertion.]

#sub[1   A statement using only geometry and cost]
Let $X = NN^NN$, indexed from zero. For distinct $x,y$ let $d$ be their first unequal index. Colour the pair red for even $d$ and blue for odd $d$. These are the positive and negative entries of a symmetric kernel with zero diagonal. At finite depth $m$ its matrix is
$ K_m = sum_(j=0)^(m-1) (-1)^j I^(⊗ j) ⊗ (J-I) ⊗ J^(⊗ (m-j-1)), $
where $I$ tests equality and $J$ is all ones. Read entries on prefixes. Exactly one term survives after the first difference. This gives a bilinear form on the free real vector space on $X$ by entrywise stabilization. The distinguished basis matters.

A *test* is an inclusion-maximal pairwise red set. A *blocker* $A$ meets every test. A code assigns a natural length $l(x)$ to each point of a subset $B subset.eq A$. Write
$ L(D) = sup_(F subset.eq D ∩ B, " finite") sum_(x in F) 2^(-l(x)). $
#note[*Principle P.* Every blocker contains a blocker $B$ with a single length assignment for which $L(D) < infinity$ for every test $D$.]

The lengths must agree across overlapping tests. There is no common bound on the loads, no computability requirement and no global prefix code. “Kraft” describes the dyadic sum. The same short label may be reused away from a test. The principle is entirely about subsets, signs and weights.

#sub[The two-bit picture]
In the order 00, 01, 10, 11, the tensor formula gives
$ K_2 = mat(0,-1,1,1; -1,0,1,1; 1,1,0,-1; 1,1,-1,0). $
A test picks one point from each half. A blocker must contain one whole half, since a missing point from each half would form a disjoint test. Keep just that half. Each test now sees exactly one point, so length zero suffices. The question is whether an infinite geometry still permits such pruning.

#pagebreak()
= From cost to a countable cover
#sub[2   The support lemma]
Call $B$ *thinly labelled* if for each test and each natural $k$ only finitely many points of that test in $B$ have label $k$. Finite load implies this, since $r$ such points contribute $r 2^(-k)$. Work throughout in ZF with dependent choice, including its consequence of countable choice.

#note[*Lemma.* For arbitrary $B$, thin labelling, coverage by countably many blue sets, and existence of lengths giving load at most one on each test are equivalent. The labels may change.]

*Proof.* Any pairwise red set extends to a test. At each odd index prescribe the digit of any represented point with the given past. Two prescribed digits cannot disagree, since that would give a blue pair. Fill missing prescriptions with zero. The set of all consistent paths is red and maximal, since a violating path first fails at an odd index and meets a consistent path with the same past there. Interchange parities for blue sets.

Fix a point $x$ of label $k$. Suppose points of label $k$ can first split from $x$ at arbitrarily late even indices. Choose such points $y_i$ with strictly increasing split indices $n_i$. For $i<j$, the point $y_j$ still agrees with $x$ at $n_i$. Thus $y_i$ and $y_j$ first differ at $n_i$. This infinite red family extends to one test, contradicting thinness.

Consequently each $x$ has a least cutoff $N$ beyond which (including $N$) no such split is possible. Group by label, cutoff and the prefix of length $N$. There are countably many keys. Within a key a red split is impossible before $N$ by agreement and impossible later by the cutoff. This gives a blue cover.

Conversely assign each point length $i+1$ for the first covering blue set containing it, starting at zero. Each test meets each blue set at most once. Its load is at most $sum_(i>=0) 2^(-i-1)=1$. This proves the lemma.

#sub[What the bound forgets]
Thinness need not make the original load finite. Give the $i$th point of a countably infinite red family length $floor(log_2 (i+1))$. Each slice is finite but each complete dyadic block contributes one. Reassigning lengths is essential.

There is a useful asymmetry here. A large blue set can use one length everywhere. A red set with finite load must be countable, since it lies inside one test and is a countable union of finite slices. A full test is uncountable because its even coordinates are free. Thus P would fail even for $A=X$ if we required coding every point of the original blocker. The freedom to discard redundant points is indispensable.

#pagebreak()
= Extracting an exact witness
#sub[3   The countable-cover argument]
Interpret even indices as moves of I and odd indices as moves of II. The extension argument identifies maximal blue sets with outcome sets of pure I strategies, and tests with outcome sets of pure II strategies, as in Blass. Opposite maximal sets meet exactly once by recursion. A payoff is a set of paths where I wins.

#note[*Extraction theorem.* If $B$ is a blocker covered by countably many blue sets, then $B$ contains a maximal blue set. No regularity of $B$ is assumed.]

*Proof.* Enlarge the covering sets to outcomes of strategies $sigma_i$ for I. Let $W$ be the finite positions from which I can force $B$. Choose a witnessing strategy at each position in $W$, a countable choice. Suppose the empty position lies outside $W$.

At a position $s$ outside $W$, for any fixed $sigma_i$ there is a continuation following $sigma_i$ from $s$, outside $B$, all of whose prefixes from $s$ onward stay outside $W$. Otherwise I could follow $sigma_i$ until first entering $W$, switch to the chosen witness there, and win even on every path never entering $W$. Choose such continuations for all relevant pairs $(s,i)$.

Start at index zero. II follows the selected continuation until I deviates. At a deviation the new position is still outside $W$, since at an I turn a single child in $W$ would put the parent in $W$. Increment the index and start afresh there. This prescribes a strategy on reachable histories, extendible by zero elsewhere.

If deviations stop, the actual path equals the last chosen continuation and misses $B$. If they continue forever, for every $i$ the actual path violates $sigma_i$ at an I move, so misses the whole cover. Either way II avoids a blocker, impossible. Thus the root belongs to $W$. A witness there supplies the maximal blue set.

#sub[4   The equivalence]
If P holds, every payoff either misses a test (II wins) or contains a maximal blue set by the lemma and extraction (I wins). Conversely AD gives a maximal blue set in every blocker. Give just that subset length zero. Its load on each test is exactly one. Thus P is equivalent to AD, even replacing finite load by finite equal-label slices. The universal thinning assertion carries the extra strength.

#note[*Where conservation enters.* For a given blocker we pass from finite load on each test to a new support with exactly one unit on every test. This is an existence result. It neither preserves the original weights nor supplies an algorithm for finding that support. The difficult hypothesis is that a coded sub-blocker exists at all.]

#pagebreak()
= What finite observations miss
#sub[5   Separation and a control]
In any model of ZF + DC where AD fails, an undetermined payoff is a blocker. Every sub-blocker, under every natural labelling, has an infinite equal-label red slice on some test. Otherwise extraction would decide it. In particular Solovay’s model from an inaccessible cardinal separates measurability from P. All sets of reals there are Lebesgue measurable, hence universally measurable on this standard Borel space by the Borel probability isomorphism theorem on the nonatomic part, treating the countably many atoms separately.

Even the two trees of possible finite prefixes of a payoff and its complement can lose the distinction. After each ordinary pair of moves append one compulsory zero from each side. If only one side violates the padding, it loses. If both violate, the last violator loses for finitely many violations, the infinitely offending side loses if unique, and I loses if both offend infinitely. For legal paths use the original payoff.

Both colours now extend every finite prefix, by making just the desired loser violate forever from then on. Determinacy is preserved in both directions. A winning player can pad legally and exploit violations. Against legal padding a winning player must stay legal, so simulating the padding recovers an original win. Apply this construction to a trivial payoff and an undetermined one in the same model. Their two prefix trees coincide. This excludes criteria using only those trees.

#sub[6   Scope and precedents]
Blass gives the strategy–clique correspondence. Geschke, Goldstern and Kojman study the binary parity colouring and Lipschitz covers. Gurvich and Naumova discuss finite hypergraph duality and tightness. Our focus is the intermediate countable-cover argument for arbitrary subsets and the resulting load criterion. We claim no priority. Finite-horizon duality alone follows by backward induction. At depth four on two symbols, enumeration gives 64 tests, 8 maximal blue sets and 22,687 blockers among 65,536 payoffs.

#text(size:9.6pt)[
#link("https://sites.lsa.umich.edu/ablass/wp-content/uploads/sites/1471/2025/10/sll.pdf")[A. Blass, _Some Semantical Aspects of Linear Logic_, p. 22.] \
#link("https://arxiv.org/abs/math/0205331")[S. Geschke, M. Goldstern and M. Kojman, _Continuous Ramsey theory on Polish spaces and covering the plane by functions_, §3.] \
#link("https://arxiv.org/abs/2204.10213")[V. Gurvich and M. Naumova, _Lexicographically maximal edges of dual hypergraphs and Nash-solvability of tight game forms_.] \
#link("https://people.math.ethz.ch/~fdalio/ZKmodel.pdf")[R. Solovay, _A model of set-theory in which every set of reals is Lebesgue measurable_, pp. 1–3.]]

#text(size:9pt)[Lean checks the split, cutoff and cover lemmas and a conditional priority step. Extraction and the foundational equivalence are written arguments. Review draft.]
