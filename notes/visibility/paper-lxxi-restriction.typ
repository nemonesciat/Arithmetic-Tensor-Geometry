#set page(paper:"a4",margin:(x:22mm,y:22mm),header:context [#set text(size:9pt,fill:rgb("#08655e")); ARITHMETIC TENSOR GEOMETRY    /    LXXI #h(1fr) REVIEW DRAFT    ·    #counter(page).display()])
#set text(font:"Georgia",size:11.3pt,fill:rgb("#142c39"))
#set par(leading:.59em,spacing:.77em)
#show heading: set text(fill:rgb("#08655e"))
#show link: set text(fill:rgb("#08655e"))
#let note(body)=block(width:100%,fill:rgb("#eaf3ef"),inset:10pt,body)
= The price of one global permutation
#text(size:13pt)[Minimum determinant products for integral tensor restrictions]

#note[*Abstract.* In a fixed $2 times 3 times 3$ format we exhibit finite global minimum indices arbitrarily larger than the product of the local minima. All tensors have full multilinear rank. A determinant pencil forces the three factor maps to share a permutation. The excess is exactly the cost of choosing one permutation for every prime. We give an exact algorithm, a second example with no integral realization, and a partial Lean formalization.]

== 1. The smallest calculation in this note
Write $v_1=(1,0), v_2=(0,1), v_3=(1,1)$ and let $e_i$ be the standard basis in dimension three. For positive integer weights define
$ T(a)=sum_(i=1)^3 a_i v_i ⊗ e_i ⊗ e_i. $
An arrow from $T(a)$ to $T(b)$ consists of three square integral matrices $C,A,B$ with nonzero determinants such that $(C ⊗ A ⊗ B)T(a)=T(b)$. Its index is $abs(det C det A det B)$, the product of the three image indices. Minimize it to obtain $D$. At $p$ use matrices over $ZZ_p$ invertible over $QQ_p$, minimizing the valuation of the same determinant product to obtain $c_p$. Write $L=product_p p^(c_p)$. Empty minima are infinite. When $D$ is finite, $L$ divides every integral index by localization. Unimodular basis changes on either side preserve these minima.

Take $a=(2,3,1)$ and $b=(6,6,36)$. The source term sent to weight 36 determines the following table. The other two destinations are interchangeable.
#align(center,table(columns:5,align:center,inset:6pt,stroke:.4pt+gray,
  [Source weight],[Target/source ratios],[Largest scale],[Index],[Valuations at 2, 3],
  [2],[$18,2,6$],[2],[108],[$2,3$],
  [3],[$3,12,6$],[3],[72],[$3,2$],
  [1],[$3,2,36$],[1],[216],[$3,3$]))
The least global index is 72. At two we prefer the first row, at three the second. All other primes contribute zero valuation. Hence $L=2^2 dot 3^2=36$. The excess in logarithmic cost is $log 2$, or one bit in base two. This unit prices lattice indices. It need not equal the length of a message describing a transformation.

*Origin.* Qwen proposed measuring integral restrictions using the Smith factors of the leg maps after reading the ATG Master guide. Even the identity on a pure tensor permits arbitrary scaling on unused coordinates. Minimization removes that ambiguity. Ben Krueger directed the inquiry. OpenAI Codex developed the minimization, examples, proofs, software and draft. Independent review pending.

#pagebreak()
== 2. Why the table exhausts all transformations
*Lemma.* Work over $R=ZZ$ or $ZZ_p$, with fraction field $K$. For any arrow there are a permutation $sigma$ and a nonzero $k in R$ such that
$ k a_i ∣ b_(sigma(i)) quad (i=1,2,3). $
Conversely these divisibilities suffice. The determinant product equals $Q/k$ up to a unit, where $Q=(product_i b_i)/(product_i a_i)$.

*Proof.* Contract the first leg with a variable covector $x$. The resulting identity of matrices is
$ A "diag"(a_i x(C v_i)) B^⊤ = "diag"(b_j x(v_j)). $
Determinants give proportional products of three distinct linear forms over $K$. Unique factorization matches their factors, so $C v_i$ lies on the line of $v_(sigma(i))$. Every permutation of the three lines lifts to a unimodular matrix $U$. Swapping coordinates exchanges the first two. The map $(x,y) ↦ (x,x-y)$ exchanges the first and third and preserves the second line. Each sends the specified primitive vectors to signed primitive vectors. Then $U^(-1) C$ fixes both axes and their diagonal, hence is $k I$. Integrality of $U^(-1)$ puts $k$ in $R$.

Now take a nonzero $x$ killing exactly $v_(sigma(i))$. The right kernel on the left is the line of $B^(-⊤) e_i$ and on the right the line of $e_(sigma(i))$. The left kernels give the same statement for $A$. As this holds for every $i$, both matrices are permutation matrices times diagonal matrices with nonzero entries $alpha_i,beta_i in R$. Comparing each term gives
$ b_(sigma(i))=± k a_i alpha_i beta_i. $
Conversely take $C=k U$, put the signed quotients in the first diagonal and use ones in the second. Multiplying the three equations contributes $k^3$, while $det C$ contributes only $k^2$ up to sign. This proves the claim. #h(1fr) $square$

*Global rule.* For each permutation with integral ratios $r_i=b_(sigma(i))/a_i$, the largest positive scale is $g_sigma=gcd(r_1,r_2,r_3)$. Thus $D=Q/max_sigma g_sigma$ over feasible permutations. For each prime put
$ h_p=max_sigma min_i (nu_p(b_(sigma(i)))-nu_p(a_i)). $
Here all permutations compete, including those infeasible elsewhere. Negative $h_p$ means local impossibility. Otherwise $c_p=nu_p(Q)-h_p$. Outside the prime support of the six weights $h_p=c_p=0$.

#note[When $D$ is finite, $D/L=(product_p p^(h_p))/(max_sigma g_sigma)$. Equality of costs holds exactly when a single permutation attains all the local maxima. For such a permutation the prime powers multiply to a valid integral scale.]

#pagebreak()
== 3. An unbounded finite excess
*Theorem.* Let $1<u<v$ be coprime integers and $m=u v$. For the arrow
$ T(u,v,1) arrow.r T(m,m,m^2) $
the local product is $m^2$ and the global minimum is $u m^2$. Consequently the logarithmic excess is $log u$.

*Proof.* Here $Q=m^3$. Sending $u$ to the large target gives ratios $(m v,u,m)$ and gcd $u$. Sending $v$ there gives $(v,m u,m)$ and gcd $v$. Sending 1 there gives $(v,u,m^2)$ and gcd one. All permutations are globally feasible, so the primewise scales multiply to the least common multiple of these gcds, namely $m$. The best single scale is $v$. Divide $Q$ by each. Taking $v=u+1$ gives every integer ratio $u>=2$. #h(1fr) $square$

For comparison, change the target to $(m,1,1)$. Each prime dividing $m$ can match its unique nonunit source weight to $m$ with identical valuation. All local indices are one. Globally both $u$ and $v$ need the single destination $m$, so there is no integral arrow. This distinguishes a failure of existence from the finite excess above.

== 4. Context and verification
The matrix-pencil method is classical. #link("https://arxiv.org/abs/0911.1803")[Chitambar, Miller and Shi] use it to classify reversible transformations over the complex numbers. #link("https://arxiv.org/abs/1008.4781")[Wood] parametrizes ideal data associated to binary forms. #link("https://arxiv.org/abs/2611.23186")[Huffstutler] studies integral isomorphism in precisely this format. Isomorphism is the index-one case here. We found no matching formula for the minimum nonunit index in this search. Priority remains open. Our three lines split over the rationals. The obstruction already occurs among six choices and requires no cohomological identification.

The companion #link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/restriction_cost.py")[Python calculator] checks integral witnesses for all feasible branches of 15,625 small pairs and computes the local minima independently from valuations. The #link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/RestrictionCost.lean")[Lean file] proves the scale divisibility criterion and the global arithmetic minimum after reduction to three branches. It also proves that the gcd of all attainable indices in the coprime family is $m^2$. Indeed the two indices $u m^2$ and $v m^2$ are attainable and every index is divisible by $m^2$. The pencil lemma and the general local argument remain manuscript proofs.

*Next test.* For four or more lines a permutation may fail to preserve cross-ratios, and a projective lift may have nonunit determinant. Which gaps survive when only the identity permutation is available?
