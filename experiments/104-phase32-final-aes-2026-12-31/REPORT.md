# Experiment 104 — restored candidate families and final AES replay

**Status: REPRODUCTION PASS / NO PRIZE MATCH.** This is a reproducible negative for the enumerated candidate families and the four registered AES forms; it is not a proof that the puzzle is unsolvable.

- Branch: `fix/experiment-104-cosmic-control-id-20261231`
- Tested commit: `3b062ad3fbfa0d1a89939253378500a96127f940`
- Push run: [52931824127](https://github.com/azharsalman293-beep/gsmgiopuzzle/actions/runs/52931824127)
- PR run: [52931833746](https://github.com/azharsalman293-beep/gsmgiopuzzle/actions/runs/52931833746)
- Artifact ID: `18316225744` (nine JSON reports, including the complete P01 report)
- PR #17 remains open; do not merge without explicit instruction.

## Restored and executed dependency chain

| Experiment | Result |
|---|---|
| 096 marker matrixsumlist | 24 markers; blue 15 / yellow 9; sums 484 / 479; controls pass |
| 097 Chain4 reconstruction | 1151-byte plaintext hash `e4269ed5fbb2...`; 35 blocks; 22 valid x-coordinates; selector 35 bytes; controls pass |
| 098 Yin-Yang operation maps | 24 registered mappings; zero target hits |
| 099 7x5 matrixsumlist passwords | 73 materials; 730 attempts; 803 skipped; zero plaintext gates / hits |
| 100 14x14 matrixsumlist | 150 materials; 1500 attempts; 1650 skipped; zero plaintext gates / hits |
| 101 Architect Yin-Yang words | 58 materials; 580 attempts; 638 skipped; zero gates / hits |
| 102 14x14 Architect Yin-Yang | 120 materials; 1200 attempts; 1320 skipped; zero gates / hits |
| 103 7x16 matrix | 16 survivors; 549 scalar candidates; zero invalid scalars; zero target hits |

## Final AES result

- Candidate materials: **1,443**
- Declared material/form combinations: **5,772**
- AES attempts: **4,841**
- Skipped: **931**
- PKCS#7 padding-valid outputs: **10**
- Scalar observations: **0**
- Exact target-address matches: **0**
- Canonical Cosmic positive control: **PASS**, plaintext matches the committed Cosmic file exactly.

All ten padding-valid outputs are 79-byte bodies. Their printable ratios range from about 0.316 to 0.481; none passes the structured-071 or A04 letter gate, none contains the tracked instruction markers (INCASE, PRIVATE, HALF, BETTER, FUNDS, GSMG, BTCSEED, MATRIX), and none parses as a 32-byte scalar, hex scalar, or WIF. Nine derive from experiment 103 candidate encodings; one derives from experiment 100. Treat these as padding events, not recovered plaintext.

## Provenance boundary

The helper scripts were recovered from their dedicated experiment branches, not invented. However, reproducibility is not proof of creator intent. In particular, E_C and E_S are reproduced from earlier primary-artifact chains, and E_B[:2] comes from the primary-derived Cosmic plaintext. The eight-byte XOR mask is secondary-only (attributed to GalloClaudio64 issue #68, with no creator source). The 1151-byte Chain4 plaintext is therefore a reproducible solver reconstruction, not authenticated creator plaintext. Its input is a 1169-byte slice of the primary Cosmic payload with a drop-last/XOR construction; do not confuse that derived 1168-byte buffer with the separate community-described 1168-byte Chain4 object whose independent bytes were never recovered. Keep Chain4/Yin-Yang conclusions conditional on the secondary mask and solver interpretation.

A complete solution still requires an independently reproducible private scalar whose address equals `1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe`.
