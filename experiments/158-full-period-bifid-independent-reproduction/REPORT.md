# Experiment 158 — independent full-period Bifid reproduction for SalPhaseIon

Date: 2027-01-02

## Source and inputs

Pinned upstream notebook:
- Repository: Naddiseo/gsmgio-5btc-puzzle
- Commit: 9e61693404ef74e8e681598116d371924f399ffa
- File: salphaseion.ipynb, cell 6 (the 570-symbol FAED segment).

The exact 570-character ciphertext was independently transcribed from the pinned source and checked against the published SalPhaseIon segment. The candidate key is `DBIFHCEG`, supported by the adjacent 91-symbol ordered-subsequence observation recorded in experiment 157.

## Method

Construct a 5×5 keyed square by taking `DBIFHCEG` followed by the standard alphabet `ABCDEFGHIKLMNOPQRSTUVWXYZ`, omitting duplicates. Decode the complete 570-character text using standard Bifid with period equal to the entire ciphertext length:

1. Map each ciphertext symbol to its square row and column.
2. Concatenate all row coordinates, followed by all column coordinates.
3. Split the coordinate stream into two 570-element halves.
4. Pair corresponding row/column coordinates and map back through the square.

Then independently re-encode the resulting plaintext with the inverse operation.

## Reproduced results

- Ciphertext length: 570
- Plaintext length: 570
- Plaintext prefix: `BTCSEED`
- Plaintext SHA-256: `0c5d984f90e9baefc09f1d3888e62acbd101f9b0194887e2ae88fc6c9967745e`
- Inverse Bifid re-encoding: exact byte-for-byte equality with all 570 ciphertext symbols.
- Odd-position rail: 285 symbols.
- Even-position rail: 285 symbols.
- Removing I/O from the odd rail: 256 symbols.
- Removing the same aligned positions from the even rail: 256 symbols.

The exact rail prefixes:
- Odd rail: `TSEDMKAHSHKDSKVXPHRQEDBNSD...`
- Even rail: `BCEDEECEDBCDBCDDBCCCCDCBEBDCDB...`

## Interpretation

**Verified computationally:** the stated Bifid transform, full-period convention, 570-symbol length, exact inverse round trip, `BTCSEED` prefix, and the 285/285 → 256/256 aligned rail lengths.

**Not established:** that `BTCSEED` is a password or seed; that either rail encodes a private key; that the adjacent 91-symbol block was intended by the creator to specify this key; or that the output yields either funded prize key.

The 91-symbol subsequence alignment is supporting evidence, not by itself a proof of intended construction. In particular, the reported permutation significance test is conditional on a chosen representation and should not be treated as global proof. More recent public research also reports multiple square orders can produce the same short `BTCSEED` header under a fixed search family; uniqueness must be demonstrated against a declared complete key census, not inferred from the header alone.

## Next discriminating route

Use the preserved original paired positions and the exact 91/472/479 source-span hypothesis only where a primary clue supplies the index/placement operation. The current public continuation report 072 finds residual order structure after marker-prefix removal and conditional shuffles, but its concrete prime-bit selector family is negative. A position-dependent decoder remains open; do not repeat static bit maps or prime-to-bit sweeps without a new rule.

No AES plaintext or prize private key was recovered in this experiment.
