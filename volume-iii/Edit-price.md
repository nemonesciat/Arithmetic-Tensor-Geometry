# CVI · When order becomes data

[Paper and checks](../notes/edit-price/README.md) · [Lean](../lean/ATG/EditPrice.lean)

Place after progressive records. Begin with two quaternion products. The single product ij and the single product 1k both return k. Reverse the factors and the answers become −k and k. The difference is visible modulo 3 and invisible modulo 2. A reader who kept k has discarded a distinction the second question needs.

Draw ((xy)z) with the two vertices marked for swaps and the connecting edge marked for rotation. Light two leaves to expose only their ancestor's swap. Light three to expose the rotation. Some swaps also change in the second picture. Correct them with the two-leaf inputs, then use a single active leaf to reset the original answer. Adding input tensors is the step that makes this work.

For octonions over Z/8, each edit has seven imaginary differences, each in {0,2,4,6}. The three edits together require 42 auxiliary bits. At fixed base there are exactly 2^42 possible lists. This is both expressive freedom and the cost of keeping the list accessible. It prices neither calculation time nor a physical process.

Keep the four-leaf 32 versus 35 example next to the theorem. Ask how many summands suffice for full price, and whether retaining edited scalar parts couples neighbouring rotations. A separate menu testing cancellation would be needed to price zero divisors.

Credit Walter Henrique Alves da Silva for the motivating doubling and decoder examples in [A Geometrical Theory of Communication](https://github.com/faltz009/geometrical-theory-of-communication).
