# Experiment 159 — Bifid header false-positive audit and LEAD91 discriminator

Date: 2027-01-02

## Why this audit

Experiment 158 independently reproduced full-period Bifid decoding of the 570-symbol SalPhaseIon FAED segment using key order DBIFHCEG. The plaintext begins BTCSEED and round-trips exactly. A separate public audit (AppleLamps/GSMG-CLEAN, FINDINGS_round1.md) warns that BTCSEED alone is not a rare discriminator within the eight-letter key family. This experiment checks that warning directly against the pinned ciphertext and exact 91-symbol LEAD block.

## Exact finite key-family census

Input:
- TAIL570: exact 570-symbol source string already recorded in experiment 158.
- Alphabet: ABCDEFGHIKLMNOPQRSTUVWXYZ.
- Candidate key family: all 8! permutations of DBIFHCEG.
- Square construction: key letters followed by the standard 25-letter alphabet, duplicate letters omitted.
- Bifid: full-period 570, same decode convention as experiment 158.

Results:
- 40,320 permutations enumerated.
- Exactly four permutations produce a plaintext beginning BTCSEED:
  1. DBIFHCEG -> BTCSEEDDEOEMCKEA...
  2. DBIFGCEH -> BTCSEEDDBYBWEHEA...
  3. EBIFHCDG -> BTCSEEDDDOCLEHBF...
  4. EBIFGCDH -> BTCSEEDDBYEVBIBF...
- Therefore BTCSEED is not unique evidence for DBIFHCEG within this family. It cannot alone identify the key order or prove the plaintext is intended.

## Independent LEAD91 ordered-subsequence discriminator

Exact LEAD91 source string is the 91-symbol segment preserved in experiment 157:
`DBBIBFBHCCBEGBIHABEBEIHBEGGEGEBEBBGEHHEBHHFBABFDHBEFFCDBBFCCCGBFBEEGGECBEDCIBFBFFGIGBEEEABE`

Test each of the four BTCSEED-producing square orders, including the ninth initial square cell A, as an ordered subsequence of LEAD91.

- DBIFHCEGA completes at source indices [0,1,3,5,7,8,11,12,16].
- DBIFGCEHA does not occur as a subsequence.
- EBIFHCDGA completes at [11,13,14,42,48,53,54,61,88].
- EBIFGCDHA does not occur as a subsequence.

This is a meaningful discriminator among the four BTCSEED-producing keys: DBIFHCEGA is the earliest and exact alignment already recorded in experiment 157. However, because the key family and subsequence statistic were selected after exploratory work, this remains supporting evidence, not a global p-value or creator confirmation.

## Interpretation and pivot

The combined evidence is stronger than BTCSEED alone:
- BTCSEED alone: non-unique (four of 40,320 keys).
- LEAD91 first-17 alignment: DBIFHCEGA uniquely among those four, with a very early completion.
- Full-period Bifid transform: invertible and reproducible.

Still not established:
- that the Bifid branch is the intended main puzzle path;
- that BTCSEED is a seed/password;
- that the residual rails encode the prize key;
- that the creator intended this alignment.

The wider evidence review indicates that SalPhaseIon may be a side branch reached through a second door. The main Phase 3.2 inner AES-256-CBC blob (salt `b45a5e3d827593ca`, 80-byte ciphertext) remains a higher-priority main-line target than expanding speculative BTCSEED interpretations. This experiment therefore recommends a provenance-first audit of the exact Phase 3.2 inner blob and its upstream clue inputs, while preserving the SalPhaseIon results as a parallel branch.

No AES plaintext, private key, or prize-address match was recovered.
