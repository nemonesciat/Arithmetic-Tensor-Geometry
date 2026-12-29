#let ink=rgb("#122d3c")
#let teal=rgb("#00675f")
#let rust=rgb("#a24922")
#set page(width:210mm,height:248mm,margin:(x:22mm,y:19mm),header:context [#set text(size:9pt,fill:teal)
ARITHMETIC TENSOR GEOMETRY    /    LXXXIX #h(1fr) REVIEW DRAFT    ·    #counter(page).display()
#line(length:100%,stroke:.55pt+teal)])
#set text(font:"Georgia",size:11.6pt,fill:ink)
#set par(leading:.59em,spacing:.76em)
#show heading: set text(fill:teal)
#show link: set text(fill:teal)
#let note(x)=block(width:100%,fill:rgb("#eaf3f1"),inset:10pt,radius:2pt,x)
#let sub(x)=block(above:10pt,below:5pt,text(size:12.6pt,weight:"bold",fill:teal,x))
#let end=box(text(fill:teal)[□])
#let tag(x)=text(fill:rust,weight:"bold",x)

#tag[Paper LXXXIX  /  Verified vocabulary]
= When does a lemma pay for itself?
#sub[Proof compression and bounded search in a two-generator action]

Ben Krueger · Research direction and question \
OpenAI Codex · Mathematical development, code, experiments and manuscript

#note[An identity may shorten many proofs and still make the next proof harder to find. We price these effects separately and allow the planner to decline a new rule.]

On nonzero pairs modulo 11, TensorScript can take a recurring path from a small archive and certify a single formula for its action. A host search then uses the formula from either end of a new problem. The proof expands into the original operations. A different planner could suggest the same identity without changing its justification.

On 1,536 related held-out problems, the chosen identities saved 2,273 of 7,762 primitive tokens including a composition charge. A separate online experiment paid for mining from its own search allowance. A conservative rule raised completions from 1,279 to 1,349 on related tasks. Swapping the two generators in subsequent task construction reduced completions from 1,353 to 1,187 relative to ordinary bidirectional search.

#sub[Scope]
Our lemmas are straight-line identities with free variables. Their value comes from choosing a useful intermediate expression. The search grammar already contains every ingredient. We study the economics of this choice, without claiming unrestricted theorem invention or shorter kernel checking times.

A frozen language model supplies a second geometry on the same states. We test whether it orders the frontier well and whether observed displacements forecast longer paths. Neither test supports using this predictor by default.

#pagebreak()
= From a path to a lemma
For a commutative ring take $L(x,y)=(x+y,y)$ and $R(x,y)=(x,x+y)$. Words are chronological, so $L R$ acts by the matrix product $M_R M_L$. To propose a rule the compiler multiplies the elementary matrices, starting at the identity. One rule recovered in the first run was
$ R R L (x,y) = (3x+y, 2x+y). $

Indeed two right additions give $(x,2x+y)$, then the left addition gives the displayed formula. Two held-out goals illustrate how the same formula specializes modulo 11.

#note[$ (4,10) quad arrow.r quad (22,18) equiv (0,7) $
$ (6,4) quad arrow.r quad (22,16) equiv (0,5) $]
The variables survive abstraction. A cache of endpoint pairs alone would not explain why the rule works elsewhere. The generated Lean file proves the identity over every commutative ring and specializes it to both examples.

#sub[Proposition 1 · Certificates compose]
Let $E$ denote primitive edges and $H$ permitted search edges. Suppose every $H$ edge admits an $E$ walk of length at most $k$. If the forward search reaches $z$ in $m$ steps and reverse search produces a suffix from $z$ to the goal in $n$, there is a primitive proof of length at most $k(m+n)$.

*Proof.* Join the two walks at the identical intermediate state. Induct on the joined walk, replacing its head edge by its certificate and appending the expanded tail. The empty walk costs zero. Each head adds at most $k$. #end

The shears have determinant one. Subtraction recovers a predecessor. We record the forward letter on the suffix, so a returned path never needs subtraction. Approximate equality in a feature space cannot discharge the join.

#pagebreak()
= Pricing a vocabulary
Fix a list of primitive proofs. We may replace disjoint occurrences of one word $w$ of length $ell >= 2$ by a single token at a one-time composition charge $s$. The model pays for adjacent compositions only. It assumes that a reference costs one token regardless of dictionary size.

#sub[Proposition 2 · Exact one-word price]
Let $u$ be the total number of matches obtained by scanning each proof from left to right and skipping a full word on success. The optimal net saving for a required dictionary entry is
$ u (ell-1) - s. $
*Proof.* Replace the first interval of an optimal nonempty packing with the earliest possible one. Its end moves weakly left, preserving all remaining intervals. Repeat on the suffix. Each replacement saves exactly $ell-1$. Subtract the charge once. #end

Our compiler sets $s=ell-1$. It forms the matrix of nonoverlapping counts indexed by candidates and archive proofs, applies it to a vector of ones in TensorScript and maximizes $(u-1)(ell-1)$. It rejects nonpositive savings. This is exact for a single entry of length two through six on the given traces. It need not optimize newly generated proofs.

#sub[Proposition 3 · Complementarity survives exact counting]
Even gross savings with optional dictionary use need not be submodular. On $L L R R$, start with the word $L R$. Its middle occurrence saves one token. Adding either $L L$ or $R R$ alone leaves the optimum at one. With both, the two disjoint end intervals save two. Thus the marginal value of $R R$ increases from zero to one as the dictionary grows. #end

This effect also occurs with mandatory additive setup charges, since subtracting a modular set cost preserves the violated inequality. Repeating the proof increases the discrepancy. A singleton score cannot generally stand in for joint selection.

#pagebreak()
= A paired search experiment
A state is one of the 120 nonzero ordered pairs modulo 11. Each task supplies only a start and a distinct target. For seeds 1–24 we generate eight archive tasks and 64 further tasks without repeating a pair within that stream and seed. Different seeds can overlap.

The shared stream uses a hidden five-letter word with independently optional single-letter flanks and random starts. Shift exchanges L and R in the hidden word after the archive. Uniform draws independent endpoints subject to rejection. The solver sees no generating words. It obtains the archive by forward breadth-first search with 480 attempted edges per task.

#sub[Equal query ceilings]
All ten policies get 24 attempted edges per new problem. Duplicate edges count. Forward explores one queue. Both alternates one vertex from each end. A new rule is tried before L and R. Hints reorder ties within a depth. The first exact intersection suffices. The resulting path can be longer than a shortest path. The host checks the expanded witness by primitive addition.

#table(columns:(1.5fr,1fr,1fr,1fr),inset:4pt,
[Policy],[Shared],[Shift],[Uniform],
[Forward],[400],[415],[285],
[Both],[1284],[1401],[929],
[Most frequent],[1224],[1045],[738],
[Net savings],[1445],[1046],[826],
[Archive race],[1445],[1046],[850],
[Cosine],[1320],[1333],[935],
[Displacement],[1304],[1317],[920],
[Subgoal],[1318],[1325],[924],
[Shuffled subgoal],[1317],[1314],[943],
[Race + subgoal],[1448],[1065],[849])
Each entry counts completions out of 1,536. The race minimizes archive search attempts plus setup over the two proposals and abstention. The same archive selects and scores the proposals. This permits overfitting.

#pagebreak()
= Which cost decreased?
#sub[The proof archive]
Independently solve every test goal by forward breadth-first search. Freeze those shortest primitive words for all policies. This off-budget evaluation prevents a solver from improving its average length by dropping the hard cases. The net-savings choice gives the following totals, including setup once per seed.
#table(columns:(1.2fr,1fr,1fr,1fr),[Stream],[Primitive],[Packed],[Saved],
[Shared],[7,762],[5,489],[29.28%],
[Shift],[7,704],[7,164],[7.01%],
[Uniform],[9,056],[7,549],[16.64%])
The online search with the archive-selected rule actually used that rule in 1,329 successful shared queries. Its mean edge count per attempted goal fell from 16.06 to 10.78. Including the cost of obtaining the eight examples raises the latter to 17.17. Whether the archive already exists matters.

#sub[Why compression can hurt]
The shifted archive still compresses test proofs. Search nevertheless loses 355 completions. The new edge may consume the last attempt before a familiar primitive edge can be tried. For example, starting at $(1,1)$ with target $(2,1)$, a one-attempt search trying L first succeeds. Trying RRL first returns $(4,3)$ and exhausts its budget. The original graph distance cannot increase when edges are added. The time of first discovery can.

#sub[Separate accounts]
The primary experiment caps archive edges at 3,840, occurrence cells at 992, setup at 10 compositions, archive race at 576 edges, observed latent transitions at 96 and hint evaluations at 38,400 per seed and stream. These are ceilings, with unused resources left idle. Embedding acquisition, Gram lookups, certification, replay and physical runtime are outside the edge comparison. The next experiment gives discovery and search a common currency.

#pagebreak()
= Paying for discovery in the stream
On fresh seeds 101–124, all four solvers start with eight *scored* queries using ordinary bidirectional search. Only successes enter memory. A further 56 queries follow. The hidden word changes at this boundary in Shift.

Every solver receives 1,536 units per stream and seed, with at most 24 edges per query. An attempted edge, one candidate-by-proof count cell and a composition each cost one unit. Counting a whole substring scan as one cell is a modeling choice. We do not meter candidate enumeration, checking or machine time. If the allowance runs out, remaining queries fail.

#sub[Policies and completions out of 1,536]
Plain continues unchanged. Fixed adds LR. Online selects a profitable word. Gate pays the same mining charge but requires length at least three and occurrences in at least three distinct successful proofs. It checks only the winning proposal.
#table(columns:(1fr,1fr,1fr,1fr),[Policy],[Shared],[Shift],[Uniform],
[Plain],[1279],[1353],[920],
[Fixed],[1155],[1084],[773],
[Online],[1257],[1099],[797],
[Gate],[1349],[1187],[904])
In shared streams the gate wins 12 seed pairs, ties 10 and loses two against plain. Mean spend per query including mining falls from 15.93 to 15.69. On shift the gate wins one and loses 13, spending 19.07 versus 15.31. On uniform it wins one and loses three.

#note[The gate estimates repetition in the past. The shared and shifted streams have identical prefixes. No deterministic rule observing only that prefix can distinguish these two futures at the decision point.]
The gate is exploratory. The 64 queries share a dictionary, and the finite state space allows repeated motifs across seeds. These totals describe the generated streams. They provide no estimate for an unrestricted proof assistant.

#pagebreak()
= Does the representation predict motion?
We ran a local frozen Qwen4-35B-A3B (IQ2_XS, existing repair adapter, llama.cpp b13710, CPU). Each of 120 synthetic state descriptions gives a normalized 2,048-dimensional last-token embedding $e(x)$. We cache its pairwise inner products rounded to nine decimals. There was no training or answer generation.

For each of 24 anchors, store the results of L and R and their inverses. For a vector $v$ choose the anchor $a$ with largest inner product and, for operation $T$, predict
$ v' = v + e(T a) - e(a). $
The transition hint ranks a frontier point by the better cosine of its two predicted successors with the opposite endpoint. The subgoal hint moves the opposite endpoint in the reverse direction and compares against the frontier. Shuffling simultaneously permutes rows and columns of the Gram matrix. The exact planner alone accepts a meeting.

#sub[Independent diagnostic of the predictor]
Seeds 101–124 each use 24 random anchors and all 96 remaining starts, in both directions. Supply a random three-action sequence. At each step carry the predicted vector forward without snapping it to a state. Decode only for scoring by maximum inner product over all states. The gold endpoint is computed separately. Later points may revisit anchors.

#table(columns:(1.5fr,1fr,1fr,1fr),[Exact hits / 4,608],[Step 1],[Step 2],[Step 3],
[Copy start],[378],[206],[104],
[Displacement],[219],[165],[101],
[Shuffled],[76],[56],[44])
Copy benefits from fixed points. The one-step mean target rank was 44.44 for copy, 45.25 for displacement and 58.07 after shuffling. State information survives, yet the estimator cannot reliably transport it. In actual planning the shared subgoal advantage over shuffling is a single goal. We find no dependable benefit from this latent rule.

#pagebreak()
= Precedents and verification
#sub[What the experiment adds]
#link("https://arxiv.org/abs/1402.3578")[Kaliszyk and Urban] mined reusable lemmas from large formal inference graphs. #link("https://arxiv.org/abs/2006.08381")[Ellis et al., DreamCoder] learned reusable program abstractions. #link("https://arxiv.org/abs/2604.26311")[Zhang et al., DreamProver] directly study transferable lemma libraries in formal proving. These works preclude a broad priority claim for lemma discovery. Here the contribution is a small reproducible separation of archive savings, search coverage and charged online discovery for the same identities.

#link("https://arxiv.org/abs/2212.13894")[Kazemi et al., LAMBADA] use backward reasoning. #link("https://arxiv.org/abs/2602.04557")[Shlomi et al.] study explicit latent transitions. #link("https://arxiv.org/abs/2612.34388")[Laitenberger, Haller and Akbik] learn forward and reverse world dynamics. Our frozen nearest-anchor transfer tests a much weaker assumption. Its failure leaves the learned models open. A useful next control would predict a set of possible predecessors and measure coverage per exact check, allowing multiple valid routes.

#sub[What can be checked]
#link("https://github.com/nemonesciat/TensorScript/tree/d841341e803613e847b6eae967389465f63c233b/tools/lemmas")[TensorScript laboratory] reproduces the three ledgers and generates the formal identities. #link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/tree/main/notes/lemma-planning")[Companion files] include a Python audit and the generated Lean source.

Lean checks walk composition and expansion, the price inequality, inverse steps, word concatenation, 23 primary candidate identities and two applications. The interval argument and complementarity example are paper proofs. Lean does not certify the search implementation, empirical counts or model measurements.

#note[Review question. Can a planner keep every primitive deadline while exploiting shortcuts? A useful answer must specify where the extra attempts come from, or prove that a discarded attempt is redundant.]
