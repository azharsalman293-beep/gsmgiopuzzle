# Experiment 150 — poster 196-cell to author-hint 161-cell bridge

Date: 2027-01-02  
Status: **PREREGISTERED; awaiting execution**  
Puzzle status: **NOT SOLVED**

## Clue-based rationale

The authenticated 161-token author hint decodes to seven phrase groups with lengths 16, 13, 26, 7, 25, 39, and 35. Their total is exactly 161. The final phrase is 35 characters. The first poster is a 14×14 grid (196 cells), so 196−35=161. Pairing adjacent poster rows or columns gives 7×28; removing five cells per paired row gives 7×23, the exact shape of the author-hint matrix.

This is an analyst hypothesis connecting the creator's “yellowblueprimes”, “matrixsumlist”, “lastwordsbeforearchichoice”, “yinyang”, and “verylaststep” phrases to the first poster. It is not a creator-confirmed decoding rule.

## Frozen test

- Re-extract the published 14×14 grid using the already-audited W/K/B/Y majority classifier; positive control is 101 binary ones.
- Rebuild the authenticated 161-token 7×23 matrix from the pinned token bytes; verify its SHA-256 and low three bits.
- Generate 32 layouts: pair adjacent rows or columns, concatenate or interleave, reverse row/column direction, and remove the first or last five cells per paired row.
- Compare each 7×23 binary layout with all five bitplanes of the author-hint matrix, all shape-preserving orientations, and Yin/Yang complements.
- Separately compare the 0/9/6/4 resistor layouts directly against the 5-bit author matrix.
- Compare the poster's 14 row/14 column sum lists with the 28 ITA2 code values from Experiment 147.
- Hash only the 32 candidate binary streams in three direct encodings (raw 0/1 bytes, ASCII bitstring, packed MSB-first) using SHA-256 and double-SHA-256; check both exact prize addresses.

No arbitrary cell masks, Caesar shifts, anagrams, extra KDFs, or phrase reordering are allowed.

## Interpretation

A dimensional match alone is not a solution. An exact matrix relation or a reproducible target-address match is required.
