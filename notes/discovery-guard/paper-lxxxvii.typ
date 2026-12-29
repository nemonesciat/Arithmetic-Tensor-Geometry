#let ink=rgb("#122d3c")
#let teal=rgb("#00675f")
#let rust=rgb("#a24922")
#set page(width:210mm,height:248mm,margin:(x:22mm,y:19mm),header:context [#set text(size:9pt,fill:teal)
ARITHMETIC TENSOR GEOMETRY    /    LXXXVII #h(1fr) REVIEW DRAFT    ·    #counter(page).display()
#line(length:100%,stroke:.55pt+teal)])
#set text(font:"Georgia",size:11.6pt,fill:ink)
#set par(leading:.59em,spacing:.76em)
#show heading: set text(fill:teal)
#show link: set text(fill:teal)
#let note(x)=block(width:100%,fill:rgb("#eaf3f1"),inset:10pt,radius:2pt,x)
#let sub(x)=block(above:10pt,below:5pt,text(size:12.6pt,weight:"bold",fill:teal,x))
#let end=box(text(fill:teal)[□])
#let tag(x)=text(fill:rust,weight:"bold",x)


= Can a compiler improve its own discovery procedure?
#tag[Paper LXXXVII   /   Certificates for recursive vocabulary search]

Ben Krueger · Question, linguistic analogy and research direction \
OpenAI Codex · Mathematics, implementation, formalization and exposition

#sub[Abstract]
A compiler invents a name by joining two earlier names. To decide whether to admit it, the compiler ordinarily reparses every example. We give upper and lower certificates for the token saving. An old suffix distance limits where the new name can help. Disjoint replacements in an old parse supply a feasible saving. When the bounds meet, the expensive reparse can be omitted.

We specialize the scoring procedure separately at four stages of invention. The driver combines predefined checks according to their measured cost. TensorScript performs the score contractions and executes the resulting programs. A generator emits Lean proofs for each binary definition in a supplied dictionary.

#note[Across 1,024 paired batches, specialization preserved every candidate score and used 42.81% fewer counted search operations than exhaustive reparsing. Always applying the strongest fixed check saved 55.89%. Adaptation therefore failed to beat a simple control after calibration.]

The experiment changes how the system seeks a definition. The initial alphabet, the available checks and the selection objective remain fixed. We study a finite language and make no claim about unrestricted self-improvement. No model training or inference was used.
#pagebreak()
= 1   A name, a meaning and a proof
When two words occur together, one may learn a convenient compound. Some combinations acquire meanings that cannot be read off from the literal parts. English “worldview” and “hot dog” suggest the distinction. In a formal language we can specify the distinction exactly.

Let a dictionary assign nonempty words over L and R to names. A new name $T = A B$ expands to the concatenation of the expansions of A and B. Evaluation in a monoid multiplies the corresponding values in order. Associativity ensures that any two parses of the same expanded word agree. This is preserved when definitions are appended without changing old bindings.

#sub[The danger of reusing a spelling]
For the upper and lower unit shears,
$ L R = mat(2,1;1,1), quad R L = mat(1,1;1,2). $
If T originally meant LR, the old assertion about T need not survive assigning T the meaning RL. Both values have determinant one and trace three. Agreement of those observations is too weak to transport all earlier claims. Our regression test changes a binding and checks that the previously valid square assertion fails.

#sub[A safe way to introduce a surprising concept]
Introduce a fresh operation with its own specification, for example $B(L,R)=L R - R L$ over integer matrices. It measures a failure of commutation and evaluates here to a diagonal matrix with entries one and negative one. The two-letter multiplication grammar cannot express that matrix since every product has nonnegative entries. Subtraction changes the available operations. This example illustrates a possible extension. It was supplied by the authors and is outside the experiment.

#note[Each proof belongs to its definitions. To change a meaning, retain the old interpretation or prove a translation for the observations that matter.]
#pagebreak()
= 2   Where a new word can help
Fix a word $w$ of length $n$ and a dictionary containing both letters. Write $p(i)$ for the least number of tokens spelling the suffix at position $i$, with $p(n)=0$. An old token spanning $[i,j)$ satisfies $p(i) <= 1 + p(j)$. A proposed concatenation of two old tokens has $p(i) <= 2 + p(j)$.

Call a candidate occurrence *live* if $p(i)>1+p(j)$. Let $U$ be the maximum number of pairwise disjoint live occurrences. In a chosen optimal old parse, greedily merge disjoint adjacent copies of the proposed token pair. Let $B$ count those merges. If $g$ is the exact drop in minimum token count, then
$ B <= g <= U. $

*Proof.* Merging gives a feasible parse using $p(0)-B$ tokens. For any new parse, sum the differences $p(i)-p(j)$ along its consecutive tokens. The sum telescopes to $p(0)$. Every edge contributes at most one except for live occurrences, each of which contributes two. They are disjoint, so at most $U$ extra units are possible. Apply the inequality to a shortest new parse. #end

#sub[Computing the upper certificate]
All occurrences have the same length. Select the earliest live start, skip to its end and repeat. Replacing the first interval of any maximum packing with the earliest finishing interval leaves the remaining intervals feasible. Induction gives the maximum. The same argument works for packing all occurrences, which gives a weaker bound without computing liveness.

#note[Example of a gap. With LL stored, a shortest parse of LLL can be L followed by LL. The proposed pair LL followed by L never appears in that parse. Its expansion nonetheless covers the whole word. The lower certificate gives zero, the upper gives one, and reparsing finds the saving of one.]
#pagebreak()
= 3   Changing the search without changing its answer
#sub[Certificate interface]
Let $b(i)$ be the maximum live packing of the suffix. Then $b(i)>=b(j)$ for every forward edge, and $b(i)>=1+b(j)$ on live edges. The Lean theorem #raw("paid") uses these inequalities as hypotheses. The theorem #raw("tight") certifies minimality of a feasible parse when its length plus the available budget reaches the old potential. This interface lets another implementation supply a different valid upper budget.

#sub[Four methods for one score]
+ *Exact (0).* Run the full suffix recurrence for every enlarged dictionary.
+ *Absent (1).* Return zero if the candidate never occurs. Otherwise reparse.
+ *Packing (2).* Compare feasible merges with a maximum packing of all occurrences.
+ *Potential (3).* Use only live occurrences in the packing.

The last two return a certified value on equality and reparse on disagreement. All methods preserve each entry of the savings matrix. With the same candidate enumeration, admission threshold and tie order, equality of the next chosen definition follows. Induction on the four admissions gives the same final dictionary. This is preservation relative to the greedy procedure of Paper LXXXVI. Global optimality of that procedure is a different question.

#sub[What the system chooses]
At each bank size from zero through three, sum the measured work of each method on two calibration batches. TensorScript contracts the cost rows against ones. Select a minimum in declaration order at each size. There are $4^4=256$ possible policies. The separable objective makes four independent minima sufficient. This optimizes the calibration ledger only.

An example policy 2333 uses ordinary packing for the first admission and the potential check thereafter. The policy is a short program assembled from supplied methods. The host still defines the method family and the space of possible discoveries.

#pagebreak()
= 4   Paired experiment
Each of sixteen seeds supplies sixteen batches in each of four streams. A batch contains eight words of length sixteen. The repeated stream repeats a random motif of length one to four, truncating to length sixteen. All eight examples in that batch coincide. Mixed inserts twelve motif letters between two random letters on either side. Noise uses random letters. Shift switches from repeated words to noise immediately after calibration.

Every arm sees the same batch and starts discovery with the two letters. Only the specialized policy persists across batches. Each candidate concatenates adjacent tokens of a chosen optimal parse. The largest summed saving strictly above one wins, with first encounter breaking ties.

#sub[Equal ceilings and work measures]
All arms receive at most four new names, 432 gain cells and 103,712 search units per batch. The latter ceiling allows 432 times 240 plus 32. No arm exhausted its allowance. We measure consumption to completion rather than truncating a procedure mid-proof.

A full reparse pays one unit per position and dictionary entry, including the new name. A shortcut pays for every candidate start inspected, every liveness test and every old pair start inspected. A fallback pays both checks and reparse. During calibration each exact answer is shared when measuring alternative guards. All extra guard scans are charged, along with 32 cost entries for choosing a policy.

#note[Units measure selected search operations. Substring lengths, allocation, original parses, common score contractions and policy bookkeeping are outside this count. Wall times cover discovery including calibration and common work. They exclude data generation, independent checks and logging.]

The driver rotates execution order, verifies all gain vectors and ordered banks against exhaustive evaluation, compares the original compiler’s bank, then checks one additional matrix request per batch. Each row is a synthetic workload, with no model or human solver in the loop.
#pagebreak()
= 5   What survived the change?
All 1,024 batches agreed on the entire vector of candidate savings and on every admitted definition. The first two batches of each adaptive run were charged. Positive entries below give percentage reductions in search work relative to exhaustive reparsing.

#table(columns:5,align:(left,right,right,right,right),inset:5pt,
[Stream],[Absent],[Packing],[Potential],[Adaptive],
[Repeat],[−2.32],[73.23],[77.34],[60.74],
[Mixed],[13.74],[40.67],[52.09],[39.82],
[Noise],[19.21],[38.88],[55.85],[42.65],
[Shift],[18.93],[39.70],[55.68],[42.64])

#sub[Totals across all streams]
#table(columns:3,align:(left,right,right),inset:5pt,
[Procedure],[Search units],[Time, ms],
[Exhaustive],[19,342,976],[979.239],
[Potential],[8,532,310],[717.206],
[Adaptive],[11,061,650],[783.952])

Potential eliminated every candidate reparse on the repeated stream. That stream is deliberately easy. A cache of duplicate words might do better still. On noise, Potential still required 18,688 full candidate reparses out of 88,632. Across streams the strongest fixed method saved 55.89% of work and the adaptive policy saved 42.81%. Single-run timings are descriptive.

#sub[A result against the adaptive hypothesis]
The selected policies were 2222 or 2333. On calibration histories with repeated motifs the simpler plan sometimes tied or won. The price of determining which rule to use left the adaptive treatment behind Potential in all four streams. No conclusion about all search languages or all input distributions follows. The next section examines a particular decision that did generalize.
#pagebreak()
= 6   A policy decision becomes a lemma
#sub[First-stage dominance]
If the initial bank contains only single letters, every two-letter candidate occurrence is live. Indeed $p(i)=n-i$ and $p(i)-p(i+2)=2$. Therefore packing all occurrences and packing live occurrences traverse exactly the same intervals. They invoke exactly the same fallbacks. The former omits a potential test at each matched start visited. #end

Thus 2333 weakly dominates 3333 for the specified operation ledger. The compiler selected the former in all mixed and noise calibrations. We recognized the argument after inspecting those decisions. The compiler did not derive this lemma on its own.

#sub[Follow-up on variable lengths]
We fixed 2333 before running seeds 301 through 316. Each seed supplied sixteen batches of eight random words with lengths from four through sixteen. Both policies were checked against exact gains and dictionary entries.

#table(columns:4,align:(left,right,right,right),inset:5pt,
[Policy],[Full reparses],[Work],[Time, ms],
[3333],[12,010],[1,539,053],[261.172],
[2333],[12,010],[1,523,509],[266.468])

The hybrid avoided 15,544 counted checks. The measured time increased slightly. The saving is too small to support a latency claim. These figures cover application of two fixed policies and exclude the earlier cost of finding 2333.

#sub[Recursive invention of checks]
The cost rows are themselves tensors on which the compiler can operate. A useful next step would let it propose a new bound, emit a proof of its admissibility, and test the bound on new traces. Here it can combine existing checks. An unsound proposed check must never gain authority from a favorable timing result.
#pagebreak()
= 7   Evidence and related work
#sub[Verification boundary]
The #link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/DiscoveryGuard.lean")[Lean module] proves the paid potential inequality, two-token bound, tightness criterion and monoid preservation under shared expansion. The #link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/discovery-guard/GeneratedBank.lean")[generated example] proves four individual definitions for arbitrary monoids. The packing implementation, policy selector and emitted TensorScript semantics have tests and mathematical arguments. They are outside the Lean verification. The #link("https://github.com/nemonesciat/TensorScript/tree/c8d3a997c6fbaf83e181febe7b659c5d0b743a16/tools/discovery")[laboratory] includes a reproducible runner.

#sub[Precedents]
Ivan Sag et al., #link("https://www.cs.toronto.edu/~suzanne/2520/readings/sag-et-al-cicling02.pdf")[Multiword Expressions], discuss the range of compositionality in language. Our formal distinction only concerns explicit definitions and changes in interpretation.

John Rice, #link("https://www.sciencedirect.com/science/article/pii/S0065245808605203")[The Algorithm Selection Problem], frames procedure choice by performance. Tianqi Chen et al., #link("https://arxiv.org/abs/1805.08166")[Learning to Optimize Tensor Programs], study learned optimization of tensor code. Matthew Bowers et al., #link("https://arxiv.org/abs/2211.16605")[Top-Down Synthesis for Library Learning], develop abstraction search. Max Willsey et al., #link("https://arxiv.org/abs/2004.03082")[egg], develop equality saturation. Here the dictionary grows by ordered concatenation and the controller optimizes score evaluation.

The proof uses familiar shortest-path potentials and interval scheduling. Our proposed contribution is their specific combination for adjacent-token gains, executable selection, and the paired audit of preservation and expense. We make no priority claim. Independent replication on real compiler histories, including caching and stronger parsers, is needed.
