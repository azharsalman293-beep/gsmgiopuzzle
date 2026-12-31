# GSMG.IO — Session checkpoint (2026-12-31)

Repository: https://github.com/azharsalman293-beep/gsmgiopuzzle
Working branch: `fix/experiment-104-cosmic-control-id-20261231`
Open PR under review: https://github.com/azharsalman293-beep/gsmgiopuzzle/pull/17

## Purpose
This note preserves the state recovered from the user's Gmail archive and the GitHub review performed in this ChatGPT session. It is a checkpoint, not a claim that the private key or prize address has been found.

## Last archived research state recovered from Gmail
- Experiment 104 was the last documented Phase 3.2 / AES checkpoint in the recovered archive.
- Experiment 105 was recorded as a Yin-Yang / 479 prize-gate investigation.
- The archive summary states that experiment 105 tested 546 materials and 14,178 derivations and did not produce a match against either prize address within the tested family.
- The archive identifies `479 -> PRIVATEKEY` as a structural lead, not a verified private key.
- PR #17 was described in the archive as open/draft and not merged. Recheck live status before relying on this status later.

## GitHub checks performed in this session
- Inspected commit `13efa6e48c41ccc68b54481046fd9c21a01bba70` and its associated workflow history.
- The isolated experiment-104 run was reported as successful.
- A broader workflow included a failing legacy probe (identified in the session as 073/A10); therefore a green isolated run must not be represented as a fully green project-wide test suite.
- The prior session summary stated 14 changed files on the working branch. Recheck the live PR/branch before making any merge decision.
- No merge was performed.

## Working hypotheses to test — NOT established facts
1. The DBBI lead has two competing readings (83-cell and 84-cell). Do not silently choose one.
2. The 84-cell reading was associated with a proposed 23-prime selection pattern split 16/7; the 83-cell alternative was associated with 15/8. These are candidate interpretations, not proof of the intended operation.
3. The next useful question is whether the Architect's SELECT instruction defines a reproducible selection operation over the 23 candidates, with the 16/7 split and seven interleaved password layers, rather than treating 16/7 as a numerical coincidence.
4. Test the operation on both candidate readings and preserve all negative results. Do not assume the 479 lead is a key.

## Next experiment (proposed; not yet run)
Create Experiment 106 as a preregistered, reproducible SELECT-operation audit:
- Freeze the source bytes and offsets for both 83-cell and 84-cell DBBI readings.
- Specify each candidate selection rule before execution (no post-hoc tuning).
- Record selected indices, intermediate strings, and all 23/16/7 groupings.
- Test the proposed seven password layers only where the source evidence defines their order/role.
- Validate any candidate only against the exact published prize-address checks (including HASH160/address derivation as appropriate).
- Report tested search space and exact limits; a partial search is not a negative proof.
- Do not repeat already completed 479/484/5 tests unless a genuinely new operation or source interpretation changes the inputs.

## Evidence standard
A readable intermediate, a plausible phrase, a successful decryption, or a 16/7 count match is not a solution. A candidate is accepted only when the derivation is reproducible from source evidence and independently matches the puzzle's required prize-address validation.

## Session outcome
No private key found. No prize-address match established. No code merged. The next work item is Experiment 106 (SELECT-operation audit), starting from the two competing DBBI readings above.
