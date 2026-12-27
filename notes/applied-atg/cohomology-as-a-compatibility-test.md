# Cohomology as a compatibility test

[Synthetic arithmetic cohomology](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Synthetic-arithmetic-cohomology) · [Illustrated PDF](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/companions/synthetic-arithmetic-cohomology/Synthetic-arithmetic-cohomology.pdf)

Can a collection of measurements be explained by one assignment of values? Here is a calculation to accompany pages 2, 3 and 5 of the guide.

## What is a class?

Label three vertices with rational numbers $a,b,c$. A measurement subtracts the value at the tail of an arrow from the value at its head. With the arrows going around the triangle in order, the observation matrix is

$$
D=\begin{pmatrix}-1&1&0\\0&-1&1\\1&0&-1\end{pmatrix}.
$$

Its rows sum to zero and its top left minor has determinant one. The rank is two. The right kernel consists of constant shifts. The left kernel is spanned by $(1,1,1)$ and gives the one consistency test on the outputs.

| Readings | Loop sum | What follows |
|---|---:|---|
| $(2,3,-5)$ | 0 | The values $(0,2,5)$ work. |
| $(2,3,-4)$ | 1 | No choice of values works. |
| $(0,0,1)$ | 1 | The same obstruction as the second row. |

The last two rows differ by the first. Modulo the readings we can realize, they represent the same class. That is the meaning of the quotient in $H^1=\mathbb Q^3/\operatorname{im}D$ for this graph. One can fix a vertex value to remove the ambiguity in $H^0$ without repairing a single impossible loop sum.

## Keep the edges and fill the triangle

A triangular wire and a triangular sheet have the same vertices and edges. On the sheet there is one additional map $S(x,y,z)=x+y+z$ from edge data to face data. Now $SD=0$ and $\ker S=\operatorname{im}D$, so $H^1=\ker S/\operatorname{im}D=0$. The reading $(2,3,-4)$ already fails the face test. It no longer even defines a cocycle. Filling the triangle changes the question a class must answer.

## What if readings are ratios?

For positive data $r_{ij}=V_j/V_i$, the condition around a loop is product one. Taking logarithms gives the same difference matrix. On a connected graph choose one value, propagate along a spanning tree, and check each remaining edge against its tree path. Each independent cycle supplies a test. Each connected component needs one absolute vertex measurement to fix its common multiplier when only individual values may be added.

## Which part transfers to arithmetic?

[Part I, definition of synthetic cohomology](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L248-L358) assigns complexes to twists. In this setting length is real-valued, and the objects and maps require a separate construction. The triangle is an example of ordinary cohomology, with no identification of its groups with arithmetic groups.

[Part II, derived localization](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L345-L384) makes the distinction between recovering groups and recovering arrows consequential. Two maps $x\mapsto(x,0)$ and $x\mapsto(x,x)$ have identical ranks. Pulling back the local condition “second coordinate zero” gives the entire source in the first case and only zero in the second. A claim of arithmetic reconstruction must specify which restriction maps, coefficient changes and point classes it preserves.

**Research direction for Volume III.** Given a proposed observation complex, first prove that successive maps compose to zero. Then show that the first map describes every admissible change of representation. Otherwise the quotient may count distinctions that the actual observer can remove. These elementary examples carry no priority claim.

[Next reading](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Hearing-zeros-through-arithmetic-cohomology) · [Source inventory](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/docs/387.md)
