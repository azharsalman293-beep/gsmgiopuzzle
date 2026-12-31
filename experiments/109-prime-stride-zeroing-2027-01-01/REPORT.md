# Experiment 109 — prime-stride zeroing

Date: 2027-01-01  
Status: **EXECUTED / BOUNDED NEGATIVE**  
Puzzle status: **NOT SOLVED**

## Result

Three dedicated GitHub Actions runs succeeded: [53045797599](https://github.com/azharsalman293-beep/gsmgiopuzzle/actions/runs/53045797599), [53045989240](https://github.com/azharsalman293-beep/gsmgiopuzzle/actions/runs/53045989240), and [53046062597](https://github.com/azharsalman293-beep/gsmgiopuzzle/actions/runs/53046062597) (jobs 164255982815, 164256638727, and 164256877893). The third run uploaded artifact 18361479826; ZIP SHA-256: `d107c1a5c4cf4e45d5c423f24f78569cc70fc7fce1c4677d02f3965b63f4e8c4`. All three runs produced identical counts and verdicts.

- Primary source hash matched; TAIL570 split into two verified 285-character A-I rails.
- All 24 preregistered combinations ran (four prime strides × three rail masks × two semantics); all fixtures and preservation checks passed.
- 20 outputs had even length and were eligible for the equal-half A1Z26 comparison; four deletion outputs were odd-length and correctly marked ineligible.
- **Zero** exact equal-half balance events.
- Smallest nonzero half-sum difference was 4: prime stride 5, A-rail only, replace selected characters with `0` (half sums 1390 and 1386).
- The nearest result is not a match and is not promoted as a signal.

This closes only periodic one-based prime-stride zeroing of the original paired TAIL570 rails under the declared A/B/both × delete/replace rules. It does not test arbitrary offsets, other masks, alternate split rules, or cryptographic derivations.

## Reproduction

```text
python experiments/109-prime-stride-zeroing-2027-01-01/scripts/p01_prime_stride_zeroing.py
```

Machine-readable output: [p01_prime_stride_zeroing_report.json](results/p01_prime_stride_zeroing_report.json). Protocol: [PROTOCOL.md](PROTOCOL.md).
