# Experiment 092 — report

Status: written; CI pending. Puzzle NOT SOLVED.

P01 reads the exact LEAD91-derived 5×5 Bifid square's five local row and five local column permutations, their inverse-ranks and Lehmer codes, in both directions. It runs 432 registered attempts against six pinned blobs under established EVP forms, after construction and cryptographic controls.


## CI result — run 52850259211

- Focused workflow completed successfully. LEAD91 reconstruction, exact 25-letter square, all five row and five column local permutations, inverse-ranks, Lehmer round-trips, six blob pins, Phase-2 known-answer decrypt, and planted round-trip passed.
- All 432 registered attempts executed. Two produced valid PKCS#7 padding; neither passed the sustained structured plaintext gate. Both events used the same material representation (rows Lehmer forward), on different blobs/forms. No prize hit.
- The count 2/432 is near the random-padding expectation (432/256 ≈ 1.69); it is not evidence of a key. A narrow diagnostic of those two exact outputs is warranted before closing the geometry branch.
