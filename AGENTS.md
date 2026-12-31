# Research navigation for agents

Start here for a question about Arithmetic Tensor Geometry. The recurring problem is to decide what survives a specified transformation, which observations distinguish the survivors, and what those observations cost. Always name the coefficient domain, allowed transformations, probe family and cost unit before comparing results.

## Find the smallest relevant source

From the repository root use Python 3.10+ with no dependencies. Search runs locally and returns four hits by default. Use a paper ID to fetch a short source extract. Open only the relevant section and proof.

```sh
python agents/find.py "minimum differential order of reconstruction"
python agents/find.py CXI
python agents/find.py --outline CXI --limit 8
python agents/find.py --lean support_bound
python agents/find.py --record i-theorem-1
```

Without execution, search [one JSON line per manuscript](agents/papers.jsonl) for an ID or title and read the source at its one-based start line. The guide and PDF fields are optional. Titles and excerpt positions are extracted heuristically. Topic hints are selective. Search results and header matches are leads. Read the hypotheses and conclusion in the original.

## Routes through the programme

| Question | Start with | Check |
|---|---|---|
| What grows under iteration? | I, XXII, XXXV | coefficient growth, orbit data and rounding describe different observables |
| What can a probe recover? | VI, XXV, XXXII | dyadic precision, marked multiplication and exchange laws |
| How expensive is a witness? | XLV, LV, LXXV, LXXX, XC | admissible errors, quantifiers, limit and choice assumptions |
| What do local arithmetic data miss? | LXI, LXIII, LXXI, LXXVI | Frobenius cycles, depth, one global permutation and joint conjugacy |
| What costs change under representation? | XCIX, CII, CVI, CX | the order, generator, product or spectral family held fixed |
| How much perturbation reveals a relation? | XXII, CX, CXI, CXII | off-orbit jets, placement derivatives and deletion differences |
| What is evidence about learning? | LIII | separate model assumptions, measurements and conjectures |

See [research notes](RESEARCH.md), [Volume III](volume-iii/README.md) and the [combined XCVII–XCIX manuscript](notes/arithmetic-width/paper-combined.tex). The index covers 111 numbered slots through CXII plus seven B manuscripts. LXXVII has no tracked primary source here. Combined manuscripts and ancillary notes are separate.

## Verify before reusing

The [historical theorem catalogue](docs/data/library.json) covers I–LII. Use snapshot_results on older cards to pick a record. Check the recorded revision, dependencies, type and proof scope. For newer work use the paper guide and search the [Lean files](agents/lean.txt). For CXI run `lake env lean ATG/DeletionOrder.lean` from lean with project dependencies installed. A passing helper lemma establishes its formal type only. Report the remaining manuscript steps, a source path and line or section, and any unverified assumptions. Preserve the attribution given in each source.

Maintainers can stage new tracked paths and run `python agents/find.py --build` then `python agents/find.py --check` in a clean checkout. Review both generated files. The smoke queries check routing only.
