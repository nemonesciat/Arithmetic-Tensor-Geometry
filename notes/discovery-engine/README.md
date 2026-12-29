# LXXXII-B · Designing discoveries under shared uncertainty

[Review draft](paper-lxxxii-b.pdf) · [Source](paper-lxxxii-b.typ) · [Volume III](../../volume-iii/Discovery-engine.md) · [Lean](../../lean/ATG/DiscoveryEngine.lean) · [Paired observations](paired.csv)

LXXXII already covers cubic reconstruction. Ben Krueger proposed the research direction. OpenAI Codex developed the argument, implementation, experiments and exposition. Priority is open.

## Try the engine

Use Python 3.10+ from this directory. No dependencies or server required.

```python
from discovery import solve
r = solve(rows=[[1,0,0],[0,1,0],[1,1,2],[0,0,1]],
          loads=[1,2,3,4], prices=[1,3,7], budget=3)
print(r)
```

The selected zero-based rows 0, 1, 2 add to twice [1,1,1] modulo four. Their masks XOR to zero. The first two binary readings supply the first two parities. Subtract those from the parity of the sum to get the third. The guaranteed, expected and possible bonus is 7. Change loads to [1,2,4,4] and the same triple only has a chance of revealing the new direction.

Each set bit of a load adds twice a shared binary vector to the row. Different bits denote independent uniform vectors for the mean. Omitted loads mean zero correction. Use objective "guaranteed", "expected" (default) or "possible". Scores value directions beyond the mod-two span only. Witnesses certify guaranteed directions. The reported expected value is an exact rational string. A parity direction v means that adding the specified readings modulo four gives twice the inner product with v. Halve the even residue to read its parity.

For ATG-Prover place [discovery.py](discovery.py) beside server.py, import discovery, append `discovery.schema(tool)` to tools and register `handlers['atg_discover']=discovery.solve` before dispatch. The local 0.19.0 server already includes this registration. Restart existing MCP sessions to refresh their tool list.

## Evidence

- `python -I test_engine.py` independently scores 64 menus times 256 assignments. Checks include invalid input, tampered certificates and six-line recovery for each omitted line on 66 flags.
- `python -I benchmark.py` regenerates paired.csv with 300 seeds per condition. Each row includes reward, selected indices (three single digits, preserve leading zeros) and predicted mean. The explicit seeds regenerate the slate, masks, offsets and hidden bits. Only the first member of a shuffled slate is used by random. Hindsight is ineligible. The score oracle enumerates the row span. All eligible policies may inspect the same 24 triples and purchase three rows. CPU time is not matched. The rotated control was added after inspecting the original comparison. Neither inference nor training was used.
- Full search is tested separately on 200 menus with three objectives each, compared against exhaustive scoring of all 120 triples. The same forecast function is used for both searches. Leaf savings are not a runtime guarantee.
- From lean run `lake build ATG.DiscoveryEngine`. In ATG.DiscoveryEngine, cancel proves the modular cancellation implication columnwise, prune checks the cutoff given the monotonicity and rank bounds, and recover is only final count arithmetic. None verifies Python, statistical priors, or the full manuscript.

The method assumes known dependencies. A useful falsification test is to rotate the loading metadata while leaving the real probes fixed. See §6 for the disappearance of the observed advantage.
