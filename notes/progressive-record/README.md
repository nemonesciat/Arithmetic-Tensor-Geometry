# CV · What should a proof retain?

[Review draft](paper-cv.pdf) · [TeX](paper-cv.tex) · [Lean](../../lean/ATG/ProgressiveRecord.lean) · [Volume III](../../volume-iii/Progressive-record.md)

## What was checked

Run `lake build ATG.ProgressiveRecord` under lean/ using the repository toolchain. The module built under Lean 4.24.0. The printed checks of progressive, ledger and mass use only propext, Classical.choice and Quot.sound.

* Theorem 1. The declaration worst_future proves the extremal identity given the triangle and self-cost laws. The declaration ledger proves telescoping for natural prices assuming stage balance. Operational composition, monotonicity and the nonnegativity arguments are on paper.
* Theorem 2. The declaration mass proves the counting step for partitions and given per-leaf bounds. The affine-fibre bound, trimming, randomized extension and matching encoder are manuscript arguments.
* Theorem 3. The key existence lemma progressive is fully formalized. Given arbitrary codimension-k spaces A(k) in a finite vector space, it constructs nested dimension-k spaces P(k) with P(k) + A(k) equal to the whole space for each k. The passage from this flag to an ordered encoder and its performance is on paper.

Use Python 3.10 or later with assertions enabled and run `python check.py` here. The script uses no external libraries.

* In dimension three over F₂ it checks 32,512 pairs of a weighted spanning menu and a record subspace. Each nonzero form is absent or priced at one or two. For one choice of optimal sets per dimension the test searches for a common order meeting every prefix/rank combination.
* It solves 704 games using coordinate probes, trying all 256 functions of the three input bits into a one-bit memory. Recursion permits distinct adaptive subtrees after each observation and a most frequent record guess at any leaf. The score agrees with the uniform bound in each game.
* The nine-coordinate case directly checks the supports and recovery prices 9, 6, 3, 0. These finite checks do not establish the universal theorem.

## Attribution and scope

Ben Krueger directed the inquiry. OpenAI Codex supplied the arguments, manuscript, code and formalization. The references in the paper distinguish standard generalized weights and related data structures from the proposed joint prefix statement. No novelty certification or external peer review. The model prices probes with fixed tariffs. It gives no claim about the running time of finding optimal sets or the storage cost of arbitrary formal proofs.
