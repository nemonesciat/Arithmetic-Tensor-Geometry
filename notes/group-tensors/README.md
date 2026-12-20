# Finite groups as tensors

## Review manuscripts

**VIII · Realizing multilinear operations by projection and transcendental growth by deletion** · [PDF](paper-viii-projection.pdf) · [Source](paper-viii-projection.tex). Run `python deletion.py --search` to verify the 171-coordinate mask and repeat the restricted prime search. The arithmetic example uses tied, scaled inputs. Independent variables on the same mask give limit one. [Deletion](../../lean/ATG/Deletion.lean) verifies the representative counts and recurrence. [Realization](../../lean/ATG/Realization.lean) checks binary tags and identities for the two-step host.

**IX · How many inputs reveal a group law?** · [PDF](paper-ix-words.pdf) · [Source](paper-ix-words.tex). [WordProfiles](../../lean/ATG/WordProfiles.lean) checks evaluation under a local product-preserving bijection and counting under tuple reindexing. The exterior-square and symplectic arguments are written proofs.

Compile with `tectonic paper-viii-projection.tex` and `tectonic paper-ix-words.tex`. Both are independent review drafts. No claim of priority.

## Projected multiplication and reconstruction

[Projected multiplication](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Projected-group-multiplication-and-transcendence) gives a zero-one idempotent on the cyclic group of order 33. With a specified starting lattice, projected squaring realizes the Liouville limit of Paper I plus one. The same note gives a larger free-input realization. [Observation arity](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Reconstructing-algebra-from-questions) constructs nonisomorphic groups agreeing on all two-variable word identity questions.

Run `python observations.py` for the 33 basis columns, 343 signed triples, the order-27 subrank bounds and the Mathieu commutator counts. [Projected.lean](../../lean/ATG/Projected.lean) checks the explicit sparse convolution formula against the recurrence and proves the iteration identity. The identification of the sparse formula with full convolution, the general realization and the valuation argument are written proofs.

[Research guide](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Finite-groups-as-tensors) · [Workshop](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Tensor-Space-workshop-on-finite-groups) · [Printable figure](table.pdf)

![Two multiplication tables with different squares](table.svg)

## From a marked reading to a linear restriction invariant

Let $A$ be finite abelian. In its integral group ring record, for every $g$, the asymptotic minimum coefficient valuation of $(1-g)^N$ divided by $N$. At a single prime $p$ the resulting histogram determines the asymptotic subrank of multiplication over the algebraic closure of the prime field. Here is the reconstruction algorithm.

1. Count infinity and the readings $1/((p-1)p^{a-1})$ for $1\le a\le j$ together. Take the base-$p$ logarithm of that count to get $b_j$. Indeed those readings detect precisely the elements killed by $p^j$. The [finite valuation proof](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/The-growth-spectrum-of-a-group) also gives the answer before taking a limit. Compare [Clark and Schauz, §4.3](https://arxiv.org/pdf/2201.02763#page=15).
2. Recover the multiplicities $m_j=2b_j-b_{j-1}-b_{j+1}$ of the cyclic primary factors for $j\ge1$. Each cyclic factor of order $p^a$ contributes $\min(a,j)$ to $b_j$, which proves the inversion. Divide the histogram size by the eventual value of $p^{b_j}$ to obtain the prime-to-$p$ order $h$.
3. Return the number

$$
h\prod_{j\ge1}\left(\min_{0<t\le1}\frac{1+t+\dots+t^{p^j-1}}{t^{(p^j-1)/3}}\right)^{m_j}.
$$

For the lower bound take products of the cyclic matchings of [Kleinberg, Sawin and Speyer](https://arxiv.org/abs/1607.00047) with [Pebody](https://arxiv.org/abs/1608.05740), together with Fourier splitting on the coprime factor. For the upper bound use truncated polynomial bases and weight each digit independently by minus the logarithm of its optimizer. One slot of each supported triple has at most one third of the total weight. Counting those indices bounds slice rank within a factor of three at every tensor power. The [full argument](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Group-tensors-in-the-asymptotic-spectrum) includes the exact strict inequality for the two groups of order four.

This is a synthesis of existing methods. Priority for this formulation has not been established. The [order-27 examples](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Learning-a-group-from-probes) show why one cannot infer general group reconstruction. Whether their modular subranks differ remains a target for investigation.

## Reproduce the examples

Run `python survey.py` here with Python 3.10 or later and no third-party packages. The script compares 12,400 exact cyclic contents with the formula, enumerates the unitriangular groups at 2, 3 and 5, generates the natural Mathieu action from the [ATLAS](https://brauer.maths.qmul.ac.uk/Atlas/spor/M11/) and approximates the two subranks. A rational inequality certifies the gap independently of floating point. To regenerate the plate with Node 24 run `node table.mjs PATH_TO_TENSOR_SPACE` using a checkout containing `src/publication/vector.ts`.

From the [Lean directory](../../lean), run `lake build ATG`. [GroupSurvey.lean](../../lean/ATG/GroupSurvey.lean) proves the multiplicative label-map construction, left translation compatibility, the product law for power counts and the commutator test. The valuation, reconstruction, subrank and query arguments are written proofs.
