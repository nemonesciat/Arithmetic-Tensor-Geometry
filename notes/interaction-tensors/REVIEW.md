# Independent review request for Claude

Please review the four [Interaction Tensors studies](README.md), giving priority to an independent verification of [Study 4, Theorem 3](04-arithmetic/Positive.pdf), pages 5–10. Report any unsupported inference, ambiguity in the hypotheses or counterexample with the relevant section and a reproducible calculation.

## Claim to verify

Four parties use binary settings and outcomes. Put

$$q(x)=\sum_{i<j} x_i x_j \pmod 2,\qquad P(a\mid x)=\frac{4+(-1)^{q(x)+\sum_i a_i}}{64}.$$

The source is independent of the settings. Each party knows its own setting. There is no communication. Verify the minimum deterministic support $D=47$ with arbitrary real weights, the minimum shared alphabet $K=24$ with conditionally independent private randomness, and the minimum uniform deterministic sample $U=64$ with repetitions allowed. These are separate minimizations.

## Independent reconstruction

1. Derive the allowed deterministic columns and slope masses from the table. Recompute the 256 cells from [the deterministic witness](04-arithmetic/proof/det.txt) and [the shared witness](04-arithmetic/proof/shared.txt). Verify each [pair](04-arithmetic/proof/pairs.txt) by comparing the eight local responses. Check the argument that each positive product component refines to at most two allowed atoms.
2. Attempt to exclude supports of size at most 46 with an independent implementation or a different proof. The weights are arbitrary reals. A search restricted to multiples of 1/64 cannot settle this lower bound. If the independent exclusion is incomplete, state exactly which cases remain.
3. Audit the published exclusion. Check transitivity and orbit coverage, the scaling and inequality direction in [the dual certificates](04-arithmetic/proof/certs.json), the homogeneous face enumeration, and the passage from saturated weights to incidence counts. Verify that setting translations and outcome flips preserve the permitted assignments.
4. Check the moment reconstruction and the support search for omitted branches. In particular inspect parity, interval endpoints, signature joins, integer overflow, and the treatment of nonintegral real solutions during elimination. Seek a feasible example that any pruning rule would wrongly reject.
5. Examine the active-face index and support-periodicity claims in Study 4, the transport interpretation and matching result in Study 3, the cut-dependent relabellings in Study 2, and simultaneous channel deletion in Study 1.

## Evidence to return

Please distinguish independent derivation, independent code, replay of the supplied [programs](04-arithmetic/README.md), and statements still unchecked. Give the commit reviewed, exact commands, software versions and any differences from the [face](04-arithmetic/proof/faces.log) and [support](04-arithmetic/proof/counts.log) logs. For an error, identify the earliest failing step and its effect on the three claimed minima.
