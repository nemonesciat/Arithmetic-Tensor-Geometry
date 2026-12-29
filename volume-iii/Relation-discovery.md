# Learning a relation from an invariance requirement

[Paper LXXXVIII](../notes/relation-discovery/) · [TensorScript example](../notes/relation-discovery/interaction.tsr) · [Generated laws](../notes/relation-discovery/GeneratedLaws.lean)

Follow [Improving discovery](Discovery-guard.md) with a change of question. Instead of asking which expression deserves a shorter name, specify what a relationship must ignore. If adding a scalar identity to either action must be invisible, an expression aXY + bYX must have a + b = 0. Normalize a to one. The result records precisely the difference between the two orders.

## A diagram in three panels

1. Draw two routes labeled XY and YX. Subtract their endpoints in matrix space. Reusing this operation on three inputs gives a three-term dependence.
2. Draw the two-by-two upper and lower unit shears. Their bracket has diagonal entries 1 and −1. Its square has trace two. Every nested bracket has trace zero. Multiplying two relations reveals a direction missed by nesting them.
3. Draw a loop at 1, a step to 2, a loop at 2 and a step to 3. These four matrix units isolate one ordering. In degree four a scalar reading on this path reveals a genuine expression invisible on all two-by-two matrices. In degree five use the path once for each deleted input to eliminate five false positives.

Distinguish three questions throughout. Does the expression have the desired symmetry? Is it visible on this instrument? Can the available readings identify its coefficients? The answers depend on different ranks. The paper gives a finite example where random dense tests matched the designed probes and sparse random tests failed.
