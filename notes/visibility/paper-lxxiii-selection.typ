#set page(paper:"a4",margin:(x:22mm,y:21mm),header:context [#set text(size:9pt,fill:rgb("#08655e")); ARITHMETIC TENSOR GEOMETRY    /    LXXIII #h(1fr) REVIEW DRAFT    ·    #counter(page).display()])
#set text(font:"Georgia",size:11.6pt,fill:rgb("#142c39"))
#set par(leading:.62em,spacing:.78em)
#show heading: set text(fill:rgb("#08655e"))
#show link: set text(fill:rgb("#08655e"))
#let note(body)=block(width:100%,fill:rgb("#eaf3ef"),inset:11pt,body)
= The geometry of selection
#text(size:13pt)[How many rules turn local solutions into a coherent response?]

#note[*Abstract.* A sender sees a request and broadcasts a message selecting a fixed response function. Each request specifies several differences that the function must realize. We characterize the minimum number of messages by the restrictions of a graph cohomology class. Regrouping the same labelled edges can change this number from two to arbitrarily large even with equal request sizes. When responders have a nonlinear gate budget, we derive an exact rank formula for prescribed derivatives of a quadratic Boolean function. On the infinite cube, measurability changes a one-rule solution under choice into a problem requiring countably many rules.]

== 1. Three requests around a triangle
A receiver sees a vertex and returns a bit. A sender knows which edge is being tested. The receiver must give opposite answers at the endpoints, using the same message at both. For the three edges of a triangle, each request is possible and any two can share a rule. All three cannot, since summing their differences gives zero on the left and one on the right. Two rules suffice.
#align(center,table(columns:4,align:center,inset:7pt,stroke:.4pt+gray,
[Message],[Bits at A, B, C],[Requests served],[Request missed],
[0],[0, 1, 0],[AB, BC],[CA],
[1],[0, 0, 1],[BC, CA],[AB]))
That single bit selects a rule. The graph, rules and protocol are known in advance. Sending the rule itself is a different expense.

*Setup.* Fix a finite nonempty set of requests $W$ and a finite graph with vertex set $X$. Edge labels $b_e$ are binary. Parallel edges are allowed. A request $w$ specifies a bundle $E_w$ of edges. A rule $f:X arrow.r FF_2$ serves $w$ if, simultaneously,
$ f(x)+f(y)=b_e quad "for every" e=x y in E_w. $
The sender sees $w$ alone. Each endpoint receives the same index and sees its own vertex alone. We assume each request is solvable. Let $M$ be the smallest menu of rules serving all requests. Its deterministic fixed-length message cost is $ceil(log_2 M)$ bits. No probability distribution is assumed.

*Scope.* This is a problem of shared witnesses. In finite examples local witnesses can always be selected separately by finite search. No foundational axiom is needed to do that.

#pagebreak()
== 2. Restricted classes determine the price
For $S subset.eq W$ take the subgraph $G_S$ with all vertices and the union of the requested edges in $S$. In ordinary graph cohomology over two elements,
$ H^1(G_S) = FF_2^(E(G_S)) \/ im delta, quad (delta f)(x y)= f(x)+f(y). $
There are no two-cells. A class vanishes exactly when the edge sum on every cycle is zero. Necessity follows by telescoping. For sufficiency assign zero at each root of a spanning forest and propagate the labels. Each remaining edge is checked by its fundamental cycle.

Let $cal(H)$ be the hypergraph on requests whose edges are the inclusion-minimal $S$ on which the restriction of $[b]$ is nonzero. Proper coloring forbids a monochromatic hyperedge.
#note[*Theorem 1.* The minimum menu size is $M=chi(cal(H))$. Equivalently, the sender partitions requests into the fewest parts on whose edge unions the class vanishes.]

*Proof.* A message class has a common rule. Its edge labels are the coboundary of that rule. Conversely each color class contains no minimal obstruction, so the forest procedure constructs one rule for it. Finite descent justifies minimality. A fixed global change of labels $b mapsto b+delta g$ simply adds $g$ to every rule. $square$

*Realization.* Every finite hypergraph without empty or singleton edges can be encoded, up to redundant supersets. For each hyperedge take a separate cycle. List its request names twice in the same cyclic order and give each successive edge to its named request. Mark exactly one edge with one, all others with zero. Each request owns a matching, since consecutive names differ. A cycle is present exactly when all its names are present. A proper part is a forest. Thus the minimal bad sets are exactly the minimal hyperedges. A single cycle on $2t$ edges hides a first failure until all $t$ requests are combined.

*Fixed class, variable price.* For even $r>=4$ take $binom(r,2)$ disjoint squares, with one marked edge per square. On each square two owners receive opposite edges each. First use every pair of owners once, giving conflict graph $K_r$ and $M=r$. Now pair the owners in a perfect matching and repeat each pair $r-1$ times. The conflict graph is a matching and $M=2$. Both constructions have $r$ requests, each of size $2(r-1)$, on literally the same labelled graph. Even the full class together with these counts misses the grouping of tests. The restriction pattern retains it.

#pagebreak()
== 3. Paying for the response function
Now require each rule to have at most $k$ binary AND gates with affine wiring and fan-out free over $FF_2$. This caps the cost of each selected rule. We charge neither storage for the entire menu nor the sender's computation. Shifting zero labels by the differences of a single product can raise the cost from zero to one.

Let $V=FF_2^n$, let $q:V arrow.r FF_2$ be quadratic of degree at most two and put
$ D_u q(x)=q(x+u)+q(x), quad B(u,v)=D_u q(v)+D_u q(0). $
The polar form $B$ is alternating and bilinear. A request names directions. For each named $u$ it requires the equality $D_u f(x)=D_u q(x)$ for *every* $x$. These are edge tests on the cube labelled by $delta q$. The unrestricted obstruction vanishes everywhere. A rule meets a collection of requests exactly when $f+q$ is invariant by the span $U$ of all their directions, since translations compose.

Write $r$ for the rank of $u mapsto B(u,-)$ from $U$ into $V^*$, and $2h$ for the rank of its restriction to $U times U$.
#note[*Theorem 2.* The minimum number of AND gates in any Boolean rule serving this collection is
$ K(U)=r-h. $
A quadratic rule attains this minimum even if competitors may have arbitrary degree and depth.]

*Upper bound.* Split $U=E plus.o R$, where $R$ is the radical of the internal form and $E$ is nondegenerate of dimension $2h$. To construct $E$, repeatedly choose two vectors pairing to one and continue in their orthogonal complement. Consequently $V=E plus.o E^perp$. Inside $E^perp$ choose any complement $W'$ to $R$.

In these coordinates the terms of $q$ involving $E$ have quadratic part a sum of $h$ paired products in a symplectic basis. There are no cross terms from $E$ to its complement. The remaining mixed terms between $R$ and $W'$ form a bilinear matrix of rank $r-2h$. Factor it into $r-2h$ products of linear forms. There is no internal quadratic part on $R$. Keep the affine terms and discard terms depending only on $W'$. The discarded function is invariant under $U$. This uses $h+(r-2h)=r-h$ gates. All polynomials here represent Boolean functions with squares reduced to linear terms.

#pagebreak()
== 4. Why a higher-degree rule cannot do better
*Lower bound for Theorem 2.* Any $k$-gate rule is affine on some nonempty affine flat $a+L$ of codimension at most $k$. At a first AND with two nonconstant affine inputs, fix one operand, substitute and recurse. Constant operands can be eliminated freely. Write $T=U ∩ L$ and $c=dim U-dim T$.

For $t in T$, the difference of $f$ along $t$ is constant on this flat. It equals the difference of $q$, hence $B(T,L)=0$. In particular $T$ is internally isotropic. Its projection to the nondegenerate $2h$-dimensional space $U/R$ has dimension at most $h$, since the projection lies in its own orthogonal complement.

Let $P=B(T,-) subset.eq V^*$. Passing from $U$ to $T$ loses at most $c$ dimensions, so $dim P >= r-c$. Restrict the covectors of $P$ to $U$. Their image has dimension at most $h$ by isotropy. The kernel annihilates both $U$ and $L$, so its dimension is at most
$ "codim"(U+L)="codim"(L)-c <= k-c. $
Combining gives $r-c <= h+k-c$, as required. $square$

*Exact advice rule.* A message can serve a block of requests precisely when its union span satisfies $K(U)<=k$. Partition into the minimum number of such blocks, or color the hypergraph of minimal violations. If any singleton fails, no number of messages suffices. The sender cannot adapt the choice to $x$. This conclusion concerns the joint derivative task. Different observation maps can lead to different prices for the same $q$.

*Combining the tests without a given potential.* Let each request prescribe any list of identities $D_u f(x)=ell_u(x)+c_u$ on the entire space, with linear $ell_u$ and constant $c_u$. Use parallel edges for repeated prescriptions and loops for direction zero. On any proposed block first check its graph class. If it is nonzero the block is impossible. Otherwise take an arbitrary primitive $f$. Choose a basis of the direction span from the listed directions and extend it to coordinates of $V$.

For a direction basis vector $e_i$, the coefficient of its own coordinate in $ell_i$ is zero since repeating the flip cancels. For two basis directions the cross coefficients agree since the flips commute. Thus the prescribed rows extend to a symmetric zero-diagonal matrix by filling the free square with zeros. Take the quadratic with those upper triangular coefficients and linear terms $c_i$ along the basis directions. Its differences agree with the primitive on those directions, hence throughout their span by translation. This produces the required $q$ and proves that $r,h$ depend only on the prescribed rows. A block is affordable exactly when its class vanishes and $r-h<=k$.

*An exact exchange law.* Let $q=sum_i x_i y_i$ on $n$ pairs. Request any $s$ of the $x$-directions. A block with $d$ distinct directions has $r=d,h=0$. For $1<=s<=k<=n$, the menu size is exactly the covering number $C(n,k,s)$, the least number of $k$-sets covering every $s$-set. Indeed each rule covers directions in a set of size at most $k$, and conversely the sum of the corresponding products implements any such set. Hence $b$ bits require
$ 2^b binom(k,s) >= binom(n,s). $
For $s=1$ the exact condition is $2^b k>=n$ by grouping the directions. For larger $s$ counting can underestimate the number of blocks.

#pagebreak()
== 5. Geometry, regularity and infinite choice
*Overlapping products.* Consider the quadratic $q_G=sum_(i j in E(G)) x_i x_j$ of a simple graph on eight vertices. Its polar matrix is the binary adjacency matrix. Compare a perfect matching and the complete graph. Both polar matrices are nonsingular. The matching matrix squares to the identity. So does $I+J$ for the complete graph since the all-ones matrix $J$ has square zero in even size. The polar forms are equivalent by a linear change of basis.

A request names two coordinate directions. The external rank is two, but the internal rank is two for adjacent vertices and zero otherwise. Thus a single gate serves the pair exactly when it is an edge. For the matching some requests are impossible. For the complete graph all 28 are possible but each requires a separate one-gate rule, since any three directions already cost two. An affine change of input coordinates preserves the price if it transports the requests too.

*Infinite cube.* Let $X={0,1}^NN$ have fair product measure. Request $i$ asks that $f(x+e_i)=1+f(x)$ everywhere. Each finite group of requests admits a continuous parity rule. With choice, choose a representative of every finite-difference orbit and take parity of distance to that representative. This gives one unrestricted rule. This upper bound uses a selector. We do not claim full choice is necessary.

#note[*Proposition 3.* A menu of measurable rules for all these requests must be infinite. Countably many continuous rules suffice. The lower bound persists if each requested identity need hold only almost everywhere.]

*Proof.* Approximate the one-set of a measurable rule by a finite-coordinate cylinder set within measure $epsilon$. Flipping a sufficiently late coordinate preserves the cylinder and preserves measure. The chance the rule changes is at most $2 epsilon$ by the union bound. It tends to zero. A finite menu therefore misses every sufficiently late request. Conversely the coordinate rule $f_i(x)=x_i$ handles request $i$. $square$

*Coexistence of universes.* In a model where all sets of reals are measurable, the same argument applies to all rules via the usual binary coding. For example, assume determinacy with dependent choice. In an ambient choice universe the orbit method can still work. Under the hypotheses of the Berkeley manuscript discussed on page 6, the inner and outer universes share all reals. The finite tables agree while admissible infinite menus can differ. This concerns available functions, without any claim that information prices imply determinacy.

#pagebreak()
== 6. Evidence and prior work
*Signed graphs.* #link("https://doi.org/10.1016/0095-8956(87)90026-8")[T. Zaslavsky, Balanced decompositions of a signed graph] (1987) treats separate edges. Our requests bundle edges that must share a message. Compare #link("https://arxiv.org/abs/1111.3620")[S. Abramsky, S. Mansfield and R. S. Barbosa] on cohomology and contextuality. The graph obstruction here is complete because the tasks are additive differences. No completeness claim extends to arbitrary measurement scenarios.

*Circuit cost.* #link("https://doi.org/10.1016/0304-3975(92)90235-8")[R. Mirwald and C. P. Schnorr] give the classical quadratic rank law recovered at $U=V$. See also #link("https://arxiv.org/abs/1407.6169")[M. G. Find and J. Boyar] on multiplicative complexity and affine restrictions, and #link("https://arxiv.org/abs/math/9502238")[D. Gordon, G. Kuperberg and O. Patashnik] on covering designs. Paper XLV uses such designs for a different observation game. Paper LXXII considers weighted errors on independent products. Here prescribed differences may overlap and the unobserved part of a rule may be nonlinear.

*Choice.* #link("https://www.math.uni-hamburg.de/forschung/bereiche/dm/personen/geschke-stefan/pdf/papers/choice-and-the-hat-game6.pdf")[S. Geschke, R. Lubarsky and M. Rahn, Choice and the Hat Game] treat infinite parity and regularity. See J. Mycielski and S. Świerczkowski, On the Lebesgue measurability and the axiom of determinateness (1964). The #link("https://math.berkeley.edu/~goldberg/Papers/CanonicalModel.pdf")[Berkeley Inner Model Theory Group manuscript] assumes ZFC with a proper class of supercompact cardinals for the relevant results on the inner model N. We use its stated Proposition 2.4 and Corollary 2.11 only for the conditional comparison. No inner model result is required for Proposition 3.

*Evidence.* #link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/check_lxxiii.py")[The checker] tests all 2,048 hypergraphs of allowed types on four requests against all 16 subfamilies. It compares the rank formula with all alternating completions on five coordinates and independently enumerates affine and one-gate Boolean responses on four. Of 4,096 affine prescriptions on three bits along the first two axes and their sum, four cost zero, 28 cost one and 4,064 are inconsistent. #link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/SelectionCost.lean")[Lean] checks the abstract menu correspondence, finite search, switching, cycle telescoping, a transfer lemma, the final dimension inequality and the finite tail step. The general menu converse uses Classical.choice. The finite search proof does not. The graph realization, linear algebra, circuit reduction and measure argument remain manuscript proofs.

*Priority and attribution.* The bundled examples and partial-direction formula are candidates for further review. The search does not establish priority. Ben Krueger directed the inquiry and curates the collection. OpenAI Codex developed the proofs, computational checks and draft.
