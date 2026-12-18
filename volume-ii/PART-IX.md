# Part IX · The geometry of compression

[Read separately](Part-IX.pdf) · [Volume II](Volume-II.pdf) · Chapters 76–85 · pp. 1423–1554

The fifth visitor has a shorter relation after the square turns. Can the shorter relation take *more* room? Bring both rows of five integers from Chapter 75. On the first pass, leave the chalk marks in place when the question changes. The same two rows will be measured three ways.

## Three meetings

1. **A place for almost all the length** (76–79). Square the entries and divide by the total. Cover the smallest drawers until the loss would exceed one quarter. Repeat with two copies. Ask for a prediction at a hundred copies before introducing entropy. Have one reader count words and another weigh them. On page 1461, explain why the limiting exponent alone gives a poor estimate for an actual shelf.
2. **Who chooses the coordinates?** (80–82). Use the angle between square roots to compare two lists of weights. Change a sign in the original signal. Explain which experiment can detect it. Then allow the two sides of a matrix to rotate separately. The singular values supply a list of weights intrinsic to that cut. End by undoing a shear after deleting a reading.
3. **Who can undo the move?** (83–85). Draw the seven-vertex tree. Give one group the root and the six differences. Have another group bound the length of the inverse by following paths. Finally redraw the repeated identity as a matrix. Which steps of the tree are legal for a person who can touch only rows?

## Reading the last proof

All rates here are in bits per copy. The allowed error is measured in squared Euclidean length after recovery. With joint integer moves the coefficient rate at conditioning rate α is max(0, H − 2α). A column of the integer inverse gives the obstruction. A tree on each block of equal products attains the rate. The lower bound permits even source-dependent maps. For pure powers the upper bound fixes both the map and reading order before seeing the vector. The stopping point may depend on the signal. Addresses, map description and precision are excluded from the coefficient count.

**Interlude VI, pages 1495–1502.** Stand a unit stick on the desk. Predict the rate of change of the thread before differentiating. Use the diagonal board with entries three and four to find the missing 144. Compute the mean order first by layers, then by angles. Compare the second derivative with Chapter 77.

For a seminar, compare the repeated identity on page 1548 with the simultaneous projections in Chapter 84. A count of local dimensions, a count of retained entries and a count of independent diagonal terms answer three different questions. Ask for the cheapest way to pass between the representations, including the price of reversing the passage.

## Further reading

- [Stanford EE376A lecture notes](https://web.stanford.edu/class/ee376a/files/lecture_notes.pdf) for typical sets and the converse in source coding.
- [Berkeley EE16B, Note 18](https://www-inst.eecs.berkeley.edu/~ee16b/fa21/notes/fa21/note18.pdf) for the matrix approximation setting.
- [Kolda and Bader, Tensor Decompositions and Applications](https://www.kolda.net/publication/koba09/) for multilinear ranks and Tucker approximation.
- [Christandl, Vrana and Zuiddam, Universal points in the asymptotic spectrum of tensors](https://arxiv.org/abs/1709.07851) for the exact transformation questions behind Chapter 85.
- [Working proof and comparison with other integer changes](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Compression-and-integer-recovery). The sharp tree argument is a draft for review. No priority claim is made.

Run **python compression_checks.py** for the finite shelf counts, the angle threshold and the integer examples. These checks do not establish the limiting assertions.
