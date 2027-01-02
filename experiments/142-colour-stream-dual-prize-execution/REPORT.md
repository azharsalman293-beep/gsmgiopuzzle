# Experiment 142 — executable dual-prize gate for colour-stream runtime candidates

Date: 2027-01-01

## Purpose
Close the precise coverage gap identified in Experiments 138–141 by preparing a reproducible executable which regenerates the colour-stream candidates and passes them through the canonical prize gate.

## Pinned source and gate
- Source repository: `AppleLamps/combined-puzzle`
- Source commit: `c48349a0ccb4fcb363dc79221925e17b9a7a8d08`
- Candidate generator: `puzle/gsmgio-5btc-puzzle-master/solver/color_stream_password_audit.py`
- Canonical gate: `puzle/gsmgio-5btc-puzzle-master/solver/targets.py`
- Local repository branch: `codex/experiment-110-screen-line-stop-20270101`

## Source-confirmed gate semantics
The canonical `solver.targets` module defines:
- Half: `1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe`, with a published uncompressed public point and HASH160.
- Better Half: `17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa`, with HASH160 only because no public point is exposed.
- `gate_scalar` derives the candidate point and tests Half's exact public point, both serializations' Half HASH160, and both serializations' Better Half HASH160.
- `self_check` validates the address payloads, Half public point, and recorded non-target controls.

This is the correct shared gate for the colour-stream runtime candidate bank. The older colour audit's local `_target` is Half-only.

## Added executable
`experiments/142-colour-stream-dual-prize-execution/colour_stream_dual_gate.py`

The script:
1. Reconstructs the same two routes, forward/reverse orders, Blue-bit conventions, and six representation families from the pinned colour generator.
2. Requires exactly 40 unique preimages before continuing.
3. Recreates all three password forms per preimage: raw, SHA-256 lowercase-hex text, and SHA-256 digest bytes.
4. Computes `SHA256(password)`, reduces to secp256k1 scalar range, and deduplicates scalar values while preserving derivation labels.
5. Calls `targets.self_check()` before accepting a negative result.
6. Runs a synthetic positive control through `targets.gate_point`, requiring a Half exact/uncompressed HASH160 hit and a Better Half compressed HASH160 hit.
7. Applies `targets.gate_scalar` to every unique nonzero scalar and writes a JSON result with all match labels and counts.

Output path on execution:
`experiments/142-colour-stream-dual-prize-execution/colour_stream_dual_gate_results.json`

## Execution status
**Prepared, not executed.** The local analysis execution facility is still under cooldown. No local interpreter, container, or alternate executor was used to bypass that restriction. Therefore:
- no candidate values have yet been regenerated;
- no positive-control run has yet been observed;
- no dual-target candidate scan has yet been executed;
- no key has been recovered.

## Exact next action
Run the committed script in the repository's Python environment. Only if the script exits successfully, the synthetic positive control passes, and `targets.self_check()` passes may a zero-match result be recorded as a bounded negative for this exact 40-preimage/three-password-form family. Any match must be independently reproduced before treating it as a key candidate.


## Runtime execution — 2027-01-02

**Executed successfully in GitHub Actions.** Workflow run:  
https://github.com/azharsalman293-beep/gsmgiopuzzle/actions/runs/53273985070

- Branch: `codex/experiment-110-screen-line-stop-20270101`
- Commit: `af7cf106b226fa0e9e8ce751b5af72f3d32cdf88`
- Job: `colour-stream-dual-gate` (all steps completed successfully)
- Python: 3.11.18
- Pinned upstream solver: `AppleLamps/combined-puzzle@c48349a0ccb4fcb363dc79221925e17b9a7a8d08`
- Runtime dependencies: Pillow 12.3.0; coincurve 21.0.0
- The first attempted run (run 53181186911, on a separate runtime branch) failed at import time because importing `prime_reinsertion_audit` pulled in missing PyCryptodome. It did not execute the candidate scan. The corrected run avoids those heavyweight imports by using the authenticated RGB constants and spiral-position routine directly, and resolves the pinned solver through the vendored path.

### Verified result

- Canonical `targets.self_check()`: passed.
- Synthetic dual-target positive control: passed (Half exact/uncompressed HASH160 and Better Half compressed HASH160).
- Unique colour preimages reproduced: **40**.
- Password/scalar derivation records: **120**.
- Unique nonzero scalar candidates: **120**.
- Canonical F73D92 overlap records: **3**.
- Matches against either actual prize target: **0**.
- Result: `NO_MATCH_IN_ENUMERATED_COLOUR_STREAM_FAMILY`.

This closes only the precise 40-preimage × 3-password-form family tested here. It does not establish that the overall puzzle is unsolved by all possible methods, and it is not a key recovery. No candidate private scalar matched either prize address.

Machine-readable result: `colour_stream_dual_gate_results.json`  
Actions artifact: `experiment-142-colour-stream-dual-prize-results` (artifact ID 18456330868; SHA-256 `3170dc01a9e1dc443799890e7e4d0af8b6057916e04c570117cc0ba2d470bfaa`).
