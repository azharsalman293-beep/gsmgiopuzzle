# Experiment 099 — report

<badge color="success">Controls and reproduction passed</badge> Focused run 52854800230.

## Matrix
The 7×5 selector-residue matrix after zeroing the 13 invalid-x positions is:
`00010 / 04101 / 10023 / 04003 / 40300 / 00300 / 13000`

- Seven row sums: `1,6,6,7,7,3,4`
- Five column sums: `6,11,7,3,7`
- Yin-Yang row pair sums: `5,9,13,7`
- Yin-Yang column pair sums: `13,14,7`
- Matrix total: 34.

## Password candidate result

- 73 distinct candidate byte strings after deduplication.
- Seven fixed blobs; three established crypto forms (EVP-SHA256 salted, EVP-MD5 salted, SHA256-derived key with zero IV).
- 1,533 declared combinations; 730 applicable attempts; 803 skipped for recorded applicability reasons.
- C04 positive/negative controls and oracle self-check all passed.
- Zero plaintext-gate passes, zero 32-byte scalar checks, zero target-address hits.

This closes only the tested row strands, row/column sum lists, pair sums, flattened matrix, and their direct forward/reverse raw/ASCII/CSV forms. It does not prove the 7×5 matrix is not involved in the final password through a different primary-supported operation.
