# Observation experiments in Tensor Space 0.2

Open a JSON file as a scene in Tensor Space. These files contain small matrices and chains. The sixteen-state tree and its large integer weights remain in the exact Python calculations.

## 1. What did the diagonal lose?

In [equal.json](equal.json) select B and E in Network. The two chains contract the same vector of ones on both sides of two matrices. Both scalars are 18. The second matrix adds one above the diagonal and subtracts one below it. Predict what will happen if both endpoints are changed to the same new coordinates.

In [ordered.json](ordered.json) the inputs are now the second coordinate vector and the readouts the first coordinate covector. The chains give 2 and 3. Swap those endpoints, keeping their vector and covector shapes. The results become 2 and 1. In Spaces, compare the two maps over the field at 2. The first has rank zero and the second has rank two. Spaces omits the endpoints, so it answers a different question from the scalar inspector.

**Research use.** A slice at a fixed parent spin exposes the two ordered child slots. This is a small example of Theorem G. The different matrices can have the same quadratic form even when their ranks differ.

## 2. Where does the third come from?

In [stopping.json](stopping.json), select B. The network starts from one continuing path. The coordinates count continuing, stopped and fully visible paths. Each slab produces four descendants. Switch to Spaces and move through the three stages.

| Slabs | Continuing | Stopped | Fully visible |
|---|---:|---:|---:|
| 0 | 1 | 0 | 0 |
| 1 | 1 | 1 | 2 |
| 2 | 1 | 5 | 10 |
| 3 | 1 | 21 | 42 |

The full network gives (1,21,42). The first column of the composed map at each stage gives the same stage counts. Divide the middle coordinate by the sum of all three. The result approaches one third. In this example the fully visible branch contributes zero valuation. The surviving limit is one third of the original Liouville rate. Try sending one additional continuing child to stop instead of full visibility by changing the first column in all three maps to (1,2,1). The answer becomes two thirds.

## 3. Does a direction vanish on returning?

[return.json](return.json) starts in Spaces with three finite-field panels for stages zero, one and two. Select A for the first chain, C for the other. The first sends the third basis vector to the first and then to zero. The second fixes the third basis vector. The ranks at 2 are (3,1,0) and (3,1,1).

For a connection to Section 12 use the residue maps
F(x) = (x1²,x2²,0) + v (x1 x3 + x3²), with v the first or third basis vector.
Both send (1,1,1) to the fixed point (1,1,0). The displayed matrices are the differentials there. Both kill the radial vector (1,1,0). In these examples their images avoid its line except at zero, so the same vanishing distinction holds on the projective tangent quotient. The nilpotent example passes a necessary test only.

## Research, exposition and testing

- Preserve the exact input file, the field and the endpoint convention with every illustration. Compare order-sensitive readouts before collapsing a chain.
- Use the first two scenes as a prediction exercise. Equal scalar answers need not mean equal maps. Reduction modulo a prime can amplify a distinction.
- The next useful tool features would be an ordered branching vertex, a visible-spin mask, and a lookup of exact sector exponents imported as strings from the research scripts. A paired export should record both the question and the answer.

With Node 24 and the Tensor Space 0.2 source directory, run `node --experimental-strip-types verify.mjs /path/to/tensor-space`. This exercises the app's state validator, chain contraction and modular ranks without opening the interface. The checks do not test interactive rendering.
