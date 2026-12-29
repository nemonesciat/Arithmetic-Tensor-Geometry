# XCI · What does reciprocity preserve?

[Review draft](paper-xci.pdf) · [Source](paper-xci.typ) · [Lean](../../lean/ATG/ReciprocityPrice.lean) · [Volume III](../../volume-iii/Reciprocity-price.md)

Ben Krueger supplied the research direction and question. OpenAI Codex developed the proofs, code, experiments and manuscript. Theorems 1 and 2 are independent of the proposed higher-rank proof. The missing-prime example compares different access policies. No separation is claimed between matching local answers at identical prices.

## Decision experiments

Run with Python 3.10 or newer, assertions enabled, no dependencies.

```sh
python prices.py
python parity.py
python extended.py
```

Compare the first two outputs with [prices.csv](prices.csv) and [parity.csv](parity.csv). Prices are exact products of primes until forming logarithmic ratios. The first test includes the trivial character and seven nontrivial ones. It compares all 127 nonconstant Boolean tasks up to complement. The second enumerates coordinate-plus-parity submenus. The third prints 34501, 34961, 12697 with negative sets {2,7}, {3,7}, {5,7} respectively among primes below 30. In that instance every later prime already exceeds the identification budget.

Run `lake build ATG.ReciprocityPrice` in the pinned lean directory. The public declarations compile, universal and invariant handle adaptive simulation for Boolean probes and natural budgets. forced charges a distinct indispensable query for each specified rival. The arithmetic realization and real-valued cost comparison are written proofs.

## Import retrieval without training

Download the [pinned archive](https://codeload.github.com/constantterm/gln/tar.gz/9924a353b78b2920c20fdf585ae0e302d6206451) of the anonymous [constantterm/gln source](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/README.md) to a scratch directory as gln.tar.gz. See its [Apache 2.0 license](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/LICENSE). Use fresh output names. The indexer reads member bytes without extracting or running third-party code.

```sh
python imports.py gln.tar.gz --tasks tasks.jsonl
python sibling.py gln.tar.gz tasks.jsonl
```

Compare [summary](census.txt). The target field is the answer key. Withhold it and the stored rankings from any evaluated system. screened_names are optional header matches, unused by these baselines. No source archive or third-party proof text is redistributed here. No proof assistant validated the import graph. The [independent MIT report](https://math.mit.edu/~drew/gln/) is a separate check of the formal submission.

These scripts generate file-level retrieval tasks, not verified mathematical demonstrations. Before evaluating a prover, split elaborated declarations by mathematical dependency, block descendants and duplicate formulations, test with opaque names and isolate the Lean checker. The pilots here used neither Qwen nor training.
