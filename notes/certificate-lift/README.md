# CIV · The cost of lifting a certificate

[Four-page review draft](paper-civ.pdf) · [Source](paper-civ.tex) · [Volume III](../../volume-iii/Certificate-lift.md) · [Lean](../../lean/ATG/CertificateLift.lean)

## Verification record

From the repository root, run `python notes/certificate-lift/check.py` with Python 3.10+ in normal mode (assertions enabled). In `lean/`, run `lake build ATG.CertificateLift`. From this folder run pdfLaTeX twice on paper-civ.tex.

* Lean 4.24.0 built the targeted module. In ATG.CertificateLift, replay, certifies, zero_certificate, zero_recovery and combine cover the transcript and kernel arguments. Recovery is encoded as returning the input after applying the differential to a primitive. The theorem area sums rank–nullity for supplied linear maps. The theorems balance, allocation and matched_prices check numerical consequences of the stated equalities or inequalities. The printed axiom audit uses only standard Lean axioms.
* The manuscript supplies the cochain interpretation, optimal basis and extension arguments, price filtration, staged optimum and general cycle family. These steps are not end-to-end formalized.
* The independent test evaluates kernels using actual binary input vectors. It enumerates all subsets of readings, computes optimal prices and compares the residual after each certifying set with its dimension sum. The 32,512 cases use every spanning subset of distinct nonzero binary forms in dimension three with prices one or two, paired with all 16 subspaces. Two additional menus per cycle length 3 through 10 verify the table. The test enumerates fixed sets, relying on the manuscript for reduction from adaptive trees.
* The decision test is a target-span problem. Basis optimization is classical. The proposed contribution is the staged comparison with matched filtrations. No priority claim or estimate for solving cubic equations is made.
