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
