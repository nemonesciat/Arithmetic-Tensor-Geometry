#let ink=rgb("#122d3c")
#let teal=rgb("#00675f")
#let rust=rgb("#a24922")
#set page(width:210mm,height:248mm,margin:(x:22mm,y:19mm),header:context [#set text(size:9pt,fill:teal)
ARITHMETIC TENSOR GEOMETRY    /    LXXX-B #h(1fr) REVIEW DRAFT    ·    #counter(page).display()
#line(length:100%,stroke:.55pt+teal)])
#set text(font:"Georgia",size:11.6pt,fill:ink)
#set par(leading:.59em,spacing:.76em)
#show heading: set text(fill:teal)
#show link: set text(fill:teal)
#let note(x)=block(width:100%,fill:rgb("#eaf3f1"),inset:10pt,radius:2pt,x)
#let sub(x)=block(above:10pt,below:5pt,text(size:12.6pt,weight:"bold",fill:teal,x))
#let end=box(text(fill:teal)[□])
#let tag(x)=text(fill:rust,weight:"bold",x)


= The value of pooling linear knowledge
#tag[Paper LXXX-B   /   Finite observations over prime powers]

Ben Krueger · research direction and curation \
OpenAI Codex · mathematical development, proofs and exposition

#sub[One subtraction, two prices]
Suppose a cheap instrument reads $x$ and an expensive one reads $y$, both modulo four. Two notebooks record $x$ and $x+2y$ respectively. Neither alone restricts $y$. Subtract their entries and you know whether $y$ is even. You still have to pay for the expensive instrument to recover $y$ exactly. How should a measure of knowledge register that gain?

#note[*Main result.* Exact completion cost determines and is determined by a flag of affordable directions. Counting savings across all arithmetic layers gives a strict potential $G$. For two compatible notebooks $U,V$, write
$ Delta = G(U+V)+G(U ∩ V)-G(U)-G(V). $
Over $ℤ ∕ p^h ℤ$ the sharp range bounds are
$ -h S <= Delta <= (h-1) S, $
where $S$ adds the price gaps between opposite ends of a cheapest basis. Each bound has an explicit attaining pair for every menu.]

Positive excess is impossible over a field. With two or more layers, it occurs for every nonconstant basis price list. In contrast, exact completion savings alone never have positive excess. The distinction comes from which question we ask about the same data.

#sub[What must a change of representation preserve?]
The binary relation containing both letters has no missing face. Duplicate the sensor and the resulting diagonal has two minimal missing pairs, so the score of LXXIX-B changes from zero to two. Either representation recovers the other. We therefore specify what observations mean, which transformations cost nothing, and which purchases remain available.

#pagebreak()
= 1   A forecast before asking
Fix a prime $p$, integers $h,d >= 1$, $R=ℤ ∕ p^h ℤ$, row module $M=R^d$, and $E=M ∕ p M$. A bar means reduction into $E$. A hidden column $x$ gives the exact scalar $q x$ for each row $q$. Known consistent answers extend linearly to a submodule $U$. All computation and linear combinations of answers are free. A finite menu of rows generating $M$ charges positive integer prices per reading. The target is exact recovery for every column.

Let $F_t$ be the span in $E$ of menu rows priced at most $t$. These nested spaces form the price flag. List the jump times with dimension multiplicities as $c_1 <= dots <= c_d = b$. Thus $F_0=0$ and $F_b=E$.

#sub[Theorem 1   ·   Exact remaining expenditure]
Every successful strategy spends at least
$ C(U)= sum_(t=0)^(b-1) (d-dim (overline(U)+F_t)) $
on every compatible input. A fixed list of readings achieves equality.

*Proof.* At a successful leaf the purchased rows together with $U$ must span after reduction. Otherwise take a nonzero orthogonal column modulo $p$, lift to $y$, and replace $x$ by $x+p^(h-1)y$. All answers on that path agree despite a different state. Conversely if the generated module $N$ spans after reduction, then $M=N+p M=N+p^2 M=dots=N$. Thus one can compute every coordinate.

At least $d-dim (overline(U)+F_t)$ purchased rows must cost more than $t$. Summing counts each price once per unit. Scan rows in ascending price order, retaining each independent reduction modulo the span already held. At every threshold the span reached is exactly $overline(U)+F_t$, so the selected list meets every bound. #end

In particular $C(0)=sum_j c_j$. This is weighted basis selection in a quotient, with the leaf argument ruling out adaptive savings.

#pagebreak()
= 2   The invariant and the tariff
#sub[Corollary 2   ·   Completeness of the flag]
The drop on adjoining a row $v$ equals
$ C(U)-C(U+R v) = min { t >= 0 : overline(v) in overline(U)+F_t }. $
Indeed the summand drops by one until first membership and by zero thereafter. At $U=0$ this reconstructs each $F_t$ by collecting all reductions with drop at most $t$. Hence two menus on the same module have identical cost functions exactly when their flags agree.

The price paid for a menu row exceeds or equals the drop. Calling the difference slack, every transcript satisfies
$ "paid" = C(U_"start")-C(U_"end") + sum "slack". $
Two notebooks with the same span agree in cost even with different generators, orders or repeated entries. A row basis change carrying the flag along, with the inverse change on columns, also preserves the forecast. Repricing a single indispensable direction changes it.

#sub[What strict improvement can mean]
For $h>1$, learning $p e_1 x$ from scratch leaves $C$ unchanged. To count partial knowledge put
$ L_i(U)=overline((U:p^i)), quad (U:p^i)={v in M : p^i v in U}, quad 0 <= i < h. $
The map $overline(v) mapsto p^i v$ modulo $U ∩ p^(i+1)M$ identifies this layer with
$ (U ∩ p^i M) ∕ (U ∩ p^(i+1) M). $
Changing lifts adds an element of the denominator, and the kernel is zero since $p^i v in p^(i+1)M$ forces $v in p M$. Surjectivity follows from the numerator. Thus
$ ell(U) = sum_i dim L_i(U) = log_p abs(U). $
This is the unique isomorphism invariant on finite $R$-modules additive on short exact sequences and normalized to one on the residue field. Filter by powers of $p$ and refine each vector space into lines.

#pagebreak()
= 3   Pricing partial information
Let $pi_t:E -> E ∕ F_t$ denote quotient. Define
$ G(U)=sum_(i=0)^(h-1) sum_(t=0)^(b-1) dim pi_t L_i(U)
= sum_i (C(0)-C((U:p^i))). $
The second formula follows by subtracting the forecasts. It prices each layer as a separate hypothetical notebook. No division of an answer by a nonunit is assumed.

#note[Every proper enlargement increases $G$. Indeed all projected dimensions are monotone and the terms at $t=0$ sum to $ell$. Also $G(M)=h sum_j c_j$. Flat price $c$ gives exactly $c ell(U)$.]

For a primitive row $v$ all layers of $R v$ equal its residue line. Thus $G(R v)$ is $h$ times its first affordable threshold. Invertible row transformations act transitively on primitive rows by basis completion. Consequently $G$ is invariant under every basis change with prices held fixed exactly for flat basis prices. Transporting the flag always preserves it.

#sub[A calibration convention]
If one requires a sum of identical layer scores, zero on the zero space, and requires a line extension of a layer $W$ by $w$ to earn the first $t$ with $w in W+F_t$, then $G$ is forced. Grow a basis one line at a time and apply Corollary 2. These are additional conventions. Exact completion alone gives only the first layer.

#sub[An arithmetic limit on inconsistent evidence]
Any infeasible collection of exact rows has an infeasible subcollection of at most $d+1$. Its row span $N$ needs at most $d$ generators by Smith form over $R$ (or lift its preimage to a sublattice of $ZZ^d$). Choose original rows forming a basis of $N ∕ p N$ and iterate $N=N' + p N$ to see that they generate. If consistent, their answers force every other reading, one of which must fail. The equations $x_j=0$ and $sum_j x_j=1$ attain the bound.

#pagebreak()
= 4   Two defects of compatibility
Take notebooks from the same state, put $I=U ∩ V$ and $P=U+V$. At each $(i,t)$ apply $pi_t L_i$ to $I,U,V,P$ to obtain $J,A,B,D$ respectively. There is a complex in degrees zero through two
$ J arrow.r.long^(z mapsto (z,z)) A ⊕ B arrow.r.long^((a,b) mapsto a-b) D. $
Its initial map is injective. The remaining groups are
$ H^1=(A ∩ B) ∕ J, quad H^2=D ∕ (A+B). $
The first measures apparent agreement that lacks a common row at this resolution. The second records directions which arise only after pooling before projection.

#sub[Proposition 3   ·   Signed accounting]
By rank-nullity the contribution to $Delta$ is
$ delta_(i,t)=dim D+dim J-dim A-dim B = dim H^2-dim H^1. $
Sum over all layers and thresholds. At $t=0$ the contributions sum to zero because $abs(P) abs(I)=abs(U) abs(V)$, by taking the kernel of addition. Zero excess can therefore hide nonzero groups.

#sub[The two notebooks revisited]
For prices $(1,4)$ and $R=ℤ ∕ 4 ℤ$ use $U=R e_1$, $V=R(e_1+2e_2)$. Then $I=2R e_1$ and $P=R e_1+2R e_2$.
#table(columns:5,align:center,inset:5pt,
[Notebook],[$L_0$],[$L_1$],[$C$],[$G$],
[$U$ or $V$],[$⟨ e_1 ⟩$],[$⟨ e_1 ⟩$],[4],[2],
[$I$],[0],[$⟨ e_1 ⟩$],[5],[1],
[$P$],[$⟨ e_1 ⟩$],[$E$],[4],[6])
At threshold zero, layer zero has one apparent agreement and layer one has one new direction. Only the latter survives thresholds one through three. Hence $Delta=6+1-2-2=3$.

#pagebreak()
= 5   The sharp pooling bound
Write $f_t=dim F_t$, $m=floor(d / 2)$ and
$ S=sum_(j=1)^m (c_(d+1-j)-c_j)=sum_(t=0)^(b-1) min(f_t,d-f_t). $
The equality counts pairs straddling each threshold when the cheapest direction is matched to the most expensive, and so on.

#sub[Theorem 4   ·   For every price flag]
$ -h S <= Delta <= (h-1) S. $
Both bounds are attained. We first prove the inequalities.

*Proof.* Fix $t$ and abbreviate $f=f_t$, $z=sum_i delta_(i,t)$. The inclusions $J subset.eq A,B subset.eq D$ imply
$ -(d-f) <= delta_(i,t) <= d-f $
by subtracting two dimension increments in a space of dimension $d-f$. At layer zero reduction and projection commute with sums. Thus $D=A+B$, so the upper bound there improves to zero. Consequently
$ -h(d-f) <= z <= (h-1)(d-f). $

There is a second description. Put $k_i(X)=dim (L_i(X) ∩ F_t)$. Subtracting the kernels of projection and using the threshold-zero cancellation gives
$ z=sum_i (k_i(U)+k_i(V)-k_i(P)-k_i(I)). $
Each bracket lies between $-f$ and $f$ by the same inclusions. At the last layer, multiplication by $p^(h-1)$ kills all lift ambiguity. Hence
$ L_(h-1)(I)=L_(h-1)(U) ∩ L_(h-1)(V). $
Intersecting with $F_t$ preserves this equality. The space counted by $k_(h-1)(P)$ contains the sum of the corresponding spaces for $U,V$, so the last bracket is nonpositive. Thus $-h f <= z <= (h-1) f$. Take the tighter bound on each side and sum over thresholds. #end

#pagebreak()
= 6   Attainment and persistence
Lift a basis adapted to the flag to an $R$-basis using invertibility modulo $p$. Pair opposite basis vectors as above, writing $e,y$ for one pair priced $alpha <= beta$. Within a pair the value of a line over the residue field is its first threshold of membership. Coordinate blocks add because every flag space splits across them.

#sub[Upper endpoint]
Take $U=R e$, $V=R(e+p y)$. Both have value $h alpha$. Their sum is $R e+R p y$ and their intersection $R p^(h-1)e$, since $p r=0$ exactly for $r in p^(h-1)R$. Thus
$ Delta=h alpha+(h-1)beta+alpha-2h alpha=(h-1)(beta-alpha). $
#sub[Lower endpoint]
Take $U=R y$, $V=R(y+e)$. Both have value $h beta$, their intersection is zero and their sum is the full block. Hence $Delta=-h(beta-alpha)$. Take direct sums of the chosen pairs and leave an unpaired middle coordinate unused. This proves attainment, also for ties and $h=1$. #end

For $h=1$ the value is submodular. For $h>1$ and $S>0$ it is neither submodular nor supermodular. Using only completion savings always gives submodularity by the layer-zero argument at every threshold.

#sub[Can we tell whether a defect is permanent?]
Growing both notebooks by inclusion induces maps of complexes and hence maps on the two groups. In the modulo-four example keep the new direction at layer one and threshold one. Repeat existing readings indefinitely, or add $e_2$ to $U$ after any chosen delay. In the latter case $U=M$, so both groups vanish. No finite unchanged prefix decides survival without a deadline. For computably generated updates the survival of this marked class forever is co-c.e.-complete. Death is detectable by finite linear algebra, and scheduling the addition exactly on machine halt reduces nonhalting to survival.

#pagebreak()
= 7   Checks and precedents
The accompanying Python script generates submodules by adjoining cyclic submodules until closure. It enumerates all ordered pairs, computes the layers from the defining membership test and checks the extrema. Separately, it minimizes over subsets of coordinate queries and pair sums priced at the larger coordinate price, testing completion by cardinalities.

#table(columns:5,align:center,inset:4pt,
[$p^h$],[Prices],[Modules],[Pairs],[Min, max],
[2],[1, 4],[5],[25],[−3, 0],
[4],[1, 4],[15],[225],[−6, 3],
[8],[1, 4],[37],[1,369],[−9, 6],
[9],[1, 4],[23],[529],[−6, 3],
[4],[1, 2, 4],[129],[16,641],[−6, 3],
[2],[1, 2, 4, 6],[67],[4,489],[−7, 0],
[4],[2, 2, 2],[129],[16,641],[0, 0],
[4],[1, 1, 4],[129],[16,641],[−6, 3])
Lean checks integer Euler bookkeeping, the conditional two-sided sum bound and endpoint algebra. The module arguments and realization proofs remain manuscript proofs.

#sub[Relation to existing work]
The forecast uses #link("https://stacks.math.columbia.edu/tag/00DV")[Nakayama’s lemma] in a nilpotent case and J. Edmonds, #link("https://doi.org/10.1007/BF01584082")[Matroids and the greedy algorithm] (1971). For torsion codes see M. Dalal, S. Dutt and R. Sehmi, #link("https://arxiv.org/abs/2307.09156")[Reversible cyclic codes over finite chain rings]. No cyclicity is used here.

Compare #link("https://stacks.math.columbia.edu/tag/0123")[filtered objects] and T. Maszczyk, #link("https://arxiv.org/abs/0811.3997")[Distributive lattices and cohomology]. Our complex records failures after two operations on subspaces. The specific question for review is the sharp asymmetric range for this priced sum of torsion layers. Priority is open. No extension to noisy, nonlinear or unrestricted mathematical knowledge is claimed.
