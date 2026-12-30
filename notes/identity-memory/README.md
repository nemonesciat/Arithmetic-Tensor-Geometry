# CVIII · What can an algebra forget?

[PDF](paper-cviii.pdf) · [TeX](paper-cviii.tex) · [Lean](../../lean/ATG/IdentityMemory.lean) · [Volume III](../../volume-iii/Identity-memory.md) · [Frozen Qwen pilot](Pilot.md)

A list of signed terms suffices to evaluate a subtraction expression. The same list can represent different trees that disagree after an edit. A small extra record preserves the missing structure. The second half of the paper instead fixes the tree and varies the tensor rank. See §7 for priority and credit, including Walter Henrique Alves da Silva's [A Geometrical Theory of Communication](https://github.com/faltz009/geometrical-theory-of-communication), the motivation for CVI and this follow-up. These are review drafts.

## Try the record

Run `python record.py` in this directory. Give it one JSON object on stdin. To store a tree use

```json
{"source":"a-(b-(c-d))"}
```

Save the returned record. Later change gap 1 from subtraction to addition by submitting

```json
{"record":{"leaves":["a","b","c","d"],"signs":"+-+-","hints":[4]},"plus":[1]}
```

The terms now read a+b−c+d. Replacing 4 by 3 selects the other valid history, ((a−(b−c))−d), giving a+b−c−d after the same edit. Hints are required evidence, never guess them. Missing or incompatible probe counts raise an error. A consistent substitute history cannot be detected by the record alone.

The interface accepts two to 128 leaves, variable names or unsigned integer literals, with binary subtraction. Gap numbering follows left-to-right operator order starting at 1. Index positions refer to occurrences even when variable names repeat. The tool parses the expression without executing it. Its output is an ordered list of signed leaves, suitable for a downstream symbolic evaluator. JSON overhead can exceed the size of the source. The theorem counts observations.

## Reproduce the mathematics

Run from this directory with Python 3.12, assertions enabled. Only support.py needs NumPy. The lift uses Node.js with no packages.

| Command | Result and scope |
|---|---|
| `python trees.py` | Ordered subtraction through 12 leaves. See [table](trees.txt). |
| `python probes.py` | All multiplier orders 1 through n for n up to 10. Tests preset plans and baseline-dependent colours. Independent adaptive minimax through n=8 and through n=10 for subtraction. |
| `python test_memory.py` | 66,196 recoveries and 66,196 edited comparisons with a recursive evaluator. |
| `python precision.py` | 17,576 tree/precision pairs. Checks the zero-probe unit criterion and all intervention widths up to the first separating one for the nilpotent multiplier. |
| `python support.py` | Exhaustive binary support under XOR convolution. See [results](support.txt). |
| `node lift.js` | Regenerate all 1,048,576 binary witnesses in memory and pass them to verify.js for direct evaluation and 24-row Jacobian checks in dimension six. Throws on any failure. |

The search verifies five base coordinates plus a repeatable extension. Section 6 explains why the repeated tail is linear and how to raise precision one bit at a time. The finite run checks the hypotheses of that argument. It does not enumerate all dimensions or precisions.

## Formal scope

From lean run `lake env lean ATG/IdentityMemory.lean`. Checked with Lean 4.24.0 directly against the local pinned mathlib oleans. All eleven axiom reports are free of placeholders and use at most propext, Classical.choice and Quot.sound.

* exactCode and safe give the finite fibre criterion and the zero-cost test. twoTerms combines a surjective defect and a base reset.
* doubleSwap, minor, missed, doubleAssoc and cancellation work with explicit coordinate multiplication over commutative rings. missed assumes a nontrivial ring.
* colourPlan and disjointBound prove the counting steps given separation and disjoint witnesses. depthSeparation proves the clipped-depth criterion.

The interval and tree arguments, application of Gordon’s result, and the higher-dimensional lifting proof are manuscript deductions. The binary certificate runs outside Lean. No end-to-end Lean claim is made.
