# Experiment 139 — reclassify the colour-stream Better Half gap after yin-yang cross-audit
Date: 2027-01-01

## Objective
Determine whether the 40-preimage / 120-scalar-family gap identified in Experiment 138 was already covered by the later first-grid yin-yang joint audit.

This is a source-level cross-audit only. No candidate values were recomputed and no puzzle script was executed.

## Pinned source
- Repository: `AppleLamps/combined-puzzle`
- Commit: `c48349a0ccb4fcb363dc79221925e17b9a7a8d08`
- Direct colour script/result:
  - `puzle/gsmgio-5btc-puzzle-master/solver/color_stream_password_audit.py`
  - `puzle/gsmgio-5btc-puzzle-master/color_stream_password_audit.json`
- Adjacent broader audit:
  - `puzle/scripts/second_door_yinyang_joint_audit.py`
  - `puzle/derived/second_door_yinyang_joint_audit.json`
- Canonical gate:
  - `puzle/gsmgio-5btc-puzzle-master/solver/targets.py`

## Confirmed from Experiment 138
The direct colour script generates 40 unique preimages from row-major/authenticated-spiral routes, forward/reverse directions, both Blue-bit conventions, packed bits, bit text, hex text, count nibbles, decimal counts and A1Z26 o/i. It applies three password forms and tests `SHA256(password)`, giving 120 scalar candidate records before deduplication.

Its own `_target()` checks only Half's uncompressed public point and address. It does not test Better Half's HASH160. The JSON's empty `target_scalar_matches` is therefore Half-only.

## Newly confirmed overlap
The yin-yang joint audit does use a complete two-target gate:
- Half exact uncompressed point / HASH160;
- Better Half HASH160 under compressed and uncompressed serializations.

It explicitly expands `markers/F73D92` from the 3-byte canonical spiral colour stream. Its `expand()` function adds:
- raw material;
- SHA-256 digest;
- double-SHA-256 digest;
- lowercase SHA-256 hex;
- SHA-256 of that hex;
- additional prefixed/suffixed hash and XOR forms.

Its prize gate checks raw 32-byte candidates from expanded materials and SHA-256 of each material. Therefore the three scalar candidates arising from the canonical spiral packed-bit preimage `F73D92` under the direct audit's raw, SHA-256-digest and SHA-256-lowerhex password forms are already covered by the yin-yang audit's full two-target gate. Those three must not be counted as uncovered work.

The joint audit result reports 1,794 materials, 2,413 unique scalars, zero prize matches, 8,076 AES attempts and zero structured AES hits. Its source explicitly lists `markers/F73D92` as an expanded material and uses both target HASH160 values.

## What is not yet established
The broader joint audit does not visibly reconstruct the full 40-preimage bank from `color_stream_password_audit.py`. Its marker materials include `F73D92`, blue/yellow index streams and the 4/6 resistor digit stream, but the source does not show the direct audit's complete set of:
- row-major and reversed packed/text/hex forms;
- both Blue-bit conventions;
- 15/9 count-nibble forms and their reversals;
- decimal count strings;
- A1Z26 o/i strings.

Some may collide with or be represented by other joint materials, but that has not been demonstrated. Thus the exact remaining scalar count is **not established**; it is at most the original 120 records minus the three canonical F73D92 scalar forms, before further deduplication/overlap. Do not state that 117 unique candidates remain.

## Disposition
- Experiment 138's target-gate defect is confirmed.
- Experiment 139 narrows, but does not close, that gap.
- The canonical spiral packed F73D92 branch is already covered by a Better-Half-capable gate.
- Remaining colour-stream representations need candidate-level reconstruction and deduplication, followed by the canonical `targets.gate_scalar` (or equivalent full gate).
- No fresh scalar derivation, positive-control execution, or key recovery occurred in this review.

## Execution limitation
The current session's data-analysis/Python capability is temporarily unavailable, so the remaining 40-preimage family could not be reconstructed and re-gated in this turn. This report records only verified source overlap; it does not claim an executed test.
