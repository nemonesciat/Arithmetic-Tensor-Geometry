#let ink=rgb("#122d3c")
#let teal=rgb("#00675f")
#let rust=rgb("#a24922")
#set page(width:210mm,height:248mm,margin:(x:22mm,y:19mm),header:context [#set text(size:9pt,fill:teal)
ARITHMETIC TENSOR GEOMETRY    /    LXXXI-B #h(1fr) REVIEW DRAFT    ·    #counter(page).display()
#line(length:100%,stroke:.55pt+teal)])
#set text(font:"Georgia",size:11.6pt,fill:ink)
#set par(leading:.59em,spacing:.76em)
#show heading: set text(fill:teal)
#show link: set text(fill:teal)
#let note(x)=block(width:100%,fill:rgb("#eaf3f1"),inset:10pt,radius:2pt,x)
#let sub(x)=block(above:10pt,below:5pt,text(size:12.6pt,weight:"bold",fill:teal,x))
#let end=box(text(fill:teal)[□])
#let tag(x)=text(fill:rust,weight:"bold",x)


= Forecasting discoveries from partial observations
#tag[Paper LXXXI-B   /   Which measurements should we combine?]

Ben Krueger · question and research direction \
OpenAI Codex · mathematical development, proofs, code and exposition

#sub[A choice before seeing the measurements]
Three instruments read linear combinations of $x,y,z$ modulo four. Their coefficients are known only modulo two. The price of reading the three coordinates separately is 1, 3 and 7. Choose two instruments. Would you choose two whose reductions both read $x$, two that both read $y$, or one of each?

For learning distinct coordinates immediately, choose one of each. For extracting an unexpected direction by subtraction, the ranking reverses. Under uniform independent missing coefficient digits the expected additional values are
#table(columns:4,align:center,inset:5pt,
[Pair],[Guaranteed],[Mean],[Best case],
[$x,x$],[0],[$17/4$],[7],
[$y,y$],[0],[$15/4$],[7],
[$x,y$],[0],[0],[0])
For the first pair the difference divided at the coefficient level by two gives a uniform vector modulo the known $x$ direction. Its four possibilities cost 0, 3, 7 and 7. A reading of $2z$ reveals parity only.

#note[We predict the value of directions newly exposed in deeper arithmetic layers. With a fixed prefix of the coefficient matrix we give all possible future flags, the sharp maximum and a conditional expectation. None of these computations uses the observed scalar answers.]

A discovery here is a gain in measurable linear information relative to a declared baseline. The same calculation cannot assign scientific importance to an arbitrary consequence. The price convention comes from LXXX-B. Its two-notebook inclusion-exclusion excess is a different statistic.

#pagebreak()
= 1   A measured quantity
Let $R=ℤ ∕ p^h ℤ$ for a prime $p$, $M=R^d$ and $E=M ∕ p M$. An $n$ by $d$ matrix $A$ lists the exact linear readings on a hidden column. Use its row module $U$ and write
$ L_i = { overline(v) : v in M, p^i v in U }, quad 0 <= i < h. $
These nested residue spaces record which directions can be read at each precision. They are computed by taking elements of $U$ divisible by $p^i$ and reading digit $i$. This operation is on rows. It never divides an unknown scalar answer by a nonunit.

Let $F_0=0 subset.eq dots subset.eq F_b=E$ be spans of all residue probes affordable at integer thresholds, with linear combinations free. Define
$ v(W)=sum_(t=0)^(b-1) (dim(W+F_t)-dim F_t), quad G(U)=sum_i v(L_i). $
A line contributes its first affordable threshold. More generally extending a space by a vector earns its first threshold modulo that space. These marginal values and zero normalization uniquely specify $v$ by adding a basis. Summing identically calibrated scores over layers is a further assumption.

#sub[Prefix and baseline]
Suppose coefficients are known modulo $p^a$, with $1 <= a <= h$. The first $a$ layers are determined since the digit test at $i$ uses only rows modulo $p^(i+1)$. Put $W=L_(a-1)$, $r=dim W$, $D=d-r$, $K=n-r$, $H=h-a$. Define
$ B=sum_(i=a)^(h-1) (v(L_i)-v(W)), quad g_t=d-dim(W+F_t). $
Thus $B$ compares the actual future with simply repeating the last known space. For total value add the known prefix and $H v(W)$. For linear knowledge already priced and held, include its fixed rows in the module. The random model later requires its own hypotheses.

#pagebreak()
= 2   Exactly which futures fit?
#sub[Theorem 1   ·   Completion of a fixed matrix prefix]
All possible sequences $L_a, dots, L_(h-1)$ are precisely the nested extensions of $W$ with final dimension at most $r+min(K,D)$. If $H=0$ the extension is empty.

*Proof.* Over $ℤ ∕ p^a ℤ$ take Smith form, lifting both invertible changes of bases to $R$. Their determinants remain units. Carry the observation flag in the ambient basis change. In these coordinates the prefix has $r$ nonzero pivots $p^(s_j)$ with $0 <= s_j < a$, because precisely those contribute to the last visible layer. Its last space is the first $r$ coordinate directions.

An arbitrary lift has these diagonal entries perturbed by multiples of $p^a$, and all remaining entries divisible by $p^a$. Clear pivot rows and columns successively. Normalize the diagonal unit and subtract multiples divisible by $p^(a-s_j)$. Corrections within the remaining block are divisible by $p^(2a-s_j)$, so this continues. Ambient changes during clearing are identity modulo $p$ and hence fix every residue layer. The remaining block is
$ p^a T, quad T in (ℤ ∕ p^H ℤ)^(K times D). $
In particular its final residue contribution has dimension at most $K$ by Smith form. Every $T$ occurs by choosing the original lift block diagonal.

Conversely take the desired flag modulo $W$ and a basis adapted to it. For every new direction entering at layer $a+j$, put its lifted vector multiplied by $p^j$ in a fresh row of $T$. Pad with zeros. Extend these independent residue vectors to a basis and lift, so independence rules out any earlier appearance. Undo the initial basis changes. This realizes the exact prescribed prefix and flag. #end

The row count matters. Two instruments with equal reductions can carry independent later digits. Copying a single complete instrument twice cannot.

#pagebreak()
= 3   The best possible combination
#note[*Theorem 2.* Conditional on the prefix and allowing every lift,
$ min B=0, quad max B=H sum_(t=0)^(b-1) min(K,g_t). $
A single completion maximizes every threshold and future layer simultaneously.]

*Proof.* At threshold $t$, quotient by $W+F_t$. The extra rank is at most the available dimension $g_t$ and at most $K$ by Theorem 1. In $E ∕ W$ choose a basis in order of entry into the flag $(F_t+W)∕W$. Take the last $min(K,D)$ directions at the first unknown layer. Precisely $min(K,g_t)$ survive at threshold $t$. Theorem 1 realizes this constant extension and also the extension with no new directions. #end

#sub[The cost of another independent opportunity]
With $W$ fixed, increasing the row allowance from $K$ to $K+1$ raises the ceiling by $H$ times the number of thresholds with $g_t>K$. This is the next most expensive quotient direction, counted once per remaining layer. Adding rows with new visible directions changes $W$, so this marginal formula then needs recomputation.

#sub[No guarantee of discovery from redundancy]
For $h=2$ the rows $e_1,e_1$ and $e_1,e_1+p e_2$ have identical reductions. Their extra values are zero and the quotient price of $e_2$. Even the separate flags of the individual rows agree. Any predictor using only the prefix must give the same output in both cases. For absolute error its worst case is at least half the range by the triangle inequality. The midpoint attains that minimax error.

In particular the maximum ranks designs by opportunity. It supplies no positive lower guarantee without assumptions on the missing digits. The next section makes one such assumption explicit.

#pagebreak()
= 4   Forecast under uniform lifts
Condition on the entire prefix. Choose each missing coefficient independently and uniformly among its possible lifts. In the proof of Theorem 1, the initial invertible maps biject the lift sets. Conditional on the other blocks, clearing pivots translates the bottom block by a fixed correction, leaving $T$ uniform.

#sub[Proposition 3   ·   A rank process]
Start with $u=0$. At each of $H$ steps draw the rank $j$ of a uniform $(K-u)$ by $(D-u)$ matrix over $𝔽_p$ and replace $u$ by $u+j$. After step $s$, $u$ has the law of $dim(L_(a+s-1)∕W)$, jointly over the steps.

*Proof.* Expose $T$ modulo $p$. Reduce the visible rank-$j$ block to pivots. The same elimination as before leaves a uniform smaller matrix after removing one power of $p$. Iteration proves the assertion. Right changes of basis of $T$ preserve its law, hence conditional on dimension the added space is uniform on the corresponding Grassmannian. #end

Write $Q(m,j)$ for the Gaussian binomial at $p$, counting $j$-spaces in dimension $m$. The probability of rank $j$ for $l$ by $m$ is
$ Q(m,j) product_(i=0)^(j-1) (p^l-p^i) ∕ p^(l m), $
by choosing the row space and a spanning list. Given dimension $u$, the probability that projection to dimension $g=g_t$ has rank $z$ is
$ (Q(g,z) Q(D-g,u-z) p^(z(D-g-u+z))) / Q(D,u). $
Choose the image, its kernel inside the fixed projection kernel, then a graph map to the remaining kernel quotient. Sum only feasible dimensions. Multiply by $z$ and sum over ranks, thresholds and steps using the state probabilities to obtain the expectation of $B$. Independence between thresholds is unnecessary.

#pagebreak()
= 5   Which coalition?
Given a finite menu and budget, enumerate feasible subsets. For each use its actual matrix prefix to compute $K$, $H$ and the sequence $g_t$. Maximize the ceiling for design freedom, or maximize the expectation for uniform lifts. Expected total value includes the baseline from §1. For known full coefficients compute the actual layers directly relative to the chosen earlier cutoff. Exhaustive selection may require exponentially many subsets.

#sub[Higher-order discovery]
For any $m >= 2$ use $m$ coordinates modulo $p^2$ and the rows
$ e_1, dots, e_(m-1), quad e_1+ dots +e_(m-1)+p e_m. $
Every proper sublist is independent after reduction and therefore has zero extra value at cutoff one. All rows together expose $p e_m$, worth the quotient price of $e_m$. Replacing the last term $p e_m$ by zero removes the gain. Even with that replacement every proper sublist has exactly the same layer spaces as before. Thus complete knowledge of proper-sublist flags need not determine the full gain. Exact lifted coefficients would distinguish the designs.

For $m>=3$ all pairwise bonuses vanish. The last marginal gain increases, violating diminishing returns. The same construction has just one residue dependence, so arbitrarily high interaction order can live in a single remaining row of the reduced block.

#sub[What survives changes of description?]
The full flag of layers is recoverable if one can vary the price flag and read the total $G$. First take flat price one. For each line $l$ repeat with $F_1=l$ and $F_2=E$. Twice the flat score minus this new score counts layers containing $l$. Nesting recovers their indices, and lines determine spaces. Conversely the layers determine all such scores. This is a complete invariant for this family of measurements. Distinct lifts of a primitive row may have identical layers and different exact answers.

#pagebreak()
= 6   Finite checks and boundaries
The script enumerates all coefficient lifts independently of the rank-process calculation. It forms each row span by addition and reads its digits. The last columns give the exact mean and maximum of $B$. Every minimum was zero. For three coordinates prices are $(1,3,7)$, for two $(1,4)$. Write $e,f$ for the first two coordinate vectors.

#table(columns:6,align:center,inset:4pt,
[Modulus],[$a$],[Rows],[Lifts],[Mean],[Max],
[4],[1],[$e,e$],[64],[17/4],[7],
[4],[1],[$f,f$],[64],[15/4],[7],
[4],[1],[$e,f$],[64],[0],[0],
[4],[1],[$e,f,e+f$],[512],[7/2],[7],
[4],[1],[$e,e,e$],[512],[111/16],[10],
[4],[1],[$e,e,f$],[512],[7/2],[7],
[8],[1],[$e,e$],[4096],[153/16],[14],
[9],[1],[$e,e$],[81],[8/3],[4],
[8],[1],[$e,e,e$],[4096],[27/4],[8],
[8],[2],[$e,2f,e+2f$],[512],[7/2],[7],
[16],[2],[$2e,2e$],[256],[5],[8])

All eleven exact comparisons passed on 10,769 lifts. These are designed finite examples. The uniform law is an assumption about unknown coefficients, never a consequence of ignorance.

#sub[Scope]
Over a finite chain ring with a uniformizer and finite residue field the same proof works using uniformizer powers, the nilpotency index and residue field size. Smith elimination works because an entry of least valuation divides all other entries, and all reduction fibers have equal size. Over general rings with incomparable ideals this reasoning need not apply. At successive digit revelations the conditional forecast of a fixed final score obeys iterated expectation. A moving baseline changes the score being forecast.

#pagebreak()
= 7   Precedents and review questions
#sub[Known mechanisms]
#link("https://arxiv.org/abs/1209.6571")[A. Fink and L. Moci, _Matroids over a ring_], associate modules to subsets of a list. Our data retain an ambient priced flag. Abstract quotient type alone loses which directions are expensive.

#link("https://arxiv.org/abs/2307.09156")[M. Dalal, S. Dutt and R. Sehmi, _Reversible cyclic codes over finite chain rings_], use torsion codes. The layers are standard. We impose no cyclic or reversibility condition.

#link("https://arxiv.org/abs/1605.08131")[M. Zabka, _A Random Bockstein Operator_], gives the uniform first obstruction map for a fixed reduction. For one additional digit the map sends a residue row relation to the divided combination modulo the existing span. Changing its lift alters the result only by that span. Its image gives the added space.

#link("https://arxiv.org/abs/1506.00160")[Y. Wang and R. P. Stanley, _The Smith Normal Form Distribution of a Random Integer Matrix_], study random Smith data, including local prime powers. The rank and subspace counts here are elementary finite enumeration.

#sub[What remains for review]
The proposed contribution is the joint fixed-prefix formulation, simultaneous price optimum and forecast in an external flag. Test it against existing lifting and coding results. No priority claim is made. The measurement separation in §5 concerns this specified model. Extension to nonlinear theories or models of intelligence remains open.

#sub[Verification boundary]
The companion Lean module checks the numerical envelope and its saturation given the layer inequalities, and a general indistinguishability argument. Smith reduction, probabilistic reasoning and reconstruction remain written proofs. The accompanying review note treats the separate sharp weighting result of LXXIX-B and the pooling inequality of LXXX-B.
