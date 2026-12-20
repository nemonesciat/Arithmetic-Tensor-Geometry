# Visual proofs for What Survives Transformation?

[Companion index](../README.md) · [Tensor Space](https://github.com/nemonesciat/Tensor-Space) · [Software roadmap](https://github.com/nemonesciat/Tensor-Space/blob/main/ROADMAP.md)

Can you find the first line of a proof that stops working when its hypothesis changes? These companions invite the reader to make a prediction, follow the argument, and then change one assumption. Everything below can be read on paper.

## 1. What did the diagonal lose?

Use the [ordered observation scene](../../notes/arithmetic-renormalization/scenes/ordered.json). Let A be the three-by-three matrix of twos. Form B by changing the entries at (1,2) and (2,1) to 3 and 1 respectively. Here is the difference between the two readouts, one summand per cell.

| D = B − A | Column 1 | Column 2 | Column 3 |
|---|---:|---:|---:|
| Row 1 | 0 | + x₁x₂ | 0 |
| Row 2 | − x₂x₁ | 0 | 0 |
| Row 3 | 0 | 0 | 0 |

Cover the row labels. Which terms can you pair? Then replace the column variables by y. The surviving expression is x₁y₂ − x₂y₁. At x = e₁ and y = e₂ the two observations are 2 and 3. At x = y they always agree.

### The general argument

Let A and B be square matrices of the same finite size over a commutative ring with identity. Put D = B − A. Then

$$
x^{\mathsf T} D x = \sum_i D_{ii}x_i^2 + \sum_{i<j}(D_{ij}+D_{ji})x_ix_j.
$$

Thus the diagonal questions agree for every x exactly when every diagonal entry of D vanishes and each opposite pair sums to zero. For necessity, use x = eᵢ first. Then use eᵢ + eⱼ. For sufficiency, group the displayed sum. This works over finite rings as well. It uses neither division nor a polynomial identity principle for infinite fields.

**Change one hypothesis.** If D is skew-symmetric the off-diagonal pairs cancel, but on the diagonal we only know 2Dᵢᵢ = 0. Take D = diag(2,0,0) modulo 4. It is skew-symmetric, yet e₁ gives 2. If the two inputs vary independently, testing all ordered pairs of basis vectors recovers every entry over any such ring.

The example isolates the slot distinction used in [the observation experiments](../../notes/arithmetic-renormalization/scenes/README.md). It does not establish the all-height tree results in Paper IV.

### Replay or challenge the argument

1. Download [diagonal.json](diagonal.json). In Tensor Space choose **Proofs → Bilinear forms → Replay file**. Each position is numbered in row order from 1 to 9. The move [2,4] pairs x₁x₂ with x₂x₁.
2. Choose **Separate the slots**. Explain why that move is now illegal before reading the witness.
3. For an independent check, save [check.mjs](check.mjs) beside the JSON and run `node check.mjs` with Node 24. Supply a second filename as the first argument to check an exported file. This checker uses differences of evaluations on basis vectors and their sums. Tensor Space groups coefficients directly.
4. Delete one group to get an incomplete proof. Duplicate a group to get a rejected replay. A refutation is a successful check of a counterexample. A partial list with no refutation exits with code 2.

The file format is [atg.diagonal/1](https://github.com/nemonesciat/Tensor-Space/blob/main/ROADMAP.md#first-implementation-contract). Its exact replay covers the given three-by-three inputs. The written argument above supplies the dimension-independent statement.

## 2. From a Lean theorem to a picture

[ATG.gen_tensor](../../lean/ATG/Bias.lean#L56) has a useful surprise. Here [tensor](../../lean/ATG/Counts.lean#L130) takes two lists of natural exponents. Each exponent j in the second list supplies a row of sums i + j, one for each i in the first. Repeated entries count separately. The generating function sends a list to the sum of its monomials. Why does the generating function of the tensor equal the product?

| b ↓ / a → | 0 | 1 | 2 |
|---|---:|---:|---:|
| 0 | 0 | 1 | 2 |
| 1 | 1 | 2 | 3 |
| 1 | 1 | 2 | 3 |

Cross out the first row. The remaining rectangle is the induction hypothesis on the tail of b. Restoring a row indexed by j adds xʲ times the generating function of a. The empty list contributes zero. This explains the roles of gen_append and gen_shift in the Lean proof. The full proof is about arbitrary lists and real x.

Open **Proofs → Lean reader**. Select an expression node to see its type. Select a degree in the bundled example to highlight all occurrences. Compare the repeated rows with a list containing just one copy of 1.

### Reproduce the Lean export

The [sample](gen_tensor.json) was exported from the ATG library with Lean 4.24.0. The [source at the checked revision](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/204855c6637b5172c313a0e624e06e9331a8f424/lean/ATG/Bias.lean#L56) fixes the conventions. In the repository's lean directory, with the pinned dependencies available, run

```sh
lake build ATG.Bias ATG.Memory
lake env lean ../companions/visual-proofs/Export.lean > gen_tensor.json
```

Only use output from a successful run containing a single JSON object. Load it with **Open .lean or JSON**. With ATG_VIEW unset the default export is ATG.gen_tensor. Set the environment variable ATG_VIEW to memory for three JSON lines from [Export.lean](Export.lean), one declaration per line. Save each line separately. Use trusted Lean projects. Source files opened directly in the app are read as text.

The export contains the elaborated conclusion, parameters, explicit application children to bounded depth, reported axioms and up to 32 directly referenced theorems in the same root namespace. The diagram omits implicit arguments. A reference list does not determine tactic order. A JSON file alone cannot certify its own origin. The source outline and the numerical table are reading aids. Only Lean checks the formal proof.

## 3. Arithmetic memory and the price of observation

- [The minimum memory of a tensor](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/The-minimum-memory-of-a-tensor)
- [The price of a reference](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/The-price-of-a-reference)
- [Nine probes for a biquadratic form](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Nine-probes-for-a-biquadratic-form)
- [Visual proofs of arithmetic memory](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Visual-proofs-of-arithmetic-memory)

In the local development build choose **Proofs → Arithmetic memory**. Start with the squared bilinear form and raise the cap from two to three. Compare [recover_entry](recover_entry.json), [squared](squared.json) and [all_eight](all_eight.json) with the proofs in [Memory](../../lean/ATG/Memory.lean) and [Essential](../../lean/ATG/Essential.lean).

In a build with proof timelines choose **Workbench → Open** and load [the wiring replay](aligned-crossed.proof.json). Both branches verify (AC + BD) − (AD + BC) = (A − B)(C − D) by ordered cancellation. They do not prove a formula for the growth of a difference.

Run python memory.py and node count-memory.mjs in this directory to compare the cap-three state counts. The Python check uses ranks over the two-element field. The Node check enumerates the possible lifts of each lower table directly. Both rely on the mathematical reduction to nine active bits at most.

## Editorial programme

| Study | Reader changes | Evidence to include before publication |
|---|---|---|
| Diagonal and ordered observations · available | Identify two inputs or vary them independently | General proof, exact replay, witness and torsion example |
| Exponent lists · available | Delete one repeated row or take an empty list | Pinned Lean theorem, export and explicit induction |
| [Six shadows](../volume-ii/six-shadows.html) · proposed proof layer | Flatten one minor, then change just one reported area | Expand the Plücker relation and identify the inconsistent report |
| [Stopping scene](../../notes/arithmetic-renormalization/scenes/stopping.json) · proposed | Change the number of stopped descendants | Exact recurrence, finite table and a separate proof of the limit |
| [Return scene](../../notes/arithmetic-renormalization/scenes/return.json) · proposed | Compare one step with two on the tangent quotient | Explicit quotient maps and a statement of what nilpotence alone cannot prove |
| Visible questions · proposed | Pool two boundary reports before measuring | Small ordered tree, exact weights, two observation maps and a cancellation witness |

For each new companion, give a chapter or research reference, the statement with quantifiers, the coefficient domain, a figure that can be read without colour, a worked proof and an adversarial change of assumption. Keep the question separate from the tensor data. Record the checker command, expected outcome, limitations and a stable input file. A conjecture remains labelled as such. A finite table does not justify a limiting statement.

ATG maintains the arguments, examples and Lean sources. Tensor Space maintains the editor and importers. A companion is ready when a reader can reconstruct the reasoning without the app and another contributor can reproduce the computational claim from the recorded inputs.
