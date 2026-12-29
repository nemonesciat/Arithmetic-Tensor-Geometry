#let ink=rgb("#122d3c")
#let teal=rgb("#00675f")
#let rust=rgb("#a24922")
#set page(width:210mm,height:248mm,margin:(x:22mm,y:19mm),header:context [#set text(size:9pt,fill:teal)
ARITHMETIC TENSOR GEOMETRY    /    LXXXVI #h(1fr) REVIEW DRAFT    ·    #counter(page).display()
#line(length:100%,stroke:.55pt+teal)])
#set text(font:"Georgia",size:11.6pt,fill:ink)
#set par(leading:.59em,spacing:.76em)
#show heading: set text(fill:teal)
#show link: set text(fill:teal)
#let note(x)=block(width:100%,fill:rgb("#eaf3f1"),inset:10pt,radius:2pt,x)
#let sub(x)=block(above:10pt,below:5pt,text(size:12.6pt,weight:"bold",fill:teal,x))
#let end=box(text(fill:teal)[□])
#let tag(x)=text(fill:rust,weight:"bold",x)


= When should a compiler invent a name?
#tag[Paper LXXXVI   /   Recursive definitions for matrix products]

Ben Krueger · Question and research direction \
OpenAI Codex · Mathematical development, implementation, formalization, experiments and exposition

#sub[Abstract]
An earlier program may provide a useful part of the next program. We ask when it pays to make that part a new instruction and then to use it in the definition of another instruction. We study four stored binary products in a language of two integer shears. A TensorScript contraction scores prospective definitions. A host selects and names them. TensorScript then evaluates the emitted straight-line programs against an independent reference.

We give a sharp expansion bound, an exact optimum on repeated powers in a restricted execution model, and a cost threshold for comparing fixed policies. We test eight policies on four streams and add a selective refresh policy on a second suite with distinct words within each run.

#note[On the second stable stream, keeping a learned library fixed costs 74.35 modeled scalar operations per request. A hand-written library costs 84.75. Relearning every batch costs 143.28. An improvement in the language can be lost in the process of continually improving it.]

#sub[What changes]
The alphabet available to a generated program grows. The rules for forming definitions, the host search and the underlying mathematics are supplied in advance. Our notion of better is fewer priced operations on a specified workload. No model was trained. All targets here are given words whose products must be evaluated. Discovering an unknown word or a new theorem is outside this test.
#pagebreak()
= 1   A definition using a definition
Write a word in left-to-right matrix product order, with
$ L = mat(1,1;0,1), quad R=mat(1,0;1,1). $
A name may multiply any two letters or previously created names. From two demonstrations of $(L R)^8$, the compiler selects
$ A=L R, quad B=A A, quad C=B B, quad D=C C. $
Now give the compiler a new request $R (L R)^4 L$. The following fragment of its output uses the third definition.

#note[#raw("t2 = compose(t0,t1)\nt3 = compose(t2,t2)\nt4 = compose(t3,t3)\nt5 = compose(t4,t4)\nu0 = compose(t1,t4)\nu1 = compose(u0,t0)\ngoal : V -> V = matrix(34,55,55,89)\nassert u1 = goal")]

The base matrices are t0 and t1. The raw request takes nine products. Four definitions plus two query products take six. With the four definitions already materialized, the marginal cost is two. The last definition earns nothing on this request. This example ignores the initial search cost.

#sub[Why use shears?]
A nonempty product ending in L has its second column componentwise at least its first. Ending in R reverses that comparison. The columns cannot coincide since the determinant is one. Subtract the smaller column to recover the predecessor. The identity has incomparable columns. This gives unique decoding by induction, a classical free-monoid phenomenon. Here we deliberately restrict optimizations to literal factorizations. No shortest general arithmetic circuit claim follows.
#pagebreak()
= 2   How much reach does a name buy?
#sub[Proposition 1 · Sharp depth bound]
Assign letters depth zero and each binary definition one plus the greater depth of its operands. If $k$ tokens of depth at most $d$ spell a word of length $n$, then
$ n <= k 2^d. $
*Proof.* A letter spans one position. Combining two names of depth at most $d$ adds their spans and gives at most $2^(d+1)$. Sum over the parse. Repeated doubling realizes the extremal span with one new definition per level. #end

#sub[Corollary · Exact price on repeated powers]
Consider $q>=1$ requests for a fixed letter repeated $2^r$ times. Charge one product per binary definition and one per join in a request. Permit up to $D$ stored definitions. The library is built once. Requests use independent token lists, with no other sharing or exponentiation. The minimum total price is
$ min_(0<=m<=min(D,r)) { m + q (2^(r-m)-1) }. $

*Proof.* With $m<=r$ definitions every depth is at most $m$. Each request needs at least $2^(r-m)$ tokens. Doubling $m$ times and reusing the longest name meets this bound. More than $r$ definitions cost more than the full doubling solution. #end

For a general corpus of lengths $n_i$ the analogous lower bound for a fixed $m$ is
$ m + sum_i (ceil(n_i / 2^m)-1). $
Equality need not hold. For LR and RL with one definition, the bound predicts one total product. One name cannot serve both requests, so the true minimum with one definition is two. The shapes that must share the dictionary matter even at length two.
#pagebreak()
= 3   The compiler and its witnesses
#sub[Optimal parsing for a fixed bank]
For each suffix starting at position $i$, set $p(n)=0$ and take the minimum of $1+p(i+|u|)$ over matching names $u$, including letters. A parse attaining $p(0)$ is shortest. Indeed the inequalities $p(i)<=1+p(i+|u|)$ telescope along every competing parse. The driver checks each inequality, the matching expansion and the attained length.

#sub[Growing the bank]
Begin with the two letters. Enumerate adjacent token pairs occurring in the selected shortest parses of the history. For each new expansion $j$ and historical word $i$, compute the difference $G_(j i)$ between the old and new minimum token counts, reparsing optimally with that candidate. TensorScript evaluates
$ s=G bold(1) $
in blocks of up to eight rows. The host admits the first maximizer if its score exceeds one, the price of materializing a new product. Repeat until four names have been admitted or no score qualifies.

This is greedy selection. Pairs absent from the chosen parses are invisible, including some appearing in other optimal parses. The threshold assumes one replay of history. It ignores candidate scoring and the possible replacement of the whole bank. Nothing proves global optimality of the chosen language.

#sub[What survives replacement]
Expanding names preserves the ordered product by associativity in any monoid. The generated program includes the definitions it uses. A separate recurrence updates columns to supply the expected integer result. Replay checks the emitted assertion. Replacing the active bank cannot change a saved self-contained program. A bare token number without its dictionary would be ambiguous.

#pagebreak()
= 4   What the experiment charges
Each seed supplies a warm-up batch and eight scored batches of eight length-16 requests. Each policy sees the same requests in the same order. The next bank depends only on completed batches. If its ordered binary definitions change, rebuild the whole bank. Otherwise reuse it. Query products are token count minus one. Replay rebuilds independently outside the modeled budget.

#sub[Common upper limits per batch]
Four stored products, 146 products including setup, 432 candidate score entries, and 16 auxiliary forecast parses. The largest possible independent construction costs $1+3+7+15=26$ products beyond the 120 raw query products. The number of scored entries is at most $8(4+9+16+25)$. These are separate allowances. The product ceiling is deliberately nonbinding. We compare consumption, with no conversion of unused credits. Past plans are metadata. Only one bank of products is active.

#sub[Controls]
Raw uses letters. Fixed stores all four ordered pairs. Pairs learns only length-two words. Frozen learns once. Recent learns from the preceding batch. Direct prices those same names as independent products of letters, isolating the setup saving from sharing. This is an analytical control with identical query outputs.

Lag uses the bank from two batches back, reusing the first plan at startup. Forecast selects between Recent and Lag by cumulative past query cost, ties to Recent. It pays for scoring each new bank and comparing past parses. Gate, added in the follow-up, keeps its bank until a batch exceeds 48 query products, refreshes once and switches permanently to Fixed after the second excessive batch.

#note[We do not count host parsing, candidate enumeration, memory traffic, comparisons or validation in the scalar arithmetic model. Forecast parses are logged separately. There is no claim of equal elapsed time or lower end-to-end latency.]
#pagebreak()
= 5   Transfer to distinct programs
In the pilot, sixteen seeds each supplied a random four-letter motif repeated three times between two random letters on either side. Switch complements the motif from scored batch four onward. Alternating complements it every other batch. Noise uses random letters throughout. Repeats were allowed. Recent beat Fixed on product count in 16/16 stable runs and 0/16 noise runs. On alternating demand, switching from Recent to Forecast reduced products from 9.685 to 5.876 per request.

The follow-up used seeds 101–116, a three-letter motif repeated three times after three random letters and before four random letters, and rejected duplicate words within each seed and stream, including warm-up. This changes both motif and novelty. It does not isolate their individual effects.

#sub[Follow-up · mean matrix products including setup]
#table(columns:5,align:(left,right,right,right,right),inset:4.5pt,
[Policy],[Stable],[Switch],[Alternating],[Noise],
[Raw],[15],[15],[15],[15],
[Fixed],[7.063],[7.063],[7.063],[7.063],
[Frozen],[5.451],[8.223],[7.695],[7.520],
[Direct],[6.842],[7.509],[11.328],[8.296],
[Recent],[5.894],[6.519],[10.319],[7.979],
[Lag],[5.846],[7.066],[6.440],[7.828],
[Forecast],[5.882],[6.778],[7.045],[7.887],
[Gate],[5.457],[6.281],[7.928],[7.309])

All costs are averaged over 1,024 requests per column per policy. Fixed costs exactly 7.0625. The full data include Pairs. Recent still beat Fixed on products in every stable and switch run. It lost every alternating and noise run. Forecast recovered much of the alternating loss, but barely beat Fixed. These are descriptive comparisons on synthetic streams.
#pagebreak()
= 6   A threshold for useful abstraction
If a policy saves $Delta>0$ products per request including setup and costs $H$ extra scalar operations to score, a product price $p$ favors it precisely when
$ p Delta > H. $
This follows by subtracting the two ledgers. The comparison holds for fixed schedules. Selection itself may change if prices are fed back into the planner.

A dense $n$ by $n$ product costs $p(n)=n^2 (2n-1)$ scalar additions and multiplications in the classical algorithm. Score each length-eight dot product as eight multiplications and seven additions. This convention prices multiplication by one and ignores sparsity. It assigns 12 units to a two-dimensional product.

#sub[Follow-up · dense scalar account per request]
#table(columns:5,align:(left,right,right,right,right),inset:5pt,
[Policy],[Stable],[Switch],[Alternating],[Noise],
[Fixed],[84.75],[84.75],[84.75],[84.75],
[Frozen],[74.35],[107.61],[101.28],[100.34],
[Recent],[143.28],[150.13],[196.28],[176.82],
[Forecast],[143.14],[153.25],[156.99],[175.71],
[Gate],[77.29],[93.42],[112.96],[108.08])

On stable demand Recent saves about 1.169 products against Fixed but scores 38.695 entries per request. Its break-even product price is about 62.1 scalar operations. Holding the parses fixed, the dense price first clears this at dimension four. This is a projection. Only dimension two was executed.

#note[The reference shears admit inexpensive column additions. A dedicated implementation could undercut dense multiplication dramatically. The cost comparison concerns the stated compiler model. It is no lower bound on evaluating shear products.]
#pagebreak()
= 7   Relationship to earlier work
#sub[Compression and libraries]
Moses Charikar et al., #link("https://ii.uni.wroc.pl/~aje/WordEq2015/papers/Charikar.pdf")[The Smallest Grammar Problem], study compact grammars for a string. Replacing recurring pairs has a long history in compression. The present objective charges future parses and the materialization of reusable operations. Our greedy procedure does not solve the smallest grammar problem.

Kevin Ellis et al., #link("https://arxiv.org/abs/2006.08381")[DreamCoder], learn a growing program library and search guidance. Matthew Bowers et al., #link("https://arxiv.org/abs/2211.16605")[Top-Down Synthesis for Library Learning], synthesize abstractions from program corpora. Ian Berlot-Attwell, Frank Rudzicz and Xujie Si, #link("https://arxiv.org/abs/2504.03048")[LLM Library Learning Fails], motivate controls for actual reuse. Our Direct comparison holds the names and query parses fixed. It measures only the price of constructing names with shared intermediates.

Melvyn B. Nathanson, #link("https://arxiv.org/abs/1406.2054")[Free monoids and forests of rational numbers], gives mathematical context for the generators. The proposed contribution is a reproducible comparison in one bounded language. We claim no priority for recursive abbreviation or the doubling argument.

#sub[Evidence boundary]
The #link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/RecursiveVocabulary.lean")[Lean file] proves span, the list bound, attainment of the span, monoid replay and a suffix lower bound. The exact repeated-power optimum is a manuscript deduction. The #link("https://github.com/nemonesciat/TensorScript/tree/1e1eda1c6048034d50de28038cd462b31d235279/tools/recursive")[TensorScript laboratory] checks actual source and parse witnesses. Lean does not verify the implementation. The next test should freeze policies before collecting real program traces and time the entire process against native optimizers.
