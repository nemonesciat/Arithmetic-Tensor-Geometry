# What Survives Transformation? · Mathematical experiments

[XXXV · The arithmetic dynamics of representation](../notes/visibility/paper-xxxv-realizations.pdf) · [Finite dynamics experiments](../experiments/04-realizations/)

[Arithmetic and the order of learning](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/tree/main/experiments/03-optimization) · [Interactive optimization pilot](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/optimization/)

These two investigations accompany Volume II, [draft 0.57b](../volume-ii/README.md). They run offline, independently of the textbook build and interactive companions. No data downloads or third-party packages are needed.

Start with [the illustrated results](Field-guide.pdf) in a browser or read either investigation below. Each folder contains a derivation, a standalone program and its expected CSV. The two experiments count different things. Both happen to involve seven multiplications.

| Investigation | Question | Evidence |
|---|---|---|
| [01 · One product, many recipes](01-orbits/README.md) | What changes when we change three binary bases? | All 216 recipes evaluated on all 256 input pairs |
| [02 · Nine addresses, seven products](02-seven-products/README.md) | Can two copies of W be computed with fewer products? | All 64 rational coefficients, a symbolic determinant and a lower-bound proof |

## Reproduce both

With Python 3.10 or newer, open a terminal in this folder and run the commands below. On Windows the Python launcher may be named `py`. On macOS and Linux it may be named `python3`.

```sh
python 01-orbits/run.py
python 02-seven-products/run.py
python verify.py
```

The last command runs six tests. It regenerates the CSV files in a temporary directory, compares them with the published records, tests the chapter's triangle rule and rational inputs, and deliberately breaks both recipes. A successful run ends with OK. The checked-in records remain unchanged.

To inspect a fresh run, use `python 01-orbits/run.py --csv my-census.csv` or `python 02-seven-products/run.py --csv my-ledger.csv`. Choose a new filename. CSV readers should import **all columns as text** to preserve leading zeros and fractions. Spreadsheet programs may interpret 1/4 as a date.

The optional guide.py typesets Field-guide.pdf with ReportLab and the CSV files. Neither experiment imports this program.

## Reporting a discrepancy

Record the edition, experiment, Python version, exact command and first mismatching input or address. Include expected and actual values. Report textbook corrections in the [project issue tracker](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/issues). A useful new example can go to the [wiki](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Examples-for-future-chapters) with its source and the smallest calculation that exhibits the effect.

The project licenses apply. Text and illustrations are CC BY 4.0. Code is MIT. The standalone archive includes both license files.
