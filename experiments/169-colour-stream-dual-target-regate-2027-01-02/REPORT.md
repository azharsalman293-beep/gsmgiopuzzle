# Experiment 169 — colour-stream dual-target re-gate

Date: 2027-01-02
Branch: codex/experiment-110-screen-line-stop-20270101
Status: COMPLETE_NO_MATCH

## Purpose
Execute the exact finite candidate family identified in Experiment 168 and close the Better Half gate omission.

## Frozen inputs and reconstruction
Pinned source: AppleLamps/combined-puzzle, commit `c48349a0ccb4fcb363dc79221925e17b9a7a8d08`.
Source script: `puzle/gsmgio-5btc-puzzle-master/solver/color_stream_password_audit.py`.

The 24-marker streams used were:
- row-major: `101111100010101110011011` (hex `BE2B9B`);
- authenticated counter-clockwise inward spiral: `111101110011110110010010` (hex `F73D92`).

Reconstruction check: placing the spiral markers at the documented 8th, 16th, ..., 192nd spiral positions reproduces the row-major stream exactly. The two sequences agree with the pinned source's published stage-one transcription. The audit's two routes, forward/reverse directions, and exact representations were then reproduced.

## Candidate derivation
- Unique direct preimages: 40.
- Derivations per preimage: 3, exactly as the source script:
  1. SHA256(raw preimage)
  2. SHA256(ASCII lowercase hex of SHA256(raw preimage))
  3. SHA256(binary digest of SHA256(raw preimage))
- Candidate records: 120.
- Unique in-range secp256k1 scalars: 120.
- Candidate manifest SHA256 (sorted 64-hex scalar strings, newline-delimited): `b6da58a64d2ad3ae269bee86dcc30db01adf4711bf8718e8273a56970d4b35e2`.
- Candidate-set SHA256 (sorted scalar bytes concatenated): `38062729f1d5722b9badc330fc9c820f8c24e2d3161fde2aa61e026712a0852d`.

## Gate and controls
Every scalar was reduced modulo secp256k1 order, then its public point was derived using independent pure-Python secp256k1 point multiplication. Both P2PKH serializations were tested.

Targets:
- Half: exact uncompressed public point and HASH160 for compressed/uncompressed serialization.
- Better Half: HASH160 for compressed and uncompressed serialization.

Positive-control validation of curve multiplication, SHA256, RIPEMD160, and Base58Check:
- scalar 1 compressed address: `1BgGZ9tcN4rm9KBzDn7KprQz87SZ26SAMH`;
- scalar 1 uncompressed address: `1EHNa6Q4Jz2uvNExL497mE43ikXhwF6kZm`.
Both match the canonical known addresses for the secp256k1 generator point. The two prize target HASH160 values were also re-derived from their canonical Base58Check addresses before the scan.

## Result
- Candidate scalars gated: 120 / 120.
- Half matches: 0.
- Better Half matches: 0.
- Total prize matches: 0.

**Conclusion:** the specific Better Half gate omission from Experiment 138 is now closed for this exact 40-preimage / 120-scalar family. It is a bounded negative, not evidence that all possible colour-stream interpretations are exhausted. The earlier one strict AES-padding event is not promoted to a semantic accept and is unrelated to a prize-key match.

## Reproducibility note
The 24-marker sequences are taken from the pinned puzzle's documented marker transcription and cross-checked by the row-major/spiral coordinate reconstruction. The candidate-generation grammar is copied exactly from the pinned source audit. No arbitrary transforms, fitted operations, or extra derivation families were added.
