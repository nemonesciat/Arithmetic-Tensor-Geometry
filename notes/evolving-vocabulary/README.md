# LXXXV · How much should a mathematical language remember?

[Review draft](paper-lxxxv.pdf) · [Source](paper-lxxxv.typ) · [Lean](../../lean/ATG/EvolvingVocabulary.lean) · [Volume III](../../volume-iii/Evolving-vocabulary.md) · [Pinned TensorScript implementation](https://github.com/nemonesciat/TensorScript/tree/4cb5001ed127aee00788d1600d69f428d3296c91/tools/vocabulary)

Ben Krueger proposed the question and directed the work. OpenAI Codex developed the proofs, software, experiments and text. No model training or inference.

## Reproduce

In the linked TensorScript checkout run the two CSV commands in the tool README using Node 24. Compare with [paired.csv](paired.csv) and [fresh.csv](fresh.csv) after normalizing line endings. From this folder run the following with Python 3.

    python summary.py paired.csv
    python summary.py fresh.csv

Columns are workload, policy, percent solved, expanded steps per query, loss per query, loss including setup per query, mean subset states per batch, mean retired words per batch and number of seeds beating Frozen on loss including setup. The long label denotes 1,024 requests in paired and 4,096 in fresh. The latter uses distinct seeds after exploratory design changes. Neither run is a preregistered evaluation. Comparisons are paired within a row group of seed, regime and epoch. Each policy faced 851,968 scored requests across both files.

The active bank is ordered and dot-separated. Loss assigns six units to each miss even if the bank was empty. Add setup to spent instead to count table operations alone. All policies have equal caps. Costs exclude host scheduling and independent audits. The alternation failure and the zero-hit control matter as much as gains on persistent blocks.

## Check the mathematics

From the book's lean directory run lake build ATG. The module proves separates_iff, constants, minimum, five and two_cells. The adaptive adversary and finite-order recurrence are manuscript arguments. No claim that two cells validate arbitrary tables. For background see [operation invention](../operation-invention/).
