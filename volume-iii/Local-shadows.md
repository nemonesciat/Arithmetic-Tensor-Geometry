# XCII · What has to cross an interface?

[Draft, pp. 1–9](../notes/local-shadows/paper-xcii.pdf) · [Reproduction](../notes/local-shadows/) · [Previous note](Reciprocity-price.md)

**Placement.** Follow the discussion of transporting decision trees with the question of whether a measurement survives composition. Use a common coordinate frame until the last step.

1. A derivative transports infinitesimal arrows. Its determinant transports signed full volume. Along a flow integrate the trace of the velocity derivative and exponentiate to get the volume factor. A translation already shows why position is missing.
2. Draw (2,1) and (2,−1) entering the same two shears. Add head to tail, then tail to head. Label the outputs (5,3) and (3,1). Hiding the incoming sign changes neither coordinate length but changes the next observation.
3. Expand to all labelled coordinate minors. Draw a support graph and a cycle with its two alternating matchings. Only the relative sign of the two terms is visible. Internal signs survive after cancelling the external frames. The sharp worst case is (n−1)d extra bits for d interfaces of width n.
4. Apply the product formula to one nonzero rational minor before taking maxima. For integral invertible A the order-k height is the logarithm of the product of the top k singular values divided by the gcd of the k-minors. Compare diag(1,4) with twice the identity. Changing the tensor cut changes which minors are measured.
5. Iterate the two possible 2 by 2 blocks. Draw growth at rates φ and φ² under the same local volume data. The single-column decoding argument uses unbounded precision.
6. End on the [jet filtration definition](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/Shtukas/Defs.lean#L221-L230). On a log axis draw a bar from log 2 to log 6, open on the left. A small dilation compares two samples one tick apart. The difference is +1 just after entry and −1 just after exit. Accumulating reconstructs the weighted dimension profile. Swapping two independent lines without changing dimension makes visible the distinction between a net shift and a relative position.

**Editorial boundary.** Integers already index the filtration. The ratio 6/2 was chosen, and a real endpoint ratio need not be prime. Introduce local integrality separately by testing a single rational against every prime. Compare the larger space of compatible residues with no rationality requirement.
