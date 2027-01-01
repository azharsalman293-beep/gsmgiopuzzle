# Experiment 138 — direct colour-stream gate omits Better Half
Date: 2027-01-01

## Objective
After correcting Experiment 136, inspect adjacent first-image colour-stream tests for a genuine target-coverage gap. This review is source-level only; no candidate derivation or script execution was performed.

## Pinned source
- Repository: `AppleLamps/combined-puzzle`
- Commit: `c48349a0ccb4fcb363dc79221925e17b9a7a8d08`
- Script: `puzle/gsmgio-5btc-puzzle-master/solver/color_stream_password_audit.py`
- Result: `puzle/gsmgio-5btc-puzzle-master/color_stream_password_audit.json`

## Finding: this is a real, narrower gate omission

The script imports only:
```python
from .prime_reinsertion_audit import BLUE, YELLOW, TARGET_ADDRESS, TARGET_X, TARGET_Y
```

Its `_target(data)` function:
1. Interprets the 32-byte input as a scalar modulo secp256k1 order.
2. Derives only an **uncompressed** public key.
3. Requires the derived X and Y coordinates to equal `TARGET_X/TARGET_Y`.
4. Requires the derived P2PKH address to equal `TARGET_ADDRESS`.

This is a Half exact-public-point test. It does not import or compare `BETTER_ADDRESS` / `BETTER_H160`, and it does not test compressed/uncompressed HASH160 serializations for Better Half.

That omission matters because canonical `targets.py` defines two distinct funded targets:
- Half: `1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe` (spent; public point available).
- Better Half: `17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa` (never spent; HASH160 gate required).

## Exact family affected

The source constructs colour-stream preimages from:
- row-major and authenticated-spiral marker orders;
- forward and reverse directions;
- both Blue-bit conventions;
- packed bits, bit text, and hex text;
- 15/9 count nibbles, packed and hex text;
- decimal count strings;
- A1Z26 `o/i` strings.

The repository ledger records 40 unique preimages and 360 AES attempts. For the scalar check, the script tests `SHA256(password)` for each of three password forms (raw, SHA-256 lowercase hex, and SHA-256 digest). This is a finite 120-candidate scalar family before any deduplication.

The committed result's zero `target_scalar_matches` is therefore a valid negative for its implemented Half-only exact-point gate, but it is **not** a complete negative for Better Half.

## Important distinction from Experiment 136

This does not revive Experiment 136. The `second_door_yellowblueprimes_audit.py` script correctly imports both funded addresses and compares both compressed and uncompressed P2PKH forms. Its 678-scalar negative remains valid within its own finite scope.

Experiment 138 identifies a separate issue in `color_stream_password_audit.py`, not in the Second Door script.

## Next action
Reconstruct the exact 40-preimage family and re-gate its 120 scalar derivations against both canonical targets:
- Half by exact public point and both address serializations;
- Better Half by HASH160 under both compressed and uncompressed serializations.

Before treating this as an uncovered prize search, inspect whether the later repository-wide `prize_gate_rescan` independently parsed and re-derived these exact scalar candidates from this script/result. The current review did not establish that it did.

No candidate was re-derived in this review, no script was executed, and no key was found.
