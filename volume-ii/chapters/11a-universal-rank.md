# The sharp universal rank exponent

How much can we save by evaluating many independent copies of one bilinear map together? The key word is *independent*. We group corresponding input and output legs, and keep every output. See [Rank under feedback](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Rank-under-feedback) for the cost of merging them instead.

## The statement and its quantifiers

Let $R_K(T)$ count the fewest simple tensors summing to $T$. For a bilinear map this counts products of linear readings, with linear preprocessing and recombination free. Write $\boxtimes$ for the Kronecker product with corresponding legs grouped. Multiplying rank decompositions gives submultiplicativity. Taking logs and applying the subadditive limit lemma gives the first limit below for nonzero tensors.

$$
\widetilde R_K(T)=\lim_{j\to\infty}R_K(T^{\boxtimes j})^{1/j},
\qquad
\sigma_K=\sup_{n\ge2,\ 0\ne T\in(K^n)^{\otimes3}}\log_n\widetilde R_K(T).
$$

[Alman, Conner, Michałek and Vassilevska Williams, Theorem 1.1](https://hexagonmath.org/pdf/2612.05793v1#page=3) give $\sigma_K=2/\sqrt3$ over every field. Their upper bound holds at each side length. The [earlier lower bound of Alman, Michałek and Vassilevska Williams](https://hexagonmath.org/pdf/2611.01211v1) supplies tensors within any positive exponent tolerance at every sufficiently large side. Whether any finite side at least two attains equality is left open in the sharp paper.

The diagonal tensor has exponent one. Its $j$th power has exactly $n^j$ diagonal terms and a matrix flattening of that rank. The universal result neither computes each individual value nor bounds ordinary one-copy rank by the same power.

## Read the proof from the end backwards

**The final calculation.** Three rays of lengths $x,y,z$ leave a point at angles of 120 degrees. The edge between the first two tips has length $\sqrt{x^2+xy+y^2}$. Its square exceeds $3(x+y)^2/4$ by $(x-y)^2/4$. Summing all three edge bounds gives

$$
\tfrac12\,\mathrm{perimeter}\ \ge\ \tfrac{\sqrt3}{2}(x+y+z).
$$

Equal lengths saturate this estimate. Realizing the corresponding obstruction by actual tensors is the separate lower-bound result.

**Why these rays enter.** In Strassen's spectrum the largest value of a spectral point on a tensor equals its asymptotic rank. A spectral point respects restrictions, sums on direct sums and multiplies on independent products. In the spectral extension used in [Section 2](https://hexagonmath.org/pdf/2612.05793v1#page=7), the three legs occupy positions. A two-party identity wire has a distance price. Normalize the rate of the shared diagonal to one. Bring the legs from a hub minimizing the sum of distances. Restriction along those wires bounds the base-$n$ logarithm of the spectral value by that sum.

**The difficulty.** The spectral geometry can be curved. Adjoining the hub preserves the rate and passing to tangent directions cannot increase it. With positive radii first variation gives stationary directions. Theorem 2.2 bounds the half-perimeter of a *planar comparison* with the same radii and balanced directions by the tangent rate. Equal weights give the 120-degree picture. A hub coinciding with a leg is treated separately using a sector. Now the first calculation bounds the distance sum by $2/\sqrt3$ for every spectral point.

**What enforces the comparison?** Section 3 uses polynomial multiplication to exchange widths of filtrations by vanishing order. After optimizing, the extra diagonal rate contributed by a marked point has convex upper level sets in inverse spectator radii. This says two placements with high gain forbid a low gain at their midpoint in those coordinates. Sections 4–6 transfer the test to Gaussian projections in tangent spaces. The overlapping-arc inequality controls two opposite perturbations. Section 7 handles boundary weights and uses the circle argument again at a putative worst interior configuration. The two perturbations would both improve the gain, contradicting the midpoint constraint. This is a guide to the proof, with the comparison theorem taken as an input.

## Unequal sides make the link to iteration

For dimensions bounded by $n^a,n^b,n^c$ with $a\ge b\ge c\ge0$, the sharp universal upper exponent is $b+c$ when $a\ge b+c$. Otherwise use the diameter of the smallest disk containing the triangle of **logarithmic** side lengths $a,b,c$. A right or obtuse triangle gives $a$. An acute one gives $abc/(2\,\mathrm{area})$. See [Theorem 1.2 and Corollary 1.3](https://hexagonmath.org/pdf/2612.05793v1#page=4).

Why a disk? Write the triangle edges as $d_i w_i=p_i-p_{i-1}$ with $w_i$ unit and the vertices centered at the enclosing disk's center. The weighted comparison points $x_i=\rho_i w_i$ have perimeter at most two. Summing cyclically,

$$
\sum_i d_i\rho_i=\sum_i p_i\cdot(x_i-x_{i+1})\le 2\max_i |p_i|.
$$

For local flattening ranks $r_0\ge r_1\ge r_2>0$, compress onto their images. If $(\log r_0)^2\ge(\log r_1)^2+(\log r_2)^2$, the largest flattening already gives the exact asymptotic rank. Its rank is a lower bound because matrix ranks multiply. Try ranks $n^5,n^4,n^3$. In contrast, sides $4,3,3$ give the upper exponent $9/\sqrt5$, above four.

## What this changes in our research

* In the shared-bit examples the hub is a choice of auxiliary object. Here optimizing the hub and bounding the diagonal rate are two distinct tasks. The latter prevents paying too little in the comparison geometry.
* A local flattening can certify the whole asymptotic answer in the right region. Outside it there are counterexamples to a uniform flattening rule. That is a precise observation boundary.
* The spectral points add on direct sums. Their maximum can lose additivity because different summands can have different maximizers. Section 8 of the sharp paper approaches the extremal ratio $1/p$ for $p$ summands even with symmetric zero-one tensors.
* Field independence of the worst exponent leaves room for field-sensitive behavior of particular maps, especially with feedback. The tree exercise below uses the rectangular bound before taking the limit.

[Worked tree exercise and proof](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Rank-under-feedback) · [Illustrated book insert](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/companions/Rank-and-iteration.pdf)
