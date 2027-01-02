# Experiment 100 — report

<badge color="success">Reproduction and controls passed</badge> Focused run 52855146669.

## Matrix reconstruction

- Canonical 14×14 image SHA-256: `38125bbdf1ea58b9b30b075bc6bf71e4089d04bba37098317e47097e2f2a1830`.
- Exact 24-marker spiral reproduced: 15 blue, 9 yellow.
- First 24 primes assigned; blue prime sum 484, yellow 479.
- Zeroing blue prime5 leaves 23 active markers and balances both colors at 479. Zeroing blue primes2+3 also balances but leaves22.

## Password/decryption result

- 150 distinct candidate byte strings from row sums, column sums, opposite-end pair sums/differences and row/column concatenations across three zeroing variants.
- Seven fixed blobs; three established crypto forms.
- 3,150 declared combinations; 1,500 applicable attempts; 1,650 skipped by fixed applicability rules.
- C04 positive/negative controls and oracle self-check passed.
- Zero plaintext-gate passes, zero 32-byte scalar checks, zero target-address hits.

This closes only the direct 14×14 matrixsumlist password serializations tested here. It does not rule out using the sums as selectors/indices in a different creator-supported operation.
