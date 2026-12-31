# CXI · The first deletion that reveals a difference

[Paper](paper-cxi.pdf) · [Source](paper-cxi.tex) · [Lean](../../lean/ATG/DeletionOrder.lean) · [Checks](check.py) · [Volume III](../../volume-iii/Deletion-order.md)

Credit to [Neo (@amazedsaint)](https://x.com/amazedsaint/status/2138290798735020434) for the original collision tables, deleting single inputs to recover multiplicities and the question about recovering a computation. This paper extends those examples. It does not rely on independently verifying his reported Lean or hardware experiments.

**Exact model.** Each row with mask M and weight w contributes w to a deletion D exactly when D is a subset of M. The baseline counts as a query. At most s positive rows, arbitrary arity, constant row allowed. Every fixed separating menu must contain every D with 2^|D| ≤ 2s. These probes suffice. The theorem is about the order and price of exact observations. Real-weight queries, noisy readings and computation time are different models.

| Declaration in ATG.DeletionOrder | Scope |
|---|---|
| support_bound | An inclusion-minimal nonzero deletion of size d needs at least 2^d rows, over any additive commutative group. |
| small_witness, threshold | Every nonzero reading has a small witness. Vanishing through the support threshold implies vanishing everywhere. |
| spike | An integer alternating table on submasks responds only at one chosen deletion. |
| one_bit, ordered_pair | Scalar arithmetic after supplying the deleted counts. |

Run `lake env lean ATG/DeletionOrder.lean` from lean. All six declarations passed on Lean 4.24.0 with dependencies contained in propext, Classical.choice and Quot.sound. Formalization is partial. Inversion, splitting signs into admissible tables, price and matching arguments, and interpreting the count as the collision partition remain manuscript steps.

Run `python check.py` with Python 3.10+ and assertions enabled. Checks include 9,840 ternary tables of lengths 1–8, every mask spike through eight labels, 2,356 sparse tables across four panels with positive weights 1 or 2, and exact minimax decision trees for one through three pairs. No claim of priority. Related literature is on page 5.
