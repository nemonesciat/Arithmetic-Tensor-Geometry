# Which readings does the adelic comparison force?

[Volume II, Chapter 31](chapters/31-measurements.md) · [Claude’s questions and proof map](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/The-adelic-comparison-theorem#questions) · [Primary manuscript, Section A](https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L326-L433)

Keep the board on page 658. Its rows are $(1,1)$ and $(1,1+p)$. At the prime $p$, subtracting the first row and then the first column exposes $1,p$. If we make the same moves at infinity, the squared length falls from $p^2+2p+4$ to $1+p^2$. Which diagonal can we trust there?

## Scope of the answer

The existence of a common geometric functional and compatible laws on all local functionals is the assertion of Theorem A.1 of the December 11 manuscript. The arguments below check consequences of its stated rules. The matrix inequalities can also be proved separately by elementary means. We have not verified the full existence proof or any application to Hodge filtrations. The book reports the theorem on pp. 660–662 and tests it on p. 663. Results 31.1–31.3 on pages 665–669 develop the matrix and three-lamp arguments. Here logarithms are natural.

### 1. Why the complex places appear

In the [lifting and trace argument](https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L1334-L1377), fix one complex embedding $\sigma$ of $K$ from each conjugate pair. Among its extensions to $L$, distinguish one for accurate approximation and prescribe targets centered at zero at the others. Complex conjugation takes the chosen lift to a lift of $\bar\sigma$, outside the chosen list. Thus the list uses one representative per complex pair of $L$. In the real vector space of archimedean coordinates, these entries can be prescribed separately before lattice rounding. The [trace](https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L1428-L1440) gets one distinguished contribution over $\sigma$.

Over a real embedding a pair of nonreal extensions lies over the *same* embedding. Their values on any algebraic number must be conjugate. Prescribing a large target at one and zero mean at its mate can then conflict. For $\mathbb Q(i)/\mathbb Q$ the trace of $a+bi$ is $2a$. We cannot choose the second value independently. This explains the convenience of the stated hypothesis for this step. It does not show that no variant works over a real field.

### 2. Two different diagonals solve every matrix

Let the two sites be a unit apart. Take any nonzero rectangular matrix $M$ over $K$, of rank $r$. At a finite place let $t_i$ be the nonzero local Smith entries, with $b_i=|t_i|_v$. One can clear denominators first and undo the common scaling. At an infinite place let $b_i$ be the positive singular values. Put $s_v=1$ at finite places and $s_v=1+\lambda/2$ at infinity. Every choice in the support gives

$$
H(M)=\log r,\qquad P_v(M)=s_v\log\sum_{i=1}^r b_i^{\lambda/s_v}.
$$

Indeed, Smith moves over the valuation ring and their inverses contract the maximum norm. Unitary moves and their inverses preserve the Euclidean norm. In the tensor convention the second map is transposed, which preserves unitarity. Coordinate inclusions and projections remove unused rows and columns in both directions. The surviving diagonal is a direct sum of scalars. These facts force the formula by the stated rules, with no expectation needed.

At a finite place use $\max b_i=F_v(M)$. At infinity apply concavity of $x^\theta$ with $\theta=\lambda/(2+\lambda)$ to the mean of $b_i^2$. They give $P_v\le\log r+\lambda\log F_v$ with equality exactly when all the positive local sizes agree.

**The global calculation.** Take the vector $C$ of all $r$-rowed minors, in fixed bases. By Cauchy–Binet at infinity and invariance of the determinantal ideal at finite places,

$$
\prod_i b_i=F_v(C).
$$

Apply arithmetic–geometric mean to the $r$ terms of the formula for $P_v$. Subtract $\log r$ before summing. As the infinite weights sum to one, we obtain

$$
\sum_v n_v(P_v-H)\ \ge\ \frac{\lambda}{2}\log r+\frac{\lambda}{r}h(C),
\qquad h(C)=\sum_v n_v\log F_v(C)\ge0 .
$$

For the last inequality keep any one nonzero minor throughout and use its product formula. In the square full-rank case $C$ has one component so its height vanishes. For a rectangular board it can add a positive term. This is exactly where the surviving-volume calculation in [Chapter 67](chapters/67-volume.md) enters. The lower bound need not equal the actual surplus. Its remaining slack is the sum of the local logarithmic AM–GM gaps multiplied by $s_v$.

Combining this lower bound at unit distance with the local upper bound at infinity for an integer matrix gives a total finite loss of at most $\lambda(\log(F_\infty(M)/\sqrt r)-h(C)/r)$. At parameter one, dropping the nonnegative height correction recovers the bound on page 659.

**Try two examples.** For $p=2$ on the opening board, the two singular values are $2+\sqrt2$ and $2-\sqrt2$. The Smith entries are $1,2$. At $\lambda=1$ the finite reading at 2 is $\log(3/2)$, while the infinite reading is $\tfrac32\log((2+\sqrt2)^{2/3}+(2-\sqrt2)^{2/3})$. As a rectangular test use rows $(1,0,1),(0,1,1)$. Its minors are $1,1,-1$. Thus $h(C)=\tfrac12\log 3$ and the extra guaranteed term is $\lambda\log(3)/4$. Both examples can be read over $\mathbb Q(i)$ by grouping the weights above each rational place.

### 3. A hand calculation with three or more sites

A decomposable nonzero tensor $U=\bigotimes_i u_i$ has $H(U)=0$ and $P_v(U)=\lambda\log F_v(U)$. For one vector at infinity, rotate onto the first axis. At a finite place choose an entry of maximal modulus and use integral row subtractions to cancel the others. This leaves a scalar and a unit coordinate. Products add, so the assertion follows. Its product surplus is exactly $\lambda h(U)$.

Take $r$ such nonzero tensors $U_j$ in disjoint blocks at **every** site of the same nonempty set $S$. Let $w=W(S)>0$, $s_v=w$ at finite places and $s_v=w+\lambda/2$ at infinity. The direct sum rules force

$$
H=w\log r,\qquad P_v=s_v\log\sum_j F_v(U_j)^{\lambda/s_v}.
$$

The local proof uses the maximum at finite places and the sum of squares at infinity, with exponent $\lambda/(2s_v)$ there. AM–GM gives a global lower bound of $\lambda\log(r)/2+(\lambda/r)\sum_j h(U_j)$ for the surplus. This supplies a family for the fifth wiki question. Overlapping blocks can interfere and are outside this argument.

### 4. Which limits are forced?

Bring the legs of any nonzero tensor together at one point $x$. The cost in either direction is at most $C_x=\sum_i d(x,x_i)\log q_i$, where $q_i$ are the leg dimensions. At one point the whole array is a single vector. Consequently **every** supported local reading satisfies

$$
|P_v(T)-\lambda\log F_v(T)|\le C_x.
$$

Thus $P_v(T)/\lambda\to\log F_v(T)$ uniformly over the choices as $\lambda\to\infty$. No global hypothesis is needed for a local tensor here.

At the other end fix $T$ over $K$ and a place $v$. The nonnegative comparison gap $G_v=H+\lambda\log F_v-P_v$ obeys $n_v\mathbb E G_v\le\lambda h(T)$. Hence

$$
\mathbb E|P_v-H|\le\lambda\left(|\log F_v(T)|+h(T)/n_v\right).
$$

This proves convergence in mean absolute deviation and in probability as $\lambda$ decreases to zero. It does not bound every point of a varying support. For the matrix and block formulas above the limit is pointwise. If $h(T)=0$, every gap vanishes on the support by nonnegativity and continuity of evaluation. The use of a mixture in a proof does not establish that no deterministic family could work.

### 5. Two prices for the three lamps

Place the three legs of $W=e_{100}+e_{010}+e_{001}$ at sites $S$. Distinguish the tensor name $W$ from the width $W(S)$. Project the third leg on its zero coordinate to obtain a rank-two wire between the other sites. The unused leg has dimension one and can move to an endpoint for $d\log 1=0$ by the movement rule. Choose the longest pair and call its distance $\ell$. For the reverse estimate, put $f(t)=(e_0+t e_1)^{\otimes3}-e_0^{\otimes3}$. Each value is a sum of two simple tensors. The coefficient of $t^n$ in the grouped $n$th power is $W^{\otimes n}$. Interpolation at $3n+1$ distinct field elements expresses it using at most $(3n+1)2^n$ simple terms. Each such sum is a restriction of a shared label of that size. Divide by $n$ and pass to the limit.

$$
\ell\log 2\ \le H(W)\le W(S)\log 2 .
$$

For the unit equilateral triangle the interval is $[\log 2,\tfrac32\log 2]$. Collinear sites give equality. For three distinct collinear sites with outer distance one, $D=e_{000}+e_{111}$ has the same geometric price as $W$. The real squared capacities in the book are 2 and 0. Indeed the determinant-one diagonal with entries $t,t^{-1}$ on each leg sends $W$ to $tW$; the balanced diagonal $D$ attains 2 by Chapter 35. Thus a positive geometric price need not imply positive capacity and the single price cannot determine capacity. This leaves room for other comparisons with additional hypotheses.

**Still open in this reading.** The estimates hold for any functional meeting the rules. They do not prove uniqueness of the selected minimal family, an exact equilateral price, or pointwise small-parameter convergence for every supported functional in general. No novelty claim is made.
