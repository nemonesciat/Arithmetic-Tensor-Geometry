# Generation, evolution and observation

[Volume III programme](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Generation-evolution-and-observation) · [TensorScript workshop](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Experiments-for-TensorScript)

Run `python checks.py` with Python 3.10 or later. It tests a signed nonassociative algebra on a 13-vertex graph, all retained rows of the cyclic mask, the two multipliers at each nontrivial nineteenth root and 39 integer specializations. The specializations use the third variable zero to avoid incidental cancellation. They illustrate the polynomial statement. They do not establish it.

From this folder, with Node 24 and a TensorScript 0.5 checkout, run

```sh
node --experimental-strip-types /path/to/TensorScript/src/cli.mjs run path.tsr
node --experimental-strip-types /path/to/TensorScript/src/cli.mjs run split.tsr
```

The [Lean module](../../lean/ATG/VisibilityProgramme.lean) checks edge composition and its converse on increasing labels, the orbit offsets, two multiplier identities and the cap comparison. Run `lake build ATG` from the Lean directory. The filtration construction, Fourier argument, valuation induction and infinite limits are written proofs for review.

- [Generation by pure deletion](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Generation-by-pure-deletion)
- [Which refinements preserve transcendence](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Which-refinements-preserve-transcendence)
- [The first visible digit of a perturbation](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/The-first-visible-digit-of-a-perturbation)
