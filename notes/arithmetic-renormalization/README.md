# Arithmetic Renormalization

## Strictly positive spin systems

Paper IV, draft 6, studies [permissible observations](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Permissible-observations). From this directory run the following with assertions enabled.

- Run geometry.py for the cut envelope and node ../../companions/price-geometry/check.mjs for an independent replay. See [the fixture](../../companions/price-geometry/README.md) and [PriceGeometry.lean](../../lean/ATG/PriceGeometry.lean) for the scope of verification.
- Run price.py for [the one-bit prices](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/The-price-of-one-bit) and jets.py for the exact lifting test. Run observations.py as well for the two-level costs. [QueryCost.lean](../../lean/ATG/QueryCost.lean) checks selected identities and bounds. The full proofs are in Sections 17–18.
- Run pool.py for the alternating correction and order witness, lifts.py for the modulo-four tests, and economy.py for interaction ranges and path budgets. [Pooling.lean](../../lean/ATG/Pooling.lean) checks selected identities. See [the property survey](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Properties-of-tensors-and-questions).
- `python classify.py` computes the stopping probability and rational offsets for finite rules with visible boundaries and separate answers. Try the one-third rule and the example with two different limits.
- `python detect.py` tests the binomial counts for order detection on a small tree. The all-height argument is in Section 14.
- `python observations.py` compares two ordered tensors, checks the dyadic costs for both schedules and enumerates the three-spin quadratic maps modulo two, including the return differential test.

The [Tensor Space teaching scenes](scenes/README.md) illustrate these tests. [Observation.lean](../../lean/ATG/Observation.lean) and [Questions.lean](../../lean/ATG/Questions.lean) check selected valuation, recurrence and arithmetic steps. The full arguments are written in Sections 8â€“14.

![Two choices of visible vertices](masks.svg)

[Paper IV](../ternary-growth/paper-iv-spin.pdf) gives the construction and the observation threshold. Run `python positive.py` in this directory with Python 3.13 and assertions enabled. It imports partition.py, constructs all 4,096 binary weights for each of 2, 3 and 5, verifies positivity and the unit condition, and checks valuations modulo the 5,000th power of each prime through height six. It prints conditional minima. At 2 the total valuation is four greater, as predicted by the column sums. The [Lean module](../../lean/ATG/Visibility.lean) covers the abstract criterion, the averaging estimate and the all-odd obstruction for three spins.

## Total counts and fluctuations

Run `python third.py` to compare the [third-moment example](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Beyond-the-variance) against its predicted limit. Path multiplicities are exact through depth 400.

Run `python partition.py` with assertions enabled. It constructs the [eight-child model](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Transcendental-divisibility-of-a-partition-sum) and the [16-state binary tensor](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/A-binary-tree-with-free-boundary) at primes 2, 3 and 5. It sums exact integer counts before taking valuations. It also checks the defect during three phases and enumerates all uniform paths through depth five for [two different fluctuation laws](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Same-profile-different-fluctuations).

[Partition.lean](../../lean/ATG/Partition.lean) verifies selected arithmetic identities and bounds. The infinite limit proofs and the [general transition theorem](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Classifying-arithmetic-transition-profiles) remain written arguments for independent review.

## Gaussian networks

The [research hub](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Arithmetic-Renormalization) develops two experiments on the same integer-weighted network. Integrating a Gaussian field gives its real boundary kernel. Counting modular harmonic assignments probes its Smith entries.

Run `python check.py` in this directory with a standard Python 3.13 interpreter and assertions enabled. No packages are required.

- The two four-vertex cells each have effective conductance 4 and interior determinant 48. The script checks their modular voltage-current tables through modulus 16 and the sign reflection used in the gluing test.
- Through depth five it constructs both hierarchies and computes the rank over the field of two elements by binary row reduction. At depth five the ranks are 1,296 and 0 on graphs with 15,552 edges each.
- Through depth three it independently computes the logarithm of the modular kernel size by eliminating unit pivots and dividing even matrices by two. It checks both the first precision and the full determinant valuation. The displayed real conductance and interior determinant valuations use the analytic elimination rule.

The [Lean module](../../lean/ATG/Renormalization.lean) verifies the local quadratic identity, cell parameters, inner-product implication and recurrence subtraction. The [all-depth proof](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Two-Gaussian-hierarchies-with-different-arithmetic) and [moving-precision limits](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Two-exact-arithmetic-transitions) are paper arguments for review.
