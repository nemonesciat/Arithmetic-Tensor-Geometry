# Rational coefficient growth for binary maps

[Five-page draft](binary-growth.pdf) · [LaTeX](binary-growth.tex) · [Wiki proof](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Rationality-for-binary-maps-of-any-degree)

For a regular binary map of degree d, measure the least coefficient valuation at depth n divided by d to the power n. The proposed proof gives a rational limit when all base-field local degrees are prime to the residue characteristic. It also covers every Pythagorean quartic at odd primes and treats a specific quadratic model at 2 separately. The unrestricted dyadic problem remains open. This note awaits independent review and has no Lean verification.

## Reproduce the experiments

Use Node.js 22 or later from this directory. No external packages are needed.

~~~sh
node check.mjs
node binary.mjs
~~~

The first command checks 1,200 standard quadratic inputs and the scaled Gaussian quartic. The second enumerates ordered pairs, filters by a Sylvester determinant, asserts the first three increments against direct expansion for 80 inputs per family, and reports counts. The shifted quadratic family uses the lift below, where m is 2 to the power D and z = 1 + mt.

~~~text
P(t,1) = a m² t² + m(a(2+h)−1)t + a(2+h)−1
R(t,1) = m² t + m
~~~

For an individual input use BigInt coefficients in order of increasing X exponent. A prime and a regular pair are required. For example, run the following as an ES module beside the scripts.

~~~js
import {regular, prove} from './binary.mjs';
const Q = [[2n,1n,1n,0n,2n],[0n,2n,0n,0n,2n]];
if (regular(Q)) console.log(prove(Q,2n)); // L = 43/510
~~~

The return value contains the prefix length, period, rational value and increment list for successful certificates. A repeated enclosing ball may give a nonminimal period. A cutoff returns `unresolved` with no claimed limit. The paper describes the three certificate types. The resulting counts are specific to this search and its precision schedule.

For independent review, check the Taylor coefficient estimates on page 2, the role of the chosen starting lattice on page 4 and the constant-denominator condition in the enclosure algorithm on page 5.
