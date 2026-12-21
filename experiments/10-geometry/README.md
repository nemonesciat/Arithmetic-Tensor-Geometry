# Which geometry survives missing comparisons?

[Paper XLII](../../notes/visibility/paper-xlii-geometry.pdf) · [Reader bounds](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/applied/xlii-5/) · [Signed extension](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/What-a-signed-loop-can-reveal)

Run with Python 3.10 or later, standard library only, assertions on. Compare the printed JSON with the corresponding checked-in files.

- `python geometry.py` enumerates 30,039 sets of missing comparisons on three through seven sites. Unit precisions. By symmetry fix the query at sites 0 and 1. Dividing the Laplacian minor that removes both by the minor that removes only 0 gives the variance by Cramer's rule. Determinants use exact fraction-free elimination. Ties and maxima use exactly f losses. Polynomial degrees cover every mask with at most f losses. The code computes the degree of the least common multiple of square-free characteristic polynomials of the deleted graphs, then subtracts one. Eigenvalues are counted exactly without numerical clustering. See results.json.
- `python signs.py` checks the separate wiki exercise. It tests full column rank after each possible single erasure for signed simple graphs, starting at n+1 links by dimension. It reports the first feasible budget and all labelled designs at that budget. Null means none. Fields of two and three elements give different answers. See signs.json.

The first computation tests uniform allocations and exact reader degree. It does not certify optimality over real allocations. The second concerns absolute recovery over fields. It uses a different observation rule.
