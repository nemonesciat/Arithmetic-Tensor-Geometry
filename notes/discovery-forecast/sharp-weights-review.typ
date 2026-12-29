#let ink=rgb("#122d3c")
#let teal=rgb("#00675f")
#let rust=rgb("#a24922")
#set page(width:210mm,height:248mm,margin:(x:22mm,y:19mm),header:context [#set text(size:9pt,fill:teal)
ARITHMETIC TENSOR GEOMETRY    /    WEIGHTS #h(1fr) REVIEW DRAFT    ·    #counter(page).display()
#line(length:100%,stroke:.55pt+teal)])
#set text(font:"Georgia",size:11.6pt,fill:ink)
#set par(leading:.59em,spacing:.76em)
#show heading: set text(fill:teal)
#show link: set text(fill:teal)
#let note(x)=block(width:100%,fill:rgb("#eaf3f1"),inset:10pt,radius:2pt,x)
#let sub(x)=block(above:10pt,below:5pt,text(size:12.6pt,weight:"bold",fill:teal,x))
#let end=box(text(fill:teal)[□])
#let tag(x)=text(fill:rust,weight:"bold",x)


= Sharp weights for missing patterns
#tag[Independent review request   /   LXXIX-B, Theorem 3]

Ben Krueger · question and curation \
OpenAI Codex · proof development, generalization and writing

#sub[Question for the reader]
Is the following least-weight criterion already recorded in work on uncovered patterns, forbidden tuples or consistent transversals? Does the short proof below cover all simultaneous removals? The object and the incremental update both have precedents. We request review of the exact optimization.

Let $X$ be a finite product of $d>=1$ alphabets each of size at least two. A pattern specifies one symbol on each of a nonempty subset of coordinates. A row matches it when every specified symbol agrees. For a nonempty relation $R subset.eq X$ let $M(R)$ consist of the patterns matched by no row but with every proper restriction matched. The empty restriction is always matched. Score $R$ by the sum of positive integer weights $w(a)$ over $M(R)$.

For a row $z$ matching $a$, write $C(a,z)$ for all extensions of $a$ by one previously free coordinate with a symbol different from that of $z$.

#note[*Criterion.* Every insertion of one previously absent full row strictly lowers the score if and only if, for every $a$,
$ w(a) >= 1 + max_(z " matches " a) sum_(b in C(a,z)) w(b). $
The unique coordinatewise least vector is obtained by equality, working backwards from complete rows of weight one.]

For common alphabet size $q$ the least vector is symmetric, so the order-$k$ weight satisfies
$ w_d=1, quad w_k=1+(d-k)(q-1)w_(k+1). $
The earlier theorem required one price per order. This formulation allows arbitrary pattern prices and unequal alphabet sizes.

#pagebreak()
= Proof and stress tests
#sub[Necessity by isolating one pattern]
Fix $a$ and take all rows except those matching $a$. This relation is nonempty. Any pattern not containing $a$ has a matching row avoiding $a$, by conflict or by choosing a different free symbol. Thus $a$ alone is minimally absent. Insert $z$ matching $a$. The remaining absences contain $a$ and conflict with $z$ at some extra coordinate. Their minimal elements are exactly $C(a,z)$. Integer strictness gives each inequality.

#sub[Sufficiency by charging]
Insert $z$ into any nonempty relation. Every new minimum $b$ was previously absent and contains a proper old minimum $a$. Since $b$ is now minimal, $a$ is now matched, hence by $z$. Some extra label of $b$ conflicts with $z$. If there were another extra label, deleting that other label would leave an absence containing $a$ and still conflicting with $z$, impossible. Hence $b in C(a,z)$.

Assign each new minimum to one such removed $a$. Each removed minimum pays for its assigned children with at least one unit left. There is at least one removal, since $z$ as a full pattern was absent. Summing and cancelling retained terms proves strict decrease. Backward induction gives coordinatewise minimality. #end

#sub[Tests a referee can reproduce]
On four binary columns the least weights are $(16,5,2,1)$. Omit all rows beginning with 00 and insert 0000. One missing pair becomes two missing triples. Reducing the pair weight alone from 5 to 4 produces a tie.

The independent script weights.py checks all 25,766 distinct-row insertion cases across alphabet sizes $(2,2,2)$, $(2,3)$ and $(2,2,3)$. It checks each isolated witness and a tight unit drop per pattern. The theorem excludes constrained row sets, repeated rows, nonunit coverage thresholds and restrictions on the order in which rows may appear.

#pagebreak()
= Prior art and provenance
#sub[Three translations]
#link("https://arxiv.org/abs/1810.06742")[A. Asudeh, Z. Jin and H. V. Jagadish, _Assessing and Remedying Coverage for a Given Dataset_, Definition 5.] At coverage threshold one a maximal uncovered pattern is exactly our minimal absence under reversed specificity order.

#link("https://www.nist.gov/publications/constraint-handling-combinatorial-test-generation-using-forbidden-tuples")[NIST, _Constraint Handling In Combinatorial Test Generation Using Forbidden Tuples_ (2015).] With $R$ as valid tests, minimal forbidden tuples express the same obstruction.

#link("https://doi.org/10.33039/ami.2023.08.007")[L. Szathmary, _An incremental algorithm for computing the transversal hypergraph_ (2023).] For each row form the edge of all coordinate-symbol labels disagreeing with that row. An absent pattern hits every edge. Retain only consistent minimal transversals, with at most one symbol per coordinate. Consistency is hereditary. Adding an edge retains its hitters and extends missed transversals by one label before minimization, as in the Berge update. This explains why the one-label argument is elementary.

#sub[What is left to assess?]
The simultaneous upper bound on child charges is realized by deleting a cylinder of matching rows, one witness per parent and insertion. This yields the exact system of inequalities. The targeted search found no matching optimization theorem in the works above. Its proximity to standard enumeration arguments makes independent priority review important. It may be useful as a lemma even if considered folklore.

#link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/66006aade789578b4aafd417e6be2b8b070be53c/notes/compatibility-holes/paper-lxxix-b.typ")[Repository record 66006aa, LXXIX-B, Theorem 3.] This records the order-weight version. The present review extends its hypotheses. Repository chronology documents provenance only. Lean checks the one-label step, integer recurrence and charge arithmetic. Translating arbitrary relations to those hypotheses remains a written argument.

#pagebreak()
= Companion check · pooling
#link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/60b1302e021fb4ba327ec75960f2480c662c5fbf/notes/knowledge-value/paper-lxxx-b.pdf")[LXXX-B, Theorem 4 · repository record 60b1302.] This distinct result concerns a weighted sum of arithmetic layers. It does not require a strict decrease under tuple insertion.

For row submodules of $(ℤ ∕ p^h ℤ)^d$, take their torsion layers $L_i$ as in LXXXI-B §1. At each layer sum the dimensions left after projection past each affordable space $F_t$. Add these scores over layers to get $G$. For $S=sum_t min(dim F_t,d-dim F_t)$ the claim for review is
$ -h S <= G(U+V)+G(U ∩ V)-G(U)-G(V) <= (h-1) S. $

#sub[Three points to challenge]
1. For each threshold the projected dimension defect sums to the negative of the defect in the projection kernels. This uses length cancellation across layers and can fail layer by layer.
2. At the first layer, reduction preserves sums. At the last, multiplication by the top power of $p$ kills lift ambiguity and preserves intersections of the resulting residue layers. These distinct endpoints save one layer only on the upper side.
3. Pair a cheapest direction $e$ with a dearest $y$ in a lifted flag basis. Compare the spans of $e$ and $e+p y$ for the upper extremum and $y$ and $y+e$ for the lower. Check direct sums, repeated prices and the case $h=1$.

#sub[Scope of the priority check]
Compare #link("https://arxiv.org/abs/1703.08047")[C. Cornut on modular lattices and filtrations], #link("https://arxiv.org/abs/0811.3997")[T. Maszczyk on lattice cohomology], and #link("https://arxiv.org/abs/2307.09156")[Dalal, Dutt and Sehmi on torsion codes]. The target is both constants for the externally priced layer sum. I found no direct match in this targeted comparison. Priority is unresolved. The original draft supplies the proof and finite checks. Lean verifies the conditional scalar estimate.
