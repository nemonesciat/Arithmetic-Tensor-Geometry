# LXXXIII-B · When is it worth learning how errors are shared?

[Paper](paper-lxxxiii-b.pdf) · [Typst](paper-lxxxiii-b.typ) · [Lean](../../lean/ATG/RecursiveDiscovery.lean) · [Volume III](../../volume-iii/Recursive-discovery.md) · [Paired data](paired.csv)

Review draft. LXXXIII is already assigned. Ben Krueger proposed the problem and directed the inquiry. OpenAI Codex developed the mathematics, proofs, code and experiments. No priority claim or peer review.

## Use the planner

Python 3.10+, standard library. Run in this directory or import the modules from it. The local ATG-Prover 0.20.0 registers recursive_discovery.schema and campaign.schema, with solve as the handler in each. The included discovery.py is the unchanged LXXXII-B dependency.

```python
from recursive_discovery import solve
r = solve(rows=[[1,0,0],[1,2,0],[0,1,2],[0,1,0]], prices=[1,3,7],
          h=3, held=[0,1], budget=1, error_bound=1, calibrations=[[1,1,0,0]])
print(r['purchased'], r['gain'], r['certificates'])
```

Expect row 2 and gain 7. The last certificate has coefficients [1,7,2] in selected order. Add that combination of readings modulo eight and divide the residue by four to obtain the last parity. The earlier divided observation appears in the trace. Held rows must refer to the same state and error realization. The tool recomputes from supplied evidence. It never saves prior answers automatically.

The offset rows are canonical integers modulo 2^h for h from 1 to 8. Errors add an unknown binary vector multiplied by 2^(h−1) to the scalar readings. The upper bound on its subspace dimension is an external hypothesis. Supply one error vector per calibration, ordered across all instruments. With no justified bound below n, use n. Exact data alone justify zero. Optional features are exponent vectors. Their parity reduction uses square-free monomials. Scores remain formal even if those functions are dependent. Limits are 24 available rows, 16 formal coordinates, 10 selected rows and 1024 subsets.

For the 72-bit controller, call campaign.solve(menus, prices, scans) or the MCP tool atg_calibration_plan. Supply eight 8 by 5 menus modulo eight sharing the same rank-at-most-two error subspace. Start with scans=[] and append a uniform independent eight-bit error vector when requested. No device access. For each final menu call atg_recursive_discover with its rows, h=3, the assigned quota, the same calibration vectors and error_bound=2. This decision rule screens only the specified stopping policy.

## Reproduce

- Run `python test_recursive.py` to check all 168,480 coefficient tuples across 144 small menus, traces, depth restrictions, malformed input and a polynomial example.
- Run `python campaign.py` to regenerate paired.csv. Each of 100 seeds is reused across two synthetic families. The id strings give zero-based purchased rows for the eight menus. one_stop reoptimizes with the stop policy's quotas and one division. Its bit charge is stop_bits. A direct choice without scans and the fixed three-scan strategy each spend exactly 72 bits. Early stop and screen use at most 72. Menus, rank ceiling, software and computation are free. No model inference, training or real sensors.
- From lean run `lake build ATG.RecursiveDiscovery`. derive, retain and example8 check local substitution and the worked identity. obstruction proves the single-coordinate test and decline proves the numerical comparison under assumed bounds. The completeness induction, saturation argument and probabilities remain written proofs.

The new linear engine and the previous tool have different objectives. Here the score is total certified parity value under scalar additive errors. LXXXII-B priced additional directions under uncertain coefficient rows. Their experimental numbers are not comparable.
