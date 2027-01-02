# Experiment 169 — Color-stream full two-target re-gate

Date: 2027-01-02  
Status: COMPLETE_NO_MATCH for the exact bounded candidate family  
Upstream source pinned: `AppleLamps/combined-puzzle` commit `c48349a0ccb4fcb363dc79221925e17b9a7a8d08`

## Question

The upstream `color_stream_password_audit.py` tests scalar candidates only against Half's known uncompressed public point and address. Does its exact candidate family match either real prize target when Better Half is checked correctly by HASH160 under both public-key serializations?

## Reproduction

Reconstructed the 24 colored markers from the stored Experiment 069 marker records. Route streams:

- authenticated spiral: `BBBBYBBBYYBBBBYBBYYBYYBY`
- row-major: `BYBBBBBYYYBYBYBBBYYBBYBB`

Reimplemented the upstream candidate generator literally:

- routes: row-major and authenticated spiral
- sequence direction: forward and reverse
- bit polarity: blue_bit 0 and 1
- representations: packed bits, ASCII bit text, packed-byte hex text, count nibbles (packed and hex text), decimal counts, A1Z26 o/i

Result: 40 unique byte preimages, matching the upstream JSON's `unique_preimages=40`.

For each preimage, reproduced the three upstream password forms:
1. raw bytes
2. SHA256(preimage) lowercase hexadecimal ASCII
3. SHA256(preimage) raw digest

For each password, derived the candidate bytes as `SHA256(password).digest()`, interpreted big-endian and reduced modulo secp256k1 order N, matching upstream `_target` semantics.

Total: 120 scalar candidates.

## Correct acceptance gates

Each candidate point was derived on secp256k1 and checked against:

- Half exact public point (x,y)
- Half HASH160 for compressed and uncompressed public-key encodings
- Better Half HASH160 for compressed and uncompressed public-key encodings

Target constants:
- Half: `1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe`, HASH160 `a9553269572a317e39f0f518cb87c1a0ee1dbae4`
- Better Half: `17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa`, HASH160 `4bc468447fe1b048ad030a2f9a125478eabc4ed6`

Both Base58Check address payloads were decoded and independently verified against the stored HASH160 values. Half's known uncompressed public point independently hashes to Half's address payload.

A synthetic positive control derived a known test scalar's public point and verified both compressed and uncompressed HASH160 branches against their planted expected values.

## Results

- Unique preimages: 40
- Password forms per preimage: 3
- Scalar candidates checked: 120
- Distinct reduced scalar values: 120
- Half exact-point matches: 0
- Half compressed/uncompressed HASH160 matches: 0
- Better Half compressed/uncompressed HASH160 matches: 0
- Total prize-target matches: 0
- Address constant checks: PASS
- Synthetic serialization-gate positive control: PASS

## Conclusion

The upstream negative result was incomplete for Better Half because its local `_target` function only compared Half's uncompressed public point and address. This experiment closes that specific coverage gap for the exact 120 scalar candidates: none matches either prize address under the correct target gates.

This is a bounded negative result only. It does not reject other transformations, other color interpretations, other puzzle stages, or any candidate family not included in the upstream color-stream generator. No private key was recovered.

## Reproduction caveat

The marker coordinates were taken from the archived Experiment 069 report's marker records, and the candidate-generation logic was transcribed from the pinned upstream source. The upstream source's original image sampling was not rerun in this environment; equality was checked at the stream/candidate-count level (24 markers per route and 40 unique preimages), not by byte-for-byte comparison against an exported upstream preimage list (none is stored in the upstream JSON).
