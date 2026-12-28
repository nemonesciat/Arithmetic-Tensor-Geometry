#set page(paper:"a4",margin:(x:22mm,y:21mm),header:context [#set text(size:9pt,fill:rgb("#08655e")); ARITHMETIC TENSOR GEOMETRY    /    LXXIV #h(1fr) REVIEW DRAFT    ·    #counter(page).display()])
#set text(font:"Georgia",size:11.6pt,fill:rgb("#142c39"))
#set par(leading:.62em,spacing:.78em)
#show heading: set text(fill:rgb("#08655e"))
#show link: set text(fill:rgb("#08655e"))
#let note(body)=block(width:100%,fill:rgb("#eaf3ef"),inset:11pt,body)
= The cost of accessible existence
#text(size:13pt)[Translation tests, parity choice and the distance to an admissible error]

#note[*Abstract.* A single bit-valued rule on countably many fair bits must change by prescribed amounts under specified finite flips. For consistent data, either a finite parity suffices or exact unrestricted solvability is equivalent over ZF to existence of an infinite parity function. For approximate local tests we identify the optimum expected coordinate cost of randomized adaptive algorithms with a distribution over finite parities. For one odd charge on a graph this gives a capped nearest-vertex problem. On a cubical lattice the cost grows like the inverse error tolerance to the power $1/d$. Allowing tests on growing boundaries instead makes every measurable rule have supremum error one.]

== 1. Moving a single error
Put independent bits on the edges of the doubly infinite line. At each vertex, flip its two incident bits. The answer must change at the origin and stay fixed everywhere else. The rule sees the configuration alone. The examiner compares the rule before and after the flip.

Read the edges from the origin to a vertex $v$ and return their parity. The two flips cancel at intermediate vertices. Only the test at $v$ fails, including when $v$ is the origin and the path is empty. Choose $v$ uniformly among the 16 nearest vertices, breaking the final tie arbitrarily. Each test now fails with probability at most $1/16$. The mean length is
$ (0+2(1+2+3+4+5+6+7)+8)/16=4. $
Can looking at some bits before deciding which others to read improve this? We prove four is optimal. Yet summing the tests from $-m$ to $m$ leaves just two distant flips and still requires a change. The failure probability of any measurable strategy for these combined tests tends to one.

#v(10pt)
#align(center,block(width:93%,height:68pt,[
#place(top+left,dy:25pt,line(length:100%,stroke:1pt+gray))
#place(top+left,dx:25%,dy:25pt,line(length:50%,stroke:3pt+rgb("#08655e")))
#for j in range(9) {
  let endpoint = j == 2 or j == 6
  place(top+left,dx:j*12.5% - 4pt,dy:21pt,circle(radius:4pt,fill:if j==6 {rgb("#c44520")} else if j==2 {rgb("#08655e")} else {white},stroke:1pt+rgb("#142c39")))
  place(top+left,dx:j*12.5% - 14pt,dy:34pt,box(width:28pt,align(center,text(size:9pt,str(j - 2)))))
}
#place(top+left,dx:25% - 20pt,box(width:40pt,align(center,text(size:10pt)[source])))
#place(top+left,dx:75% - 30pt,box(width:60pt,align(center,text(size:10pt)[failed test])))
]))
#text(size:10pt)[The highlighted four reads move the failure from 0 to 4. Interior tests flip two selected edges each. A random endpoint spreads the failure across tests.]
#v(10pt)

*Conventions.* Sections 2 and 5 distinguish set-theoretic existence from regularity. The probability arguments use ordinary countably additive product probability in standard classical mathematics. No probability of error is assigned to a nonmeasurable response. All bit sums use the field of two elements.

#pagebreak()
== 2. Exact existence and its logical strength
Write $X={0,1}^NN$, and let $D$ be its subgroup of finite flips. Prescribe $f(x+a)+f(x)=b_a$ for every $x$ and each listed $a in D$. Every finite relation among the $a$ must give the same relation among their labels. Assume this holds. Equivalently every finite subsystem is solvable, by finite linear algebra. The labels extend uniquely to a linear $lambda$ on their span $H$. Any exact solution automatically serves $H$ by telescoping.

*Theorem 1 (ZF, given numbered coordinates).* Exactly one of these cases holds.
+ Some finite set $S$ represents $lambda$ on $H$ by the dot product $S dot a$ (identify a set and its indicator). Its parity is an exact continuous solution.
+ Existence of any exact solution is equivalent to existence of a function $P:X arrow.r {0,1}$ changing under every single flip. Every measurable response has supremum error one on the span tests.

*Proof.* If $lambda$ kills the kernel of projection to the first $m$ coordinates of $H$, it factors through that finite projection. Extend there by finite linear algebra. Otherwise for every $m$ a flip beyond the prefix has label one. Choose successive such flips $a_i$ in disjoint increasing blocks by taking the least binary code beyond the preceding block. Put
$ J(z)=sum_i z_i a_i . $
Each coordinate involves at most one summand. Now $P=f compose J$ changes under every single flip. Conversely extend $lambda$ to $D$ by adjoining the numbered unit vectors successively, assigning zero on each new independent vector. Write $c_i$ for the extended values. Then $f(x)=P((c_i x_i)_i)$ works by finitely many flips.

For measurable $f$ under fair product measure, approximate its one-set in measure within $eta$ by a cylinder. Beyond the cylinder, a flip changes $f$ with probability at most $2 eta$ by translation invariance. Apply this to $a_i$ and let $eta$ decrease to zero. For jointly measurable random rules the same limit follows by bounded convergence. $square$

A transversal for finite-change orbits supplies $P$ by counting changes from the representative modulo two. The theorem identifies precisely the parity principle used. It gives no deduction of full choice. In settings with universal measurability and the usual product measure facts, the second case has no solution. The restriction to span tests in the error claim is essential.

#pagebreak()
== 3. The cost of approximate tests
Fix positive read prices $w_i$. Use one randomized decision procedure, independent of the requested flip. Conditional on its seed it adaptively reads coordinates and returns a bit, terminating almost surely. The examiner uses the *same seed* on paired inputs. Charge one run on uniform input, each distinct coordinate read once. Randomness, prior design and computation are free. We allow arbitrary probability laws, without an effectiveness requirement.

*Theorem 2 (spectral reduction).* For any per-test error ceilings $epsilon_a$, the infimum expected price is the infimum of
$ sum_S mu(S) sum_(i in S) w_i quad "subject to" quad
  sum_(S: S dot a != b_a) mu(S) <= epsilon_a $
over probability masses on finite coordinate sets. Empty feasibility has price infinity. Every feasible mass gives a procedure with those errors.

*Proof.* For a fixed seed write $g=(-1)^f$. Expand in the orthonormal characters $chi_S(x)=(-1)^(S dot x)$. Finite-coordinate functions are dense by cylinder approximation, so Parseval gives a probability mass $mu(S)=hat(g)(S)^2$. Translation multiplies each coefficient by $chi_S(a)$. Thus
$ bb(E)[g(x)g(x+a)] = sum_S mu(S) chi_S(a). $
Multiplying by the required sign and subtracting from one, then halving, gives exactly the displayed error. For a single flip $e_i$ the probability of changing equals the mass of sets containing $i$. Any change requires a read of $i$, since executions agree until that read. Ignore the null sets of nontermination and their translates. Sum with prices and average over seeds using nonnegativity. Conversely sample $S$ and read its parity. $square$

#note[*Scope.* This replaces a procedure by a distribution preserving every translation error and weakly reducing read cost. It need not reproduce individual answers. It uses uniform inputs, public randomness across paired evaluations and coordinate queries. It gives no algorithm for sampling the spectral distribution efficiently.]

For exact tests admitting a finite parity the cost reduces to the cheapest finite parity when a minimum exists. For exact measurable satisfaction even just almost surely per test, the spectral distribution must put mass one on simultaneous solutions, since the test family is countable. This supplies an alternative regularity proof.

#pagebreak()
== 4. The exact distance law
Let $G$ be an infinite connected locally finite graph with numbered edges of prices bounded below by a positive constant. Bits live on edges. A test flips the star of vertex $v$ and asks for change precisely at the source $o$. Write $d_v$ for shortest weighted distance from $o$. Bounded balls are finite. Every finite list can be passed by a path to a vertex outside it.

*Theorem 3.* At uniform local tolerance $0<epsilon<=1$, list the distances with repetitions as $d_1=0,d_2,...$. For $m=floor(1/epsilon)$ the minimum expected read cost is
$ C(epsilon) = epsilon sum_(j=1)^m d_j + (1-m epsilon)d_(m+1). $

*Proof.* A sampled finite parity $S$ fails at the symmetric difference of its odd-degree vertices and $ {o} $. The component of $o$ in the selected edges, including an isolated source, has an even number of odd vertices. Consequently it contains a failed vertex $v$. Take the first such vertex in a fixed numbering. Its distance is at most the total price of $S$, and its selection probability is at most the error at $v$. Replace $S$ by a shortest path to $v$. This leaves exactly that failure and weakly reduces every error and the cost.

The problem is therefore to distribute one unit of mass with cap $epsilon$ per vertex. For each radius $R$ and endpoint $Y$,
$ bb(E) d_Y >= R - epsilon sum_v max(0,R-d_v). $
Take $R=d_(m+1)$. Filling the nearest vertices first attains equality, also at tied distances. $square$

*An inverse measurement.* With $t>=1$, $t C(1/t)$ interpolates the partial sums of sorted distances linearly. Its successive integer differences recover *every* distance with multiplicity. The response curve determines rooted ball growth. It cannot recover all adjacency data, since adding edges within a level of an unweighted rooted tree leaves the distances unchanged.

*Composition.* Summing the stars of a growing finite ball leaves its outgoing cut. Each fixed edge eventually disappears, while the target stays one. These tests give the second case of Theorem 1. Thus local tolerances can tend to zero at finite cost for each positive tolerance, while a uniform tolerance below one on the combined cuts is impossible.

#pagebreak()
== 5. Higher cells and arithmetic prices
Tile Euclidean $d$-space by unit cubes for $d>=1$. Place input bits on facets and test the boundary of each top cube. Demand a change at one cube only. A finite parity is a compactly supported cochain of degree $d-1$ and its reported labels are its coboundary. The dual graph is the integer lattice. The one-cube target is nonzero modulo compactly supported coboundaries, since every facet occurs twice. Conversely any finite even target is a sum of paired paths. The quotient is one binary dimension. With unrestricted cochains a ray has the desired single boundary. Reading a parity of infinitely many arbitrary bits along that ray is a separate issue.

*Corollary.* At unit prices the lattice ball of integer radius $r$ has size
$ B_d(r)=sum_(j=0)^d 2^j binom(d,j) binom(r,j) $
by choosing nonzero coordinates, signs and positive magnitudes of total at most $r$. Write $A_d=2^d/d!$. The capped nearest law and the tail sum give
$ C_d(epsilon)=sum_(r>=0) max(0,1-epsilon B_d(r))
  tilde.op d/(d+1) (A_d epsilon)^(-1/d). $
Indeed $B_d(r)=A_d r^d+O((r+1)^(d-1))$. Scaling radii by $(A_d epsilon)^(-1/d)$ gives the Riemann integral of $1-x^d$ on the unit interval. For $d=1$ and even $q$, $C_1(1/q)=q/4$ exactly.

#align(center,table(columns:4,align:center,inset:6pt,stroke:.4pt+gray,
[Dimension],[Error 1/16],[Error 1/32],[Error 1/64],
[1],[64/16],[256/32],[1024/64],
[2],[29/16],[84/32],[238/64],
[3],[24/16],[63/32],[160/64],
[4],[22/16],[54/32],[141/64]))
#text(size:9pt)[Expected reads. The compactly supported obstruction has the same dimension in every row.]

*Prime prices.* Give edges crossing from radius $j-1$ to $j$ price $log p_j$ for the $j$th prime. Every shortest radial path costs $log(product_(i=1)^j p_i)$ at depth $j$, since every level must be crossed. By the prime number theorem this is asymptotic to $j log j$. Writing $L=(A_d epsilon)^(-1/d)$ the weighted optimum is asymptotic to $d/(d+1) L log L$ by the same tail sum with factors $log p_(r+1)$ (uniformly asymptotic to $log L$ away from zero on the rescaled interval, bounded above by $O(log L)$). These prices are imposed. No prime distribution follows from the obstruction.

#pagebreak()
== 6. Position, checks and further questions
*Foundations.* #link("https://www.math.uni-hamburg.de/home/geschke/papers/Choice_and_the_hat_game6.pdf")[Geschke, Lubarsky and Rahn, Choice and the Hat Game] identify parity functions with a choice between the two parity halves of each finite-change orbit and establish regularity obstructions. Section 2 gives explicit reductions for numbered translation systems. Descriptive regularity and the ability to implement a finite procedure are distinct conditions. The argument uses no assertion that determinacy follows from a resource bound.

*Fourier analysis.* The spectral sample and influence identity are standard. See #link("https://www.math.chalmers.se/~steif/clay.pdf")[Garban and Steif, Lectures on noise sensitivity and percolation, IX], and #link("https://arxiv.org/abs/math/0510547")[Khot and Naor, Nonembeddability theorems via Fourier analysis] for related metric uses. Theorem 2 combines this identity with the elementary necessity of reading a pivotal bit. The cost refers to one evaluation. Independent seeds, nonuniform inputs or a charge for generating random samples would change the question.

*Graphs and cohomology.* Compare #link("https://www.cs.toronto.edu/~toni/Papers/kfoldtseitin.pdf")[Beame, Pitassi and Segerlind, §2.3] on locating a violated parity constraint and #link("https://pagesperso.g-scop.grenoble-inp.fr/~seboa/sebo_files/papers/mp86finding.pdf")[Sebő on T-joins] on realizing prescribed odd vertices. Here the designer chooses a law of violations with pointwise caps. For a different cost involving cochains see #link("https://arxiv.org/abs/1510.00839")[Evra and Kaufman on cosystolic expansion]. The lattice calculation concerns support of primitives on an infinite complex. For prime asymptotics see #link("https://cs.uwaterloo.ca/journals/JIS/VOL22/Axler/axler17.pdf")[Axler on the nth prime].

*Evidence.* The #link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/check_lxxiv.py")[exact checker] verifies 1,050,696 function/translation pairs through four bits, the endpoint bound and singleton minima on all connected labelled simple graphs through five vertices, and lattice counts through radius 20 in dimensions one to four. #link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/AccessCost.lean")[Lean] checks the parity pullback given intertwining, path cancellation, closed-cut cancellation, finite histogram bounds and a line tail inequality. The spectral reduction, set-theoretic classification and full optimum remain manuscript arguments.

*Next.* Which profiles survive if the observer can combine up to a fixed number of tests? For several charges, which joint distributions replace the single endpoint? The spectral-to-distance reduction and inverse profile are submitted for scrutiny without a priority claim. Ben Krueger directed and curates the inquiry. OpenAI Codex developed the arguments, checks and draft.
