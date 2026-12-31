# CX · What a spectral price curve can certify

[Draft PDF](paper-cx.pdf) · [TeX](paper-cx.tex) · [Lean](../../lean/ATG/SpectralContact.lean) · [Volume III note](../../volume-iii/Spectral-contact.md) · [Exact examples](check.py)

**Question.** Can the rate at which a price separates from a reference determine the cost of applying a matrix?

For a batch of Walsh transforms the second derivative counts active address bits. The published-source circuit estimates used here are from the OpenAI [Fourier manuscript](https://github.com/openai/math/tree/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026). Our draft compares that family with matrices of high linear circuit complexity.

| Claim | Evidence |
|---|---|
| Theorem 1, active coordinates | Manuscript corollary of external price and circuit theorems |
| Theorem 2, same rectangle curve and determinant | Manuscript proof using dimension and Baire category |
| Theorem 3, integer approximants preserving Smith data and congruences | Manuscript proof using congruence density and a finite grid |
| Supporting estimates | Lean 4.24.0, module ATG.SpectralContact. Eight declarations checked with no placeholders. |
| Examples | Python 3.10+ standard library. Seven modular kernel enumerations, 256 exact square identities. |

Run `lake env lean ATG/SpectralContact.lean` from lean. The declarations potential, probes and cover handle the directed cost formula and restricted observations. contact and crossing use a nonnegative diagonal d with d² = 1 + t². shear is one scalar congruence. mesh propagates grid estimates assuming a common modulus. distortion compares two costs given one estimate. The kernel reports only propext, Classical.choice and Quot.sound in their combined dependencies. No end-to-end formalization of the three theorems.

Run `python check.py` here and rebuild with `pdflatex -no-shell-escape paper-cx.tex` twice. The sheared examples illustrate arithmetic invariance only. No claim of explicit hard matrices, primacy or independent review.
