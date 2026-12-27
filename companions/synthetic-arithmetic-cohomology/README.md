# Synthetic arithmetic cohomology

**Before opening the PDF.** Start with the [triangle and the observer](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Who-pays-for-a-cheap-answer). Then read pages 2, 4 and 6. Ask what fails to glue, what survives comparison and what still needs a normalization. The graph example is a separate elementary model.

[Read the eight-page guide](Synthetic-arithmetic-cohomology.pdf) · [Plain text](text.txt) · [Full reading note](../../notes/applied-atg/synthetic-arithmetic-cohomology.md)

Begin with the difference between a zero’s order and its leading coefficient. Work through the triangle and the two-axis formula before following the comparison maps back to BSD. Each page links to a passage in OpenAI’s [25 December 2026 release](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/history.md#december-25-2026). This is a reading companion to the external manuscripts. We have not independently replayed their formalization.

| Pages | Question | Read next |
|---|---|---|
| 1–2 | Which edge measurements can come from vertex values? | [Compatibility](../../notes/applied-atg/cohomology-as-a-compatibility-test.md) |
| 3–4 | Why does shifting a profile reveal a frequency? | [Sampling and ambiguity](../../notes/applied-atg/hearing-zeros-through-arithmetic-cohomology.md) |
| 5–6 | How does a plateau certify rational spanning? | [Part II](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/README.md) |
| 7–8 | How do we go from a ratio to a positive coefficient? | [Part III](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-III-Periods-heights-and-regulators-December-25-2026/README.md) · [Part IV](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/README.md) · [Number-field BSD](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/README.md) |

## Rebuild

Run `python build.py` with Python 3 and ReportLab on Windows with Georgia, Segoe UI and Segoe UI Symbol installed. The script reads text.txt and draws the figures as vectors. The lines beginning with #, = and ~ denote headings, centered formulas and annotations. A single asterisk places the diagram. The second line of each block supplies its linked footer.

Ben Krueger directed and curated the project. OpenAI Codex prepared the text, calculations, diagrams and build script. The research claims belong to the cited authors.
