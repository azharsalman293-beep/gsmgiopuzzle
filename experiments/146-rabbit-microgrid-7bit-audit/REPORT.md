# Experiment 146 — rabbit microgrid and 7-bit audit

Date: 2027-01-02  
Status: **PREREGISTERED; awaiting execution**  
Puzzle status: **NOT SOLVED**

## Rationale

The creator's 2020-01-14 hint says the rabbit's nest may contain more than the first visible door. The 2021-12-02 hint announces another door, and the 2021-12-25 follow-up says primes are required and some characters must be zeroed. The canonical poster is 1048×1556. Its top puzzle area contains a 14×14 grid, but the rabbit artwork is visibly rendered with smaller square pixels inside that grid. The older 069 classifier extracts one colour per 75px macro-cell and therefore does not preserve this overlay as a separate object.

The 13×14 bounding box of the residual rabbit overlay contains 182 bits, exactly 26 groups of 7. This motivates a bounded 7-bit ASCII test. The 7-bit encoding itself is an analyst hypothesis, not a creator-authenticated instruction.

## Frozen extraction

1. Verify canonical poster SHA-256 `38125bbdf1ea58b9b30b075bc6bf71e4089d04bba37098317e47097e2f2a1830`.
2. Build the 14×14 macro-cell background using 75×75 majority colours.
3. Sample the same image as a 70×70 grid of 15×15 microcells.
4. Mark a residual bit when the microcell's majority colour differs from its parent macro-cell background.
5. Require exactly 37 residual black blocks and a 13×14 bounding box (182 bits). No resampling, threshold sweep, OCR or manual pixel edits.

## Frozen decoding family

Test 7-bit ASCII over all eight rotations/reflections, both bitmap polarities, three masks (none, zero one-based prime positions, or zero non-prime positions), and MSB-first / LSB-first bit order. No bit-offset search, alternate crop, arbitrary transposition, cipher, or scalar derivation.

A fully printable 26-character result is required before a candidate can be called readable. A positive control round-trips `GSMG.IO PUZZLE` through the 7-bit MSB-first decoder.

## Interpretation

A negative result closes only this discrete 7-bit reading family. It does not show that the rabbit overlay is irrelevant or that no second door exists.

## Execution — 2027-01-02

- GitHub Actions run: [53275841160](https://github.com/azharsalman293-beep/gsmgiopuzzle/actions/runs/53275841160), completed successfully.
- Artifact: [experiment-146-rabbit-microgrid-7bit-audit, ID 18455983322](https://github.com/azharsalman293-beep/gsmgiopuzzle/actions/runs/53275841160/artifacts/18455983322); ZIP SHA-256 `91a5bf0776499515df9d8bc5f6d74bddaf2f095d27ecd128a98fd1820b8672b5`.
- Extraction confirmed 37 residual black 15×15 blocks in a 13×14 bounding box (182 bits). The 7-bit test covered 96 variants; none produced 26 fully printable characters. Best printable ratio was 0.884615. The positive control passed.

**Verdict: BOUNDED NEGATIVE for 7-bit ASCII only.** The extracted rabbit bitmap remains a distinct source object and is not discarded.
