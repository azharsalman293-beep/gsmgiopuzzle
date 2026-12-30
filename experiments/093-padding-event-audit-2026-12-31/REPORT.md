# Experiment 093 — report

Status: written; CI pending. Puzzle NOT SOLVED.

P01 re-runs only the two exact padding-valid attempts from experiment 092. It records non-sensitive plaintext-gate metrics, not decrypted bytes. A one-byte mutation is included as a negative diagnostic control.


## CI result — run 52850582430

- Both exact padding events reproduced with all controls passing. Phase3.2 output: 2,431 bytes, 38.87% printable, 498 letters, 19 common digraphs, vowel ratio 0.1767; no magic/JSON/structured signal. Cosmic output: 1,327 bytes, 37.68% printable, 268 letters, 13 common digraphs, vowel ratio 0.1828; no magic/JSON/structured signal.
- Both fail the sustained-printable and A04 letter gates. One-byte-mutated passwords fail padding on both blobs. No prize hit.
- Verdict: these two events are random-padding events. Close the registered LEAD91 square local row/column permutation family at experiment 092; do not widen it.
