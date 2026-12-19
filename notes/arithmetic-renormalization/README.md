# Arithmetic Renormalization

The [research hub](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Arithmetic-Renormalization) develops two experiments on the same integer-weighted network. Integrating a Gaussian field gives its real boundary kernel. Counting modular harmonic assignments probes its Smith entries.

Run `python check.py` in this directory with a standard Python 3.13 interpreter and assertions enabled. No packages are required.

- The two four-vertex cells each have effective conductance 4 and interior determinant 48. The script checks their modular voltage-current tables through modulus 16 and the sign reflection used in the gluing test.
- Through depth five it constructs both hierarchies and computes the rank over the field of two elements by binary row reduction. At depth five the ranks are 1,296 and 0 on graphs with 15,552 edges each.
- Through depth three it independently computes the logarithm of the modular kernel size by eliminating unit pivots and dividing even matrices by two. It checks both the first precision and the full determinant valuation. The displayed real conductance and interior determinant valuations use the analytic elimination rule.

The [Lean module](../../lean/ATG/Renormalization.lean) verifies the local quadratic identity, cell parameters, inner-product implication and recurrence subtraction. The [all-depth proof](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Two-Gaussian-hierarchies-with-different-arithmetic) and [moving-precision limits](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Two-exact-arithmetic-transitions) are paper arguments for review.
