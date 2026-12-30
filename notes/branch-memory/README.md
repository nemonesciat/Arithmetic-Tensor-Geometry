# CIX · What the reverse product remembers

[Review draft](paper-cix.pdf) · [TeX](paper-cix.tex) · [Lean](../../lean/ATG/BranchMemory.lean) · [Volume III](../../volume-iii/Branch-memory.md) · [Frozen results](results.txt)

The extra information gained by reversing a product plus the information invisible in both orders equals the original cancellation loss. Sections 2–3 classify the possible dimensions at one fixed multiplier. Section 4 uses a three-coordinate example to carry one history bit for a later operator edit.

## Run the native program

Use Node 24 and a local checkout of [TensorScript](https://github.com/nemonesciat/TensorScript/tree/143c758bec03d2b97e689f5569cfd74be3fe0207). The tested revision is 143c758. From this directory, substitute its path for TS below.

```sh
node TS/src/cli.mjs run memory.tsr
node replay.mjs TS run.jsonl
python check_reader.py TS
```

[memory.tsr](memory.tsr) is a standalone TensorScript program. X stores (7,5,h), with h the branch. The product tensor T contracts against U on opposite sides. Its scalar difference recovers h. P,Q,S are signs at gaps 1,2,3. The example changes gap 1 and returns 7. Change the last coordinate of X to 0 to get −7 with the same first reading and the same original value. The bit is supplied at write time. The algebra cannot regenerate it after disposal.

[reader.mjs](reader.mjs) consumes the ASCII subset of the longer [CVIII records](../identity-memory/README.md) as JSON lines. Run `node reader.mjs TS` and send, for instance,

```json
{"record":{"leaves":["a","b","c","d"],"signs":"+-+-","hints":[4]},"plus":[1]}
```

TensorScript reads each endpoint bit. The JavaScript host validates the format, reconstructs the stack and emits signed leaves. The host still handles variable-length loops. Use CVIII record.py to produce records. The test compares 588 cases against recursive evaluation through seven leaves. The direct four-leaf test covers 144 cases and checks all 48 one-bit experimental prompts term by term.

## Audit

From this directory use Python 3.12 with assertions enabled. No inference is needed for these checks.

```sh
python profiles.py
python audit.py run.jsonl
python challenge.py challenge.jsonl
```

The panel is frozen in [experiment.py](experiment.py). The columns in [run.jsonl](run.jsonl) give tuple index j, global sign m, branch h, gap g, condition arm, visible expression expr, padding count pad, probability p of + among the two choices, and evaluated tokens n. The independent evaluator parses the displayed arithmetic with a restricted AST. It never runs model code. Compare the source sign with the visible one before interpreting a wrong answer. The flat record uses a fixed default branch. Repeat sends the identical request. Flipped deliberately uses the wrong bit. The experiment uses Python for encoding and decoding. TensorScript independently replays the one-bit calculations. No activation or parameter was changed.

For fresh inference the sibling [CVIII CPU harness](../identity-memory/cpu/isolated.py) takes local ATG_LLAMA_BIN, ATG_GGUF and ATG_ADAPTER environment variables. Run `python -I experiment.py NEW_DIRECTORY` on Windows with the same model and server settings as Section 5. Use an empty directory for a new run. An interrupted run can resume from a matching prefix. Records contain only synthetic arithmetic and probabilities.

## Evidence boundary

Lean 4.24.0 and the pinned Mathlib oleans checked eight declarations. From lean run `lake env lean ATG/BranchMemory.lean`. The finite-monoid argument, boundary implications, additive exchange, three-coordinate readings, nonassociativity and edit polynomial are formalized. No placeholder axioms appear. The classification, including its all-dimension constructions, is a manuscript result. Priority remains open. See the draft for references and credit.
