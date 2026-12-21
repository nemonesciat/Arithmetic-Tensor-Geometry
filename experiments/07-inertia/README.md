# Paper XXXIX · Inertial measurements

Run `python inertia.py > results.json` with assertions enabled in this directory. No packages are required.

* For μ = 1 the first nine triples are width, energy and momentum. The outer loop uses multipliers 0, 1 and 3 and the inner loop uses speeds 0, 0.6 and 0.8. Midpoint quadrature in the polar angle checks the dual energy and free mass shell.
* The probe test compares the Poisson control at r = 1/2 and the matched harmonic with ε = 1/2 for δ = 1/4. The output gives the expected exact Poisson difference and the measured harmonic difference. Both are checked against quadrature.
* Rational divided differences recover a degree-four example from five exact polynomial readings. This checks interpolation with synthetic data, not experimental reconstruction.
* At C = 1, seven offsets and four radius parameters give 28 endpoint checks and 2,828 rational checks on the tie segment of the finite-radius proof. No dynamical switching is simulated.

See [the manuscript](../../notes/visibility/paper-xxxix-inertia.pdf) and [selected Lean steps](../../lean/ATG/Inertia.lean).

## Joint experiment

Run `python joint.py > joint.json` with assertions enabled. For five exponential control values, each row gives the common mass and angular readings followed by the two different meridian lengths. The pointwise inverse check also uses the local profile derivative. The simulated data have no calibration noise.
