# Experiment 137 — correction of Experiment 136: second-door target gate is correct
Date: 2027-01-01

## Why this correction exists
Experiment 136 incorrectly concluded that `second_door_yellowblueprimes_audit.py` compared candidates against secondary/non-prize addresses. Re-reading the pinned source's canonical target definitions and the committed JSON disproves that conclusion. Experiment 137 supersedes the target-gate finding in Experiment 136.

## Pinned source and artifacts
- Source repository: `AppleLamps/combined-puzzle`
- Pinned commit: `c48349a0ccb4fcb363dc79221925e17b9a7a8d08`
- Script: `puzle/gsmgio-5btc-puzzle-master/solver/second_door_yellowblueprimes_audit.py`
- Canonical targets: `puzle/gsmgio-5btc-puzzle-master/solver/targets.py`
- Committed result: `puzle/gsmgio-5btc-puzzle-master/second_door_yellowblueprimes_audit.json`

## Verified correction

The canonical `targets.py` explicitly defines:
- `HALF_ADDRESS = 1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe`
- `BETTER_ADDRESS = 17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa`

Those are the two funded prize addresses. The two different Cosmic base-38-derived addresses are explicitly recorded in `NON_TARGETS`, not in `HALF_ADDRESS` or `BETTER_ADDRESS`.

The audited script imports `BETTER_ADDRESS` and `HALF_ADDRESS` from `.targets`, sets:
```python
PRIZE = {
    "Half": HALF_ADDRESS,
    "Better_Half": BETTER_ADDRESS,
}
```
and its `_prize_hit()` derives both compressed and uncompressed P2PKH addresses for each candidate scalar and compares them to both imported targets. Therefore the scalar gate does test the actual funded addresses. Experiment 136's claim that it does not is wrong.

The committed JSON independently records the exact same two values under `prize_addresses`, with:
- `unique_preimages = 134`
- `scalar_attempts_unique = 678`
- `prize_matches = []`
- `aes_attempts = 4020`
- `strict_padding_hits = 11`
- `semantic_or_format_hits = []`
- `alternate_structure_hits = []`
- `status = NO_MATCH`

## Correct interpretation

The old JSON's scalar `NO_MATCH` is a valid bounded negative for the 678 unique scalar candidates produced from those 134 preimages and the exact expansion/scalar forms implemented by that script, against both funded prize addresses and both P2PKH serializations.

It is not a universal negative for all possible second-door readings. The script's own `scope_note` excludes plain spiral bit orders, the published 15/9 colour-count reinsertion, and unconstrained password search. The 4,020 AES attempts and 11 strict-padding events are a separate gate; none became a readable/format or alternate-structure hit. Do not describe 11 padding events as plaintext recovery.

## Remaining audit-quality limitation

The script's custom `_prize_hit()` contains no explicit planted positive-control test in the same run. The canonical `targets.py` separately documents address/hash160 consistency checks and the known Half public point, but this turn did not execute those self-checks or rerun the audit. This is a source/result audit, not a fresh execution.

## Disposition
- Mark Experiment 136's target-mismatch conclusion **withdrawn / superseded**.
- Retain the finite negative from the committed JSON: 134 preimages, 678 unique scalar candidates, zero exact funded-address matches.
- Do not rebuild this same preimage set merely to change the target addresses; they were already correct.
- A useful next test is a separately executed, reproducible positive-control harness for this exact custom gate, followed only by genuinely uncovered candidate families. Avoid duplicating the 678 scalar checks without a new hypothesis.

No private key was found or derived in this review.
