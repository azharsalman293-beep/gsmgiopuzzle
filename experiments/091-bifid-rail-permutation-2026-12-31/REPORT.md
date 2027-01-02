# Experiment 091 — report

Status: written; CI pending. Puzzle NOT SOLVED.

P01 reads the exact Bifid coordinate rail-splitting permutation and its inverse-rank and Lehmer representations, serialized as uint16-BE in both directions. It runs 216 registered attempts against six pinned blobs using established EVP forms, after the known-answer and planted controls.


## CI result — run 52849927339

- Focused workflow completed successfully. Exact TAIL570/Bifid construction, 1,140 coordinate count, prefix check, permutation bijection, inverse-rank and Lehmer round-trip passed. All six blob pins, Phase-2 known-answer decrypt and planted round-trip also passed.
- All 216 registered attempts executed: 0 valid-padding decryptions, 0 plaintext-gate passes, 0 prize hits.
- Verdict: this exact Bifid rail-splitting permutation family is negative under the registered representations. Key-square geometry remains the next branch.
