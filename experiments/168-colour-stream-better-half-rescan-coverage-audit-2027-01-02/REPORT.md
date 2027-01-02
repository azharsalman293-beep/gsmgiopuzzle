# Experiment 168 — colour-stream candidate gate coverage audit

Date: 2027-01-02
Branch: codex/experiment-110-screen-line-stop-20270101

## Question
Did the repository-wide prize-gate rescan close the Better Half omission identified in Experiment 138 for the exact colour-stream password family?

## Pinned source evidence
Repository: AppleLamps/combined-puzzle
Commit: c48349a0ccb4fcb363dc79221925e17b9a7a8d08

### Colour-stream audit
File: `puzle/gsmgio-5btc-puzzle-master/solver/color_stream_password_audit.py`

The function `_target(data)`:
- interprets a 32-byte value as a scalar modulo secp256k1 order;
- derives only an uncompressed public key;
- compares the point and P2PKH address only to Half;
- does not test Better Half HASH160 under compressed or uncompressed serialization.

Its committed result `color_stream_password_audit.json` reports:
- 40 unique preimages;
- 360 AES attempts;
- one strict-padding event;
- zero semantic accepts;
- zero scalar matches under its Half-only gate.

The script creates three scalar candidates per preimage:
`SHA256(raw)`, `SHA256(SHA256(raw).hexdigest().encode("ascii"))`, and `SHA256(SHA256(raw).digest())`.
That is up to 120 candidate derivations before deduplication.

### Repository-wide rescan
File: `5g-puzzle/analysis/PRIZE_GATE_RESCAN.md`
Result: `5g-puzzle/analysis/prize_gate_rescan.json`

The rescan reports 122 files, 33,867 unique scalars and zero hits against both targets. It explicitly lists the files and candidate counts. Neither `color_stream_password_audit.py` nor `color_stream_password_audit.json` appears in the scanned-file inventory. The script itself is not in the repository's 122-file scan inventory, and its result JSON is also absent.

The rescan's 120 `derived_sha256` aggregate is not evidence that these exact 120 colour-stream candidates were included: the inventory does not identify them and does not list the result artifact. Do not infer coverage from the coincidental aggregate count.

## Finding
**The documented Better Half gate omission remains open for this exact family.** The repository-wide rescan is a strong bounded negative for the files it actually scanned, but it does not establish that the 120 colour-stream scalar candidates were among them.

## Required next test
Reconstruct the 40 preimages from the pinned puzzle image and source script, derive the exact three SHA-256 scalar forms per preimage, then run each unique 32-byte candidate through the canonical target gate:
- Half: exact public point and HASH160 under both serializations;
- Better Half: HASH160 under both serializations.

Record candidate hashes and target verdicts. Do not infer a match from AES padding. A positive result must reproduce the exact funded address.

## Current disposition
No new candidate was gated in this source audit. No prize match is claimed. This report documents a real, precisely bounded coverage gap, not a recovered key.
