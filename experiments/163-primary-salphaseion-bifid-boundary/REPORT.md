# Experiment 163 — primary SalPhaseIon Bifid reproduction and endpoint boundary

Date: 2027-01-02  
Status: independently reproduced from the user's archived primary HTML capture; structural clue only; no prize key recovered.

## Input and extraction

Input file:
`raw/web/archive/salphaseion/20230601222752.html`

The first textarea was read without changing the archived file. Whitespace was removed only in a derived in-memory string. The compact text is 1,075 symbols.

- LEAD: `compact[0:91]`, length 91.
- TAIL: `compact[195:765]`, length 570.
- First-occurrence key from LEAD: `DBIFHCEGA`.
- Completed 5×5 square (I/J merged): `DBIFHCEGAKLMNOPQRSTUVWXYZ`.

## Independent Bifid reconstruction

Implemented whole-period Bifid decoding directly from the square coordinates:

1. Convert each TAIL symbol to its (row,column) pair.
2. Concatenate all 570 row coordinates followed by all 570 column coordinates.
3. Re-pair the 1,140 coordinates and map through the square.

The result is 570 symbols and begins:

`BTCSEEDDEOEMCKEADHBSCHDKBDCSDKDVBXC...`

The output splits into two 285-symbol rails using zero-based parity:
- `output[::2]` (one-based odd positions)
- `output[1::2]` (one-based even positions)

The second rail, reversed in full, ends exactly with `SHAKMODEST`. No I/O deletion is used for this observation.

## Boundary observation

The decoded output has exactly one `Z`, at zero-based position 97.

- `output[0:7]`: `BTCSEED` (7 symbols)
- `output[7:98]`: 91-symbol middle block ending in the sole `Z`
- `output[98:]`: 472-symbol suffix
- Prefix plus suffix, omitting the middle block: 479 symbols.

This matches the independently reported Architect-text offsets 472 and 479 and the yellow-prime sum 479. This is an interesting cross-stage alignment, but it is not proof that the 91-symbol block should be deleted or that 479 is the intended cut. The 91-letter VIC funds message is also a length match, not proof of a relationship.

The 472-symbol suffix inverse-encodes to two 236-symbol source spans:
`TAIL[49:285] + TAIL[334:570]`.
That is an algebraic consequence of the Bifid transform and should not be counted as independent corroboration.

## Interpretation and limits

- The Bifid key, square, 570-symbol output, `BTCSEED` prefix, reversed-even-rail `SHAKMODEST` ending, sole-`Z` position and 91/472/479 lengths were reproduced from the archived primary HTML in this experiment.
- Reading `SHAKMODEST` as “SHA-256 of KMODEST” remains an interpretation, not a proven instruction.
- The 91/472/479 relationship is post-hoc cross-stage alignment and does not supply the next cipher or a prime reinsertion rule.
- No AES envelope was opened, no private key was recovered, and neither funded prize address was matched.

## Next research question

Find a creator-grounded operation that joins the 91-symbol middle block, the 472-symbol source-preserving suffix, and the prime/479 pointer. Avoid arbitrary transpositions or password sweeps. First look for an explicit placement/order rule in primary puzzle instructions or creator-authenticated hints.

