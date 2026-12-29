#let ink=rgb("#122d3c")
#let teal=rgb("#00675f")
#let rust=rgb("#a24922")
#set page(width:210mm,height:248mm,margin:(x:22mm,y:19mm),header:context [#set text(size:9pt,fill:teal)
ARITHMETIC TENSOR GEOMETRY    /    LXXXII-B #h(1fr) REVIEW DRAFT    ·    #counter(page).display()
#line(length:100%,stroke:.55pt+teal)])
#set text(font:"Georgia",size:11.6pt,fill:ink)
#set par(leading:.59em,spacing:.76em)
#show heading: set text(fill:teal)
#show link: set text(fill:teal)
#let note(x)=block(width:100%,fill:rgb("#eaf3f1"),inset:10pt,radius:2pt,x)
#let sub(x)=block(above:10pt,below:5pt,text(size:12.6pt,weight:"bold",fill:teal,x))
#let end=box(text(fill:teal)[□])
#let tag(x)=text(fill:rust,weight:"bold",x)


= Designing discoveries under shared uncertainty
#tag[Paper LXXXII-B   /   A finite discovery engine for ATG-Prover]

Ben Krueger · research question and direction \
OpenAI Codex · mathematics, proofs, implementation and experiments

#sub[Three rows that eliminate two unknowns]
Work modulo four. Let $e,f,g$ be the coordinate rows, priced at 1, 3 and 7. An instrument returns the dot product of its row with a fixed unknown column. Two unknown binary rows $u,v$ perturb the instruments. Consider
$ e+2u, quad f+2v, quad e+f+2g+2u+2v. $
Adding all three rows gives $2(e+f+g)$. The binary reductions already read $e,f$. Thus the three readings together recover the parity of the third coordinate for every perturbation. No pair does so, since every pair is independent modulo two.

#note[The engine searches for subsets whose residue relations expose valuable parity directions. A second relation among the perturbations can turn a possible discovery into a guaranteed one. We give exact floor, mean and ceiling formulas, a witness procedure and a safe search cutoff.]

#sub[What is being discovered?]
The output is a consequence of a specified finite linear model. The engine chooses a subset and gives row sums that a reader can independently check. It does not choose the original mathematical vocabulary or certify that a result is absent from the literature.

We extend the independent lifts of LXXXI-B to shared binary corrections at one extra digit. The unrestricted design problem is computationally hard even for independent lifts. We also give a sharp query count for recovering a filtration from priced observations.

#pagebreak()
= 1   The score and the prior
For a chosen list of $k$ rows in dimension $d$, let $A$ be their known offsets modulo four and $B$ a binary loading matrix. The actual rows are
$ T=A+2B Y mod 4, $
where $Y$ is an unknown binary matrix with $d$ columns. Multiplication inside the correction can be binary. For bounds every $Y$ is allowed. For the mean its entries are independent fair bits. A zero loading specifies an exact row.

Let $E=𝔽_2^d$, $W="row"(overline(A))$, and $L$ the binary directions $v$ such that $2v$ lies in the row module of $T$. Then $W subset.eq L$, since doubling a row removes its correction. Nonempty positive integer coordinate prices define $F_t$, the span of coordinates costing at most $t$. Let $b$ be the largest price.

#sub[Objective]
The additional value beyond repeating $W$ is
$ Z=sum_(t=0)^(b-1) (dim(L+F_t)-dim(W+F_t)). $
This isolates the second-layer bonus. A high-rank list can already supply abundant first-layer information and score zero. Maximizing total evidence would add twice the first-layer score.

#sub[Relation spaces]
Use row coefficients and put
$ K={x:x overline(A)=0}, quad K_0={x in K:x B=0}, quad m=dim K-dim K_0. $
For $x in K$, take its zero-one representative and divide the even offset sum $x A$ by two, reducing modulo two and then modulo $W$. Call the resulting class $beta(x)$. Another lift changes it only by a row of $W$, hence $beta$ is linear. Write $C=beta(K_0)$ inside $E∕W$.

An ordinary residue dependency provides an opportunity. Membership in $K_0$ also cancels all latent corrections. Neither test alone promises that the resulting class is nonzero.

#pagebreak()
= 2   Exact correlated forecast
#sub[Theorem 1   ·   Reduction to a uniform map]
In $E∕W$, the extra space $L∕W$ is the image of
$ x mapsto beta(x)+(x B)Y mod W, quad x in K. $
It is the span of $C$ and $m$ freely specifiable vectors. Under the uniform prior these vectors are independent and uniform.

*Proof.* Every even row combination reduces to a relation. Dividing its sum by two gives the displayed class, and each relation supplies such a combination. Choose a basis for $K_0$ and extend to $K$. The extra basis elements have independent images under multiplication by $B$. Thus multiplication by $Y$ can send those images to arbitrary vectors, independently column by column. All fibers of this surjective linear map have equal size. Translation by the known offset contributions and projection modulo $W$ preserve uniformity. #end

#sub[Three forecasts]
Let $g_t=d-dim(W+F_t)$ and $c_t$ be the dimension of the image of $C$ modulo $W+F_t$. Write $mu(l,n)$ for the expected binary rank of $l$ independent uniform vectors of dimension $n$.
#note[
$ min Z=sum_t c_t, quad max Z=sum_t min(g_t,c_t+m), $
$ "mean"(Z)=sum_t (c_t+mu(m,g_t-c_t)). $
]
Set all free vectors to zero for the minimum. For the maximum work modulo $W$ and $C$, choosing the latest entering directions of the induced price flag first. These attain every threshold ceiling simultaneously. Projection of the independent vectors gives the mean by linearity of expectation. For positive arguments conditioning on whether the first vector vanishes gives
$ mu(l,n)=2^(-n)mu(l-1,n)+(1-2^(-n))(1+mu(l-1,n-1)). $
Either zero argument gives zero. The implementation uses exact fractions.

#pagebreak()
= 3   Searching and checking
Eliminate the augmented binary rows $(overline(A),B)$ while carrying a bit mask of row indices. A zero residual yields an independent relation in $K_0$. Sum the selected offsets, halve their even residues and retain independent directions modulo $W$. These witnesses generate exactly $C$. For each witness independently check
$ sum_(i in I) B_i =0 mod 2, quad sum_(i in I) A_i = 2v mod 4. $
The first identity cancels every shared source. The second determines the parity direction. A direction can be combined with already readable residue rows, as in the opening example. Witnesses certify consequences. Optimality also requires a search argument.

#sub[Proposition 2   ·   Safe elimination of search branches]
For a partial list $P$ of rank $r_P$ modulo two, let $W_P$ be its residue span. Every extension to $k$ rows has all three scores bounded by
$ sum_t min(k-r_P,d-dim(W_P+F_t)). $
Indeed the final relation dimension is at most $k-r_P$, and the available quotient dimension only shrinks. The image of the relation map at each threshold obeys both bounds. #end

The engine visits subsets in lexicographic order. It skips a subtree if this bound is no greater than the incumbent. The first optimizer therefore survives ties. It counts skipped leaves by binomial coefficients. Limits are 32 rows, 16 coordinates, 32 latent sources, 12 purchased rows and 4096 candidate subsets, with exact cardinality and unit acquisition prices. Coordinate prices value discoveries.

#sub[Separate full-search check]
For 200 seeded menus with ten uniform offset rows of length four and loads from 0 through 3, each of the three objectives selected the same first optimizer as exhaustive search. Of 72,000 candidate leaves across 600 searches, 43,334 were skipped. This counts leaves only. Computing bounds also costs time.

#pagebreak()
= 4   Why efficient selection is limited
#sub[Theorem 3   ·   Unbounded design]
For independent lifts and flat unit coordinate prices, selecting exactly $k$ rows to maximize either the ceiling or the mean is NP-hard, with dimension and menu size unrestricted.

*Proof.* Use a simple graph with one residue row per edge, supported on its two endpoints. Give each row its own independent correction. For a target clique size $s>=3$ take $k=binom(s,2)$. Trivial instances with too few edges or vertices can be answered directly. Pad with zero residue coordinates so $d>=k$.

For a selected edge set of binary rank $r$ the ceiling is $k-r$ and the mean is $mu(k-r,d-r)$. Both strictly decrease with $r$. For the mean couple a smaller matrix to the upper left corner of a matrix larger in both dimensions. Rank never drops, and increases with positive probability, for example on a zero corner with a new nonzero diagonal entry.

Each nontrivial connected component on $v$ vertices has rank $v-1$ by a spanning tree and the even parity constraint. If the component ranks are $r_j$, the number of edges satisfies
$ k <= sum_j binom(r_j+1,2) <= binom(r+1,2). $
The second inequality is strict with multiple nontrivial components. Thus rank at most $s-1$ is possible precisely for a complete graph on $s$ vertices among the selected edges. Finding the optimizer decides CLIQUE. #end

This reduction transfers a familiar graph rank constraint to the priced forecast. It says nothing about hardness at the fixed software limits. It does explain a limitation of independent scoring of candidates. A single dependency among many rows can matter even if every proper sublist is independent.

#pagebreak()
= 5   How many price experiments?
#sub[Theorem 4   ·   A restricted reconstruction model]
Let $E$ have positive dimension $d$ over a field of size $q$. A hidden chain consists of $h>=1$ nested subspaces. We are given the sum of their dimensions, the flat unit score. Each further experiment prices one chosen line at one and all complementary directions at two, returning the layered score of LXXX-B.

Exactly $N-1$ such experiments are necessary in the worst case and sufficient, where $N=(q^d-1)∕(q-1)$ counts lines. This permits adaptive choice of lines and exact answers.

*Proof.* Twice the flat score minus a line score counts the layers containing that line. Because the layers are nested these are the final layers of the chain. Query all but one line. In every layer take the span of the known lines present. Any layer of dimension at least two is recovered even if the omitted line is contained in it. Indeed a vector on the missing line can be written as the difference of two vectors off it within the layer.

The only lost dimensions therefore come from layers equal to the missing line. Their number is the difference between the flat score and the sum of reconstructed dimensions. Add this number to the count of reconstructed layers containing the missing line. Nesting determines all its memberships and completes the chain.

For necessity consider chains constant at one unknown line. The flat score is always $h$. Every line query merely tests equality with that line. Until all but one candidate have been excluded the negative transcript is ambiguous. #end

In dimension three over the binary field this takes six line queries. The script tests all 66 two-layer flags and all seven omissions. Arbitrary price flags are more powerful. The lower bound applies only to this line experiment. The operational planner uses coordinate prices and does not provide an oracle for hidden subspaces.

#pagebreak()
= 6   Matched selection experiments
For each of 300 seeds, generate ten rows on four coordinates priced 1, 3, 5, 9. Low bits are uniform on the seven nonzero vectors of the first three coordinates. Offset high bits are fair. Draw the same ordered slate of 24 distinct triples from 120 for each strategy. Choose once before revealing the missing bits. Break ties by slate order. Every policy has the same slate and buys three readings. Computation time is unrestricted and differs.

#table(columns:6,align:center,inset:4pt,
[Policy],[Independent],[Shared],[Exact],[Ignored],[Rotated],
[First random],[2.663],[2.530],[2.613],[2.530],[2.530],
[Visible rank],[0],[0],[0],[0],[0],
[Assume independent],[6.573],[6.690],[6.517],[6.690],[6.690],
[Maximize floor],[2.663],[7.237],[9.507],[2.530],[5.867],
[Maximize ceiling],[6.177],[6.917],[9.507],[6.357],[6.427],
[Maximize mean],[6.573],[8.270],[9.507],[6.690],[6.673],
[Hindsight],[9.433],[9.503],[9.507],[9.503],[9.503])
Entries are mean realized bonuses. Hindsight sees answers and is a reference only. An independent scorer enumerates all 64 coefficient combinations for each triple. Visible rank almost always favors independent rows in this design and is misaligned with bonus by construction.

Shared load masks are uniform on 1, 2 and 3. Exact means all corrections vanish. Ignored and rotated reuse the shared realizations with independent masks or cyclically misplaced masks given to the chooser. Rotation was added after seeing the first comparison. These panels are paired, not independent replications.

With correct shared masks, mean selection beats the independence rule on 85 seeds, ties on 200 and loses on 15. With rotated masks this becomes 50, 200 and 50. The gain depends on access to accurate structural information. No language model is evaluated.

#pagebreak()
= 7   Review and reuse
#sub[Prior work]
#link("https://arxiv.org/abs/1605.08131")[M. Zabka, _A Random Bockstein Operator_], treats uniform lifts of fixed reductions. The map in §2 is its two-digit relation construction with an affine restriction on the available corrections. The extra step is to split the relation space using the loading kernel and price its fixed and free parts separately.

#link("https://arxiv.org/abs/1209.6571")[A. Fink and L. Moci, _Matroids over a ring_], study module data on subsets. Compare #link("https://dmtcs.episciences.org/articles/2135")[G. Joret and A. Vetta, _Reducing the rank of a matroid_], for rank optimization. Our hardness proof uses the classical CLIQUE problem of R. Karp, _Reducibility Among Combinatorial Problems_ (1972).

#link("https://doi.org/10.1186/s13634-024-01127-1")[Y. H. Kim, _Greedy selection of sensors with measurements under correlated noise_], addresses a related selection problem with a different statistical objective. Our uncertain quantities are coefficient digits shared across probes. The scalar answers themselves are exact.

#link("https://www.nature.com/articles/s41586-023-06924-6")[B. Romera-Paredes et al., _Mathematical discoveries from program search with large language models_], provide a broader example of proposal and evaluation. Our engine has a finite candidate grammar and uses exact enumeration with pruning.

#sub[Evidence and open questions]
The review targets are the structured forecast, the query bound for the specified oracle and the practical value of certified cancellation. No priority claim is made. The test suite checks a further 16,384 latent assignments. Lean checks the cancellation identity and conditional pruning inequality. The probabilistic law, complexity reduction, reconstruction theorem and implementation are not end-to-end formalized.

Can one infer the loading relation reliably from calibration data? A useful follow-up would charge for that calibration and test new instruments with independently measured sharing patterns.
