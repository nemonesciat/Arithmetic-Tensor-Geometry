# Parallel calibration checks

Run `python calibration.py` and `python resolution.py` here with Python 3 and compare stdout with results.json and resolution.json respectively. Both use the standard library.

The first checks support updates on 27,474 connected labelled graphs of orders three through six, all 729 assignments of precisions 1 through 3 on four complete sites, and a weighted pair of triangles sharing an edge. The cycle example tracks separate updates of precision and sample discrepancies.

The second checks 180 commuting updates and 60 failures of the unrelaxed rule, then tests all ternary resistance inputs on cycles of sizes three through eight. Mesh rows give the label count, sampled maximum error on 15 points per cell and installed precision times squared error for unit circumference. The sampled error need not attain the continuum supremum. See [the draft](../../notes/visibility/paper-xliii-calibration.pdf) for the proofs.
