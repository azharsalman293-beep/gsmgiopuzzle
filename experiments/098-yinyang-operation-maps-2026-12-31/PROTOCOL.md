# Experiment 098 — Yin-Yang-symmetric Chain4 operation mappings

Date: 2026-12-31 · Puzzle NOT SOLVED · Bounded hypothesis.

## Primary clue basis
The recovered creator message ends with `lastwordsbeforearchichoiceyinyang`. The 125-letter Architect passage before the two-door choice ends with `asbothbeginningandend`. The 35-byte Chain4 selector has residues 0..4. The natural Yin-Yang structure is two opposite pairs around a central identity:
- endpoint residues 0 and 4 map to P+G / P-G in either order;
- inner residues 1 and 3 map to 2P / P/2 in either order;
- central residue 2 maps to P.
This gives exactly four pair-preserving mappings.

## Inputs
Reproduce Chain4 1151B and the exact 35-byte selector as in 097. Interpret each 32-byte block as a valid secp256k1 scalar. Also derive the 22/35 valid-x-coordinate subset; the alternate filter zeros the other 13 blocks. Convert point operations to exact scalar arithmetic modulo n: P+G=s+1, P-G=s-1, 2P=2s, P/2=s*2^-1.

## Candidate family
Four mappings × two filters (all 35 / only 22 valid-x) × three operand modes (none / +30-byte operand / -30-byte operand) = 24 candidates. Every candidate is checked with the verified P2PKH oracle for both compressed and uncompressed public keys.

## Exclusions
No arbitrary 5! operation permutations, no offset scans, no point-lift y-parity sweep, no extra masks, no modulo other than the secp256k1 group order. Candidate scalars and addresses are never written; only SHA-256 fingerprints and hit booleans.


## Matrixsumlist / Yin-Yang diagnostic
Using the same 7×5 arrangement (7 groups of five selector residues), zero the 13 positions whose aligned Chain4 x-blocks are invalid. Report the seven row sums and five column sums. Pair rows (1,7), (2,6), (3,5) around center row 4; pair columns (1,5), (2,4) around center column 3. This is a diagnostic list only; it does not alter the 24 scalar candidates or authorize further moduli.
