# Which trapped frequency comes first?

[Paper XXXVIII](../../notes/visibility/paper-xxxviii-transport.pdf) · [Interactive design](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/applied/xxxviii-3/) · [Lean lemmas](../../lean/ATG/Transport.lean)

Run `python transport.py > rerun.json` with Python 3.11 or later, standard library only. Compare the parsed result with `results.json`. The archive uses CPython 3.13.5.

Path lengths are measured in half waves at the target. The search covers every set of at least two distinct positive integer lengths with sum at most 46. The test for earlier modes scans every rational candidate j/n below one and looks for two paths of matching parity. A separate gcd predicate must agree. At the target, ranks are computed by the signed two-row matrix minors. For each feasible set, all survivor sets up to complete loss of the initial mode dimension are examined.

The key `first` counts feasible sets. The key `subsets` counts survivor checks, including unchanged designs. Each row in `minima` reports initial mode dimension, boundary rank, cost and one minimizing list. The rank-one optimum at six modes lies beyond this budget. The global minima through six are inside it.

These checks concern exact resonances, with no tolerance or time evolution. The physical graph and the optional uniform tension law are assumptions. The search does not model an electron or a self-confined electromagnetic field.

## Draft 2 checks

Run from this directory with assertions enabled.

```
python -B -c "import transport,json;print(json.dumps(transport.run(63),indent=2))" > extended.json
python feedback.py > feedback.json
```

The extended finite search covers 142,237 sets and 397,227 deletion checks through seven dimensions. The floating-point test solves the two-arm determinant at unit mean length for detunings 2⁻³ through 2⁻⁹. It also evolves the oscillator between four equal extractions, enumerating all 4,845 multisets of times on each 17-point grid. The initial charge is two and the extracted charge is one. These examples test the pole and the time bound. They do not simulate infinite-volume stability.

## Moving pulses and switching paths

Run `python motion.py > motion.json` with assertions enabled. The first experiment moves one unit of grid occupation between two channels at a time and uses a priority queue to minimize the highest energy visited. It compares the result with the one-variable route on grids of 40, 80 and 160 divisions. Each pair reports the full grid then the reduced search. C = j = 1 and α = 1/2. K is α times the initial kinetic energy. Both methods use the analytic constrained energy, so agreement tests the reduction and does not validate the field model experimentally.

The separate quadrature uses a unit-width sech profile and several boosts. It integrates charge, momentum and energy, with m = g = 1 and N = 2. These parameters are independent of the first experiment.

## Readout experiment

Run `python readout.py > readout.json` with assertions enabled. Each run checks 180 combinations of message count, polarization count and spectral shift. Exact fractions test the dual bound and finite complex Fourier matrices check every label. The two entries of the four-label example are success and normalized spread times inertia.
