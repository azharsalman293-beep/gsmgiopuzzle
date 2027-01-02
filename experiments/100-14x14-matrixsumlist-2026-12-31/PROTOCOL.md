# Experiment 100 — canonical 14×14 matrixsumlist

Date: 2026-12-31 · Puzzle NOT SOLVED · Bounded candidate test.

## Source matrix
Use the canonical 14×14 puzzle image and established down-first spiral. Assign the first 24 primes to the 24 yellow/blue markers; store prime p at each marker cell, zero elsewhere. Preserve blue/yellow groups separately. The authenticated 069 arithmetic must reproduce blue=484 and yellow=479.

## Explicit zeroing variants
- unzeroed control;
- zero blue prime5 (marker3), leaving 23 active markers and blue=yellow=479;
- zero blue primes2+3 (markers1,2), leaving22 active markers and blue=yellow=479.

The single-prime option is the leading hypothesis because it leaves 23 active markers, matching the Architect's 23-cipher count. This is suggestive, not proof.

## Matrixsumlist candidates
For each variant, compute 14 row sums, 14 column sums, opposite-end row/column pair sums and pair differences. Test only direct forward/reverse raw-byte (where values fit), unsigned 16-bit big/little-endian (for pair sums >255), decimal ASCII and CSV serializations against the fixed C04 blob set.

## Crypto controls and limits
Reuse C04's seven blobs, three established forms, positive/negative controls, plaintext gate and verified scalar/address oracle. No arbitrary modulo, index shifts, new KDF, custom cipher or extra padding. Candidate strings and plaintexts are never emitted.
