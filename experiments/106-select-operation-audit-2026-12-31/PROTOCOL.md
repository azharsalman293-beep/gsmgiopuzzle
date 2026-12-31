# Experiment 106 — SELECT instruction audit (preregistered)

**Status: PROTOCOL FROZEN / EXECUTION NOT YET CLAIMED.**

Branch: `fix/experiment-104-cosmic-control-id-20261231`

## Research question

The authenticated Architect plaintext contains the instruction sequence:

- carry / reinsert the prime basics;
- after that, select from “over twenty three ciphers, sixteen encryptions and/or seven intertwined passwords”;
- find the actual private key.

Experiment 106 asks whether **SELECT** specifies a finite, reproducible operation over creator-authored source objects, rather than inviting arbitrary selection or combinatorial brute force.

## Evidence boundary

Primary-source computations already recorded in experiment 069:
- canonical poster marker stream: `BBBBYBBBYYBBBBYBBYYBYYBY`;
- first 24 consecutive primes 2..89;
- blue sum 484, yellow sum 479;
- zeroing blue prime 5 yields 479 active markers and a 479 pointer to `PRIVATEKEY` in the authenticated Architect text.

Important limitations:
- The balancing operation is not unique: experiment 069 records both zeroing {5} (23 active markers) and zeroing {2,3} (22 active markers).
- The 479 pointer is promising, not proven creator intent or a private key.
- Experiment 105 already tested 546 materials / 14,178 scalar derivations from its enumerated families against both funded prize addresses; do not repeat that family.
- The old 83-cell / 84-cell DBBI readings and 16/7 vs 15/8 split are **not accepted as inputs** in this protocol unless exact primary-source bytes, offsets, and a creator instruction supporting that reading are independently located. They are not established by experiments 069, 071, or 105.

## Frozen protocol

### A. Source inventory
1. Use only authenticated creator artifacts already preserved in `raw/` and their verified decoded descendants.
2. Record each source path, byte length, SHA-256, decoding, and exact offset range.
3. Separate literal creator text from solver-added labels, inferred operands, and community claims.
4. Inventory every object plausibly described by the Architect as a cipher, encryption, or password. No object may enter a candidate list solely because its length or output looks convenient.

### B. Interpret SELECT before testing
For each candidate interpretation, preregister:
- the exact candidate set and its provenance;
- whether selection is by index, marker, prime position, ordering, or another explicitly stated rule;
- index base and direction;
- treatment of the 23-marker / 22-marker ambiguity;
- the role and order of the 16 encryptions and seven intertwined passwords;
- the exact output representation and inverse/reconstruction check.

A rule is eligible only if its choices are directly specified by a primary clue or forced by an independently verified source relation. No post-hoc offsets, masks, permutations, password schedules, or cipher modes.

### C. Controls
1. Demonstrate the selection operation on a planted/synthetic control with a known answer.
2. Verify that the operation is deterministic and reversible where the proposed mechanism requires reversibility.
3. Run both admissible prime-balance readings separately; do not merge their outputs.
4. Keep every intermediate and negative result, with hashes and exact indices.

### D. Prize gate
A candidate is accepted only if the resulting scalar, under the supported compressed or uncompressed P2PKH serialization, independently reproduces one of the two funded prize HASH160/address targets. Readable text, valid padding, a plausible phrase, a valid WIF, or a 16/7 count alone is not a solution.

## Stop conditions
- If the source does not define the candidate objects or selection rule, stop and report underdetermination rather than inventing a search.
- If a finite preregistered family produces no exact target match, report only that bounded negative.
- Do not repeat experiment 105's 546-material / 14,178-derivation family.
- Do not merge PR #17 without explicit user instruction.

## Next action
Locate and bind the primary-source operands for the 23 ciphers / 16 encryptions / seven intertwined passwords, then freeze a machine-readable manifest before any key derivation. If those operands cannot be tied to primary evidence, return to experiment 071's open question: the rule for prime placement/reinsertion across the 91-letter boundary and the removed 49 source pairs.
