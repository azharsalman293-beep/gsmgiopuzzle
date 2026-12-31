# Experiment 109 — prime-stride zeroing

Date: 2027-01-01  
Status: **EXECUTED / BOUNDED NEGATIVE**  
Puzzle status: **NOT SOLVED**

## Result

Dedicated GitHub Actions runs [53045797599](https://github.com/azharsalman293-beep/gsmgiopuzzle/actions/runs/53045797599) and [53045989240](https://github.com/azharsalman293-beep/gsmgiopuzzle/actions/runs/53045989240) both succeeded (jobs 164255982815 and 164256638727). The latest run uploaded artifact 18362258200; ZIP SHA-256: `8d9890d9b2b336f249c6b2f6c65b19ffdd85a2098dd912042540b1cc2a45d7e2`. The first run's artifact was 18361988572 (ZIP SHA-256 `2fd6f6d09f2a8f73fb386eab0e1544a184dc755cc5604c0ba955e13902801e33`). Both runs produced identical counts and verdicts.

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
