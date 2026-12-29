# XCVII · What survives a change of arrangement?

[Draft](../notes/reorganization/paper-xcvii.pdf) · [Proof map](../notes/reorganization/) · [Previous lesson](Repair-width.md)

## Start with two lists

Place four cards in columns numbered 0 through 3. The upper strip reads 0,1,2,3. Slide its last card to the front. Keep the lower strip 0,3,6,9 fixed. Draw the four sloping lines on page 1 of the draft. They show how to keep the upper values unchanged. Keeping the lower ones unchanged would require vertical lines. A common permutation cannot do both.

Read the upper strip as exponents of 2 and the lower as exponents of 3. A single allowance applies to all rows. Moving down a position in the lower strip would require a factor of 27. Matching vertically instead costs a factor of 2 forward or 8 backward. These are ratios over the separate-prime benchmark after uniform target scaling.

## Why four cards are necessary

Read the signed changes in the upper strip. Three units lost in one place appear as three gains of one elsewhere. In any column the changes sum to zero, so a loss can be at most the sum of the other r−1 gains. Apply that observation to the inverse of an optimal assignment. A threefold disparity of logarithms forces at least four rows. The two-price theorem gives the converse by taking partial sums.

## From a distance to an arrangement

For each destination z store the distance to z at the front of a block. Restore the other values in increasing order. Only the front can vary by more than one position in value. The triangle inequality bounds its drop and the destination itself witnesses equality. A second prime keeps blocks and positions aligned. Every table has the same prime histograms. This is a representation theorem with a width cost.

## Connect to computation

Teach the distinction between the entropy of a random list, the cost of a particular sequence of operations and the infimum over such sequences. Reversing a list by adjacent swaps or by unrestricted swaps gives the same bijection. Translating operations functorially preserves composition. To transport quantitative bounds also charge for each replacement path, including any encoding or decoding that is required. A cheap inverse translation is a separate hypothesis.

Editorial boundary. The distance to a target is a valid accounting potential even if unavailable to the observer. These constructions establish neither a conserved quantity equating bits with time nor a method to find optimal programs.
