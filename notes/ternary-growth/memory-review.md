# Papers V and VI · Review notes

These are AI-assisted review drafts for scrutiny. A targeted literature search found the following overlaps. It cannot establish priority. Equivalent statements under other terminology, especially over finite chain rings, remain possible.

## [V · Pure tensor probes and the cost of a reference](paper-v-memory.pdf)

- **Established at height one.** In the language of minimal codes, zero-set containment reverses support containment. [Bartoli, Bonini and Güneş, Proposition 1.2](https://vbn.aau.dk/ws/portalfiles/portal/737284816/Inductive_minimal_codes.pdf#page=3) record the product result over fields. Iterating it on the one-slot evaluation codes suffices.
- **Close general criterion.** [Chatterjee and coauthors, Proposition 14](https://arxiv.org/pdf/2603.26614#page=9) treat minimality over Galois rings through spans of orthogonal columns. For our columns one still needs to establish the required property for pure products. Search terms included minimal linear codes, Kronecker products, finite chain rings and Galois rings.
- **Review target.** Does an earlier theorem already prove the product case with arbitrary nonprimitive coefficients over a prime-power ring? The specific application to audit is the count for homogeneous operations interleaved with translations from an ideal. If product minimality is established elsewhere, retain the reference calculation as the focus of a short note.

## [VI · Sharp dyadic probes for binary biquadratic forms](paper-vi-probes.pdf)

[Johnson and Patterson](https://math.colgate.edu/~integers/l21/l21.pdf) study projective interpolation for homogeneous integer-valued polynomials. [Shubham](https://doi.org/10.7546/nntdm.2023.29.4.737-751) studies valuation trees for quadratics in two variables. Searches for projective testing sets, valuation profiles, biquadratic forms and the numerical counts found no exact match for the sharp fixed probe minima and profile counts. Please check adjacent work on separating polynomial evaluations over residue rings.

From [companions/visual-proofs](../../companions/visual-proofs) run the following in PowerShell 7.

```powershell
python memory.py
node count-memory.mjs
Add-Type -Path ./DirectProfiles.cs
[DirectProfiles]::Count()
```

All three gave 2,886,742. Python computes ranks and JavaScript enumerates perturbations. C# evaluates all 134,217,728 arrays directly. All use the same 36-point grid. Check the sufficiency proof separately, especially the lift of an odd multiple of a representative and the treatment of even inputs. The lower bound applies to fixed queries.

## Paper VI draft 2 · Adaptive observation

The new claim is an exact deterministic worst-case query count for unrestricted integer binary biquadratic coefficients. A targeted search for adaptive valuation queries and polynomial interpolation did not identify a matching theorem. Priority remains unverified. Please check the four-element fibres, the preserved common subgroup and the third constant query separately. Fixed-list isolation at each higher precision is a separate lower bound.

From the visual proofs directory run

```text
python adaptive.py
node replay-adaptive.mjs PATH_TO_TENSOR_SPACE
```

[adaptive.py](../../companions/visual-proofs/adaptive.py) represents the candidate set by a base vector and subgroup generators. A least-valuation generator solves each new congruence. Subtract its multiples from the remaining generators and retain its period multiple to generate the new kernel. The script checks full grids through cap six for the listed examples and the shifted sets through cap nine. Use `--export` to regenerate [the fixture](../../companions/visual-proofs/adaptive-17.json).

[replay-adaptive.mjs](../../companions/visual-proofs/replay-adaptive.mjs) uses Node 24 with [Tensor Space](https://github.com/nemonesciat/Tensor-Space/tree/2f4a4eb). It replayed the 17 questions and enumerated all 65,536 arrays with one specified parity pattern and pivot, obtaining 16,384 profiles of multiplicity four. This checks a finite instance. Neither program searches all decision trees.

[Adaptive.lean](../../lean/ATG/Adaptive.lean) checks the constant-cost divisibility tests, toggle, quadratic root choice, tangent parity and final arithmetic. The determinant, cardinalities and adversarial decision-tree argument are written proofs.

## Lean scope

Run `lake build ATG` in [lean](../../lean). Read [Memory](../../lean/ATG/Memory.lean) and [MemoryPapers](../../lean/ATG/MemoryPapers.lean) together. The latter adds four checked statements.

| Lemma | What it proves | What remains outside that lemma |
|---|---|---|
| `proportional` | Bilinear zero containment with first pivot one | Content reduction, flattening induction, state count |
| `liftsThree` | Equal capped readings survive congruent increments divisible by four | Passage from polynomial coefficients to the increments |
| `isolatedTable` | The separating condition on 256 representatives | Lifting and moving the cell |
| `histogramTotal` | Weighted sum and 22-bit bounds | Generation of the histogram |

The manuscripts supply written proofs and label the computer-assisted step. Neither manuscript is fully formalized.
