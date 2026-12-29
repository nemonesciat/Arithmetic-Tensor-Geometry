#let ink=rgb("#122d3c")
#let teal=rgb("#00675f")
#let rust=rgb("#a24922")
#set page(width:210mm,height:248mm,margin:(x:22mm,y:19mm),header:context [#set text(size:9pt,fill:teal)
ARITHMETIC TENSOR GEOMETRY    /    LXXXV #h(1fr) REVIEW DRAFT    ·    #counter(page).display()
#line(length:100%,stroke:.55pt+teal)])
#set text(font:"Georgia",size:11.6pt,fill:ink)
#set par(leading:.59em,spacing:.76em)
#show heading: set text(fill:teal)
#show link: set text(fill:teal)
#let note(x)=block(width:100%,fill:rgb("#eaf3f1"),inset:10pt,radius:2pt,x)
#let sub(x)=block(above:10pt,below:5pt,text(size:12.6pt,weight:"bold",fill:teal,x))
#let end=box(text(fill:teal)[□])
#let tag(x)=text(fill:rust,weight:"bold",x)


= How much should a mathematical language remember?
#tag[Paper LXXXV   /   Evolving a vocabulary of pointwise transformations]

Ben Krueger · Research question and direction \
OpenAI Codex · Mathematical development, software, experiments, formalization and exposition

#sub[Abstract]
Suppose a compiler sees pairs of operations and seeks a short program turning one into the other. Which programs should it keep ready? We separate two decisions. Merging two programs requires evidence that they act alike. Retiring one requires a forecast of demand. Only the first admits a workload-independent guarantee here.

For arbitrary pointwise contexts on a finite alphabet, a panel identifies all contexts exactly when it covers the alphabet at every coordinate. Over five residues this takes five whole tables. For an explicit twelve-word grammar, two individual cells of one constant table suffice. We give an exact search-order recurrence and implement it in TensorScript with replayable integer witnesses.

#note[In a changing workload of 4,096 requests per batch, refreshing three slots raised coverage from 56.23% to 66.24%. The saving after pricing calibration was small. On rapidly alternating demand, refreshing lost most of the answers a frozen library found.]

#sub[Scope]
This is a finite experiment in program synthesis. Targets are given. A successful search produces a witness. The system changes its active derived operations while the primitives and the selection procedure stay fixed. We make no priority claim for library learning, decision-tree bounds or subset optimization.
#pagebreak()
= 1   A language that acts on operations
Put $K = ZZ / 5 ZZ$ and $X=K^2$. A table $f:X -> K$ is a binary operation. A context $C:X times K -> K$ transforms an entire operation by
$ C[f](u) = C(u,f(u)). $
For $u=(x,y)$, the letter S squares the value in the hole, A adds $x$, and M multiplies by $y$. Words execute from left to right. Thus SA sends every $f$ to $f^2+x$. Its output on the constant two is $4+x$, while on the constant three it is also $4+x$. A program transfers even when a particular observed output does not distinguish its inputs.

#sub[Three different assertions]
+ A word solves a given pair $(f,g)$ if all 25 outputs equal $g$.
+ Two words are interchangeable if their outputs agree for every $f$.
+ A word deserves a slot if the other words and expected tasks make it worth trying.

On the zero table, S and M agree. On the constant one at $y=0$ they differ. Equating them from one demonstration can erase a future solution. Evicting M from a search list poses a different risk. It can increase future search loss, yet every old proof survives if it stores the expanded word and its input and target.

#note[Composing words makes an operation on operations. A table of 25 outputs represents one result. A table of 125 outputs represents the entire pointwise rule. A rule allowed to read neighboring cells would require a different test.]

The experiment enumerates lengths one and two. Introducing names for those compositions changes search order and access under a deadline. Every use pays for its primitive steps.
#pagebreak()
= 2   What justifies a merger?
#sub[Proposition 1 · Complete testing panels]
Let $X$ be nonempty and $K$ a finite alphabet of at least two elements. A family $P_i:X -> K$ separates all pointwise contexts if and only if for every $u in X$ the values $P_i(u)$ cover $K$.

*Proof.* If the values cover, evaluate an agreed probe at each desired pair $(u,z)$ by choosing an index with $P_i(u)=z$. Conversely, if a pair is missing, change a constant context at that one pair. The probes see no change. #end

Every panel therefore needs at least $|K|$ probes. Constants achieve equality. Deterministic adaptive testing has the same worst case. Follow the responses of the zero context. Stopping earlier leaves a missing pair and gives an alternative context with precisely that transcript. Over a finite field even polynomial rules permit this adversary. Multiply the coordinate indicators $1-(t-a)^(|K|-1)$ for all coordinates of the missed point, including the hole.

#sub[The grammar changes the price]
For the twelve words in order S, A, M, SS, SA, SM, AS, AA, AM, MS, MA, MM, supply constant two and read cells $(1,2)$ and $(3,1)$. Writing the two answers as adjacent digits gives
#note[#raw("44  30  42  11  02  34  40  43  10  14  00  32")]
These are distinct. One cell has only five answers. Thus the restricted optimum is two scalar readings, or one probe if charged by whole tables. These fingerprints identify a promised member. They cannot certify membership of an arbitrary target.

For $r$ independently supplied holes replace the alphabet of probe values by $K^r$. The same missing-pair argument requires $|K|^r$ whole probes for unrestricted rules with at least two output symbols.
#pagebreak()
= 3   The price of ordering the library
Take finitely many weighted tasks of nonnegative weight. Word $j$ costs $c_j>0$ and hits a known subset of tasks. A list contains at most $k$ distinct words of total cost at most $B$. Each task pays the cumulative price through its first hit, or $B$ on failure. Let $U(S)$ be the weight missed by all words in $S$, and $c(S)$ their summed price.

#sub[Proposition 2 · Optimal remaining loss]
After the words of $S$ have been tried, the optimal additional loss is
$ F(S)=min {(B-c(S)) U(S), min_j (c_j U(S)+F(S union {j}))}. $
The inner minimum ranges over unused words fitting both limits. Omit it when there is no such word.

*Proof.* Stopping charges the remaining deadline to every unresolved task. Continuing charges the next word to exactly those tasks. Their successors depend only on the enlarged set. Induction on unused slots proves the assertion. A word hitting no remaining positive weight can be dropped without increasing loss. #end

With twelve words and three slots, at most $1+12+66+220=299$ subsets occur. The implementation uses unit weights, word length, and $B=6$. A tie favors stopping over adding a word. A hit at exactly six therefore has the same loss as a miss. We report coverage separately.

#sub[When should a library change?]
Suppose refreshing costs an extra $H$ and saves expected loss $d$ per future query for $N$ queries. The forecast favors updating exactly when $N d > H$. This elementary comparison requires an estimate of future demand. Optimal retrospective ordering alone gives no such estimate. Two environments with identical histories can next demand disjoint groups of three uniquely identified words. A three-slot policy cannot cover both groups in advance.

#pagebreak()
= 4   A paired workload
Each seed shuffles the twelve words. A batch uses positions 1–3 with probabilities 50%, 30%, 15%, otherwise a uniform draw from positions 4–9. The second regime shifts these positions by three. Each request supplies an independently generated pseudorandom table and its transformed target. The solver sees the pair and never the generating word. Batch zero provides history. Eight further batches are scored in sequence.

#sub[Matched limits]
Every policy gets the same tasks, three active words, six expanded table steps per query, and up to 64 past pairs for calibration per batch. The common setup ceiling is 105 steps once for five constant probes on words totaling 21 letters, plus 1,344 per batch for 64 full scans. Unused setup cannot buy extra query slots. The primitive policy skips synthesis. The other policies are charged the full signature check once. A table step performs one letter on 25 entries.

#sub[Six policies]
Atoms tries S, A, M. Fixed tries SS, SA, SM. Frozen fits the exact order once. Greedy rebuilds by uncovered hits per unit cost. Rolling solves the recurrence anew. Four does the same with only the first four previous examples. All other fits use the first 64 previous pairs. Retired words disappear from the queue. We replay the successful Rolling and Four records at the end by lifting to integers.

#note[Loss includes a failure penalty. Actual steps count only evaluated letters. We also charge setup against loss. These accounts exclude scheduling, comparisons, archiving, interpreter overhead and the separate replay audit. This is a matched arithmetic budget, with no wall-clock claim.]

The 64-query pilot motivated Four and longer batches. An early shuffle used adjacent seeds directly, concentrating the first draw. We reran all regimes after multiplying the seed labels by a fixed odd constant. The comparisons are exploratory.
#pagebreak()
= 5   When adaptation pays
For 32 seeds we used 64 requests per batch and also 1,024 for blocks. Sixteen separate seed labels were used for the longer follow-up. Blocks switch at batches three and six. Alternating switches every batch. Outside asks for $f+1$ after calibration. Each cell below is the percentage solved.

#table(columns:5,align:(left,right,right,right,right),inset:5pt,
[Workload],[Frozen],[Greedy],[Rolling],[Four],
[Steady],[91.02],[91.05],[91.25],[76.04],
[Blocks 64],[57.95],[68.10],[68.54],[57.47],
[Alternating],[46.78],[1.10],[2.44],[2.47],
[Outside],[0],[0],[0],[0],
[Blocks 1,024],[57.46],[68.10],[68.55],[54.96],
[Blocks 4,096],[56.23],[65.98],[66.24],[56.45])
#sub[The longest run · per request]
#table(columns:5,inset:4pt,align:(left,right,right,right,right),
[Policy],[Solved %],[Steps],[Loss],[Loss + setup],
[Atoms],[21.39],[2.803],[5.161],[5.161],
[Fixed],[26.43],[5.474],[5.474],[5.477],
[Frozen],[56.23],[3.613],[4.139],[4.183],
[Greedy],[65.98],[3.234],[3.787],[4.118],
[Rolling],[66.24],[3.360],[3.784],[4.116],
[Four],[56.45],[3.046],[4.062],[4.086])
Rolling beat Frozen on loss plus setup in 11 of 16 paired runs. With setup, actual steps rose from about 3.657 to 3.691. The advantage depends on valuing missed answers. Four had the lowest mean charged loss here. Greedy visited four planning states per batch against Rolling’s 40.25 on average. The observed difference in score gives little reason to prefer exact planning for this generator.
#pagebreak()
= 6   Evidence and prior work
#sub[What the evidence establishes]
At 64 requests in blocks, Rolling improves mean query loss from 3.991 to 3.653, yet raises charged loss from 6.821 to 24.858. At 1,024 it still costs 4.989 against 4.179. The observed reversal at 4,096 uses other seeds. It gives no universal break-even point. Rapid switches punish extrapolation from the previous batch. A predictor of periodic switches could exploit the same data. We did not optimize the predictor.

The #link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/EvolvingVocabulary.lean")[Lean module] checks the panel criterion, cardinal lower bound, constant construction and twelve distinct keys. The recurrence has a mathematical proof here and a small exhaustive regression test. The #link("https://github.com/nemonesciat/TensorScript/tree/4cb5001ed127aee00788d1600d69f428d3296c91/tools/vocabulary")[TensorScript tool] emits concrete integer congruence witnesses. The bulk experiment is a JavaScript simulation. Neither the scheduler nor the empirical results are Lean theorems.

#sub[Related research]
Kevin Ellis et al., #link("https://arxiv.org/abs/2006.08381")[DreamCoder], learn reusable programs and search guidance. Matthew Bowers et al., #link("https://arxiv.org/abs/2211.16605")[Top-Down Synthesis for Library Learning], extract abstractions from program corpora. Céline Hocquette, Sebastijan Dumančić and Andrew Cropper, #link("https://arxiv.org/abs/2308.08334")[Learning logic programs by discovering higher-order abstractions], address higher-order reuse in logic programming.

Uriel Feige, László Lovász and Prasad Tetali, #link("https://tetali.math.gatech.edu/PUBLIS/mssc_final.pdf")[Approximating Min-sum Set Cover], study ordering sets by first coverage. Unit costs and a full cover recover that objective. Here the list can stop early, with variable costs and a deadline.

The contribution proposed for review is the worked connection between separating probes, retirement with replay, and priced online selection in a common finite language. Extending the experiment to independently collected workloads remains open.
