# Interaction tensors

[Research catalogue](../../RESEARCH.md) · [Review brief](REVIEW.md) · [Four-party proof files](04-arithmetic/proof/)

These four studies have their own numbering. The main ATG paper numbers are unchanged.

| Study | Manuscript | Reproduction |
| --- | --- | --- |
| 1 | [Interaction tensors and cohomological lifting](01-interactions/Interactions.md) | [Integral tensor trains](01-interactions/train.py) · [Checks](01-interactions/verify.py) · [Results](01-interactions/checks.txt) |
| 2 | [Adjacency, interaction and locality](02-locality/Locality.pdf) | [Source](02-locality/locality.typ) · [Checks](02-locality/verify.py) · [Results](02-locality/checks.txt) |
| 3 | [Admissible contraction](03-admissible/Admissible.pdf) | [Source](03-admissible/admissible.typ) · [Checks](03-admissible/verify.py) · [Clique construction](03-admissible/clique.py) |
| 4 | [The arithmetic of positive realization](04-arithmetic/Positive.pdf) | [Source](04-arithmetic/positive.typ) · [Certificates and scripts](04-arithmetic/proof/) · [Replay instructions](04-arithmetic/README.md) |

## The four-party question

Study 3, §6 gives the minimum uniform sample size for the complete graph at its Bell-locality threshold. Study 4, Theorem 3 proposes exact values for the two costs left open there. At four sites and visibility one quarter, the claimed minima are 47 deterministic assignments with arbitrary positive weights, 24 shared states with independent private randomness, and 64 equally likely deterministic rows.

The upper witnesses are printed on pages 6 and 11 of Study 4. Its computer-assisted exclusion of smaller real-weight supports is the principal subject of [independent review](REVIEW.md). The claims have not been independently verified or formalized in Lean.

## Running the studies

Use a working copy and Python 3.10 or newer with assertions enabled. Run each script in its own study directory. Study 1 uses SymPy 1.14.0 and writes a depth table. Studies 2 and 3 use the Python standard library. Run both verification scripts in Study 3. The full Study 4 replay also needs Rust and a linker. Run the scripts sequentially in a writable copy of its proof directory. No network access or numerical optimizer is required for the replay.

Ben Krueger directed and curated the investigations. OpenAI Codex developed the arguments, exposition and verification programs. These manuscripts are research drafts.

[Text and figures · CC BY 4.0](../../LICENSE) · [Code · MIT](../../LICENSE-CODE)
