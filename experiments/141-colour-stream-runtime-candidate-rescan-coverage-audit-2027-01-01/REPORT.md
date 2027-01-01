# Experiment 141 — colour-stream candidate coverage against the repository-wide prize rescan

Date: 2027-01-01

## Objective
Determine whether the October 2026 repository-wide prize-gate rescan actually closed the candidate-coverage gap identified in Experiments 138–139.

## Pinned source
- Repository: `AppleLamps/combined-puzzle`
- Commit: `c48349a0ccb4fcb363dc79221925e17b9a7a8d08`
- Colour generator: `puzle/gsmgio-5btc-puzzle-master/solver/color_stream_password_audit.py`
- Rescan report: `puzle/docs/PRIZE_GATE_RESCAN.md`
- Rescan JSON: `puzle/gsmgio-5btc-puzzle-master/prize_gate_rescan.json`

## Confirmed facts

1. The colour generator creates 40 unique preimages from two routes (row-major and authenticated spiral), forward/reverse order, both Blue-bit conventions, packed/text/hex forms, count-nibble/decimal forms, and A1Z26 o/i forms.
2. For each preimage it derives three password forms: raw bytes, SHA-256 lowercase-hex text, and SHA-256 digest bytes. It then computes `SHA256(password)` and passes that 32-byte digest to its local `_target` function.
3. The local `_target` in this script checks only the uncompressed Half public point and Half address. It does not check Better Half.
4. The October 2026 repository-wide rescan gates both canonical prize targets under compressed and uncompressed serializations, and its self-test passed 55 planted checks.
5. However, that rescan parses committed file contents and specific encoded representations (raw32 windows in binary files, hex/WIF/mini/base64/decimal forms in text, and SHA-256 of whole files). It does not execute Python programs or evaluate their internal runtime candidate-generation loops.
6. The rescan's per-file entry for `gsmgio-5btc-puzzle-master/solver/color_stream_password_audit.py` records one `derived_sha256` and one `derived_sha256_stripped` candidate: these are hashes of the script file, not the 120 runtime values `SHA256(password)` produced by its loop.
7. The colour audit result reports match labels only and does not serialize the 120 derived scalar digests as candidate values. Therefore the repository-wide rescan cannot be credited with checking those runtime digests merely because it scanned the script and its JSON result.
8. Experiment 139 established overlap for the three candidates associated with the canonical spiral preimage `F73D92` in the Yin-Yang audit's dual-target gate. That overlap is limited to those three derivations; it does not demonstrate coverage of the remaining colour preimage bank.

## Conclusion
The October 2026 rescan is a valid broad scan of committed file-encoded candidates, but it does not close the colour-stream runtime-candidate gap. The uncovered candidate family remains bounded by the 40-preimage generator and three password forms, with at least the three `F73D92` derivations already covered by the separate Yin-Yang audit. The exact number of remaining unique scalar digests is still unknown until candidates are actually regenerated and deduplicated.

## Next executable action
When local analysis execution is available, regenerate the exact 40-preimage bank from the pinned generator, derive all three `SHA256(password)` values per preimage, deduplicate by 32-byte scalar digest, and run the canonical dual-target gate against Half and Better Half under both compressed and uncompressed serializations. Run the gate's planted positive controls in the same test before accepting a negative result.

## Execution status
Source-level audit only. No candidate values were regenerated here, no secp256k1 candidate checks were executed here, and no key was recovered.
