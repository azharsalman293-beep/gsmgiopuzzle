# Experiment 126 — Recheck of the 479/484 Architect pointer and continuation boundary

Date: 2027-01-01
Pinned source: AppleLamps/combined-puzzle @ c48349a0ccb4fcb363dc79221925e17b9a7a8d08

## Purpose

Correct the prior modulo-91 detour and determine what is genuinely established by the 479/484 values, while avoiding repetition of already completed tests.

## Verified facts

1. The poster colour-prime sums are yellow 479 and blue 484; zeroing the blue prime 5 balances blue to 479.
2. The authenticated 1,539-letter Architect plaintext has `PRIVATEKEY` at zero-based offset 479.
3. Character-by-character:
   - 479 P
   - 480 R
   - 481 I
   - 482 V
   - 483 A
   - 484 T
   - 485 E
   - 486 K
   - 487 E
   - 488 Y
   Therefore offset 484 is **inside** `PRIVATEKEY`, at T; it does not begin `KEY`. The suffix at 484 begins `TEKEY...`.
4. The authenticated S91 checkerboard plaintext is:
   `INCASEYOUMANAGETOCRACKTHISTHEPRIVATEKEYSBELONGTOHALFANDBETTERHALFANDTHEYALSONEEDFUNDSTOLIVE`
   Applying 479 and 484 modulo 91 gives offsets 24 and 29. This is not a standalone `IS THE PRIVATE` extraction. The earlier claim that it yielded a phrase was an overinterpretation and is withdrawn.
5. The creator's "One for one, four for one" clue is an 1141 hint. The canonical source says direct IBM1141 decoding is not the actual raw-record decode; cp273 is used for the record because it agrees on all bytes absent the euro sign. The phrase is already accounted for and must not be treated as a new untested route.

## Prior bounded work already present in pinned source

- v71 479/484 index selection across Architect, S570, S91 and difference corpora: 160 families, 3,840 AES trials, 320 scalar gates; 3 padding hits, zero legible outputs, zero prize matches.
- v76 literal named continuation operations: 19 materials, 456 AES trials, 38 scalar gates; zero padding hits, zero prize matches.
- v78 post-479 suffix operations: 17 materials, 408 AES trials, 34 scalar gates; 3 padding hits, zero legible outputs, zero prize matches.
- A previously registered complete Fresco/23-16-7/CIAO-BELLA-O/Beaufort semantic pipeline also produced no prize match.
- The 479 pointer and 484−479=5 are explicitly described in canonical notice as a pointer with no payload; all 476 literal outputs of the older construction failed exact oracles.

## Corrected interpretation

The exact, reproducible result is a **pointer**:
- 479 lands at `PRIVATEKEY` in the authenticated Architect plaintext.
- 484 is five characters later, inside the same token.
- The blue prime 5 can explain the displacement arithmetically, but does not specify what to do with the source bytes or how to derive a scalar.

No claim is made that the pointer identifies a key algorithm or that the puzzle is solved.

## Remaining productive gap

The canonical source itself says the continuation is not uniquely specified. It identifies the raw/pre-Beaufort 1,539-byte record as the immediate referent of "source codes", but does not authenticate a next operation. The creator pipeline's operand for `matrixsumlist` / `lastwordsbeforearchichoice` remains unresolved; previously tested representations should not be rerun under new labels.

Next work should identify a creator-authored selector or operation on the raw source layer, not repeat modulo indexing, CP1141 direct decoding, or blind envelope candidates.
