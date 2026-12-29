# LXXXIV-B · When does inventing an operation make discovery cheaper?

[Paper](paper-lxxxiv-b.pdf) · [Source](paper-lxxxiv-b.typ) · [Lean](../../lean/ATG/OperationInvention.lean) · [Volume III](../../volume-iii/Operation-invention.md) · [Initial data](paired.csv) · [Fresh seeds](holdout.csv)

Review draft. LXXXIV already covers preservation prices. Ben Krueger proposed the investigation and directed the work. OpenAI Codex developed the mathematical arguments, formalization, experiments, implementation and text. No priority claim.

## A two-task example

The local ATG-Prover 0.21.0 server exposes atg_invent and atg_invent_sequence. For the sequence tool use [example.json](example.json) as the complete argument object. From this directory, Python 3.10+ also works without an MCP client.

```python
import json
from invent import sequence
with open("example.json") as file:
    data = json.load(file)
for mode in ("base", "grow"):
    r = sequence(**data, policy=mode)
    print(mode, r["solved"], r["total_spent"], r["library"])
```

The cap is 500 per problem. Fresh enumeration solves one task. Growth solves both for a total of 263 charged steps. Raise the per-task cap to 10,000 to see both finish. Fresh enumeration then spends 9,852. This development example was selected to illustrate reuse.

## Interface and interpretation

- Each sensor and target is a vector of residues 0 through 4 over the same 1 to 64 states. Optional extra vectors are candidates for additional observations. Up to eight vectors in each menu. A collision yields a pair of indices. The smallest additional separating subset is selected exhaustively before search. This purchase count is separate from arithmetic work.
- A code instruction [op,i,j] appends the sum, difference or product for op 0, 1 or 2 respectively. Register zero is one. Initial inputs are the supplied sensors followed by purchased extras in returned order. Return register identifies the output, including direct input answers. A library entry uses just two input registers in addition to one.
- The sequence handler passes the library between up to eight tasks. For subsequent calls pass the returned library explicitly. Entries are lists of instructions, held as data. Neither tool writes files or changes weights. To integrate elsewhere, register invent.schema(tool) and invent.sequence_schema(tool) with handlers invent.solve and invent.sequence.
- Status verified means replay on the supplied finite table. Status impossible includes a witness pair even after all offered extras. Status budget leaves the question of finding a short program open. Code equivalence in the library means functional equality over all 25 ordered field pairs. A problem fit on fewer points has no implied generalization.
- Base ignores prior programs. Frozen uses any supplied library without growing it. Replay checks whole imported proposals before ordinary enumeration. Grow attempts admission and uses prior intermediates. Fallback reserves a quarter of a nonempty-library search for growth before a possible fresh restart. The benchmark explicitly seeds frozen and replay once through growth, charging for that step.

## Checks and study design

Run `python -I test_invent.py`, `python -I benchmark.py` and `python -I holdout.py`. The latter two regenerate the two CSVs. Each row is a paired task with seed, family, zero-based stage and policy fields. A policy column is one on verified success. Suffix spent counts actual instruction charges, charged assigns failures the full cap, reuse records template provenance, admit records successful insertion and size is the retained library length. Holdout records capped costs and fallback restarts. The task generator and seeds reconstruct all vectors. No neural inference or training.

All policies receive the same 768-step ceiling on each task. This unit prices one arithmetic operation on a 25-element vector. It includes verification and library expansion, excludes Python overhead, hashing, sensor choice and storage, and cannot be read as elapsed time. The hard shift panel had no follow-up successes. The shallow control was added after that observation. The quarter-budget fallback was chosen after examining those panels, then tested on new seeds from the same generators.

From lean run `lake build ATG.OperationInvention`. Theorem ATG.OperationInvention.complete gives an equivalence for unbounded expressions with constants, addition, subtraction and multiplication over the field of order five. The proof uses interpolation. The payback theorem is arithmetic. Neither checks the Python implementation or benchmark. Each successful benchmark answer was independently replayed with a scalar interpreter.
