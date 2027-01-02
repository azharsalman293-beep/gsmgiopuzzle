# Experiment 093 — targeted audit of 092 padding events

Date: 2026-12-31 · Puzzle NOT SOLVED · Strictly bounded diagnostic.

## Basis
Experiment 092 produced exactly two valid-PKCS#7-padding events, both from the same registered row-Lehmer material but on different blobs/forms. Neither passed the structured plaintext gate. The expected random-padding count in 432 attempts is about 1.69, so the two events are not presumptive evidence.

## Exact scope
Re-run only these two exact tuples:
- rows_lehmer/square25/forward · SHA-256-hex password · phase3.2 blob · EVP MD5
- rows_lehmer/square25/forward · raw-byte password · cosmic blob · EVP MD5

Record only plaintext length/hash and existing 071/A04 gate diagnostics. No decrypted bytes are saved. Also run a one-byte-mutated password negative diagnostic and the unchanged J04 known-answer/blob/planted controls.

## Interpretation
A sustained structured gate pass would trigger independent verification. If both exact events reproduce but remain gate-negative, close them as random padding events. No broader search is allowed in this experiment.
