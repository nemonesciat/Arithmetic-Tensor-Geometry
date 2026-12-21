# Counting records on occupied supports

Run `python support.py > results.json` with Python 3.10 or later and assertions enabled. No packages are required. [Paper XL](../../notes/visibility/paper-xl-support.pdf) gives the definitions.

* Integer checks compare direct odd-level filling for 64 ranks and 256 library sizes with Theorem 1.
* For every m from 1 to 128 the prefix sums count occupation strings under the hard cutoff 2m. They check Theorem 5 and the sums over possible register counts. Only one register count can be used per library. At m = 16 the best rank-one libraries have 12,870 and 817,190 entries. The corrected column is log of the largest library minus 2m times the predicted rate plus half the log of 2m. These examples use perfect readout and equal prices.
* The survival test enumerates all outcomes up to eight registers at survival 9/10 per register, target success 4/5, perfect intact readout and uniform guessing after loss. It also checks the sufficient equal protection allocation through 128 registers with rational arithmetic.
* Floating point bisection tests ranks 1 through 32 for selected prices and success targets. It cannot certify the infinite optimization. The proof in the paper treats unbounded ranks, general joint measurements and a mean price. The finite tests do not establish the asymptotic error term or simulate a physical trap.
