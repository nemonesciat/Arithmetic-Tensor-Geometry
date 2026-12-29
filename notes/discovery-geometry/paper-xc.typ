#let ink=rgb("#122d3c")
#let teal=rgb("#00675f")
#let rust=rgb("#a24922")
#set page(width:210mm,height:248mm,margin:(x:22mm,y:19mm),header:context [#set text(size:9pt,fill:teal)
ARITHMETIC TENSOR GEOMETRY    /    XC #h(1fr) REVIEW DRAFT    ·    #counter(page).display()
#line(length:100%,stroke:.55pt+teal)])
#set text(font:"Georgia",size:11.6pt,fill:ink)
#set par(leading:.59em,spacing:.76em)
#show heading: set text(fill:teal)
#show link: set text(fill:teal)
#let note(x)=block(width:100%,fill:rgb("#eaf3f1"),inset:10pt,radius:2pt,x)
#let sub(x)=block(above:10pt,below:5pt,text(size:12.6pt,weight:"bold",fill:teal,x))
#let end=box(text(fill:teal)[□])
#let tag(x)=text(fill:rust,weight:"bold",x)

#tag[Paper XC  /  Recursive discovery]
= How lemmas change the geometry of discovery
Ben Krueger · Research direction and question \
OpenAI Codex · Arguments, formalization, software and manuscript

#note[A lemma changes two distances. It can put a conclusion within fewer proof steps. It can also bring the description of a further lemma within a fixed proposal budget.]

Consider a library of transformations acting on a finite set. We show that two derived operations can have zero individual benefit on a goal and arbitrarily large joint benefit, even as their combined savings across all goals fall strictly below the sum of their separate savings. A directed cycle suffices. The construction uses translation matrices and applies to exact shortest proofs independently of any heuristic.

We then measure the effect in TensorScript. On the 120 nonzero pairs modulo 11 every one of 66 tested pairs of short rules exhibited both strict local complementarity and aggregate diminishing returns. Recursive selection recovered the same dictionaries as a wider search on 23 of 24 archives at 29.8% of its scoring cells.

#sub[Where this matters]
A decision to keep a rule based only on its average reduction in proof length can miss particular goals that require a coalition. Conversely, a striking joint success can exaggerate a library's general value. Archive composition, future task distribution and discovery cost enter separately.

The experiment uses bounded searches for concrete transformation witnesses and symbolic matrix checks. A second experiment separates the archives for the two generations. A strong frequency control wins on independent patterns. No neural model was trained.

#pagebreak()
= Two distances
Write $d_D (x,y)$ for the fewest letters sending $x$ to $y$ in a directed action, allowing primitive letters and names in dictionary $D$. We restrict attention to reachable pairs. A name expands into a primitive word. For a fixed word $w$, let $c_D (w)$ be the fewest tokens that expand literally to $w$. This second distance ignores alternative words whose actions happen to agree.

#sub[Proposition 1 · Certificates across generations]
If first-generation moves expand into at most $k$ primitive steps, and second-generation moves into at most $l$ first-level steps, any $n$-step proof at the top expands to at most $n l k$ primitive steps.

*Proof.* Replace each top edge by its lower walk, preserving endpoints. Concatenate, then repeat on the resulting walk. Include old letters with identity expansions. The result follows by multiplying the two bounds. #end

Define $A_0=L$ and $A_(i+1)=A_i A_i$. Each definition costs one binary composition. After $i$ definitions the last name expands to $2^i$ copies of $L$. For $L(x,y)=(x+y,y)$ it sends $(x,y)$ to $(x+2^i y,y)$ by induction. Thus a two-token proposal can describe an exponentially long primitive word. This is the familiar straight-line grammar effect. It says nothing by itself about shortest paths on a finite quotient.

#sub[How the compiler scores a proposal]
For a proof of length $n$, set $C(0)=0$. For each nonempty prefix take the minimum of $1+C(j)$ over earlier cuts $j$ whose remaining suffix is a single letter or dictionary word. Every tiling has such a final tile and every minimizing cut extends a valid tiling. Induction proves $C(n)=c_D(w)$. Charge a new definition $c_D(w)-1$ compositions in the prior alphabet. Ties keep the first enumerated option.

#pagebreak()
= Local gain and global redundancy
For two added rules $A,B$ define the interaction on an ordered goal by
$ J = d_A + d_B - d_emptyset - d_(A B). $
Subscripts denote the enabled rules. Positive $J$ means joint saving exceeds the sum of separate savings. Summation weights all ordered pairs equally.

#sub[Theorem 2 · Unbounded separation]
For every integer $m>=8$ there is a transitive finite action and two derived rules with $J=m-3$ at one goal and strictly negative total interaction.

*Proof.* Take $N=m^2$ and allow the primitive move $+1$ modulo $N$. Add $A=+m$ and $B=-1$, naming $m$ and $N-1$ primitive steps respectively. Translation by $t$ is the action of $mat(1,t;0,1)$ on $(x,1)$ as a column over $ZZ slash N ZZ$.

From zero to $m-1$ the primitive distance is $m-1$. With A alone, fewer steps cannot wrap around since even $m(m-2)<N$. A single stride already overshoots. With B alone the signed displacement in fewer steps cannot equal $m-1$ modulo $N$. With both, take A and then B. No single enabled move reaches the target. Hence $J=m-3$.

For any source the primitive distance sum is $N(N-1)/2$. With A alone write the offset as $q m+r$ with $0<=q,r<m$. At most $2(m-1)$ steps suffice per target. With B alone the sum of the shorter circular distances is $floor(N^2/4)$ by pairing opposite offsets. Now
$ 2(m-1)N + N^2/4 < N(N-1)/2 $
because $8(m-1)+2<m^2$. The joint distance sum is nonnegative. Subtracting it keeps the interaction strictly negative for every source. #end

This theorem prices use after installation. Charging the same additive setup cost to each entry cancels in the interaction. A cheap inverse is a substantial operational assumption.

#pagebreak()
= A finite census of shear pairs
Take $L(x,y)=(x+y,y)$, $R(x,y)=(x,x+y)$ modulo 11, excluding the origin. For each of 120 sources we computed directed breadth-first distances to every other state. All are reachable. The 12 primitive words of length two or three yield 66 unordered pairs. The census covers all these choices, with expanded words as rule identifiers.

#note[Every pair had between 40 and 650 ordered goals on which neither rule helped separately and the two together helped strictly. Every pair had negative total interaction, ranging from −16,280 to −7,260.]

Across 942,480 pair–goal combinations there were 32,740 with positive interaction. Of these, 16,080 had both separate savings zero. Counts include repeated goals under different libraries.

#sub[A kernel-checked example]
From $(1,0)$ to $(9,7)$ consider the derived moves LL and LLL. The distances are
#table(columns:4,[Primitive],[LL only],[LLL only],[Both],[6],[6],[6],[5])
One primitive witness is RLRRRL. A joint witness is R, LL, LLL, R, LL. Its expanded length is nine. The shorter named proof can take a longer underlying path.

The Lean check recursively tests membership in the radius-$n$ ball. At zero it compares endpoints. At the next depth it accepts equality or any outgoing neighbor in the preceding ball. By induction this computes reachability in at most $n$ moves. Testing consecutive radii supplies the lower bound as well as existence.

For this pair the four distance sums are 84,060, 65,840, 62,760 and 57,570. Together the two names save 26,490 tokens overall. The negative interaction of −13,030 measures overlapping savings. It does not mean that the second rule increases shortest distance.
#pagebreak()
= Inventing a second rule
In each seed 301–324 the archive supplies eight traces made from a hidden five-letter word with independent optional one-letter flanks. A host enumerates names, computes optimal tilings and uses TensorScript to sum the resulting savings across traces and check selected matrix identities. The first search considers all two- and three-letter words and abstention.

*Flat* adds another such primitive word. *Recursive* allows two or three tokens including the first name. *Wide* enumerates all primitive words of lengths two through six in the second search. All methods cap expansions at six, deduplicate words and price definitions using prior names. *Joint* searches the entire ordered recursive family including smaller dictionaries. It may select a less useful first entry to enable a better second. Ties use enumeration order.

#sub[An observed change in proposal distance]
Seed 301 chose LLR. The second search could now propose LLRRL as three tokens. The new name appeared in 215 returned proofs on 256 related tasks. Every recursive run selected a second word longer than three primitive letters. The two selected entries matched Wide in 23 seeds. The archive score required 7,832 cells across the seeds versus 26,304 for Wide. Joint changed the ordered selection on seven seeds and consumed 63,552 cells.

#table(columns:(1.2fr,1fr,1fr),[Library],[Mean distance],[Goals within 3],
[Primitive],[5.887],[1,440],
[Single],[4.368],[3,206],
[Flat],[3.753],[5,200],
[Recursive],[3.588],[5,940],
[Wide],[3.584],[5,965],
[Joint],[3.599],[5,890])
We average over all 14,280 distinct ordered endpoint pairs and then over seeds. Distances and counts are computed after selection. The repeated motif deliberately favors transfer. The next tests vary that assumption.

#pagebreak()
= Equal budgets for finding proofs
Each stream supplies 256 distinct ordered goals per seed. Shared draws a random start and applies a fresh flanked motif. Shift interchanges L and R in the core. Uniform samples independent endpoints. Reject equal endpoints and repeated pairs within a stream. The solver receives endpoints only. A held-out goal can have a familiar proof word.

Allow 6,144 units per stream, at most 24 attempted moves per task. Charge one unit per archive letter read, candidate–trace tiling score, definition composition and attempted edge including duplicates. Exhaustion means failure. Additional diagnostics, proposal enumeration, verification, replay and physical runtime are outside this abstract budget. A tiling score can take multiple machine operations.

Alternate vertices in forward and reverse breadth-first queues. Try newer names first. Join at an exact match and check all expanded additions. Retire disables both shortcuts after the first 16 tasks when fewer than 13 succeeded. It retains the certificates.

#table(columns:4,[Policy],[Shared],[Shift],[Uniform],
[Plain],[5260],[5274],[3706],
[Single],[5617],[3887],[3367],
[Flat],[5456],[3788],[3319],
[Recursive],[5665],[3756],[3637],
[Wide],[5653],[3748],[3658],
[Joint],[5613],[3006],[2727],
[Retire],[5665],[5139],[3696])
Each denominator is 6,144 tasks. Shared mean spend fell from 15.94 units under Plain to 9.01 under Recursive. Joint packed the fixed shortest shared archive into 17,520 tokens including setup versus 17,601 for Recursive, yet solved fewer tasks. Under Shift, Joint exhausted its allowance before 1,404 tasks could start.

Retirement triggered in 0, 21 and 23 streams respectively. It recovered 1,383 shifted completions relative to Recursive. It remained below Plain. The threshold is exploratory.

#pagebreak()
= What survives a change of archive?
Seeds 501–596 each supply eight traces containing a hidden three-letter word with two random letters on either side. Keep only the selected first name. Supply eight new traces with a five-letter core and fresh two-letter flanks on each side. The core extends the hidden original word by two letters or is independently sampled. The first name can differ from the original word.

Give each policy the recursive candidate count for this seed as its maximum second-stage slots, including abstention. Short uses primitive lengths two and three only. Random samples distinct primitive words of lengths two through six. Frequent ranks observed substrings by overlapping counts. All then use identical tiling and setup scores with a 600-unit ceiling for archive reading, scoring and composition. Enumeration, including frequency counting, is outside this comparison.

#table(columns:5,inset:4pt,[Policy],[Hits R],[Cost R],[Hits I],[Cost I],
[Recursive],[33],[31,461],[16],[33,468],
[Short],[0],[32,857],[0],[34,208],
[Random],[11],[32,397],[13],[34,124],
[Frequent],[31],[31,055],[43],[31,336])
Hits count exact second-name recovery out of 96 for related (R) and independent (I) streams. Cost measures tokens in 64 new traces per seed plus both definition charges, from 55,296 raw tokens per condition. These are fresh samples, with replacement. The 16 possible flank pairs make repeats inevitable. Short cannot name a five-letter word directly.

#note[Recovering the generating word and compressing the resulting proofs are different goals. The frequency shortlist compresses best in both conditions.]
Repeated probes share one generated distribution. This is an exploratory comparison without an independent replication or a claim of statistical superiority.

#pagebreak()
= Reverse planning and prior work
We reused the frozen Qwen measurements from Paper LXXXIX. For each of 24 seeds, reserve 24 anchor states and query both operations on each remaining target. Rank predecessors by cosine to the target (Copy), or to its embedding plus the nearest anchor's observed inverse displacement (Transfer). Shuffle permutes state labels. Verify each guess by applying the forward operation and stop on success.

#table(columns:4,[Verified / 4,608],[1 check],[4 checks],[16 checks],
[Copy],[364],[906],[1581],
[Transfer],[228],[587],[1310],
[Shuffle],[74],[391],[860],
[Exact inverse],[4608],[4608],[4608])
Caps apply to forward checks only. Exact inversion uses the known law. Transfer remains weaker than Copy. No model weights changed. A learned reverse predictor such as #link("https://arxiv.org/abs/2612.34388")[Laitenberger, Haller and Akbik's] is a different experiment.

#sub[Provenance and limits]
Recursive substitution occurs in #link("https://arxiv.org/abs/1704.08558")[Re-Pair compression]. #link("https://mlb2251.github.io/stitch.pdf")[Bowers et al.] study abstraction synthesis. #link("https://arxiv.org/abs/2604.26311")[Zhang et al.] evolve formal lemma libraries. #link("https://www.sciencedirect.com/science/article/abs/pii/0004370290900599")[Minton] discusses the utility of learned knowledge. #link("https://proceedings.mlr.press/v97/jinnai19a.html")[Jinnai et al.] optimize options for planning time. The explicit cyclic separation and the finite shear census are the results we submit for scrutiny. Priority remains open.

#link("https://github.com/nemonesciat/TensorScript/tree/143c758bec03d2b97e689f5569cfd74be3fe0207/tools/discoveryGeometry")[TensorScript code] and the #link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/tree/main/notes/discovery-geometry")[audit package] support reproduction. Lean checks two-level expansion, repeated doubling, the four local radii and arithmetic steps of Theorem 2. The graph-to-count translation, summation and experiments remain outside that formalization.
