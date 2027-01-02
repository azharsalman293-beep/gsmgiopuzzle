# Experiment 098 — report

<badge color="success">Reproduction passed</badge> Focused run 52854166810.

## Scalar-sum oracle result

- Reconstructed the same Chain4 plaintext and 35-byte selector hashes as experiment 097.
- Tested exactly four Yin-Yang pair-preserving mappings around central residue 2.
- Two block filters: all 35 blocks, or only the 22 blocks whose values are valid x-coordinates (13 zeroed).
- Three operand modes: none, plus 30-byte operand, minus 30-byte operand.
- Total: 24 exact candidate scalars.
- Oracle self-check passed. **Zero of 24 candidates matched** the target address, compressed or uncompressed.

This closes only this pair-preserving scalar-sum family; it does not establish that the clue's Yin-Yang instruction was interpreted correctly.

## 7×5 matrixsumlist after zeroing invalid x positions

Rows:
`[0,0,0,1,0]`
`[0,4,1,0,1]`
`[1,0,0,2,3]`
`[0,4,0,0,3]`
`[4,0,3,0,0]`
`[0,0,3,0,0]`
`[1,3,0,0,0]`

- Row sums: `1,6,6,7,7,3,4`
- Column sums: `6,11,7,3,7`
- Total: 34.
- Yin-Yang row pairs (1↔7, 2↔6, 3↔5): sums `5,9,13`, differences `3,3,1`; center row sum=7.
- Column pairs (1↔5, 2↔4): sums `13,14`, differences `1,8`; center column sum=7.

The row/column sum lists are now a concrete candidate for the creator's `matrixsumlist` clue, but their use as passwords or indices has not been proven. No extra modulo or text decoding is applied.
