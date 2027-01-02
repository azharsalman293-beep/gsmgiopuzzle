# Experiment 092 — Bifid square row/column geometry

Date: 2026-12-31 · Puzzle NOT SOLVED · Preregistered scope.

## Basis
081/CONTINUE Branch 8(c) names the LEAD91-derived Bifid key-square geometry as the remaining primary object after selector-rail and rail-interleaving permutation tests. The square is exactly the 5×5 Bifid square keyed by first-occurrence order in LEAD91.

## Exact question and construction
For each of the five rows and five columns, sort the five cell positions by the alphabetical rank of their letters in the Bifid alphabet. Each line therefore yields a local permutation of 0..4. Concatenate the five row permutations and, separately, the five column permutations. For each axis derive only:
1. local permutation bytes,
2. local inverse-rank bytes,
3. local Lehmer-code bytes.
Test forward/reverse forms.

## Candidate scope
Two axes × three representations × two directions = 12 materials. Each uses three established password forms against six C03-pinned blobs and two established EVP digests: 432 attempts.

## Controls
Rebuild LEAD91 and the exact 25-letter square; assert each row/column contains five distinct letters. Assert all ten local permutations, inverse-ranks, and Lehmer round-trips. Reuse J04's six blob pins, Phase-2 known-answer decrypt, and planted round-trip.

## Interpretation
A gate pass requires fresh independent verification. A negative closes only the registered local row/column geometry representations under established EVP/blob forms. No private key or decrypted plaintext is written to the report.
