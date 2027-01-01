# Experiment 130 — Independent 161-token hint-matrix cross-audit
Date: 2027-01-01

## Purpose
Check whether the 2023-02-23 creator hint image contains an independently useful 161-value matrix, and prevent repeating work already completed in another public research repository.

## Source and provenance
The independent repository `dqbq/gsmgiopuzzle`, commit `406ccc92142cb775541540026d0a35ef43122951`, records:
- `evidence.md`: 161 OCR-recovered bytes, all with low three bits `110`; reversing each byte's bits and reversing token order recovers the creator's seven-phrase message.
- `experiments/next_stage/hint161_matrix_probe.py`: the exact recovered token bytes and a bounded matrix probe.
- `experiments/next_stage/hint161_matrix_probe_report.json`: recorded results.

This is a cross-repository audit of those published artifacts; this turn did not independently OCR the source PNG or execute the third-party script.

## Recovered object as recorded by that repository
- Token count: 161.
- Token-stream SHA-256: `ca3d8ab58d893c9a3b955adbdb4f6bf812dd86941401f2d583729e1c1e16c5f5`.
- Each byte satisfies `byte & 7 == 6`.
- Reversing bit order within each byte and reversing token order yields:
  `yellowblueprimesmatrixsumlistlastwordsbeforearchichoiceyinyangwewontgiveawaythepassworditsinfrontofyoureyesbutyourenotseeingitverylaststepisatruegiveawaypromised`.
- The five upper bits form a 7×23 numerical matrix.

## Recorded test coverage and result
The published probe tested eight orientations of the 7×23 matrix (transpose / row reversal / column reversal), prime rows {2,3,5,7}, prime columns up to 23, zero/keep masks, the four named primes {2,3,5,7} reinserted into prime rows or columns, row/column sum families, and raw5/decimal/CSV/hex/Base32 encodings. It gated SHA-256 and double-SHA-256 results against the recorded target HASH160.

Recorded totals:
- 2,337 distinct candidate materials.
- 4,674 hash/key checks.
- 0 exact target matches.
- The best reported prefix was one byte, consistent with no meaningful target match.

The route tree in the same repository classifies prime-row/column masks, reinsertion, matrix sums/encodings and all 4,674 checks as closed negative.

## Interpretation
1. The 161-byte hint and 7×23 object are useful recovered structure, but the upper-five-bit matrix did not directly yield a prize key under the tested families.
2. Do not rerun those exact families as a new experiment.
3. This does not prove every possible use of the matrix is exhausted. The remaining conceptual gap is a source-supported combine operation connecting the 23-object, 16-encryption object and seven-password object. Any further test must specify that operation before candidate generation.
4. No candidate private key was derived; no prize-address match was found in this audit.

## Primary references
- https://github.com/dqbq/gsmgiopuzzle/blob/406ccc92142cb775541540026d0a35ef43122951/experiments/next_stage/hint161_matrix_probe.py
- https://github.com/dqbq/gsmgiopuzzle/blob/406ccc92142cb775541540026d0a35ef43122951/experiments/next_stage/hint161_matrix_probe_report.json
- https://github.com/dqbq/gsmgiopuzzle/blob/406ccc92142cb775541540026d0a35ef43122951/route_tree.md
