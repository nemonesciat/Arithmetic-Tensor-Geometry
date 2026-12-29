# Volume III · A probable record and a winning strategy

[Research map](Research-map.md) · [Paper LXXIX](../notes/heavy-paths/paper-lxxix.pdf) · [Proof ledger](../notes/heavy-paths/README.md)

Suggested companion to the observation and synchronization lessons. The objective is to distinguish an observation available separately in every experiment from a rule that works through the entire sequence.

## Draw a tree before defining entropy

A player tosses a biased coin. The left branch has mass 0.6 and the right 0.4. An opponent chooses a reply. Regardless of that reply, the left branch then divides 60–40 and the right continues deterministically.

| First move | First mass | Heaviest complete record |
|---|---:|---:|
| Left | 0.60 | 0.36 |
| Right | 0.40 | 0.40 |

Suppose worst loss is at most 0.38. It cannot include the record of mass 0.40. Taking the locally heavier branch would miss this certificate. A complete record has mass given by a product. Its negative base-two logarithm is a sum of information costs. In a longer game, a player's minimization of worst total cost must allow the next reply to depend on the whole history.

## Put the quantifiers on the board

1. Fix one behavioral policy. For every pure opponent and finite horizon some transcript has mass at least q, with q positive and independent of both.
2. Keep histories of weight at least q. At the player's moves there are at most floor(1/q) surviving children. An opponent may have countably many choices.
3. If any horizon fails the safety recursion, one opponent defeats the mass test at that horizon. Otherwise nested finite sets of viable moves have a common member. Taking the least such move at each history protects q forever.
4. Decreasing cylinders converge to one play. If q exceeds the policy's worst loss, this play must win.

For a concrete distinction between measurement and play, fix every other pair of digits in a random recording. The resulting set can be null while the free pairs still encode arbitrary play. A first player to violate the fixed digits can be declared the loser. This is why the choice of reference law matters.

## Foundational caution

AD concerns winning strategies in length-omega games of natural numbers. Universal measurability asks for membership in every completed Borel probability law. Section 5 gives an equivalence over ZF + DC only by adding a strong strategic condition. Paper XLIV's measurable-volume obstruction supplies no such condition. Section 6 explains why even a countable panel of fixed measures cannot replace the universal quantifier. Keep the Lean safety lemmas separate from the foundations of the written argument.
