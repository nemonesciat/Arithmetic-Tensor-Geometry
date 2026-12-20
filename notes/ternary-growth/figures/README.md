# Figures for Papers I–VII

[Open the illustrated guide](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Illustrated-guide-to-the-six-papers). To use [the interactive replay](learning.html), download the HTML file and open the local copy. It contains its own data and does not contact any service.

The eight PDF figures are the vector originals included by the papers. Corresponding SVGs are used on the wiki. Run Tectonic in the parent directory to typeset a manuscript with its figures.

| Paper | Illustration | What to check |
|---|---|---|
| I | [Digit positions](digits.svg) | Align the tail by subtracting 31. Spacing is ordinal. |
| II | [Critical divisor](critical.svg) | In the real chart with Y + Z = 1, 4YZ equals 1 minus the square of Y − Z. The two horizontal lines at d = 0 meet outside this chart. |
| III | [Four regions](cover.svg) | The first qualifying slot takes precedence. The triangle shows the sum-one face at threshold 0.44. |
| IV | [Subtree swap](siblings.svg) | The diagram compares the events on two leaf assignments. The sums require the full calculation in the paper. |
| V | [Unit classes](reference.svg) | The order 1, 5, 3, 7 puts each congruence class modulo four together. |
| VI | [Shrinking candidate set](learning.svg) | One square represents one profile among 256 after the first nine calls. This is one path through a strategy. |
| VI | [Four child probes](corners.svg) | Evaluate the two witness forms at x = y = 1. The diagonal costs agree even though residues change. |
| VII | [Congruence trees](branches.svg) | At three and cap four, count the children below one node at each level. Both trees have 27 leaves. |

## Reproduce

Use Node 24 with a local checkout of [Tensor Space](https://github.com/nemonesciat/Tensor-Space/tree/21c986a). From this folder run

```text
node plates.mjs PATH_TO_TENSOR_SPACE
node check-replay.mjs
```

The first command uses the Tensor Space vector renderer and the interpolation, biquadratic and valuation functions. The arrangement of the panels is specific to these papers. The generator reads the [17-call fixture](../../../companions/visual-proofs/adaptive-17.json), writes [replay data](replay.json) and embeds the same data into the [template](replay.template.html). It checks distinct profiles, the exact surviving matrix, the split at every question and the number of determined readings. The second command tests the replay logic with plain JavaScript objects. Neither check is a proof of optimality.

## Coordinates in the replay

Use row-major order on the three sample vectors (1,0), (0,1), (1,1) in each slot. The first sample is normalized to one. For each other sample the representative is 1 or 3 if odd, and 2 or 6 if even. The two nonpivot odd samples have invisible high bits. The low four bits of the profile index choose a column and the next four a row. On the right the six projective representatives in each slot are (1,0), (1,1), (1,2), (1,3), (0,1), (2,1).

| Calls | Profiles | Measured | Deduced | Still unknown |
|---:|---:|---:|---:|---:|
| 9 | 256 | 9 | 15 | 12 |
| 10 | 128 | 10 | 15 | 11 |
| 11 | 64 | 11 | 15 | 10 |
| 12 | 32 | 12 | 16 | 8 |
| 13 | 16 | 13 | 17 | 6 |
| 14 | 8 | 14 | 18 | 4 |
| 15 | 4 | 15 | 18 | 3 |
| 16 | 2 | 16 | 18 | 2 |
| 17 | 1 | 17 | 19 | 0 |
