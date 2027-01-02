# Experiment 157 — independent check of the SalPhaseIon 91-symbol key-order lead

Date: 2027-01-02

## Scope

This is a narrow independent transcription check of a public research lead. It does not claim a puzzle solution and does not rerun AES cracking.

Canonical source pinned:
- Repository: Naddiseo/gsmgio-5btc-puzzle
- Commit: 9e61693404ef74e8e681598116d371924f399ffa
- File: salphaseion.ipynb, cell 1 (the 91-symbol a–i block before the binary marker).

## Reproduced observation

The first 91 single-character tokens in that cell compact to:

`DBBIBFBHCCBEGBIHABEBEIHBEGGEGEBEBBGEHHEBHHFBABFDHBEFFCDBBFCCCGBFBEEGGECBEDCIBFBFFGIGBEEEABE`

The nine-symbol sequence `DBIFHCEGA` occurs as an ordered subsequence at zero-based positions:

`0, 1, 3, 5, 7, 8, 11, 12, 16`.

The skipped symbols at positions 2, 4, 6, 9, 10, 13, 14, 15 are:

`B B B C B B I H`.

This exactly reproduces the proposed alignment to the nine-symbol prefix of the published Bifid square order `DBIFHCEGA`. The check was performed directly against the pinned notebook transcription, not copied from the third-party report.

## Interpretation and confidence

- **Verified:** the 91-symbol transcription and the stated ordered-subsequence positions.
- **Supported but not independently established here:** that `DBIFHCEG` is the intended key for the adjacent 570-symbol block. This is a known community decoding claim and needs its own reproducible cipher verification from the exact source bytes.
- **Hypothesis:** the 91-symbol block supplies key-order material for the adjacent 570-symbol ciphertext rather than being an independent plaintext.
- **Not established:** why the filler symbols are skipped, whether the remaining 74 symbols encode anything, or whether this branch yields either remaining AES password/private key.

The statistical p-values in the external GSMR report were not independently reproduced in this experiment. Do not promote the interpretation to creator-confirmed fact.

## Next discriminating test

Reconstruct the adjacent 570-symbol block from the same pinned source, independently implement the exact proposed Bifid transform and square construction, and verify the full output byte-for-byte against a known published result. Then test whether the 91-symbol stream contains a deterministic rule for selecting/ordering the square, beyond this nine-character prefix.

No prize-address private key was derived or verified in this experiment.
