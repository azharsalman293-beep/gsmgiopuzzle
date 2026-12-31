# Experiment 109 — prime-stride zeroing of original paired characters

Date: 2027-01-01  
Status: CI PENDING  
Puzzle status: NOT SOLVED

## Question
Do the hinted prime basics 2, 3, 5, 7 act as periodic strides that identify characters in the original two-rail TAIL570 source for zeroing? This is distinct from Exp 088 (association of source positions modulo p with feature values) and Exp 074/B08 (zeroing by character value or the literal positions 2,3,5,7).

## Frozen source and construction
- Input: `raw/web/live/salphaseion/response.bin`; exact SHA-256 must equal `a83d3de7810f26b19b4965339b76d403e44f6b6877e5d7de2555480ca1779d77`.
- Extract the first textarea, remove whitespace, uppercase ASCII.
- TAIL570 is compact[195:765], split into two original rails A=tail[0:285], B=tail[285:570].
- Pair index is the original zero-based index i in 0..284. A position is selected iff (i+1) mod p = 0. No offset scan, index-base scan, or reindexing after deletion.

## Registered finite family
For each p in {2,3,5,7}, apply one of three masks to each original pair:
1. A only;
2. B only;
3. both A and B.

For each mask, test two literal semantics:
- delete: omit the selected character(s);
- zero: replace selected character(s) with ASCII '0'.

Serialize the remaining pair characters in original pair order, A then B. This yields exactly 24 outputs. No interleave rearrangement, cipher, hash, key derivation, matrix, or address oracle is used.

## Pre-registered observable
For every output with even length >=2, map A..Z to A1Z26 and '0' to zero. Split into equal halves and record both sums and their absolute difference. A balance event requires at least one changed character, even output length, and exactly equal half sums. Odd-length outputs are ineligible, not silently padded.

## Controls
- Verify source hash, 570-character TAIL length, two 285-character rails, and A-I alphabet.
- Verify selected pair counts equal floor(285/p), and exact selected indices are 1-based multiples of p.
- Verify each output preserves all unselected source characters and order.
- Unit fixtures: `ABCCBA` has equal half sums; `ABCCBB` does not; zero contributes 0.
- Report all 24 outcomes, including ineligible odd-length outputs. No post-hoc filters.

## Interpretation
A balance event is only a structural coincidence under this registered operation. It is not plaintext, author intent, a private key, or a prize claim. A null result closes only this prime-stride zeroing family.
