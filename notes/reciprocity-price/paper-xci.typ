#let ink=rgb("#122d3c")
#let teal=rgb("#00675f")
#let rust=rgb("#a24922")
#set page(width:210mm,height:248mm,margin:(x:22mm,y:19mm),header:context [#set text(size:9pt,fill:teal)
ARITHMETIC TENSOR GEOMETRY    /    XCI #h(1fr) REVIEW DRAFT    ·    #counter(page).display()
#line(length:100%,stroke:.55pt+teal)])
#set text(font:"Georgia",size:11.6pt,fill:ink)
#set par(leading:.59em,spacing:.76em)
#show heading: set text(fill:teal)
#show link: set text(fill:teal)
#let note(x)=block(width:100%,fill:rgb("#eaf3f1"),inset:10pt,radius:2pt,x)
#let sub(x)=block(above:10pt,below:5pt,text(size:12.6pt,weight:"bold",fill:teal,x))
#let end=box(text(fill:teal)[□])
#let tag(x)=text(fill:rust,weight:"bold",x)

#tag[Paper XCI  /  The price of reciprocity]
= What does reciprocity preserve?
#sub[Adaptive observation costs and a missing prime]

Ben Krueger · Question and research direction \
OpenAI Codex · Proof development, code, experiments and exposition

#note[Matching local factors preserve the price of every decision problem when the same places are available at the same prices. Even one missing prime can destroy this conclusion while leaving all pairwise costs and the full identification price unchanged.]

We work with finite families, exact observations, known answer tables and deterministic worst-case cost. A query at a finite place costs the natural logarithm of its residue field size. We charge no fee for translating labels, computing with an answer already obtained, or designing a strategy. This measures acquisition of information. Running time, proof length and the price of establishing reciprocity are separate quantities.

Our first result reduces universal cost comparison to simulation of individual probes. Our second realizes an unbounded separation with ordinary quadratic characters of the rationals. Both results are independent of the proposed higher-rank Langlands formalization in constantterm/gln. We examine that library separately as a source of proof-retrieval problems.

#sub[Why the distinction matters]
A correspondence may tell us what information two descriptions share without specifying which parts an observer may request. Fix the allowed observations before comparing representations. In particular, an identity valid outside a finite set does not pay for reconstructing an omitted observation.

#pagebreak()
= An exact comparison principle
Pull two descriptions back to the same nonempty finite set $X$ of candidates using a specified correspondence. A menu $A$ offers deterministic probes $q$ of finite image, with strictly positive prices $w_A(q)$. Let $C_A(f)$ denote the minimum worst-path sum for computing a function $f$ on $X$. Allow arbitrary finite output labels. A constant costs zero. Assume the menus separate $X$ and bounded prices admit only finitely many probes, so optima exist.

#sub[Theorem 1 · A sharp test for all tasks]
For $|X|>=2$ the least factor by which B can replace A is
$ sup_(f " nonconstant") C_B(f) / C_A(f)
= sup_(q in A) C_B(q) / w_A(q). $

*Proof.* If B obtains each A answer within $k$ times its posted price, graft that B decision tree at every occurrence of the A query. Each leaf prescribes the original continuation for the simulated answer. Every input follows the same outer path. Its cost increases by a factor at most $k$. Conversely the task of reporting $q$ itself costs at most its posted price in A. Applying the all-task bound to this task gives the reverse inequality. Constants contribute zero. #end

Thus mutual simulation at factor one is necessary and sufficient for equality of the whole cost profile. An attained simulation can use several cheaper observations in place of one. Matching probe names is unnecessary.

#sub[Relation to earlier work]
This is a direct decision-tree substitution argument. It belongs beside #link("https://doi.org/10.1214/aoms/1177729032")[Blackwell’s] comparison of experiments and #link("https://arxiv.org/abs/1302.4207")[Montanaro's composition theorem]. Here every subroutine interrogates the same hidden object. Paper LXV compared prices on fixed paths. Grafting allows the two sets of questions and even their branching structure to differ.

#pagebreak()
= Matching at good places
Fix a finite family of paired Galois and automorphic objects over a number field. At a good finite place $v$, request the characteristic polynomial of the Frobenius parameter on one side and the corresponding Satake polynomial on the other. Fix the coefficient identification, Frobenius convention and normalization in advance.

#sub[Corollary · Common measurements]
Assume that at each admitted place the two answers determine each other by a known decoding independent of the unknown candidate. Charge both sides $log N(v)$. Each probe is simulated by one probe. All task prices agree by Theorem 1. More directly every adaptive transcript can be relabeled, preserving its individual path price. The relabeling argument also preserves impossibility if the menus do not separate.

For a finite family a union of finitely many finite exceptional sets is finite. Restricting both menus to its complement gives a common experiment when the asserted local matches hold. This alone gives no price comparison for other menus. The same finite-union argument cannot simply be applied to an infinite family.

#note[For a quadratic character and an unramified prime, the splitting sign and degree-one Euler coefficient encode the same bit. An observer who sees only the dimension of the representation has a different experiment.]

#sub[Information absent from the hypothesis]
A conductor bound on a distinguishing place does not optimize the sum of logarithms over an adaptive tree. Compare #link("https://arxiv.org/abs/math/0306052")[Brumley's effective multiplicity one] and #link("https://arxiv.org/abs/1112.1175")[Martin and Pollack on least character nonresidues]. #link("https://arxiv.org/abs/1009.0785")[Buzzard and Gee] explain why the algebraicity and normalization conventions in the Galois–automorphic dictionary matter.

#pagebreak()
= A single missing prime
#sub[Theorem 2 · Pairwise and total identification do not suffice]
For each $n>=2$ there are $2^n$ quadratic characters (including the trivial character) with two observation menus differing only at one prime. Every pair has the same cheapest distinguishing price under both menus. The adaptive price of identifying the entire character is also unchanged. Yet the ratio of costs of a Boolean task tends to infinity.

*Construction.* Write $p_1,...,p_n,r$ for the first $n+1$ rational primes and $P=product_(i=1)^n p_i$. Take distinct prime discriminants $q_i>P$, each congruent to one modulo four. Choose them so the character of $q_i$ is negative at just $p_i$ and $r$ among primes below $P$.

This is possible. At 2 choose 5 or 1 modulo 8 for a negative or positive sign. At each odd prime below $P$ choose a nonzero nonsquare or square residue as required. The Chinese remainder theorem yields a reduced progression and Dirichlet's theorem supplies arbitrarily large primes in it. The next prime $r$ is below $P$ since a prime factor of $P-1$ exceeds $p_n$.

Label a character by the binary vector $x$ indicating which of these characters are multiplied. Admit every prime outside the common ramification set, then compare with the menu omitting $r$. In sign-bit notation the complete low-price table is
#table(columns:(1fr,1.8fr),[Probe],[Answer],
[$p_i$],[$x_i$],
[$r$],[Parity of all coordinates],
[Other primes below $P$],[Constant zero])
The coordinate responses ensure that the family has the stated size. In rank one these are simultaneously quadratic Galois signs and Dirichlet character values by quadratic reciprocity.

#pagebreak()
= Why the gap grows
*Pairwise.* Two different labels are distinguished at the first coordinate where they differ. The parity prime costs more than any coordinate. No other prime is cheaper and informative. Removing parity leaves every such minimum unchanged.

*Identification.* Reading all coordinates costs $log P$. An identifying binary tree with $2^n$ leaves must have a path of at least $n$ reads. Repeated queries may be pruned. The $n$ cheapest distinct allowed primes are precisely the coordinate primes, giving the matching lower bound even with parity available.

*One Boolean task.* With $r$ present, parity costs exactly $log r$. Any path cheaper than this has only coordinate observations and constants. It cannot contain every coordinate since $P>r$. Flipping an unread bit changes the answer without changing the transcript. Without $r$, this argument applies to every path cheaper than $log P$. Reading all coordinates attains the bound.

Consequently the ratio is $log P / log r$. Since $p_i>=i+1$, the numerator is at least $log((n+1)!)$. Bertrand's postulate gives $r<=2^(n+1)$, so the ratio is unbounded. #end

#note[This is a change of access, with the same characters on both sides. It supplies no example of unequal prices for identically normalized local factors at a common set of places.]

#sub[A small instance with all later primes allowed]
Use discriminants 34501, 34961 and 12697. Among primes below 30 their negative sets are respectively {2,7}, {3,7} and {5,7}. Identification costs $log 30$. Hiding 7 raises parity from $log 7$ to $log 30$. The companion script extended.py verifies the three prime searches.

The construction does not optimize discriminant height. Prescribing all signs below a primorial can require a very expensive family to construct. This is precisely where the separate accounting in Papers LXV–LXVI becomes relevant.
#pagebreak()
= Exact experiments
For each subset of {5,13,17} multiply its elements to obtain a fundamental discriminant, using 1 for the trivial character. Across primes up to 100 away from 5, 13 and 17 we compute both the quadratic splitting sign and the Euler coefficient by multiplying the corresponding prime-modulus characters. Use the modulo-eight rule at 2. All 176 entries agree.

For a current candidate set $S$ return product 1 if the target is constant there. Otherwise minimize over splitting probes $p$ the product of $p$ and the larger optimal child product. This is exact by conditioning on the first query. Integer products avoid roundoff in comparing log prices. We try every nonconstant Boolean task up to complementation.

#table(columns:(1fr,1fr,1.2fr,1fr),[First prime],[Identify],[Changed / 127],[Max ratio],
[2],[42],[0],[1.000],
[3],[231],[120],[5.044],
[11],[4,807],[126],[5.555],
[29],[33,263],[127],[6.489],
[43],[123,281],[127],[7.165])

Identify gives the product, so the cost is its logarithm. Ratios divide log costs and are rounded. For each successive deletion the worst ratio against the full menu equals the worst normalized single-probe replacement cost to numerical precision. Full identification also agrees with exhaustive search over separating triples. On a binary vector space a leaf identifying zero must contain a spanning set of linear tests.

A second script checks dimensions two through eight on the restricted coordinate-plus-parity menus. At dimension eight the full identification product is 9,699,690 with or without the extra prime. The parity product drops from that value to 23. The restricted table does not impose the extra sign conditions on all later primes. The separate three-coordinate example does.

#pagebreak()
= Reading the proposed formalization
#link("https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L174-L176")[Results.Main] supplies a proof term for the Galois-to-automorphic statement. It assembles components from Field.result, Place.result and Gs.automorphy. The reverse direction at lines 190–195 uses modelsAdic, isobaric reciprocity and local compatibility statements. These terms direct further investigation. Their names alone cannot settle the interpretation of the formal objects.

#link("https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L24287-L24288")[GeometricRepresentations] asserts a matching algebraic isobaric family with a uniqueness condition for geometric inputs. In #link("https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L23713-L23714")[Matching] the formal comparison is eventual on the cofinite filter. The local data hypothesis has a separate existence component in LLC (line 8289), included in Results.words. The existential condition alone does not identify the conventions with every classical formulation.

The #link("https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/AllFields/TensorMotives/Main.lean")[tensor motives assembly] builds rigid braided structure using duals and product data. The challenge also includes a #link("https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37222-L37223")[shtuka statement] involving a place system, scaling and a representation condition. Coexisting in the same library does not demonstrate that the reciprocity proof requires those statements or the methods of arithmetic tensor geometry. That would require tracking elaborated proof terms and inspecting the constructions.

#sub[Verification boundary]
In the #link("https://math.mit.edu/~drew/gln/")[Andrew Sutherland report] dated 29 December 2026, 06:34 UTC, four checks passed, two were running and two returned no verdict. The challenge file is a specification with placeholders. The separate solution is the object checked. We did not rebuild that library or certify the correspondence between every formal definition and the classical statement.

#pagebreak()
= A map through the source
For the pinned revision, follow the assembly in reverse, beginning with the desired statement. These are explicit references in source terms. This is a partial route and does not reconstruct every proof dependency.

#sub[1 · From a named theorem to a component]
The Galois-to-automorphic result in Results.Main projects a clause of #link("https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/NumberFields/HasseWeilTransport/Main.lean")[Field.result]. That file assembles Galois, factor and geometry components. Its inputs already contain modelsAdic, Growth.result and Growth.selbergClass. The reverse direction in Results.Main also references modelsAdic directly.

#sub[2 · The common interface]
#link("https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/NumberFields/ReciprocityModels/Main.lean")[ReciprocityModels.Main] packages models together with an adic assertion. Its #link("https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/NumberFields/ReciprocityModels/Hypotheses.lean")[input construction] draws on transfer, Artin statements, isobaric reciprocity and completed L-functions. #link("https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/NumberFields/ReciprocityModels/AdicReciprocity.lean")[AdicReciprocity] transports geometric and semisimplicity conditions, employs a matching equivalence and invokes compatibility and Frobenius semisimplicity. These are natural places to compare definitions.

#sub[3 · A concrete audit exercise]
Take a single unramified place. Write both local polynomials in the same variable. Track geometric versus arithmetic Frobenius, duals, residue norms, Tate twists and the chosen coefficient embedding. Test whether the conversion can be computed from the answer and public data alone. A conversion requiring the hidden character itself would not furnish a probe simulation.

#note[Several conclusions use a shared package. Demonstrating that one conclusion logically requires every component of the package would require a separate argument. An import list alone cannot establish that necessity.]

#pagebreak()
= A retrieval pilot on the source archive
At #link("https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/All.lean")[revision 9924a353] a textual import scan found 129,496 modules reachable from Results.All including the root, 344,039 internal edges and a longest chain of 288 edges. Results.Main reaches 128,001 modules. Challenge is outside this closure. Its SHA-256 matches the MIT report. The scan looks for simple import lines. It can miss syntax or count commented text. It does not elaborate Lean.

We group by the first two components of the module name and reserve one deterministic hash bucket out of five. Of the held-out modules, 2,905 have at least two internal imports. Mask one by a hash of the module name. Only 998 hidden names occur as imports in the 124,910 reference modules.

#table(columns:(2.4fr,1fr,1fr),[At most eight guesses],[Hits],[Recall],
[Global frequency],[7],[0.24%],
[Shared imports],[147],[5.06%],
[Same directory, alphabetical],[701],[24.13%],
[Four siblings first, then shared],[499],[17.18%])

Shared counts how often a candidate occurs with visible imports, omitting reference lists longer than 100 from pair counting. Fill remaining slots by popularity. The directory baseline sees the public file catalogue, including unseen names, while the frequency policies draw from reference imports only. Of the targets, 1,263 lie in the same folder. These policies have equal answer slots but different information. Neither semantic generalization nor premise necessity follows from these scores.

#note[The strongest measured shortcut was directory organization. Any future model should beat metadata baselines and survive a test with opaque names and genuinely unseen mathematical families.]

#pagebreak()
= From files to mathematical exercises
A narrow pattern for single-line theorem headers ending in a tactic block opening flagged 289,829 lines in 79,715 reachable modules. These are leads for inspection. The pattern omits many multiline statements and can include incidental text. We assign no exercise count to them.

#link("https://arxiv.org/abs/2612.32252")[Wei, Zou, Kong and Huang] report Riemann-8K with 8,058 demonstrations, 4,782 exercises and 4,139 intermediate theorems. Their pipeline adds generated solutions checked by Lean. #link("https://arxiv.org/abs/2306.15626")[Yang et al., LeanDojo] emphasize premise retrieval and generalization to new premises. An import-completion score measures neither success at proving nor gains from fine-tuning.

#sub[Proposed next experiment]
Extract elaborated types, universe levels, section assumptions and proof-term references in isolation. Select lemmas crossing the matching and transport interfaces. For each goal hide the original proof and all results that use it. Deduplicate equivalent statements before splitting. Require an independent Lean check in the original environment. Track proof success, new premises used, timeouts and attempted elaborations at fixed budgets. Compare a name-only index, statement retrieval and retrieval with dependency structure. Reserve separate tasks that expose missing normalization assumptions.

#sub[Scope and provenance]
#link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/tree/main/notes/reciprocity-price")[Reproduction package] includes the source indexer and numerical checks. Our Lean module proves adaptive compilation and its converse for Boolean probes with natural budgets, plus a forced-query bound. The real-price argument, Dirichlet construction and asymptotics are paper proofs. No formal verification or training on third-party solutions was performed. The proposed contribution is the missing-prime realization with simultaneous controls. Priority remains open.
