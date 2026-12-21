# Research site and archival preparation

[Public site](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/) · [JSON manifest](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/data/manifest.json) · [Correction tracker](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/issues)

GitHub Pages serves the static files in `docs/` on main. Publication is a snapshot. No runtime database or JavaScript is needed to read a result. Search filters run in the reader's browser. KaTeX generates MathML at build time. The script reads the public wiki's Markdown articles, excluding the GitHub navigation sidebar. The source wiki remains editable in GitHub. Links on the mirror point back to the original.

## Refresh

Use Python 3.11+, Git and a current Node.js release. Start at the book repository root with the public wiki checked out separately. Use an isolated environment for the packages. Either install KaTeX in the Node module path or set NODE_PATH to its parent node_modules directory.

```sh
python -m pip install mistune==3.1.4 beautifulsoup4==4.14.3
npm install --no-save --ignore-scripts --no-package-lock katex@0.16.25
python tools/discovery/build.py ../wiki-ix
python tools/discovery/validate.py
node --check docs/search.js
```

Commit the source manuscripts, catalogue and Lean changes before rebuilding. The generator refuses dirty source checkouts. It uses the last content commit and the wiki revision for provenance. It writes into the existing output directory. Check for retired routes before publication. Edition changes require reviewing old URLs and adding redirects if needed. Commit the generated site only after reviewing the diff and the checks. The paper count, result and declaration totals are explicit edition checks. When expanding the library update those counts, the descriptive copy and metadata.txt in paper order. Confirm every statement locator still matches its manuscript. For names and keywords, use established mathematical terms as well as the terminology of the course.

## What the catalogue records

- A paper gets its Roman numeral, PDF and TeX from the [manuscript list](../../notes/ternary-growth/README.md). The abstracts and subject keywords in metadata.txt are editorial. Source dates are Git revision dates. Institutional affiliation and journal publication are not claimed.
- A result has a permanent edition URL, a descriptive summary, the source excerpt and a link to the full manuscript. Opening passages may require surrounding definitions. IDs use paper number and statement label. A small number of unnumbered propositions use catalogue line labels. Preserve them explicitly on revision.
- The declaration index scans named Lean theorem and lemma declarations. The evidence graph records the links selected by the wiki editors. It is neither a compiler dependency trace nor a certification of a whole proof. A private helper need not be importable.
- The problem list and glossary are extracts of the earlier Volume III registers. Some problems subsequently received partial answers. Current status should be checked in the paper guides and public issues.
- Apply the course credit in the root README to the collection. Project attribution in catalogue metadata is a bibliographic convention. Cite the version used and preserve the contributions recorded in each manuscript. The mission and paper-specific credits are in `credits.json` beside the builder. The builder adds the shared roles and joins each paper with its results and Lean links in [the public credits catalogue](../../docs/data/credits.json). Keep the source disclosures, [research credits](../../RESEARCH-CREDITS.md) and wiki guides consistent when revising the papers.

## Archive candidates

Run `python tools/discovery/prepare.py ../atg-submission-review` outside the site's build step. It creates separate working folders for I (arithmetic dynamics), XX (observation geometry) and XXXII (predictive processes). Each includes the PDF, TeX source bundle with required figures, BibTeX, abstract and a draft record. No credentials, deposition, DOI registration or external submission are involved.

The JSON is a human review sheet, not an upload payload. Creator fields are intentionally empty. Confirm the responsible human authors and contribution statements, agree on the final manuscript version and disclosures, check figure rights and bibliography, and choose the subject category and licence before using [Zenodo](https://help.zenodo.org/docs/deposit/create-new-upload/) or [arXiv](https://info.arxiv.org/help/submit/index.html). Check current moderation and endorsement rules separately. If a persistent identifier is assigned, link the exact deposited version in both directions and update the relevant citations.

## Corrections

Use the reader-report issue template. Record the paper ID, result ID, source revision and a reproducible calculation. A correction should link the report, the change and its verification. Preserve historical links. Keep mathematical review, computational verification and editorial changes distinct.
