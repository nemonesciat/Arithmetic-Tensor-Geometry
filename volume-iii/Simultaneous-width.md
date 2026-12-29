# XCVIII · Why three objects can need seven rows

[Paper](../notes/simultaneous-width/paper-xcviii.pdf) · [Proof map and sources](../notes/simultaneous-width/) · [Previous lesson](Reorganization.md)

Give three places an order. Moving to any later place costs one unit. Returning to any earlier place costs three. Draw the three profile rows first and reveal the four pale columns only after asking which values are missing.

| Place | To x | To y | To z | Fill 1 | Fill 2 | Fill 3 | Fill 4 |
|---|---:|---:|---:|---:|---:|---:|---:|
| x | 0 | 1 | 1 | 2 | 2 | 3 | 3 |
| y | 3 | 0 | 1 | 1 | 2 | 2 | 3 |
| z | 3 | 3 | 0 | 1 | 1 | 2 | 2 |

Subtract one row from another. The largest directed difference in the first three positions gives the price by the triangle inequality, with equality at the destination column. This familiar tropical representation is covered by Johnson and Kambites, Corollaries 5.5–5.6. The four extra positions restore a common inventory without changing the answer. Any two completion entries in the same position differ by at most one.

**Why six fail.** Compare z against x. One increase of three is required. A second increase of two would need at least five compensating positions because no fall exceeds one. With six positions there is only one possible place for a large increase. Both intermediate comparisons need it. Two rises of three in that position violate the cap of three.

**Return to the frame.** The words are lists of exponents at 2. Put the same list 0,3,6,9,12,15,18 at 3 alongside each. Use the term weights obtained by multiplying those prime powers. A mismatched position costs at least 27, more than any desired factor. For the tensor comparison the common target scale is 216. The baseline determinant product is 216^6 and the extra factor is 2 or 8. A word position is a frame term, whereas a place is one entire tensor.

**Contrast.** Six equally distant places fit in four positions by using the six two-element subsets of four. Increasing that common distance only changes the symbols. The directed triple requires 2D+1 positions. Geometry can force width even when no new places are introduced.

Keep the distinction between log prices, raw determinant products and ordinary message lengths. The paper gives no lower bound for unrestricted tensor encodings.
