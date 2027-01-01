# Experiment 112 — X2SH / VIC width bridge: stop at operation gate

Date: 2027-01-01
Status: **NO UNIQUE OPERATION DERIVED; DO NOT REPEAT PRIOR SWEEPS**
Puzzle status: **NOT SOLVED**

## Primary source facts

Authenticated Phase 2 plaintext is 648 bytes, SHA-256
`e2f9dd65604a3231f8b3301724e8d713a88fffc4b6c7c4aeeb20f58a582b593a`.
It contains the literal ten-token block:

`# X 2 S H 4 Y 0 Q B 15 #`

and four token riddles:
- Q → QWERTYUIOP extended under the digit row; I/W are under 8/2.
- B → (5i−i)^2, sign still disputed.
- H → answer to a different puzzle multiplied by −1, giving ±42.
- S → cha' + (vagh × jav) = 32.

Thus X and Y remain unresolved. The VIC board is ten columns wide. This creates a width coincidence/possible pointer, not an operation.

## Prior work found (must not repeat)

The pinned source repository already contains `5g-puzzle/analysis/x2sh_sweep.py`. It searched:
- H ∈ {42, −42}
- B ∈ {−16, 16, 25}
- X,Y ∈ [−99,99]
- forward/reverse token order
- eight concatenated/absolute/spaced/framed/reversed serializations
- raw, lowercase SHA-256 hex and uppercase SHA-256 hex passphrases
- both inner Phase 3.2 and SalPhaseIon envelopes, with MD5 and SHA-256 KDF trials.

This is an extensive prior passphrase sweep. It is not a test of a positional transform of the block against the VIC board. The exact sweep script and prior findings are preserved in the source repo.

The two historical coordinate interpretations (SafeNet building and Decentraland parcels) also miss their targets and must not be revived as exact solutions.

## Result of this session

No primary clue presently specifies:
- what X and Y stand for;
- whether H/B signs are fixed;
- how token order maps to VIC rows, columns, cells or digits;
- whether the 10-wide phrase means a board dimension, keyboard layout, or something else.

Therefore there is no deterministic, preregisterable X2SH→VIC transformation to execute. A search over arbitrary row/column mappings would be another unconstrained sweep and is rejected. This route stops at the operation-derivation gate, not at a cryptographic negative.

## Next source-backed lead

The creator's #60312 “Bingo” directly endorses the *Looking Forward* reference after a solver suggested it as a referent for “in front of your eyes but you're not seeing it.” The 2023 SalPhaseIon roadmap also contains `lastwordsbeforearchichoice`. The text of *Looking Forward* (Jacque Fresco & Ken Keyes Jr., 1969) is a plausible source-text candidate, not a password candidate.

Next test must obtain an authenticated/edition-identified text, verify provenance and completeness, then test only the clue-forced operation: whether “last words before [the Architect's] choice” selects a contiguous, uniquely defined span in that source. Do not search arbitrary book phrases as passwords. First establish the exact choice referent and source edition. If no unique span is forced, stop and record underdetermination.

## Prize gate

No key candidate or prize-address match has been produced. Do not claim solution.
