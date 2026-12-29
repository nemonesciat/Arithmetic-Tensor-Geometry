#set page(width:210mm,height:270mm,margin:(x:23mm,y:23mm),header:context [#set text(size:9pt,fill:rgb("#00675f"))
ARITHMETIC TENSOR GEOMETRY   /   LXXIX #h(1fr) REVIEW DRAFT   ·   #counter(page).display()
#line(length:100%,stroke:.5pt+rgb("#00675f"))])
#set text(font:"Georgia",size:11.4pt,fill:rgb("#142d40"))
#set par(leading:.58em,spacing:.72em)
#show heading: set text(fill:rgb("#00675f"))
#show link: set text(fill:rgb("#00675f"))
#let note(x)=block(width:100%,fill:rgb("#e7f4f1"),inset:10pt,radius:2pt,x)
#let sub(x)=block(above:10pt,below:4pt,text(size:12pt,weight:"bold",fill:rgb("#00675f"),x))
= Heavy paths and pure strategies
#text(size:13pt)[A transcript concentration criterion for determinacy]
#v(3pt)
#text(size:9.5pt)[Ben Krueger · direction and curation #h(1fr) OpenAI Codex · proofs, checks and text]

#note[*Abstract.* For a fixed behavioral policy in an alternating game, we identify the largest transcript mass a pure strategy can protect against every response. It equals the worst finite-horizon peak probability. If this exceeds the worst probability of losing, a pure winning strategy exists. Applying the criterion to all universally measurable payoffs recovers determinacy under universal measurability. The resulting additional hypothesis has substantial strategic content. We also show why checking regularity under countably many fixed laws does not isolate that content.]

#sub[1   The question in a single game]
Work in ZF with dependent choice (DC). Players I and II alternately choose natural numbers, with perfect information. A set $A subset.eq NN^NN$ specifies the plays won by I. A pure strategy chooses one move at every history belonging to its player. AD says that for every $A$ one player has a pure winning strategy.

Fix a side P and a behavioral policy $sigma$ assigning a probability distribution on the naturals at each P history. For a finite history $h$, let $w(h)$ be the product of the probabilities of P's moves along it. Opposing moves contribute factor one. Against a pure opponent $tau$, the induced probability $mu_tau$ of a cylinder $[h]$ is $w(h)$ if $h$ follows $tau$, zero otherwise. These countable transition laws give ordinary Borel probabilities. No distribution over opponents is assumed.

Let $L$ be P's losing set. Write $mu_tau^*$ for outer probability. Define
$ C = inf_(tau,n) max_(|h|=n) mu_tau([h]), quad
 E = sup_tau mu_tau^*(L). $
The maximum exists because the level is a countable probability distribution. $C$ measures concentration of complete finite transcripts, including all past moves. The two extrema may involve different opponents.

#note[*Theorem 1.* If $C > E$, P has a pure winning strategy. In particular, if every opponent at every horizon leaves a transcript of probability at least $1/4$ and loss never exceeds $1/8$, then P can win with certainty.]

The move from a different likely history for each test to a single strategy for every test is the main point. No assumption of independence between histories is needed.

#sub[The motivating distinction]
A measure assigns a size to a set of complete records. A strategy must choose an action using only the record so far. A set of measure zero for a reference law can contain every record an adaptive opponent steers us toward. Section 6 makes this precise.

#pagebreak()
= A finite test for failure
#sub[2   The safety recursion]
Fix $0 < q <= 1$. Keep a history if $w(h) >= q$. These histories form a tree. At a P node only finitely many children survive since their weights sum to the parent's weight. An opponent node may have infinitely many children. Requiring finite branching on both sides would exclude the games of interest.

Call a node viable for zero steps if kept. For $n+1$ steps require that it be kept and that some child be viable for $n$ at a P turn, or every child at an opposing turn. Viability decreases with the horizon.

*Finite alternative.* If the root fails at horizon $n$, a pure opponent forces every play outside the tree by then. Indeed, at an opponent node take the least failing child. At a P node every child fails at the shorter horizon. Continuing with the remaining horizon gives a single response rule. Extend it arbitrarily off the relevant histories. Then the peak probability at level $n$ is strictly below $q$, since a maximum exists.

*Passage to infinity.* If $q <= C$, the finite alternative forces root viability for every horizon. At a P node viable forever, the nested finite sets of surviving moves have a common member. Choose the least one. At an opponent node every reply preserves viability forever. This defines a pure strategy $s$ keeping all prefixes above or at the threshold, even when P moves second.

#sub[3   An exact identity]
For pure strategies $s,tau$ let $z(s,tau)$ be their unique play. Then
$ max_s inf_tau mu_tau({z(s,tau)}) =
  inf_tau max_z mu_tau({z}) = C. $
For the last maximum use zero if there are no positive atoms. Any singleton is contained in each of its prefix cylinders. Hence the middle quantity is at most $C$. The left side is at most the middle one. When $C>0$ apply the safety recursion at $q=C$. Continuity from above gives singleton mass at least $C$ for the selected path against each opponent. For $C=0$ every pure strategy attains zero worst-case mass. This proves the identity, including attainment on the left.

#note[*Proof of Theorem 1.* If any opponent defeated the extracted strategy, the losing set would contain a singleton of mass at least $C$, contradicting $E<C$. This uses only monotonicity of outer probability. No regularity of the losing set enters the extraction.]

#sub[A computational interpretation]
For a truncated tree label each leaf by its weight. Propagate maxima on P turns and infima on opposing turns. The root value is the best protected weight at that horizon, by threshold viability. On taking negative logarithms, a P move contributes the surprisal of its conditional probability. Along a play these costs add. P minimizes worst total surprisal. Zero probabilities have infinite cost.

Conversely, if P has no pure win, every policy with $E<q<=1$ admits a finite horizon and an opponent driving every cylinder below $q$. This conclusion concerns a specified policy. It gives no computable upper bound on the horizon.

#pagebreak()
= The additional principle
#sub[4   Information and error]
Use base-two logarithms. The worst finite transcript min-entropy is
$ B = sup_(tau,n) (-log_2 max_(|h|=n) mu_tau([h])) = -log_2 C. $
Thus $E < 2^(-B)$ suffices. A uniform Shannon entropy bound $H$ also suffices with $E < 2^(-H)$, since each nonzero point's surprisal is at least the minimum surprisal. These are bounds on total transcript uncertainty against each pure response. A rate bound would miss fair choices at square-numbered turns, with deterministic moves elsewhere. After $m$ own turns the entropy is $floor(sqrt(m))$ bits. The rate tends to zero while $C=0$.

Local greed can fail. Suppose P first chooses left with probability $3/5$ and right with $2/5$. After either opposing move, left splits in proportions $3/5,2/5$, and right continues deterministically. All subsequent P moves are fixed. The largest left atom is $9/25$, smaller than the right atom $10/25$. Following the locally most likely move need not protect the largest path mass. On the grid of fifths for the initial split and four conditional binary splits, local greed is strictly worse in 160 of 7,776 policies.

#sub[5   An equivalence with explicit scope]
Let UM say every subset of Baire space belongs to every completed Borel probability law. Define R on *universally measurable payoffs only*. For each such game require that some side has a full-support behavioral policy with worst loss at most $1/4$ and every finite transcript distribution against a pure opponent has a point of mass at least $3/4$. Full support means positive probability for every move at every own history.

#note[*Theorem 2 (ZF + DC).* AD is equivalent to UM together with R. More precisely, R alone is equivalent to pure determinacy of the universally measurable payoffs.]

*Proof.* Apply Theorem 1 for the reverse direction. Given a pure win, at own turn $j=1,2,...$ deviate from it with probability $2^(-j-3)$, distributing that mass positively over all other moves. The chance of any deviation is at most $1/8$ by summation. Following the pure rule up to any horizon has probability at least $7/8$. This proves R on the indicated class. Under AD all sets of reals are Lebesgue measurable by Mycielski and Świerczkowski. Sampling an arbitrary Borel probability on Baire space by a Borel function of a uniform real transfers this to UM. For example, subdivide intervals recursively by cylinder masses and discard the countably many endpoints. For completion, a measurable inverse image contains compact subsets of arbitrarily close mass on which the sampler is continuous by Lusin's theorem. Their compact images give inner approximation, also for the complement. DC suffices for these countable choices. □

R is a quantitative reformulation of a restricted determinacy principle. This argument does not show that R and UM are independent, or derive R from an ordinary entropy inequality.

#pagebreak()
= Which observations matter?
#sub[6   Countably many priors can miss an entire game]
*Proposition 3.* Fix any sequence of Borel probability laws on the play space. If all games whose payoffs are measurable in each of those completions are determined, then AD holds.

*Proof.* Insert one compulsory pair of moves after each original pair. At the $k$th inserted pair, starting at one, prescribe a digit for I having marginal probability at most $2^(-k)$ at that coordinate under each of the first $k$ laws. Such a digit exists since only finitely many can exceed the bound for any one law. Use the least eligible digit. Prescribe zero for II. The closed set $F$ of plays respecting all prescriptions is null for every listed law, by bounding its mass using arbitrarily late single coordinates.

On the first violation the violator loses. On $F$ delete the compulsory moves and use the original payoff. The new I payoff is a Borel first-violation event union a subset of $F$, hence measurable in all listed completions. A winning strategy restricts to the original game by simulating legal padding. It cannot be the first violator on a reachable legal history. Conversely any original win extends by compliance. This proves the claim. □

A single reference measure, even supplemented by countably many others, therefore leaves a coding route for arbitrary games. The same argument fails for universal measurability. A law can concentrate on $F$ and reproduce the original observations. If R were stated for just one fixed completed law, it would already imply full AD via padding.

#sub[7   Context and limits]
Solovay's model from an inaccessible cardinal has DC and Lebesgue measurability for every set of reals, hence UM by the preceding transfer, yet AD fails. The model refutes R. Our criterion uses alternating visible actions. It makes no claim about the equivalence of ordinary Blackwell determinacy and AD. Ikegami and Woodin's equivalence concerns games with real moves and their Blackwell counterparts. Turing determinacy in $L(RR)$ is another distinct result.

#text(size:9.6pt)[
#link("https://doi.org/10.4064/fm-54-1-67-71")[J. Mycielski and S. Świerczkowski (1964)], _On the Lebesgue measurability and the axiom of determinateness_. \
#link("https://people.math.ethz.ch/~fdalio/ZKmodel.pdf")[R. Solovay (1970)], _A model of set-theory in which every set of reals is Lebesgue measurable_, pp. 1–2. \
#link("https://nzjmath.org/index.php/NZJMATH/article/download/140/81/609")[W. H. Woodin], _Turing determinacy and Suslin sets_, Theorem 1.1. \
#link("https://arxiv.org/abs/2510.11034")[D. Ikegami and W. H. Woodin], _The axiom of real determinacy and the axiom of real Blackwell determinacy_. \
#link("https://arxiv.org/abs/0807.1338")[R. König, R. Renner and C. Schaffner], _The operational meaning of min- and max-entropy_. \
#link("https://www.sciencedirect.com/science/article/pii/S089982569990725X")[A. Neyman and D. Okada], _Repeated games with bounded entropy_.]

#text(size:9.5pt)[Review draft. Lean checks the finite safety recursion and extraction on a supplied arena. The probability, padding and foundational arguments are written proofs. No priority claim.]
