# CXII · What does a change of coordinates buy?

[Manuscript and checks](../notes/concealment/README.md) · [Previous example](Deletion-order.md)

Take equal numbers of even and odd parity strings of length d, with uniform weight within each class. Every proper subset of bits looks the same under the two distributions. Testing all bits for one gives a difference of 2^(1−d) in magnitude. Every extra bit halves this last signal. In a probability table with weights quantized to multiples of 2^(−b), first detection therefore requires d ≤ b+1. A parity bit can reveal the difference immediately. Its real polynomial degree is d.

A coordinate of degree k turns a new q-bit conjunction into an old test of degree at most kq. Therefore the original first visible order is at most kq. Grouping bits into parity blocks attains this bound up to rounding. The same signed parity table is a pure tensor, so this order cannot lower-bound signed tensor rank.

Adaptation changes a separate budget. Learn masses of prefixes. Choose enough independent low-degree tests to separate the known prefixes. Append one bit to each test and solve for the split masses. Ten labels and four rows cost at most 36 readings instead of the 176 required on a fixed list. This uses positivity.

## A comparison with combinatory logic

Takuma Imamura's [preprint](https://hexagonmath.org/pdf/2612.12821v1), Proposition 4.5 and Theorem 6.5, assigns weighted heights to duplication events. In his specified fragments a fixed point would require translation symmetry of the spectral class, hence finite multiplicities with eventual periodicity. Arbitrarily long gaps rule that out in the relevant case. Example 6.7 illustrates loss of ordering for nonmonotone sequences. The main monotone heights admit a direct gap argument.

A separate measurement question concerns the regularized coefficient [m]_q = 1 + q + ... + q^(m−1). A further event changes the raw summand at height n by q^m/(a+n)^2 at exponent two. With fixed a and q and bounded additive errors ±ε, two such raw values are distinguishable in the worst case precisely when this gap exceeds 2ε, assuming all other contributions known. A finite change at one finite multiplicity disappears in Imamura's quotient. Precision cannot reverse that deliberate identification. The comparison concerns observables, with no assertion that arbitrary spectra come from terms.
