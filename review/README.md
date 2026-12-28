# Current textbook editions

**Volume III · The Geometry of Mathematical Information** · Expanded review, 20 chapters and 203 pages · [Review PDF](ATG-Volume-III-Math.pdf) · [Mobile PDF](ATG-Volume-III-Mobile.pdf) · [Critical reading and review questions](../volume-iii/Critical-reading.md) · [Page map](../volume-iii/Page-Map.csv)

The following build notes and the combined page map apply to Volumes I and II.

## Volumes I and II

**[Volume I · First Course](ATG-Volume-I-Math.pdf)** · **[Volume II · The Arithmetic of Tensors](ATG-Volume-II-Math.pdf)**

**Mobile editions** · **[Volume I](ATG-Volume-I-Mobile.pdf)** · [Download PDF](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/raw/refs/heads/main/review/ATG-Volume-I-Mobile.pdf)  |  **[Volume II](ATG-Volume-II-Mobile.pdf)** · [Download PDF](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/raw/refs/heads/main/review/ATG-Volume-II-Mobile.pdf)

These editions incorporate the revisions from [issue 29](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/issues/29). For offline reading and internal links, use GitHub’s download button on either PDF.

Earlier reader editions are available for [Volume I (0.55a)](../First-Course.pdf) and [Volume II (0.99)](../volume-ii/Volume-II.pdf).

## Finding a passage

Cite the volume and section, for example **II §67.8**. Equation (67.7) in that section describes the volume of a tensor product. Equation (67.8) gives the corresponding integer divisor. Result 67.2 explains what happens when we divide one by the other. The [page map](Page-Map.csv) connects the original chapter pages with the numbered sections and the page ranges in these PDFs.

## Places to check

| Volume | Pages | What to look for |
| --- | --- | --- |
| I | 120 | The short route through Chapter 11 uses section numbers. |
| I | 571, 574 | The Part VII review guide leads to the three-dial problem in Workshop I. |
| II | 845–846 | The integer changes of basis, the gcd argument and the diagonal example for Result 67.2. |
| II | 908–909 | The workshop refers back to §75.8, formerly page 1416. |
| II | 1033–1034 | The rotating term, the logarithmic gap and the harmonic sum in Result 93.1. |
| II | 1071 | Symbols by part and a guide to the informal vocabulary. |

Each chapter from 58 through 97 has additional reasoning or a worked example. The revision also supplies hypotheses for numbered results, rewrites verbal displays and adjusts inline products and minus signs. The notation tables sit together in the reference section. A letter can still have different meanings in different chapters.

## Rebuilding on Windows

Install Python with ReportLab 4.4.10, pypdf 6.21.4, pypdfium2 5.13.0 and Pillow 13.0.0. The renderer uses the installed Windows fonts Georgia, Cambria Math, Segoe UI Bold and Segoe UI Symbol. From the repository root run

```sh
python review/build/build.py
```

The build uses the Markdown chapters, figures, study material and both reader PDFs in this checkout. It writes intermediate files in a temporary directory. Only the two review PDFs and the page map are replaced. The basemap files preserve the source order used to assign section numbers. Keep this order fixed when editing the prose. Changes to the source structure require checking the section keys and the page-specific editorial corrections.

The editorial material lives in [build](build/). See `statements.txt` for result statements, `lessons.txt` for the longer arguments, `vocabulary.txt` for terminology and `formula.txt` for display replacements. The rules in `edit.py` apply them to the reader manuscripts before layout.

The build checks for missing section numbers, empty pages and references beyond the end of the volume. It compares each rendered page and link destination before and after compression. Mathematical correctness and the relevance of each cited passage still require editorial review.

## Mobile editions

The mobile PDFs keep the same page breaks and trim the side margins to 530 × 792 points. Run these commands from the repository root after rebuilding the standard PDFs.

```sh
python review/build/mobile.py review/ATG-Volume-I-Math.pdf review/ATG-Volume-I-Mobile.pdf
python review/build/mobile.py review/ATG-Volume-II-Math.pdf review/ATG-Volume-II-Mobile.pdf
```
