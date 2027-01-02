# Experiment 101 — Architect last-seven-word Yin-Yang reading

Date: 2026-12-31 · Puzzle NOT SOLVED · Bounded hypothesis.

## Text anchor
In the Architect scene transcript, the seven content words immediately before "There are two doors" are:
`anomaly revealed as both beginning and end`.
Source: https://scottmanning.com/content/the-architect-transcript/.

## Matrixsumlist selector
Use the 7×5 selector-residue matrix after zeroing the 13 positions aligned to invalid Chain4 x-coordinates. Its row sums are `1,6,6,7,7,3,4`; column sums are `6,11,7,3,7`.

- One-based row indices are direct; column sums wrap to 1..7.
- Zero-based alternative uses each sum modulo 7.
- For each selected word, Yin-Yang means its first and last letters, paired in order.

## Candidate strings
Test each selected word and pair individually, initials, endings, interleaved pairs, grouped initials+endings, reversed order, and row/column combinations. Also test the direct seven-word sequence as a control. Use C04's seven fixed blobs, established crypto forms, positive/negative controls, plaintext gate and exact scalar/address oracle.

No new KDF, offsets, custom cipher or arbitrary word selection.
