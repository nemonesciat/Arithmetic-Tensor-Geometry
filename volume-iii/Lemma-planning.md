# How a path becomes a reusable proof

[Paper LXXXIX](../notes/lemma-planning/paper-lxxxix.pdf) · [Evidence and code](../notes/lemma-planning/) · [Previous lesson](Relation-discovery.md)

Put this after relations between operations. Draw two rows ending at distinct targets. For L add the second coordinate to the first. For R add the first to the second. Work modulo 11.

```
(4,10) → (4,3)  → (4,7) → (0,7)
(6, 4) → (6,10) → (6,5) → (0,5)
          R          R       L
```

Read both rows as one formula. RRL sends (x,y) to (3x+y,2x+y). Symbolic expansion gives a proof valid for any commutative ring. A planner can use this formula to jump forward, or subtract coordinates in reverse order to propose a predecessor. Require an exact meeting and replay every letter.

## Three prices for the same identity

1. The archive pays two compositions once. Each use saves two action tokens.
2. The graph gains an edge. Shortest distances can only decrease.
3. The planner has another edge to inspect. If the goal is (2,1) from (1,1) and only one attempt is allowed, trying RRL before L loses the solve.

Diagram for the next spread — draw LLRR with the middle LR shaded. LL and RR each conflict with that middle interval, yet together cover the word. The gain of a lemma depends on the rest of the library.

## Reading the evidence

A repetition gate gained 70 solves on stable streams and lost 166 after a shift under the same priced allowance. The two streams are indistinguishable at the commitment point. A follow-up should choose how long to keep a shortcut active using only subsequent successes and wasted probes.

Frozen state vectors provided weak guidance. Next test a backward predictor that returns several possible predecessor states. Charge each proposed predecessor against the same exact verification allowance. Measure the fraction retaining at least one feasible suffix and compare with ordinary reverse expansion. No learned transition model was trained here.
