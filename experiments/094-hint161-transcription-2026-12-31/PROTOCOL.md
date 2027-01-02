# Experiment 094 — transcribe the 2023-02-23 161-token image

Date: 2026-12-31 · Puzzle NOT SOLVED · Source recovery only.

## Basis
A01 and Discovery #27 identify the creator-authenticated final ingredient order: yellow/blue, primes, matrixsumlist, lastwordsbeforearchichoice, yin-yang. The 2023-02-23 image is known to contain 161 binary tokens (7×23 arithmetic), each reported to have low three bits 110. Existing OCR metadata says the first 145 tokens were reliable and the final 16 came from upscaled crops, but the token values are not stored in the workspace.

## Exact scope
Use the original PNG from the repository. OCR only the text bubble with three Tesseract segmentation modes (PSM 6, 4, 11), normalize common OCR confusions, split 8-bit tokens, and compare the resulting token sequences. Record the source SHA-256, dimensions, counts, line lengths, token values, and exact mode disagreements.

## Prohibitions
Do not arrange into 7×23, decode Base32, reverse bits, compute matrix sums, apply primes, or zero any characters in this experiment. Those are downstream hypotheses; first recover the source values exactly.

## Acceptance
A candidate transcription is strong only if all three modes agree exactly, produce 161 eight-bit binary tokens, and every token ends in 110. Any mismatch is retained for manual visual review rather than silently corrected.
