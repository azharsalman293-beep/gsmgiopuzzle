# Experiment 099 — matrixsumlist as seven password strands

Date: 2026-12-31 · Puzzle NOT SOLVED · Bounded candidate test.

## Source matrix
Rebuild the 35-byte selector and Chain4 x-blocks. Arrange selector residues mod5 in 7×5 row-major order; zero the 13 positions aligned to invalid x-coordinates. This yields seven 5-byte rows (candidate password strands) and five columns (candidate operation strands).

Verified matrix:
`00010 / 04101 / 10023 / 04003 / 40300 / 00300 / 13000`
Row sums: `1,6,6,7,7,3,4`; column sums: `6,11,7,3,7`; total34.

## Candidate forms
Test each row as a strand forward/reversed, raw bytes/ASCII digits/CSV. Test row sums, column sums, Yin-Yang pair sums, their forward/reversed raw/ASCII/CSV forms, and the flattened matrix forward/reversed raw/ASCII. Deduplicate identical byte strings. No other transformations.

## Crypto and controls
Reuse C04's seven fixed blobs, three established forms (EVP-SHA256 salted, EVP-MD5 salted, SHA256-derived key with zero IV), plaintext gate, and verified scalar/address oracle. Run C04's positive/negative controls first. Candidate passwords and plaintexts are never printed or written; only hashes/counts/hit booleans.

## Interpretation boundary
This is a direct reading of seven rows × five operation columns and the explicit "both beginning and end" clue. A successful decrypt is not automatically a private-key hit; scalar outputs must pass the verified target-address oracle.
