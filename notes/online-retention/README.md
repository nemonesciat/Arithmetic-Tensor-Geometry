# CVII · What can an observer safely forget?

[Five-page review draft](paper-cvii.pdf) · [TeX](paper-cvii.tex) · [Lean](../../lean/ATG/OnlineRetention.lean) · [Volume III](../../volume-iii/Online-retention.md)

## Use the binary implementation

Run `python -B retain.py` from this directory. No dependencies. Python 3.10+. An integer mask 1 selects the low bit, 2 the next and 3 their parity. A row carries its public mask and one private bit. A menu pairs each fresh probe's price with its mask.

```python
from retain import retain, finish

menus = [[(1, 1), (9, 2)], [(9, 1), (1, 2)]]
left = retain([(1, 0)], 1, menus)
right = retain([(2, 1)], 1, menus)
saved = retain(left + right, 1, menus)
assert saved == [(3, 1)]
assert [finish(saved, m, 2) for m in menus] == [(1, [1]), (1, [2])]
```

To ingest another batch, call retain on the concatenation of the summary and new observations with unchanged menus and equal or smaller capacity. To combine two compressed sources respect both prior capacities. Inputs must be consistent on one fixed binary state, with masks in its declared dimension and spanning menus. Row labels must be public and independent of values. The routine does not validate every assumption. It recomputes ranks directly for clarity. Computational time, mask storage and workspace are outside the price.

## Verification

* Under lean/ run `lake build ATG.OnlineRetention`. The module passed with Lean 4.24.0. The general finite-field result several constructs one simultaneous summary space for any family of at most q monotone chains with a common finite index range. Chains can be padded. The theorem escape proves the finite union bound. For a single chain selectRows retains an actual subset of generators. Tracks.full gives the rank expression. Tracks.insert, Tracks.merge and Tracks.trim prove the threshold-by-threshold preservation statements. Printed axiom checks use propext, Classical.choice and Quot.sound.
* The operational offline price, arbitrary encoder lower bound, streaming induction, schedule counterexample and growing-target separation are manuscript arguments. The Python program is independently written and has no formal refinement proof.
* Run `python -B check.py` with assertions enabled. We compared the actual completion bill to direct enumeration of fresh purchases and saved rows from the full history span. The binary three-dimensional tests included 10,160 stream prefixes over menus with scalar prices one and two. Two-schedule tests used all 21 complete flags with successive basis prices 1, 3, 6, every unordered pair including repetitions, all pairs of history subspaces and every 0 ≤ output capacity ≤ input capacity ≤ 3. All 314,160 cases passed. The tests use a fixed state for value consistency. Prices depend only on public labels.
* Separately all 16 one-bit encoders miss a three-schedule optimum. At block sizes 3 and 4 the 32 checks verify the collision-family size and informed parity retention for every initial encoder. The decision-tree counting step is on paper.

This is a finite exact recovery model. No neural model was trained or evaluated. The literature and credit statements in the paper apply to this package. The common-complement threshold is classical. Priority for this particular operational synthesis is open.
