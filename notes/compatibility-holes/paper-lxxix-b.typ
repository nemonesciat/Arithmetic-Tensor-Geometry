#let ink=rgb("#122d3c")
#let teal=rgb("#00675f")
#let rust=rgb("#a24922")
#set page(width:210mm,height:248mm,margin:(x:22mm,y:19mm),header:context [#set text(size:9pt,fill:teal)
ARITHMETIC TENSOR GEOMETRY    /    LXXIX-B #h(1fr) REVIEW DRAFT    ·    #counter(page).display()
#line(length:100%,stroke:.55pt+teal)])
#set text(font:"Georgia",size:11.6pt,fill:ink)
#set par(leading:.59em,spacing:.76em)
#show heading: set text(fill:teal)
#show link: set text(fill:teal)
#let note(x)=block(width:100%,fill:rgb("#eaf3f1"),inset:10pt,radius:2pt,x)
#let sub(x)=block(above:10pt,below:5pt,text(size:12.6pt,weight:"bold",fill:teal,x))
#let end=box(text(fill:teal)[□])
#let tag(x)=text(fill:rust,weight:"bold",x)


= The cost of a missing face
#text(size:12.4pt)[Synchronized observations, induced cohomology and a sharp stopping rule]
#v(3pt)
#text(size:9.6pt)[Ben Krueger · direction and curation #h(1fr) OpenAI Codex · arguments, proofs and text]

#note[*Abstract.* Given finitely many computable recordings, ask which tuples of words ever start together. At each length, a minimally impossible tuple contributes one reduced cohomology class on its own vertices. Counts by order recover the joint language relative to lower-order answers. We give the coordinatewise least positive integer weights, depending only on order, for which their sum strictly decreases under every new row of a finite relation. The limiting score has exactly the Turing degree of synchronized occurrence. At any prescribed order the obstruction counts can carry any computably enumerable degree even at zero entropy.]

#sub[1   Three clocks]
Take the binary rows 110, 101 and 011. At length one, the demand that every clock read one can be met on any pair. No row meets all three demands. In the complex on the three requested readings, all edges are present but the triangle is absent. Add a fourth row 111 and the loop fills.

#align(center)[#grid(columns:(1fr,1fr),gutter:14pt,
 ..(false,true).map(filled=>block(fill:rgb("#eef4f2"),inset:8pt,width:100%)[
 #align(center)[#box(width:46mm,height:24mm)[
 #place(top+left,polygon((3mm,21mm),(23mm,2mm),(43mm,21mm),stroke:1.4pt+teal,fill:if filled {rgb("#97cbbf")} else {none}))
 #for (x,y) in ((3,21),(23,2),(43,21)){place(top+left,dx:(x - 1.15)*1mm,dy:(y - 1.15)*1mm,circle(radius:1.15mm,fill:rust))}
 ] \
 #text(size:9pt)[#if filled [111 observed · rank 0] else [Pairwise witnesses · rank 1]]]
]))]

The cohomology in this example is elementary. The computational issue is whether a loop that has appeared will ever fill. A finite prefix can witness a filling. In general it cannot certify permanence. We distinguish a finite algebraic calculation, its limiting value over an infinite run and the resource required to know when that value has settled.

#pagebreak()
= Which complex should be measured?
#sub[2   Relations and restrictions]
Let $d>=2$ streams over a common alphabet be computable at each tick. Fix length $L>=1$. Each sensor supplies one of $q>=2$ possible words, including words that might never appear. Form the nonempty relation $R$ of all rows seen at simultaneous starts. The same definitions apply to any nonempty finite relation on $d$ columns of alphabet size $q$.

A partial row $a$ specifies one value on each member of a nonempty support $S$. It is present if some row extends it. Present partial rows, together with the empty face, form $K(R)$, a complex on sensor–value labels. Equivalently each label has a set of occurrence times and a face means these sets intersect. This is a Dowker complex [1]. Ignore tuples assigning two different values to one sensor.

Write $K[a]$ for the induced restriction to the labels requested by $a$. Put $k=|S|$. Call $a$ a minimal absence if it is absent but every proper restriction occurs. Define $h(a)$ as the dimension of reduced cohomology of $K[a]$ in degree $k-2$ over the two-element field. For one requested label use the augmented convention, one for absence and zero otherwise.

#note[*Lemma 1.* The value $h(a)$ is one precisely for a minimal absence and is zero otherwise.]

*Proof.* If the row occurs, its induced complex is a simplex. Otherwise the possible top faces omit one vertex each. For $k>=2$ represent cochains by their supports on these facets. When all facets occur, each ridge coboundary toggles two facets, and any pair can be toggled. The quotient is parity. This includes the augmented empty ridge for $k=2$. If a facet is missing, each present facet shares a ridge with that missing facet. Its coboundary now toggles only the present facet. Thus the quotient vanishes. #end

This is the first-generator case of Hochster's formula [2]. The relevant ideal is formed with a fixed ground set, including absent singleton labels. Only multidegrees using at most one label per sensor are counted.

#pagebreak()
= An exact count at each order
Let $H_k(L)$ be the sum of $h(a)$ over all partial rows of order $k$ at length $L$. Let $F_k$ answer occurrence queries at any length on any set of at most $k$ sensors. Take $F_0$ computable. For sets, $⊕$ denotes tagged union. A number-valued function is represented by its graph.

#note[*Theorem 2.* For $1<=k<=d$,
$ F_k ≡_T F_(k-1) ⊕ H_k. $
One integer per length suffices at each order, even without knowing the locations of the missing faces.]

*Proof.* The left side gives every required membership test by finite enumeration. Conversely list all order-$k$ requests whose one-coordinate deletions occur, using the lower oracle. Call this candidate set $C$. Every occurring request is in $C$. Exactly $H_k(L)$ candidates are absent, by Lemma 1. Enumerate common starts and record distinct order-$k$ requests across all supports. Stop when $|C|-H_k(L)$ have been seen. This terminates and gives the entire answer table. #end

For a specific group the identical argument works with its own count and the join of its proper projections. In the two-sensor case $H_2$ is precisely the number of separately possible pairs lacking a common start [3]. A degree increase occurs exactly when the new count function cannot be computed from the lower oracle. A large finite count does not imply a degree increase.

#sub[Why all labels and the limit matter]
Add a further sensor constantly reading zero. At each length its sole present vertex extends every existing face. The total complex becomes a cone and all its reduced cohomology vanishes. The old induced restrictions are unchanged. Thus global reduced Betti numbers can miss even halting-complete occurrence. Also, two relations with opposite choices of a missing row can have identical counts. Recovery in Theorem 2 uses positive enumeration from the given streams. Counts alone do not reconstruct an arbitrary unknown relation.

#pagebreak()
= The sharp price of a newly filled face
A raw sum of minimal absences need not fall when evidence arrives. With four binary sensors take all rows except those starting in 00. The only minimal absence is the first pair 00. Insert 0000. Two minimal absences replace it, prescribing 00 on the first two sensors and 1 on either of the other two.

#note[*Theorem 3.* For arbitrary nonempty relations on $d$ columns of $q$ values, the coordinatewise least positive integer weights making
$ Phi(R)=sum_(k=1)^d w_k H_k(R) $
strictly decrease at every insertion of a distinct row are
$ w_d=1, quad w_k=1+(d-k)(q-1) w_(k+1). $]

*Necessity.* Fix a partial row $a$ of size $k$ and take every full row except those extending $a$. Its only minimal absence is $a$, since any partial assignment not containing it has an extension avoiding it. Insert one extension $z$. The new minimal absences are exactly $a$ with one extra coordinate outside its support set differently from $z$. There are $(d-k)(q-1)$ choices. Strict decrease forces the stated integer lower bound at each order.

#sub[Sufficiency · assign the new absences]
Let $z$ be the inserted row. Each newly minimal absence $b$ was already absent but had a strictly smaller old minimal absence $a$ inside it. Choose one such $a$. It is now present, so it agrees with $z$. The request $b$ must disagree with $z$ somewhere. Deleting any one of the extra labels outside $a$ leaves a formerly absent request which now occurs, hence matches $z$. It follows that exactly one extra label is present.

#sub[Counting the charges]
In this last inference, deleting an extra label always leaves $a$. Even when several old minimal absences lie inside $b$, that one fact suffices. Thus each removed order-$k$ absence is charged at most $(d-k)(q-1)$ new order-$(k+1)$ absences. No assignments to previously present rows are needed.

At least one old minimal absence is removed, since $z$ itself was absent. Each pays for its assigned children with one unit to spare. This proves sufficiency. #end

#pagebreak()
= From evidence to a stopping rule
#note[*Corollary 4.* For fixed computable streams take $q$ to be the alphabet size raised to $L$. The single function $L ↦ Phi(R_L)$ has exactly the Turing degree of the full joint factor language.]

A language oracle computes the relation by testing all rows, hence computes the score. In the other direction start with the first observed row. Add previously unseen rows in order. The score strictly decreases until the oracle value is reached, at which point no further distinct row can ever occur. A finite relation has a last first occurrence, so the algorithm terminates. #end

For four binary columns the weights in increasing order are $(16,5,2,1)$. In the example on page 4 the score falls from 5 to 4 even though the raw count doubles. Sharpness concerns all finite relations and positive integral weights common to each order. It makes no optimality claim about coding length or trajectories subject to additional overlap constraints.

#sub[5   The lifetime of a hole]
At finite time $t$ use the rows starting through $t$. For a fixed request of order at least two, let $b$ be the maximum of the first occurrence times of its facets, and $e$ the first occurrence time of the request. Missing occurrences have time infinity. Lemma 1 gives the exact interval
$ h_t(a)=1 quad <==> quad b<=t<e. $
It may be empty. This describes ranks of induced restrictions, with cohomology maps contravariant under inclusion. During a nonempty interval the induced complex is the same boundary throughout. No persistence of a class in the full complex is implied.

Even the entire list of proper occurrence tables cannot distinguish a permanently unfilled boundary from one eventually filled if both extensions preserve those tables. A terminal score is extra information. The construction on the next page makes the absence of an effective general stopping rule precise.

#pagebreak()
= Undecidability at any order
#note[*Theorem 5.* Fix $d>=2$ and a c.e. set $A$. There are $d$ computable binary recordings such that every proper joint language is decidable and $H_d ≡_T A$. The full factor count is $O_d(L log(L+1))$.]

Emit separated constant pulses, each specified by a nonempty support and width. The support gives precisely the sensors lit. Use widths $2^j$ for $j>=0$. Allow every width on every proper support. On the full support allow all widths $2^(2n)$ and allow $2^(2n+1)$ exactly when $n in A$. Dovetail the positive enumeration, repeating every admitted packet infinitely often. Before packet number $s$, starting at zero, leave at least $2^s$ dark ticks. One may extend gaps computably to prepare packets on the quadratic lattice of [3].

For any view, a window seeing two pulses must cross the end of one of the first $O(log(L+1))$ global packets. Search through the first $L$ packets plus $L$ ticks. A remaining possibility is darkness or one constant block. Endpoint blocks can be cut from arbitrarily long pulses. Interior blocks demand an allowed width. On a proper view any projected nonempty support can be emitted directly as a proper support, so hidden coordinates impose no further test. On the full view at most one query to $A$ is needed.

Conversely ask for simultaneous ones of width $2^(2n+1)$ bracketed by dark ticks. Every proper restriction occurs. The induced boundary survives exactly when $n$ is absent from $A$. Thus the joint language computes $A$, and Theorem 2 gives the count assertion. Each early boundary permits at most $L$ starts. There are only logarithmically many interior widths and at most $L$ placements per width per support. Endpoint words add $O_d(L)$. #end

This variant has zero entropy. If full proper languages are preferred, replace proper pulses by arbitrary words on proper subgroups as in [3]. Then the same degree argument holds without the sparse growth bound.

#pagebreak()
= Arithmetic and the limits of the test
#sub[6   Two elementary sources of compatibility]
*Congruence clocks.* Suppose each requested event fixes one congruence $t ≡ a_i$ modulo $m_i$. Pairwise agreement modulo every corresponding greatest common divisor implies a common time. For each prime choose a condition carrying its highest required power. Pairwise agreement enforces every weaker condition at that prime, and the Chinese remainder theorem combines the chosen prime powers. Thus no minimal absence has order greater than two. This argument concerns a single residue class per request. Unions need not have the same property.

*Linear readings.* Enumerate every vector of a finite vector space of dimension $r>=1$ over a prime field periodically. Request zero on each coordinate and one on their sum. Every proper subfamily is feasible, since one omitted coordinate can carry the sum when necessary. The full system is impossible. Its induced cohomology has rank one in degree $r-1$. More generally a minimally inconsistent system of linear equations in this space has at most $r+1$ rows. Select a basis of the row normals. Its equations are solvable, and one remaining equation must disagree with their forced prediction.

#sub[7   Time and physical size]
For the pulse example the indicator of the full support can be computed locally from $d$ parallel output tracks. A single pulse gate suffices on a finite track bundle. Store its intended mask, wait for the head at the origin and time a round trip to a marker at half the desired width, with one tick for the exceptional width one. On a separate tape the controller dovetails the enumeration. The local alphabet may grow with $d$. The overlapping-pair realization in [3] gives an integral bilinear neighbor rule on an unbounded line. No minimum cell alphabet is inferred.

Arbitrarily late filling is possible even with decidable languages. Set $A$ equal to all naturals. Before the first full pulse of each designated odd-exponent width, schedule its proper facets and wait longer than any prescribed computable delay for that width. This changes no admission rule. The early-boundary algorithm still decides membership. Slow evidence and undecidability are distinct phenomena.

#pagebreak()
= Position and evidence
Dowker relations and their filtrations [1] give the observation complex. Hochster's formula [2] already identifies the local algebraic rank in Lemma 1. Abramsky, Mansfield and Barbosa [4] study obstructions to global sections of empirical models. Carù [5] discusses limitations of that obstruction. Our exact criterion concerns the induced complex of a specific partial row. Its top rank tests minimal absence by construction. It does not establish completeness of a general contextuality invariant.

The potential contribution is the combination of orderwise aggregate recovery, sharp positive integer weights for arbitrary relation insertions, and prescribed computational degrees with sparse temporal languages. Priority is open. In particular the weighted potential is a combinatorial quantity expressed through standard cohomology. The proof gives no algorithm that decides an arbitrary limiting obstruction from a finite prefix.

#sub[Independent checks]
We enumerated nonempty relations, computed induced reduced ranks by binary incidence elimination and compared them with deletion tests. We then checked each insertion into each such relation.
#align(center)[#table(columns:5,stroke:.4pt+teal,inset:4pt,
 [Sensors],[Values],[Relations],[Insertions],[Raw rises],
 [2],[2],[15],[28],[0],
 [2],[3],[511],[2,295],[585],
 [3],[2],[255],[1,016],[200],
 [4],[2],[65,535],[524,272],[111,344])]
Every insertion lowered the weighted score. Lean checks the parity and elimination argument, the finite stopping equality, persistence after birth, and key steps of the weight proof. The computability and realization results are manuscript arguments.

#sub[References]
#let cite(url,body)=block(above:4pt,below:4pt,text(size:9.8pt)[#link(url,body)])
#cite("https://arxiv.org/abs/1608.05432")[1. S. Chowdhury and F. Mémoli, _A functorial Dowker theorem and persistent homology of asymmetric networks_.]
#cite("https://www.math.columbia.edu/~bayer/papers/Betti_BCP99/Betti_BCP99.pdf")[2. D. Bayer, H. Charalambous and S. Popescu, _Extremal Betti numbers and applications to monomial ideals_, Theorem 2.3 (Hochster).]
#cite("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/tree/main/notes/joint-observation")[3. ATG LXXVIII, _When two clocks agree_, §§3–7, review draft.]
#cite("https://arxiv.org/abs/1111.3620")[4. S. Abramsky, S. Mansfield and R. S. Barbosa, _The cohomology of non-locality and contextuality_.]
#cite("https://arxiv.org/abs/1701.00656")[5. G. Carù, _On the cohomology of contextuality_.]
