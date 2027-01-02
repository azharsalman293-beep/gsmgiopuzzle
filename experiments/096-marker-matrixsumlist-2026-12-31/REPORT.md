# Experiment 096 — report

Status: corrected prime-only construction verified by focused CI run 52852741636. Puzzle NOT SOLVED.

## Source and controls

- Canonical image SHA-256: `38125bbdf1ea58b9b30b075bc6bf71e4089d04bba37098317e47097e2f2a1830`, dimensions 1048×1556.
- 14×14 center-sampled grid reproduced exact marker sequence `BBBBYBBBYYBBBBYBBYYBYYBY`: 15 blue and 9 yellow.
- First 24 primes assigned in the established spiral yield blue prime sum 484 and yellow prime sum 479, matching the 069 audit.

## Prime-only matrixsumlist

Prime values are placed at the 24 marker cells; other cells are zero. B=6/Y=4 are recorded separately as resistor labels, not multiplied into prime values.

- Blue row sums: `13,68,53,71,17,0,59,2,90,41,0,43,19,8`
- Yellow row sums: `11,0,0,0,79,156,47,29,0,73,61,0,23,0`
- Combined row sums: `24,68,53,71,96,156,106,31,90,114,61,43,42,8`
- Combined column sums: `2,36,81,59,71,96,162,114,43,102,103,47,29,18`
- Combined total: 963.

## Zeroing alternatives already documented in 069

1. Zero blue prime 5 (marker 3): 23 active markers, blue=479 and yellow=479. Combined row sums: `24,68,53,71,96,156,106,31,90,114,61,43,42,3`; column sums: `2,36,81,59,71,96,162,114,43,102,98,47,29,18`.
2. Zero blue primes 2 and 3 (markers 1 and 2): 22 active markers, blue=479 and yellow=479. Combined row sums: `24,68,53,71,96,156,106,29,90,114,61,43,42,5`; column sums: `0,36,78,59,71,96,162,114,43,102,103,47,29,18`.

The 23-active-marker variant is more consistent with the Architect's 23-cipher count, but this remains a clue alignment, not proof.

## Interpretation boundary

This is a bounded candidate for `matrixsumlist`. No row/column sum has been converted into text, an index, a password, or key material. The first draft's 4p/6p multiplication was withdrawn; only the prime-only construction above is retained.
