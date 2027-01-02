# Experiment 168 — Better Half gate gap: exact scope reconciliation

Date: 2027-01-02
Branch: codex/experiment-110-screen-line-stop-20270101

## Primary source inspected
Pinned upstream repository: `AppleLamps/combined-puzzle`
Commit: `c48349a0ccb4fcb363dc79221925e17b9a7a8d08`

Files:
- `puzle/gsmgio-5btc-puzzle-master/solver/color_stream_password_audit.py`
- `puzle/gsmgio-5btc-puzzle-master/color_stream_password_audit.json`
- `puzle/gsmgio-5btc-puzzle-master/solver/targets.py`

## Exact finite family in the upstream audit
The direct colour-stream audit records:
- 2 traversal routes: row-major and authenticated spiral;
- forward and reverse order;
- both Blue-bit conventions;
- packed bits, bit text and hex text;
- count nibbles, nibble hex text, decimal counts and A1Z26 o/i;
- 40 unique preimages;
- 3 password forms per preimage;
- 360 AES attempts;
- 120 scalar derivations (SHA256(password));
- 1 strict-padding event, no semantic plaintext, no scalar match.

## Gate defect confirmed
The source imports only `TARGET_ADDRESS`, `TARGET_X`, and `TARGET_Y` from `prime_reinsertion_audit`. Its `_target(data)` derives an uncompressed public key and accepts only when both exact coordinates and the Half address match.

It does not compare the candidate's HASH160 against Better Half's target. The upstream result's `target_scalar_matches: []` is therefore a valid negative only for the Half exact-point gate. It is not a negative for Better Half.

Canonical target definitions in the same pinned source:
- Half address: `1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe`, public point known.
- Better Half address: `17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa`, HASH160 `4bc468447fe1b048ad030a2f9a125478eabc4ed6`; no public point is available because it has never been spent.

## Reconciliation against this project's Experiment 069
Experiment 069's separate `second_door_yellowblueprimes_audit.py` imports both `HALF_ADDRESS` and `BETTER_ADDRESS` and its `_prize_hit` compares compressed and uncompressed P2PKH addresses. That is the correct two-target gate.

However, the committed Experiment 069 `report.json` does not contain a replay record for the exact 40 preimages emitted by the upstream `color_stream_password_audit.py`. Its broader 4,240-material historical replay lists five other source reports; it does not list `color_stream_password_audit.json`. Therefore the Better Half gap for these exact 40 preimages is **not shown closed** by the available Experiment 069 evidence.

The mere existence of a broader two-target audit script is not proof that these exact 120 scalars were fed into it.

## Status
- Source-level defect: CONFIRMED.
- Better Half re-gate of exact 120 candidates: NOT YET EXECUTED.
- No new scalar candidates or address matches were derived in this experiment.
- Do not report the old zero-match as a complete two-target negative.
- Do not report a Better Half hit.

## Next bounded execution
Recreate the 40 preimages byte-for-byte from the pinned image and exact traversal rules, derive the same 120 SHA256(password) scalar candidates, then gate each against:
1. Half exact public point and both P2PKH serializations;
2. Better Half HASH160 under both compressed and uncompressed serializations.

Require positive-control validation of the secp256k1/Base58Check gate and exact byte/hash agreement with the upstream 40-preimage report before accepting a result.
