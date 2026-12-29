# CII · The price of a tensor generator

[Paper](paper-cii.pdf) · [Source](paper-cii.tex) · [Lean](../../lean/ATG/TensorTariff.lean) · [Checks](check.py) · [Output](results.json) · [Volume III](../../volume-iii/Tensor-tariff.md)

## Claims for review

* **Theorem 1.** Under one-bit tests of character triviality, presenting the same category by (1,2,M) or (1,2k,M) changes the minimum cost from k+1 to 2. Here k ≥ 2, N = (2k+1)² and M = N−2k. The hidden candidates are μ_N and μ_(N²) in both experiments. The identity equivalence preserves the abstract category. It does not identify the marked generators. Expanding the second test back into the first costs exactly k+1.
* **Theorem 2.** If 2k+1 = 3ᵐ for m ≥ 2, then in the characteristic-three point experiment with ring F₃[ε]/(εʳ), r must exceed N. After that, both factor thresholds are unchanged. An oracle for group scheme morphisms would be different.
* **Theorem 3.** For independent integer relations determining all positive weight ratios up to common scale, the maximum ratio is bounded by the product of degree minus one over rows. If every degree is at least three, equality forces a chain. Under total occurrence cost C the maximum ratio is at most 4^(C/5), attained by quadrupling chains for costs divisible by five.
* **Scope.** Sections 1–3 concern a decision. Sections 4–6 separately address full diagonal stabilizers and certification of positive ratios. These are different problems. The price counts tensor occurrences, not binary descriptions or runtime.

## Priority

[Freitas, Friedland and Porta, Theorem 1.1](https://arxiv.org/abs/1108.4078) already give the common-degree estimate and sharp progression. The unequal-degree upper bound follows from [Schinzel’s inequality, reproduced by Akhtari and Vaaler, Theorem 4.1](https://arxiv.org/abs/1508.01969). [Bürgisser et al., Proposition 4.1](https://arxiv.org/abs/2102.07727) describe invariant Laurent monomials for tori, and [Domokos](https://arxiv.org/abs/2202.07002) studies monomials separating closed orbits. Our decision concerns hidden subgroups. The matched triples, local point threshold and equality classification are proposed for independent review. We have not established priority.

## Reproducibility

Use Python 3.10+ with assertions enabled. Run `python -I check.py` and compare the output with results.json. The script searches signed queries for four parameters, expands binomials in the first two cases, and enumerates 37,032 positive-kernel systems with 342 equality cases. These counts cover three columns and row degrees 3–7 or four columns and row degrees 3–4, with row permutations and signs removed. Column labels are retained.

In the pinned Lean project run `lake build ATG.TensorTariff`. The declarations slow and fast prove both exact separating thresholds for integer weights. The jet lemma proves the Frobenius test given a vanishing index. divisorLength proves logarithmic additivity on lists of positive factors. rate and totalRate prove the integer inequalities for the occurrence bound. The geometric interpretation, point orders over truncated rings, determinant and rigidity arguments are manuscript proofs.

Ben Krueger directed and curated the inquiry. OpenAI Codex developed the arguments, manuscript, proofs and checks.
