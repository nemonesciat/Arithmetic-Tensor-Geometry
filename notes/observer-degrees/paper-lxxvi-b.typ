#let ink=rgb("#122d3c")
#let teal=rgb("#00675f")
#let rust=rgb("#a24922")
#set page(width:210mm,height:248mm,margin:(x:22mm,y:19mm),header:context [#set text(size:9pt,fill:teal)
ARITHMETIC TENSOR GEOMETRY    /    LXXVI-B #h(1fr) REVIEW DRAFT    ·    #counter(page).display()
#line(length:100%,stroke:.55pt+teal)])
#set text(font:"Georgia",size:11.6pt,fill:ink)
#set par(leading:.59em,spacing:.76em)
#show heading: set text(fill:teal)
#show link: set text(fill:teal)
#let note(x)=block(width:100%,fill:rgb("#eaf3f1"),inset:10pt,radius:2pt,x)
#let sub(x)=block(above:10pt,below:5pt,text(size:12.6pt,weight:"bold",fill:teal,x))
#let end=box(text(fill:teal)[□])
#let tag(x)=text(fill:rust,weight:"bold",x)


= One tensor, many degrees
#text(size:12.5pt)[Finite recordings of a single computable orbit]
#v(3pt)
#text(size:9.6pt)[Ben Krueger · direction and curation #h(1fr) OpenAI Codex · construction, proofs and text]

#note[*Theorem 1.* There is one finite zero–one local tensor on the integer line, one configuration blank outside a finite interval and one binary linear readout. Moving the readout through the nonnegative sites realizes every computably enumerable (c.e.) Turing degree as the degree of the finite-factor language. For any nonempty finite set $S$ of sensors the joint degree is exactly the join of their degrees. The number of distinct joint recordings of length $L$ satisfies
$ p_S(L) = (|S|/4) L^2 + O_S(L^(3/2)). $
Even at one site, the exact counting function recovers the entire degree.]

#sub[What the observer asks]
At time $t$ read the output bit at each site of $S$, in increasing site order. This gives one symbol of a computable infinite word. Its language $F_S$ consists of the finite strings that occur consecutively, starting at some time $t>=0$. The input to the decision problem is the string. The run never changes. The individual bit at a specified place and time is always computable by a finite light cone.

Write $A <=_T B$ if an algorithm with answers to membership questions about $B$ decides $A$. Mutual reducibility defines a degree. The join of finitely many sets is their tagged union up to this equivalence. A c.e. set admits a program listing its members, possibly with repetitions. Each $F_S$ is c.e. by simulating the orbit. Hence the claimed spectrum is as large as possible for this observation.

#sub[Why a sparse signal matters]
It is easy to make a lamp flash whenever a program prints a number. The intervals between flashes may then disclose details of the computation. We arrange that every recording containing two flashes can be recognized by a finite search with a computable stopping rule. All undecidability is carried by isolated flashes. This also controls the information available to several sensors acting together.

#pagebreak()
= A clock made of quiet intervals
Fix a uniformly c.e. sequence $(A_i)_(i>=0)$. The construction below works for any such sequence. Use even sites for a standard enumeration $A_(2e)=W_e$ of all c.e. sets. We reserve odd sites for a descending chain (§5). Put
$ c(n)=2(n+1)^2, quad B_i={3,5,7,...} union {c(n) : n in A_i}. $

#sub[Schedule]
Dovetail the enumeration of pairs $(i,m)$ with $m in B_i$. At stage $s$ replay every pair seen so far once, using a finite simulation through stage $s$. Thus each pair is replayed infinitely often. Number the resulting events $j=0,1,...$ and emit one pulse of $m$ consecutive ones at site $i$, with every other output zero. Before event $j$ leave at least $2^j$ all-zero ticks. Additional computable delays are harmless. No choice of a noncomputable time is needed.

#align(center)[#block(fill:rgb("#eff4f3"),inset:10pt,width:100%)[
#let bar(n,c)=box(width:n*1mm,height:3mm,fill:c)
#let gray=rgb("#d4dfdf")
#text(size:9pt)[Two outputs at successive events · quiet intervals compressed] \
#v(3pt)
#text(size:9pt)[Site 0  ] #bar(10,gray)#bar(9,teal)#bar(34,gray)#bar(24,rust)#bar(18,gray) \
#text(size:9pt)[Site 1  ] #bar(29,gray)#bar(15,teal)#bar(51,gray) \
#text(size:9pt)[Odd runs are background. A run of eight encodes membership of 1.]
]]

#sub[Compiling the schedule]
A fixed single-tape machine on a work track, started at a marked origin, executes the dovetailing. It stores a finite list, a stage counter and an event counter. Finite sweeps can count out the delay, find the destination by distance from the origin, and mark it on an independent track. To produce length $2d$ put a reflector $d$ cells to its right. At launch set the output latch and send a right-moving signal from the destination. Reflect it on arrival and clear the latch upon return, exactly $2d$ ticks later. For length $2d+1$ wait one extra tick at the reflector. Both cases have $d>=1$. The head can wait at the destination for completion, then clear the markers. Preparation and cleanup have zero visible output.

#pagebreak()
= Why the full language is controlled
#sub[Local implementation]
All tracks have finite alphabets. A tape cell holds a symbol and optionally the head state. A moving head writes at its old cell and supplies the new state to a neighbor. Arrival, reflection and latch clearing can use the incoming neighbor state in the same update. Thus a radius-one rule $f$ suffices, completed arbitrarily on illegal neighborhoods while fixing blank triples. Encode states by basis vectors. The integral tensor
$ T^d_(a b c) = bold(1)[f(a,b,c)=d] $
contracts three neighboring basis vectors to the next central state. Read the latch by summing coordinates of states with output one. Induction on time gives the prescribed run. The alphabet, tensor and readout are fixed once the uniform enumeration is fixed. The line is unbounded. This is a finite local tensor reused in space, with no assertion of universality on a bounded finite alphabet array.

#sub[Lower reduction]
Write $e_i$ for the joint symbol with only sensor $i$ lit and $0$ for darkness. For $i in S$,
$ n in A_i quad <==> quad 0 e_i^(c(n)) 0 in F_S. $
The zeros force a complete pulse. Odd lengths cannot imitate it and the code is injective. Arbitrarily late repetitions supply the flanking zeros.

#sub[Upper reduction]
Given a word of length $L>=1$, reject illegal symbols. Count maximal nonzero blocks. A block cannot change its nonzero symbol. An all-zero string occurs. A single block touching either boundary occurs by truncating a sufficiently long odd pulse with ample adjacent darkness. An interior block requires exactly its length in $B_i$, decidable with at most one membership query.

If two or more blocks occur, let $j$ be the first visible event in the window. The next global gap gives $2^(j+1)<L$. Simulate through the end of the first $L$ events and another $L$ ticks. This finite prefix catches every possible such window, even if intervening events were invisible. Search it directly. This proves the join assertion with no timing oracle. The empty word always occurs. #end

#pagebreak()
= The price of an exact count
#sub[Proof of the growth estimate]
The all-zero word and single blocks meeting an endpoint contribute at most $1+2|S|L$ words. An interior block at one specified site, of length $m$, has exactly $L-m-1$ placements for $m<=L-2$. Hence the odd background lengths contribute per site
$ sum_(3<=m<=L-2, m " odd") (L-m-1) = L^2/4 + O(L). $
There are at most $sqrt(L/2)$ even code lengths up to $L$, contributing at most $O(L^(3/2))$. Distinct interior blocks have distinct words. Every multi-block window must cross the end of one of the first $O(log(L+1))$ events. Each end permits at most $L$ starting positions. This bounds their contribution even if many different starts yield the same word. Adding the estimates proves Theorem 1. #end

#sub[Exact counts versus asymptotics]
For any computable word on a known finite alphabet, its factor language computes its complexity function by asking about every string of the specified length. Conversely, given the exact count, enumerate windows until that many distinct strings have appeared. Membership is now decidable by comparison. This elementary equivalence applies also to the joint word. Thus the leading coefficient reveals only sensor count while the exact function can have intermediate degree.

#note[*Corollary 2 · Sparse coding.* For a single sensor, the same asymptotic $p(L) ∼ L^2/4$ holds at a decidable site, a halting-complete site and every intermediate site. Every one of these sequences has zero entropy in the sense $lim_(L -> infinity) log(p(L))/L=0$.]

#sub[When improved observation really means refinement]
If a new sensor record projects letter by letter to the old one, an old word occurs exactly when some one of its finitely many lifts occurs. Thus nested finite observation can only increase the degree weakly. In this construction even joint observation incurs no degree beyond the join. A strict descent requires a change of observable or of the question. Adding a sensor while keeping all old readings cannot produce it.


#pagebreak()
= Descending to a simple limit
#note[*Theorem 3.* Along the odd sites the languages can have strictly decreasing intermediate degrees and converge pointwise on every finite query to a decidable language. They can simultaneously have a common noncomputable lower bound.]

#sub[Independent columns]
Build uniformly c.e. sets $C_i$ such that no column is computable from the tagged join of the others. Here are details of the standard finite-injury argument after Friedberg. List requirements $(i,e)$ in a computable order of type $omega$. Require that oracle program $e$, using all columns except $i$ (replace $i$ by zeros), fail to compute the characteristic function of $C_i$.

At stage $s$ visit the first $s$ requirements in priority order. An uninitialized requirement reserves a globally fresh witness $x$ in its column, above all higher restraints in a fixed computable pairing of coordinates. Simulate its program at $x$ for $s$ steps on the current finite oracle. On convergence to zero, enumerate $x$ in column $i$, restrain every queried oracle coordinate from lower changes, initialize all lower requirements anew and retire until injured. Discarded witnesses are never reused. Only finitely many reservations exist at any stage.

After all higher actions settle, this requirement acts at most once. If it acts, its computation is preserved since the changed column is invisible to its oracle. If it never acts, its witness remains out. Any final zero computation has finite use, hence would eventually have been seen. Either way equality fails. Induction gives finite injury for each requirement. In particular each column is noncomputable.

#sub[Moving the sensor]
Use a standard computable pairing with computable inverse. At site $2k+1$ enumerate the numbers
$ A_(2k+1) = {2⟨ i,x ⟩ : i>=k, x in C_(i+2)} union {2⟨ k,x ⟩+1 : x in C_0}. $
The common column can be read at every odd site by changing its address. Each next set reduces to the previous one by dropping the first tail column and retagging the common column. The converse would compute $C_(k+2)$ from the others, impossible.

#pagebreak()
= Which limit is computable?
Every tail is noncomputable since it computes the common column. The indexing deliberately reserves column 1. Each tail is computable from the join of all columns except column 1. By independence no tail computes $C_1$, so none can be halting-complete. All these degrees are intermediate.

#sub[Pointwise convergence]
For fixed $L$, the first $L$ global events touch only finitely many sites. Beyond their maximum site, no length-$L$ word contains two blocks. Every even interior length at most $L$ has at most one inverse code. Each such number eventually disappears from the moving column because its first paired coordinate is fixed. All remaining words are exactly the all-dark word, the endpoint blocks and the single interior blocks of odd length at least three. This description decides the limit. One can compute a stabilization index by simulating those first events and decoding the finitely many potential even lengths. Yet $C_0$ reduces to every language by Theorem 1. The pointwise limit therefore does not give their greatest lower bound. #end

#sub[The raw trace and its quotient]
At a single site, deciding equivalence of two proposed words under the relation “both occur or both fail” has exactly the language degree. Membership compares their two answers. Conversely compare with the known occurring word 0. The quotient has just two classes, since 010 is impossible. Even a two-class quotient can have an intermediate membership problem. The equivalence relation here explicitly uses occurrence, so this is an illustration of the cost of assigning classes, not an independent source of hardness.

#sub[An absolute obstruction]
Sacks density gives a c.e. degree strictly between zero and each nonzero c.e. degree. Because even sites realize all c.e. sets, no nonzero site degree is minimal in this spectrum. This does not exclude minimal degrees among arbitrary sets.

#pagebreak()
= Scope and prior work
#sub[Relation to the automata question]
Uezato’s Theorems 1 and 2 classify a longest-run problem for words selected by accepting and observing automata. For fixed observing heads $h>=2$, increasing accepting heads gives a strict rise. For $g,h>=2$ one has $P_(g,h) cancel(<=)_T P_(g,h+1)$. Thus no intermediate member of that family can be least. This direction alone does not imply a strict descent. The reverse reduction remains open in that manuscript. Our sites change the readout location. They do not solve that problem.

#sub[What this draft contributes]
Arbitrary c.e. degrees in cellular automata, observer-dependent computation, temporal traces and priority constructions have substantial precedents. Our specific result packages one finite seed, identical translated binary sensors, exact finite joins, a common quadratic leading term and an effective language limit with a persistent nonzero lower bound. This is a constructive synthesis. Priority for the combination is unestablished. The construction deliberately routes an enumeration to each address. It leaves open whether similarly rich degrees arise in a simple independently motivated physical rule.

#sub[Sources and verification]
#let cite(url,body)=block(above:5pt,below:5pt,text(size:10.1pt)[#link(url,body)])
#cite("https://hexagonmath.org/pdf/2612.07767v1")[Y. Uezato, _An Undecidable Automata Problem Easier than the Halting Problem_, v1, pp. 1–3. Motivation only.]
#cite("https://doi.org/10.3233/FUN-2002-521-312")[K. Sutner, _Cellular Automata and Intermediate Reachability Problems_, Fundamenta Informaticae 52 (2002). Reachability and confluence.]
#cite("https://arxiv.org/abs/0906.3228")[K. Sutner, _Computational Processes and Incompleteness_ (2009). Observer classes and the danger of complete internal computations.]
#cite("https://arxiv.org/abs/cs/0404021")[J.-C. Delvenne, P. Kůrka and V. Blondel, _Decidability and Universality in Symbolic Dynamical Systems_.]
#cite("https://arxiv.org/abs/1001.0251")[J. Cervelle, E. Formenti and P. Guillon, _Ultimate Traces of Cellular Automata_. Traces over varying initial states.]
#cite("https://pubmed.ncbi.nlm.nih.gov/16590005/")[R. M. Friedberg, _Two recursively enumerable sets of incomparable degrees of unsolvability_ (1957).]
#cite("https://people.math.harvard.edu/~sacks/Short%20Bibliography.pdf")[G. E. Sacks, _The recursively enumerable degrees are dense_, Annals of Mathematics 80 (1964), 300–312.]

#text(size:9.6pt)[Lean checks pulse arithmetic, a time bound and conditional reductions. The automaton realization, priority argument and asymptotics are manuscript proofs. No independent peer review is claimed.]
