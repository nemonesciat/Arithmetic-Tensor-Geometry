# Research site and archival preparation

## Unified library for Papers I–LI

Use [the search page](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/library/) or download [library.json](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/data/library.json). The manifest's library field gives the checksum, counts and Lean revision. Legacy datasets remain available for reproducible benchmarks.

From a checkout of main with Python 3.10+ and Lean installed via elan, run the following after updating the legacy snapshots. Commit the Lean sources and manuscript changes first so source links resolve. The library builder also updates a sibling wiki checkout. Keep the PDF copies for XXXIII–LI in docs/manuscripts synchronized with the manuscripts.

~~~sh
cd lean
lake exe cache get
lake build ATG
lake env lean ../tools/discovery/Export.lean
lake env lean ../tools/discovery/Reuse.lean
cd ..
python tools/discovery/library.py ../wiki-ix
python tools/discovery/validate.py
python tools/discovery/query.py search adaptive divisibility
python tools/discovery/query.py show vi-theorem-4
python tools/discovery/query.py lean ATG.ProbeGame.integer_adaptive
python tools/discovery/query.py deps ATG.Response.modal_sum
~~~

The generator uses pinned original paper records, applied records and guides.json. The export reads public ranged declarations of selected kinds, including some generated names. The graph keeps direct type and term references between indexed names. Lean imports supply dependencies outside this graph. Editorial links describe evidence scope separately. Never infer full formalization from a module association or an individual step. Recheck the formal type and manuscript hypotheses before use.

## Earlier discovery stages

The final stage of `applied.py` runs `synthesis.py`. Edit its reading routes and review notes there, regenerate, and validate. Each paper belongs to one route. Featured results can connect routes. The outputs are `docs/research/`, `docs/data/research.json` and `notes/visibility/research-synthesis.md`. Copy the Markdown to `Research-synthesis.md` in the separate wiki checkout when updating that guide. The original 32-paper benchmark stays fixed.

Run `python tools/discovery/applied.py` after editing the applied papers or the reading guides in `context.json`. This also runs `contextualize.py` on the frozen library. Each stable result ID needs one standalone description. An entry in `specific` overrides the paper-level setup. The guide is separate from manuscript excerpts and evidence. Run `python tools/discovery/validate.py` after regeneration.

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

## Discovery tests

[Pre-publication web baseline](external-baseline.json) · The 32 unscoped probes produced 272 parsed URLs and no direct project hits on 21 December 2026 UTC. This is a sample from one search service. It does not measure all web indexes.

Start at the [question index](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/questions/) or download [questions.json](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/data/questions.json). Follow `statement` to the claim and `source` to its assumptions. Preserve the paper number, source revision and evidence scope. Related questions are suggestions from embedding similarity across papers. They imply no mathematical dependency.

The [benchmark](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/benchmark/) uses one manually written paraphrase per paper. No query is a search document. The same editor prepared both sets, so use newly written questions for independent evaluation. Preserve the first edition as a baseline. The target is editorial, and several papers may be relevant. The top-three metric counts papers after deduplication. An unmatched keyword query is a miss. The strongest question score determines each paper's position.

- The website and benchmark use the same BM25 implementation in `rank.js`. It scores question text, title, selected result summary, keywords and abstract. No external service processes site searches.
- The semantic baseline compares individual questions only, using cosine similarity of normalized 384-dimensional vectors. The site uses the nearest question from a different paper as a suggestion. For arbitrary free-text semantic searches run the Python command below. The two retrieval methods have different inputs.
- Use Python with NumPy and ONNX Runtime. Download `vocab.txt` and `onnx/model.onnx` from [all-MiniLM-L6-v2 at the pinned revision](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/tree/1110a243fdf4706b3f48f1d95db1a4f5529b4d41) into the same relative paths under `ATG_MODEL`, or use the existing Hugging Face cache. The implementation uses uncased English WordPiece and mean pooling. Use [the model card](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) for background. No model weights are distributed here.

```sh
python tools/discovery/semantic.py "Can a quadratic map generate a Liouville number?"
# After editing question or test sources, regenerate vectors and semantic ranks.
python tools/discovery/semantic.py --build
python tools/discovery/build.py
python tools/discovery/validate.py
```

For outside discovery, export queries with `python tools/discovery/external.py`. Search each without a project hint or site filter. Record engine, date, query and the first ten organic URLs. Keep each engine and date in its own file. Score a JSON object mapping each query to an ordered list of URLs using `python tools/discovery/external.py responses.json`. Omit failed requests and use an empty list for a successful search with zero results. The scorer checks direct links to paper-specific pages, sources, guides or statements. It ignores shared indexes and the benchmark. Check redirects and unfamiliar mirrors manually. Verify exact-title controls separately. Published test wording may contaminate future measurements.

## Search console setup

Use a URL-prefix property for `https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/`. Save only public HTML verification token values in `verification.json` under `google-site-verification` or `msvalidate.01`, rebuild and keep the tags after verification. Never store account credentials. Submit the [project sitemap](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/sitemap.xml) in the verified property. A project path cannot set the host's robots policy. If the user site is configured later, add the sitemap directive to its root robots file while preserving any existing rules. Verify Tensor Space separately. The GitHub repository and wiki pages on github.com are outside this prefix.

Link independent discussions or reviews only after checking their provenance. Cite a specific result with its pinned source. A bibliographic link from this project to another work is not evidence of a citation in the other direction.

## Cross-project discovery

The [combined directory](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/explore/) uses the question index ranker on tools, wiki articles and research questions. The [TensorScript reference](https://nemonesciat.github.io/TensorScript/) and [Tensor Space guides](https://nemonesciat.github.io/Tensor-Space/explore/) publish their own data/catalogue.json. The tool rows are snapshots. After a release, save the two public catalogues and run the following commands with the MiniLM setup above, then rebuild and validate the site.

~~~sh
python tools/discovery/semantic.py --tools tensorscript.json tensor-space.json
python tools/discovery/semantic.py --find "How do I contract the curvature tensor?"
~~~

The second command ranks tool titles and summaries locally. A similarity score suggests a reading path. It does not certify a calculation.

## Volume III reading order

The library build finishes with the reading map. To refresh just this guide against the current catalogue, run `python tools/discovery/volume.py ../wiki-ix` from the repository, then `python tools/discovery/validate.py`. Edit the part assignments in volume.py. Every paper must have exactly one primary home. The guide writes matching book and wiki Markdown, a Pages collection and data/volume-iii.json. Join core and extension IDs to library.json papers and workshop IDs to results. The I–XLIII synthesis remains a historical snapshot.
