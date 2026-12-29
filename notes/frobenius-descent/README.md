# CI · The price of detecting a continuous twist

[Seven-page paper](paper-ci.pdf) · [Source](paper-ci.tex) · [Lean](../../lean/ATG/FrobeniusDescent.lean) · [Checks](check.py) · [Results](results.json) · [Volume III](../../volume-iii/Frobenius-descent.md)

## Statement and cost convention

Fix a continuous permutation action of the absolute Galois group of the rationals, unknown and unramified at 2 and 3. At each good prime p multiply its Frobenius spectrum by exp(2π i a log p) for one unknown real a. Decide a = 0. A query returns one exact Laurent polynomial symmetric within each supplied block. Charge the largest absolute monomial degree (at least one) times log p. A bad prime returns a ramification flag at the query price. No auxiliary conductor bound, joint basis, approximate oracle or charge for processing answers.

**Theorem 1.** For labelled permutation blocks the exact deterministic worst-case cost is h log 6, where h is the smallest labelled block size. With no labels h is the full dimension. A marked untwisted fixed line and permission to query it separately reduce the price to log 6. This comparison treats the marking as supplied information.

* Upper bound — the determinant of one smallest block, squared after observation, at 2 and 3. The prime logarithms have irrational ratio.
* Lower bound — impose a full Frobenius cycle per block at every prime affordable to a bounded strategy. Degrees below h are blind by scalar symmetry. One remaining high-degree prime permits an exact nonzero alias. Two cost at least h log 6.
* Pointwise termination — ordinary traces can wait for two nonzero values, with no uniform budget in dimension greater than one.
* Transcendence — a nonzero twist gives a transcendental block determinant at some point in each triple of good primes by the classical six exponentials theorem. Exact recognition of transcendence from a decimal expansion is not assumed.
* Scope — the full proposed Langlands group may have further connected directions. No unconditional finite descent test for that group is claimed.

## Reproduction and dependencies

From the pinned lean project use `lake build ATG.FrobeniusDescent`. In namespace ATG.FrobeniusDescent, onePrime constructs a nonzero resonance, twoPrimes proves that a nonnegative frequency resonant at distinct primes must vanish, twoPlaces proves transcript separation under explicit mimicry assumptions, and price proves the product lower bound. The normalizations, CRT and Frobenius construction, scalar-weight argument, algorithmic reduction, precision bound and six-exponentials application remain on paper.

Run `python -I check.py` with Python 3.10+ and assertions enabled. Compare the JSON with results.json. It constructs polynomials for d = 2 through 6 at 2, 3, 5, 7 and tests irreducibility by trial division. The cyclic shift test checks the exact multiplicities of residue exponents for nonzero-weight Laurent monomials of absolute degree below d. The product-price search checks the finite two-full-degree menu. These computations do not certify the general Galois theorem or all adaptive algorithms.

## Literature and review

[Conrad](https://kconrad.math.uconn.edu/blurbs/gradnumthy/galois-Q-factor-mod-p.pdf) supplies the factorization background. [Grenié](https://arxiv.org/abs/math/0506053) compares semisimplifications of p-adic representations with ramification restrictions. Here the objective is detecting one common real twist with unbounded conductor and a specified degree charge. [Waldschmidt, Theorem 10](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/SurveyTrdceEllipt2006.pdf#page=4) gives the transcendence input. The candidate contribution is the combined minimax theorem with marked access under this explicit tariff. Priority remains open.

Ben Krueger directed and curated this investigation. OpenAI Codex developed the proofs, manuscript and code. [Marty Weissman's thread](https://x.com/marty__weissman/status/2137981504886354104) motivated the question. No verification of the external proof library is claimed.
