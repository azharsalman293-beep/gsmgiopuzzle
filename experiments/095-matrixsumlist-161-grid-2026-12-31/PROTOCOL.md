# Experiment 095 — matrixsumlist on the recovered 161 tokens

Date: 2026-12-31 · Puzzle NOT SOLVED · Bounded hypothesis census.

## Basis
Experiment 094 recovered the original 161 binary tokens exactly by PSM 4/11 consensus. The creator-authenticated final sequence names `matrixsumlist`; the authenticated Architect text says 23 ciphers and seven intertwined passwords. Since 161=7×23, the 7×23 arrangement is a plausible structural hypothesis, not a quoted instruction.

## Exact scope
Interpret each token's high five bits as an integer 0..31; the low three bits are the constant `110`. Test only two natural stream layouts:
- 7 rows × 23 columns, row-major;
- 23 rows × 7 columns, row-major.
For each, output raw row sums and column sums, prime-valued sum positions, and any exact equality to the already-authenticated yellow/blue totals 479 or 484. Verify sum conservation and the affine relation between top-five-bit sums and full-byte sums.

## Exclusions
No prime-position or prime-value zeroing, reinsertion, modulus, character conversion, cipher selection, encryption/decryption, or yin-yang partition. Those require additional source evidence and must not be fitted to the sums.

## Interpretation
This report is a list of arithmetic consequences of two plausible layouts. A nonempty prime-sum list or any numerical coincidence is not itself a key or an instruction.
