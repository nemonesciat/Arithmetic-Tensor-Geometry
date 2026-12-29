#let ink=rgb("#122d3c")
#let teal=rgb("#00675f")
#let rust=rgb("#a24922")
#set page(width:210mm,height:248mm,margin:(x:22mm,y:19mm),header:context [#set text(size:9pt,fill:teal)
ARITHMETIC TENSOR GEOMETRY    /    XCII #h(1fr) REVIEW DRAFT    ·    #counter(page).display()
#line(length:100%,stroke:.55pt+teal)])
#set text(font:"Georgia",size:11.6pt,fill:ink)
#set par(leading:.59em,spacing:.76em)
#show heading: set text(fill:teal)
#show link: set text(fill:teal)
#let note(x)=block(width:100%,fill:rgb("#eaf3f1"),inset:10pt,radius:2pt,x)
#let sub(x)=block(above:10pt,below:5pt,text(size:12.6pt,weight:"bold",fill:teal,x))
#let end=box(text(fill:teal)[□])
#let tag(x)=text(fill:rust,weight:"bold",x)

#tag[Paper XCII / Reconstruction]
= How many signs does a product forget?
#text(size:13pt)[Global actions from local minors, with an application to filtered dimensions]

Ben Krueger · research question and direction \
OpenAI Codex · mathematical arguments, computation and manuscript

Consider a sequence of linear operations. At each step we can measure the volume of every coordinate projection of every coordinate box. Even knowing the exact answers in all dimensions leaves a question. How are the outgoing coordinates of one step oriented relative to the incoming coordinates of the next?

#note[*Main result.* For $d+1$ real square matrices of size $n ≥ 2$, fix every labelled absolute minor separately at each step. Up to independent sign changes at the two outer ends, at most $2^((n-1)d)$ product matrices remain possible. The bound is attained by integral unimodular steps. A single unsigned final column separates all these products.]

Thus for these observations the worst-case supplementary cost is exactly $(n-1)d$ bits in a fixed-length, noiseless protocol. The dimensions and chain length are known. We allow unlimited decoding and charge only the extra report. There is no assumption that an exact real number costs one bit.

#sub[The smallest ambiguity]
Let $M=mat(2,1;1,1)$ and $D="diag"(1,-1)$. The second block could be $M$ or $M D$. Its local volumes are identical either way. Yet
$ M M e_1 = vec(5,3), quad M D M e_1 = vec(3,1). $
At the intermediate coordinate one contribution changes sign. Even after forgetting the final signs we can see whether addition or cancellation occurred.

#pagebreak()
#tag[01 / One block]
= What absolute minors determine
*Lemma.* Two real square matrices with the same absolute minors for every pair of equal-sized row and column sets differ by row and column signs.

*Proof.* The entries give the same support and magnitudes. Make a bipartite graph with a vertex for each row and column. Label each nonzero edge by the ratio of corresponding entries, a sign. Row and column signs exist exactly when the product of labels on every cycle is positive. Indeed assign one vertex sign per component, propagate along a spanning tree and use the cycle test on each remaining edge.

A shortest negative simple cycle would have no chord, since a chord splits it into two shorter cycles whose products multiply to the old one. On its $k$ rows and $k$ columns there are exactly two perfect matchings. Write the signed determinant terms as $u,v$. The negative product would change their relative sign. This contradicts
$ (u+v)^2 - (u-v)^2 = 4u v ≠ 0. $
Conversely sign changes preserve every absolute minor. #end

#sub[Why the labels matter]
The proof needs the minors on specified coordinates. A list of singular values would allow arbitrary orthogonal factors. For sparse supports a long cycle can require a high-order minor. On the support of a single cycle, all smaller square submatrices have at most one perfect matching.

This lemma belongs to the theory of signed graphs and principal minors. For the symmetric block matrix with off-diagonal blocks $A,A^top$ and zero diagonal blocks, the principal minor on $I,J$ with $|I|=|J|=k$ equals $(-1)^k det(A_(I,J))^2$. Unbalanced principal minors vanish. This gives the precise connection with symmetric recovery.

#pagebreak()
#tag[02 / Interfaces]
= An exact worst-case budget
*Upper bound.* Choose a representative $A_j$ for each realizable local record. By the lemma every product, modulo exterior row and column signs, has the form
$ A_d D_d A_(d-1) dots D_1 A_0, $
where the diagonal signs at an interface combine two adjacent choices of frame. A common minus sign in any $D_j$ passes through all subsequent factors and disappears at the endpoint. Normalize its first entry to one. There are $n-1$ free signs per interface. Stabilizers and collisions can lower the count.

*Construction.* Take every $A_j=M$. For a scalar $x$ and $n-1$ tail coordinates $z_i$ define
$ t_i=x+z_i, quad M(x,z)=(x+sum_i t_i,t). $
These are two integral shears of determinant one. Put $D_j="diag"(1,s_(j,1),…,s_(j,n-1))$ with independent signs. The actual steps are $M$, then $M D_1$ through $M D_d$ in chronological order.

#note[*Decoder.* Start from the unsigned final first column $y$. Compute $x=y_0-sum_i y_i$ where the sum ranges over the tail. Read $s_i="sign"(y_i-x)$ and recover $z_i=|y_i-x|$. Replace $y$ by $(x,z)$ and repeat $d$ times.]

Indeed $M e_1=(n,1,…,1)$. Whenever $x>z_i>0$, each new tail $x+s_i z_i$ is positive and strictly below the new head. Hence the true column equals its absolute value at every stage. The inverse step above never encounters a zero sign argument. Different histories therefore give distinct absolute columns, which endpoint signs cannot identify. This proves sharpness. #end

#pagebreak()
#tag[03 / Precision]
= What survives reduction?
The examples are integral. At every prime all stepwise absolute minors in the $p$-adic norm agree across histories, even with the archimedean observations omitted. Conversely, for rational matrices all those finite-place data, including zeros, recover the real absolute minors by unique factorization. The same sharp bound follows.

All signs coincide modulo two. If each of the $n$ final coordinates is reported modulo $2^b$, injectivity requires $n b ≥ (n-1)d$ by counting. This is necessary and can be loose. In the opposite direction the head increases by a factor less than $2n-1$ per interface, so $2^b > n(2n-1)^d$ suffices by reading the entries exactly.

#sub[Four tests with 4,096 histories each]
#table(columns:6,align:center,stroke:.4pt+teal,inset:6pt,
[$n$],[$d$],[mod 2],[mod 3],[mod 11],[least $b$],
[2],[12],[1],[4],[120],[12],
[3],[6],[1],[26],[1024],[10],
[4],[4],[1],[67],[2298],[8],
[5],[3],[1],[176],[3000],[7])
Entries under each modulus count distinct final columns. The last column uses powers of two. For example, twelve bits of history fit into four signs at each of three interfaces in dimension five. Uniform dyadic readout costs $5 times 7=35$ bits there.

The companion script enumerates all histories in eight parameter pairs (16,722 total), compares all labelled local minor magnitudes, multiplies whole matrices and checks the inverse. These finite checks illustrate the theorem. They establish no uniform noise tolerance for normalized columns. Restricting to an even number of flips per interface still gives $2^((n-2)d)$ distinguishable products with positive unit determinant at every step.

#pagebreak()
#tag[04 / Arithmetic volume]
= Which budgets add?
On invertible real matrices, a continuous real functional additive under composition and taking $t I$ to $log t$ for positive $t$ must be $log |det A| / n$. Indeed it vanishes on the compact orthogonal group. On positive diagonals the logarithmic coordinates give a continuous additive function, hence a linear form. Permutations equalize the coefficients. Singular value decomposition finishes the proof. This normalization also adds under tensor products by pairwise multiplication of singular values.

#sub[Higher volumes]
For rational invertible $A$ write $C_k(A)$ for its matrix of signed minors of order $k$. Use the Euclidean operator norm at infinity and the maximum entry norm at each finite place, with $|p|_p=1/p$. Put
$ H_k(A)=sum_v log ‖C_k(A)‖_v. $
Rational scalar multiplication leaves this unchanged by the product formula. Clear denominators. For an integral representative with descending singular values $sigma_i$ and positive Smith factors $s_i$ in divisibility order,
$ H_k(A)=sum_(i=1)^k log (sigma_i / s_i). $
Orthogonal changes preserve the real norm of the exterior action. Integral unimodular operations preserve the ideal of minors by Cauchy–Binet in both directions, so their gcd is $s_1 dots s_k$. This proves the formula.

Successive increments decrease, and $H_0=H_n=0$, hence all heights are nonnegative. Each is subadditive under composition by the norm inequalities. For $2I_2$ and $"diag"(1,4)$ the determinants agree while $H_1$ is respectively zero and $log 4$. Each fixed nonzero rational minor balances across places. Taking a maximum separately at each place changes the accounting.

#pagebreak()
#tag[05 / Transport and wiring]
= Which observations compose?
The map $C_k$ respects products. For fixed $1 ≤ k < n$ its kernel on invertible real matrices consists of scalars $lambda I$ with $lambda^k=1$. Indeed fixing every simple wedge preserves every $k$-plane and therefore every line by intersection. A map preserving all lines is scalar by testing basis vectors and their pairwise sums. Apply this to the quotient of two actions with identical signed exterior data.

Entrywise absolute values destroy the sum over intermediate indices in Cauchy–Binet as a reconstruction rule. Even long-run rates can change. In dimension two the repeated blocks $M$ and $M D$ have characteristic polynomials $X^2-3X+1$ and $X^2-X-1$. Their spectral radii are $phi^2$ and $phi$ for the golden ratio $phi$, despite identical local shadows at every time. Both have zero logarithmic absolute determinant.

#sub[Continuous motion]
Along a smooth trajectory let $J'=B(t)J$, $J(0)=I$. Jacobi's identity gives
$ det J(t)=exp(integral_0^t "tr"(B(s)) dif s). $
The full derivative needs the ordered evolution. For upper and lower unit shears, reversing the order changes which diagonal entry is two. Each shear is an exponential of a square-zero generator. Even a full derivative along a trajectory does not specify the final point without position data, as translations show.

#sub[The tensor cut is part of the observation]
For $T_(i j k l)=delta_(i k) delta_(j l)$ with each index of size $n$, grouping $i j$ against $k l$ gives the identity of size $n^2$. Grouping $i k$ against $j l$ gives an outer product of rank one. Any attempt to assign a volume profile must specify which wires constitute the input.

#pagebreak()
#tag[06 / A second reconstruction problem]
= The scale of a filtration
Consider the jet filtrations in the linked #link("https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/Shtukas/Defs.lean")[gln definitions]. Write $A_0=V$ for the common space of forms, with descending $A_i$ eventually zero, and $c(A)=sum_(i≥1) dim A_i$. For a pair $A,B$ let $d_(i j)=dim(A_i ∩ B_j)$. The relative position lists $j-i$ with multiplicity
$ m_(i j)=d_(i j)-d_(i+1,j)-d_(i,j+1)+d_(i+1,j+1). $
This is a quotient dimension. Inside $A_i ∩ B_j$ divide out the sum of its two immediate successors. Their intersection is the diagonal successor. Summing over $j$ gives $dim A_i-dim A_(i+1)$ and similarly in the other direction. Thus the sum of the relative position is $c(B)-c(A)$.

*Proposition.* Under the cited ShtukaCondition, put $s=log mu$, $C(s)=c(T(exp s))$, $b_i=log a_i$ at each leg, and $q_i$ equal to the sum of its prescribed integer shifts. Then
$ C(s)=sum_(b_i<s) q_i, quad sum_i q_i=0, quad
integral_R C(s) dif s = -sum_i q_i b_i. $

*Proof.* Choose one permitted dilation by density, with $h=log t>0$ small enough for disjoint windows. By the modification rule,
$ C(s)-C(s-h)=sum_i q_i bold(1)_{b_i < s ≤ b_i+h}. $
Iterate toward the left where the function vanishes. Translates of each window tile the open ray past its leg exactly once. Vanishing on the right gives balance. Integrate to any cutoff beyond all legs and cancel the cutoff term by balance. #end

#pagebreak()
#tag[07 / Interpretation and scope]
= An integer jump and a real length
A single form active at level one on $(2,6]$ gives charges $+1,-1$ and integrated size $log 3$. Any positive length is possible by varying the endpoint ratio. A line changing to a different line in dimension two gives shifts $-1,+1$ and zero net charge. The scalar profile can therefore miss an entire change of subspace. The proposition recovers a dimension statistic. It requires no claim that every filtration admits a barcode.

There is a separate arithmetic identity $QQ ∩ product_p ZZ_p = ZZ$ inside the finite adeles, using diagonal rationals. A reduced denominator greater than one has a prime divisor and gives a negative valuation there. Conversely every integer passes every local test. This uses rationality as a global constraint. Coherent finite residues alone give the profinite completion. The filtration definitions already use integer indices and shifts. They do not derive the natural numbers or identify the legs with primes.

#sub[Evidence and priority]
The local sign lemma is classical in substance. Our candidate contribution is the sharp chain count together with its explicit all-dimensional integral realization and single-column decoder. Priority remains open. The filtered dimension formula is an elementary deduction from the cited definitions.

The Lean module #raw("ATG.LocalShadows") checks the integer recurrence, its inverse on reachable histories of fixed length, recovery from squares, a scalar interference identity and the binary report lower bound for injective codes. The count parameter there is the number of tail coordinates. The support graph proof, matrix identification, upper bound, heights and filtration proposition are manuscript arguments. No theorem from the external repository is assumed beyond the displayed hypotheses.

#note[*Open problem.* Determine the smallest uniform residue precision for these columns as depth grows. The counting and entry-size estimates leave a gap. A normalized noisy channel would require a separate separation estimate.]

#pagebreak()
#tag[08 / Sources and reproducibility]
= Reading the result in context
+ Urschel, Brunel, Moitra and Rigollet, #link("https://arxiv.org/abs/1703.00539")[Learning Determinantal Point Processes with Moments and Cycles]. Cycle tests and recovery of signs from principal minors. See also Brunel and Urschel, #link("https://arxiv.org/abs/2404.06302")[Recovering a Magnitude-Symmetric Matrix from its Principal Minors].
+ Nathanson, #link("https://arxiv.org/abs/1406.2054")[Free monoids and forests of rational numbers]. Related decoding of words by disjoint images in dimension two.
+ Beinert and Hasannasab, #link("https://arxiv.org/abs/2103.10086")[Phase Retrieval and System Identification in Dynamical Sampling via Prony’s Method]. A different observation model using samples over time.
+ Bar-Shalom, Dalin and Margaliot, #link("https://arxiv.org/abs/2204.00676")[Compound matrices in systems and control theory]. Exterior transport and variational equations.
+ Fulton, #link("https://arxiv.org/abs/math/9908012")[Eigenvalues, invariant factors, highest weights, and Schubert calculus]. Background on multiplicative inequalities.
+ Talamanca, #link("https://arxiv.org/abs/math/9912251")[A Gelfand-Beurling formula for heights on endomorphism rings]. Operator heights and iteration.
+ #link("https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/Shtukas/Defs.lean#L221-L230")[constantterm/gln, Shtukas/Defs.lean], revision 9924a353. The precise modification rule used on page 7.

#sub[Replication]
Run #raw("python -I check.py") from the #link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/tree/main/notes/local-shadows")[companion directory] and compare standard output with #raw("counts.csv"). Use #raw("lake env lean ATG/LocalShadows.lean") in the repository's prepared Lean environment. The recurrence stores the newest sign vector first.
