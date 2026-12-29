# What supplies the ruler?

[Paper LXXXIV](../notes/preservation-price/paper-lxxxiv.pdf) · [Evidence](../notes/preservation-price/README.md)

Place after minimal predictive representations (XXXVII), with a return to the Frobenius examples (LXI). Start with three drawings.

1. Mark 0, 1/2, 1 along an interval. Draw them again at 0, 1/4, 1. The same labelled states predict the same readings. Continuity allows both rulers. An operational task decides which distances matter.
2. Draw the residues of 0 through 11 in rows modulo 4 and columns modulo 6. Each row meets three columns and each column meets two rows. Converting either way needs alphabets of sizes three and two respectively. Their log prices add to log 6. Product additivity and monotonicity in alphabet size explain the prime weights. Without the latter assumption unit prime prices are also possible.
3. Draw a 13 by 13 incidence board for the projective plane over the field of three elements. Shade four entries per row. Rational translation reads four inputs and its inverse thirteen. Modulo two the nine unshaded entries give a translation with nine reads in each direction. Allow only powers of three as denominators and it takes nine and thirteen. On the same two sets each operation separately admits a one-read relabelling. Requiring all operations to respect one translation creates the gap.

The third price counts direct coordinate access, the second counts messages. A common logarithm does not identify the resources. Compare [Sharma and Bhardwaj](https://arxiv.org/abs/2612.32411) on predictive topology and [Sutherland](https://arxiv.org/abs/2104.01956) on arithmetic equivalence.

## A frozen attention head

For query (x,y) on the unit circle use keys (1,0), (−1,0) and values 1, −1 with unit temperature. The softmax average is tanh(x). A fixed reflection is invertible. The fold (x,y) ↦ (|x|,y) instead identifies pairs and maps the circle onto a closed semicircle, homeomorphic to an interval. Every task depending only on |x| and y survives. No decoder can recover sign(x) from the folded state for both members of a nontrivial pair.

[Run the illustration](../notes/preservation-price/check.py) on 256 evenly spaced half-step angles. Identity, reflection and fold give 128, 128 and 256 matches to tanh(|x|), and 256, 0 and 128 matches to tanh(x), at tolerance 1e−12. The continuous formula establishes the topology. The finite sample alone cannot do that.

For a protected decoder with Jacobian J, a displacement v has squared first-order output cost vᵀJᵀJv. Its null directions permit first-order motion. A finite step requires rechecking the decoder. A full-rank square Gaussian map almost surely preserves ambient topology. Snapping to lattice points creates cells and discontinuities. Random signs redrawn each time require a stochastic model.

A future frozen-model experiment should pair paraphrases with matched sign-sensitive controls, fix the layer and intervention before evaluation, compare with random directions at the same norm, and log protected failures independently. Consult [Li et al. on inference-time intervention](https://arxiv.org/abs/2306.03341) and [Naitzat, Zhitnikov and Lim on network topology](https://arxiv.org/abs/2004.06093).
