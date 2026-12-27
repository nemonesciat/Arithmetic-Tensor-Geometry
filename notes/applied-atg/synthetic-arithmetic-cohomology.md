# Synthetic arithmetic cohomology and the scale of BSD

**External reading guide · OpenAI, 25 December 2026 · Family 387.** [Release history](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/history.md#december-25-2026) · [Theorem 1.1](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L155-L191) · [Lean scope](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/docs/387.md). This guide follows selected statements and proof passages. It records the authors' claims and gives two elementary calculations. It does not certify the proof.

[Eight-page illustrated guide](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/companions/synthetic-arithmetic-cohomology/Synthetic-arithmetic-cohomology.pdf) · [Text and source](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/companions/synthetic-arithmetic-cohomology/README.md) · [Cohomology as a compatibility test](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Cohomology-as-a-compatibility-test) · [Hearing zeros through arithmetic cohomology](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Hearing-zeros-through-arithmetic-cohomology)

**Start with one observation.** A triangle with edge differences 2, 3 and −4 cannot arise from a consistent assignment of vertex values. Page 2 explains why. For the arithmetic construction begin on page 3. Pages 4 and 6 give two different answers to the question of what finite measurements can determine.

## How the argument is divided

| Step | What the source reports | What still needs attention |
|---|---|---|
| [Part I](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L336-L358) | Charts and restrictions define a complex for each twist. Its cohomology has additive real length. | A two-axis Euler characteristic isolates one group only with a separate vanishing result. |
| [Part II](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L345-L384) | Auxiliary coefficients recover the localization diagram up to derived isomorphism. | Direct evaluation at the number of active axes is injective but misses classes for nonzero coefficients. |
| [Part III](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-III-Periods-heights-and-regulators-December-25-2026/build/main.tex#L280-L298) | Common bases allow comparison of determinants for geometrically isogenous products over the rationals of equal rank. | Relative volumes still allow a common multiplier. |
| [Part IV](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/build/main.tex#L340-L352) | An all-place comparison fixes the modulus on each constructed branch. | The sign and the choice of a single branch require further input. |
| [Number-field BSD](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/README.md) | Frobenius trace cancellation supplies an Euler logarithm real to the right of 1, giving positivity and the specified continuation. | This does not give global continuation. |
| [Artin twists](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/README.md) | The order records representation multiplicity. The authors give the modulus and recover the coefficient for rational-valued characters. | A general arithmetic phase formula remains open in the cited release. |

## What the rank leaves undetermined

Near $s=1$, put $t=s-1$. Both $3t^2$ and $17t^2$ vanish to order two. A rank theorem can distinguish either from $t^3$. To tell the first two apart one needs the **scale** of the first surviving term. In rank two this is half the second derivative.

The [earlier rank argument](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Applied-ATG-and-the-BSD-rank-theorem) concerned elliptic curves over the rationals. The new [number-field paper](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/README.md) states the following for **every abelian variety $A$ over every number field $K$**. Write $r$ for the free rank of the group of $K$-rational points. Then $L(A/K,s)/(s-1)^r$ extends holomorphically without zeros, single-valued on the union of $\Re s>1$ and a disk around 1. Its value at 1 is

$$
\frac{L^{(r)}(A/K,1)}{r!}
=\frac{\Omega_K(A)\, R_K(A)\,\#\mathrm{Sha}(A/K)\,\prod_{v\nmid\infty} c_v(A)}
{\#A(K)_{\mathrm{tors}}\,\#A^\vee(K)_{\mathrm{tors}}}.
$$

* The regulator $R$ is the absolute determinant of the height pairing on free bases for $A$ and its dual. In rank zero the empty determinant is one. The two torsion orders need separate accounting.
* Sha counts locally trivial torsor classes. Its finiteness is an earlier input. Each $c_v$ counts residue-field points of the Néron component group.
* The period $\Omega$ combines integrals of an invariant top differential at infinity with its finite-place sizes relative to Néron generators and the factor $|D_K|^{-\dim A/2}$ for field discriminant $D_K$.

**Check the units.** Over the rationals multiply the differential by 12. The real integral gains 12, the factors at 2 and 3 gain $1/4$ and $1/3$, and all others stay fixed. The product is unchanged. This checks a choice of units. It cannot by itself identify a coefficient of an analytic function.

## How to invent the auxiliary object

Work backwards from the comparison. A determinant needs compatible coordinates. A local condition needs a restriction map. A list of dimensions forgets which classes map where. Build an object that lets both calculations use the same data.

1. **Encode relations as sections.** [Part I](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L248-L296) models a complex of sections on a product of curves. Give each axis a pole allowance and each pair a signed condition along a translated diagonal. The complex retains obstructions as well as sections. [Artin holomorphy and positive interpolation](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-holomorphy-and-positive-interpolation-December-25-2026/README.md) supplies nonnegative test functions preserving specified Fourier data at Artin zeros for the Riemann–Roch calculation.
2. **Recover the maps.** [Part II](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/README.md) takes Laurent expansions with finite coefficients. Its comparison recovers Galois localization diagrams up to derived isomorphism, including the images of point classes. This last detail makes it possible to test a particular proposed list of points.
3. **Measure on shared coordinates.** [Part III](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-III-Periods-heights-and-regulators-December-25-2026/README.md) uses loops and paths on extensions by split tori to compare periods and heights. Its relative formula concerns geometrically isogenous varieties over the rationals of equal rational rank. For the conductor-389 example the two surfaces have ranks split as $2+0$ and $1+1$. They become isomorphic over an algebraic closure even though every rational homomorphism between them is zero.
4. **Find the invisible constant.** [Part IV](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/build/main.tex#L251-L274) explains that the difference of normalized log determinants tends to the log of a predicted ratio in planar density. The fraction of a shrinking disk with error above any fixed tolerance tends to zero. Adding the same constant to both logs leaves that test unchanged. The conductor-389 pair illustrates relative comparison between products of elliptic curves. Neither product is absolutely simple. A different issue arises for an absolutely simple surface, whose normalization elliptic examples cannot fix. Part IV applies the product formula to the determinant of a comparison realized at all places. The [Lie coordinate theorem](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/build/main.tex#L711-L728) makes one comparison compatible with the infinite and finite places. The [absolute comparison](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/build/main.tex#L340-L352) fixes the modulus.
5. **Select the analytic branch.** The [final argument](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/README.md) uses cancellation of Frobenius traces to obtain an Euler logarithm on the right. Positivity along the real axis fixes the sign. The [elliptic paper](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-strong-Birch-and-Swinnerton-Dyer-conjecture-for-elliptic-curves-over-Q-December-25-2026/README.md) gives a separate focused treatment. The [Artin twist paper](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/README.md) relates orders to representation multiplicities. It leaves a general phase formula and the integral equivariant conjecture open.

## Where ATG enters

[Part II explicitly identifies the connection](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L621-L626). For its holomorphic families the disk mass of the Laplacian of a logarithmic determinant, divided by $2\pi$, equals an alternating sum of cohomology lengths on asymptotic germs. Part IV uses this to track a change of omitted prime. [Part III](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-III-Periods-heights-and-regulators-December-25-2026/build/main.tex#L718-L732) connects the earlier common section space and simultaneous bounds with the new comparison machinery.

A scalar model explains the blind spot. For $f(z)=cz^r$ with $c\ne0$, $\log|f|=\log|c|+r\log|z|$. On a circle of radius $\rho$, the outward derivative is $r/\rho$. Integrate around the circle and divide by $2\pi$ to recover $r$ exactly, for every radius. Every value of $|c|$ gives that same answer. **Which changes of the object leave every proposed probe unchanged?** Ask this before refining a probe. Here a separate normalization is indispensable.

## A finite observation that really does certify spanning

[Part II's test](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/README.md) has a short explanation once Selmer data are available. Let $H$ be generated by the proposed points, $M=A(K)/H$, and $Q_m$ the order of the $p^m$-Selmer group modulo their Kummer images, for a fixed prime $p$. The Kummer exact sequence gives

$$
Q_m=\#(M/p^mM)\cdot\#\mathrm{Sha}(A/K)[p^m].
$$

If $M$ has free rank $d$, its free factor grows by $p^d$ each step. The finite torsion contribution and the Sha contribution cannot decrease. Thus $Q_{m+1}/Q_m\ge p^d$. A **plateau** $Q_{m+1}=Q_m$ forces $1\ge p^d$, hence $d=0$. Equality in the lower bound $Q_{m+1}/Q_m=p^d$ by itself does not force this. Conversely, when $d=0$, finiteness of Sha guarantees an eventual plateau. Growth at a single step is inconclusive.

| Toy group, $p=2$, trivial Sha term | $Q_1$ | $Q_2$ | $Q_3$ | $Q_4$ |
|---|---:|---:|---:|---:|
| $A(K)$ modeled by $\mathbb Z$, $H=4\mathbb Z$ | 2 | 4 | 4 | 4 |
| Same model, $H=0$ | 2 | 4 | 8 | 16 |

The first list spans rationally and misses integral generators. Its free quotient rank is zero from the start. The finite torsion term grows and then stabilizes. The second row attains the lower bound with ratio two at every step and has one missing rational direction. These are abstract group calculations. Computing the Selmer groups is a separate task. The certificate rests on a lower bound for every missing direction. An arbitrary sequence of equal finite observations has no such guarantee.

## A transfer experiment for Volume III

Take positive unknown volumes $V_i$ and an edge measurement $V_i/V_j$ on a graph. Two solutions differ by one positive multiplier per connected component, since their pointwise quotient agrees across every edge. Conversely those multipliers preserve all readings. For consistent data exactly one absolute vertex reading per component suffices and is necessary if anchors are individual vertex values. For example $V_1/V_2=2$ and $V_2/V_3=3$ leave $(6a,3a,a)$ with $a>0$. Measuring $V_3=5$ fixes the triple. A fourth isolated vertex still needs its own measurement.

**Open project question.** For a family of tensor comparisons, which rescalings survive all admissible local observations, and can an integral lattice or a product formula remove them? First exhibit the kernel of the observation map. Then test whether the proposed anchor actually varies along it. The extra vertex measurement changes when the unknowns are rescaled. It is this sensitivity that breaks the ambiguity. A rescaling-invariant observation alone cannot fix it. The graph calculation is an elementary model. Identifying the admissible comparisons in a given family remains the hard step.

## Evidence boundary

[OpenAI's formalization inventory](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/docs/387.md) reports the number-field result. The [Lean challenge](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/ComparatorChallenges/NumberFieldBSD.lean#L609-L632) specifies the target and contains a placeholder. A challenge alone is no proof. We have not replayed the solution or independently audited the comparison theorems. The earlier rank checks do not validate this release. The stated continuation leaves global meromorphic continuation and the general functional equation open. This entry adds no local Lean declaration or numbered paper.
