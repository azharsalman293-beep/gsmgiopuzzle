# Experiment 168 — scope check: direct colour-stream candidates vs universal re-gate

Date: 2027-01-02
Pinned upstream source: AppleLamps/combined-puzzle @ c48349a0ccb4fcb363dc79221925e17b9a7a8d08

## Finding
The older `solver/color_stream_password_audit.py` is genuinely Half-only at its direct scalar gate:
- It derives scalar = SHA256(password) mod secp256k1 order.
- It derives an uncompressed public key.
- It compares the public point to Half's X/Y and the uncompressed P2PKH address.
- It does not compute HASH160 for either serialization against Better Half.

Its result records 40 unique preimages, 360 AES attempts, one strict-padding event, no semantic accept, and no target scalar matches. It does not serialize the 120 SHA256-derived scalar candidates (40 preimages × 3 password forms) into its JSON result.

## Important correction to the proposed follow-up
The repository's `solver/universal_regate.py` scans JSON artifacts for literal 64-hex tokens, then re-gates both prize targets under big-endian and byte-reversed readings. Its committed result reports:
- 163 JSON files / 1,402,149,098 bytes scanned;
- 793,185 unique 64-hex tokens;
- 1,586,356 unique in-range scalar readings;
- both Half and Better Half HASH160 gates under compressed and uncompressed serialization;
- no prize matches; positive controls passed.

However, this does **not** close the colour-stream omission: the 120 derived SHA256(password) scalars are generated in memory by `color_stream_password_audit.py` and are absent from its JSON output. A token scan of JSON cannot recover values that were never written there. Thus the exact 120-member family remains a real, finite coverage gap unless another artifact independently records the same digests.

## Interpretation boundary
- Do not describe the entire repository candidate corpus as untested: the broad universal re-gate is extensive and its two-target gate is explicit.
- Do not claim the 120 colour-stream candidates have already been checked against Better Half merely because the universal JSON scan ran.
- Conversely, no candidate match is known. The direct audit's one padding event is not evidence of plaintext or a key.
- The image-derived colour sequence must be reconstructed from the pinned `puzzle.png` before claiming an independent reproduction of the 120 candidates.

## Next bounded action
Recreate the 40 source preimages from the pinned image and the exact row-major/authenticated-spiral routes; derive all three password forms per preimage; gate each SHA256(password) scalar with the canonical two-target gate, including Better Half HASH160 under both public-key serializations. Record candidate digests and exact labels so the result can be independently audited. Do not widen the route family or add new colour transforms.
