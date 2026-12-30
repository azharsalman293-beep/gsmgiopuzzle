# Experiment 087 — Bifid source-order provenance

Date: 2026-12-31 · Status: **DESIGNED; CI PENDING** · Puzzle: **NOT SOLVED**

## Question

Does the row/order structure measured on the 256-letter payload arise already in the two TAIL570 source rails, or does it appear only after the whole-period Bifid coordinate recombination?

This is the next test after the 083 selector-carrier, alternate-key, 084 matrix-sum/72, 085 period-24, and 086 red-line/210 branches returned no exact hits. It does not repeat the cut-order test: J05/K01's D=0 relation is not treated as independent evidence because stable sorting by identical values and then deleting positions makes restriction order preservation construction-determined. K01's CI was also not clean overall.

## Primary construction (fixed)

- Read the authenticated SalPhaseIon textarea from `raw/web/live/salphaseion/response.bin`.
- LEAD91 = compact[0:91]; TAIL570 = compact[195:765].
- Bifid square key = first-occurrence order of LEAD91; full-period decode TAIL570.
- For source pair i in 0..284, source letters are TAIL570[i] and TAIL570[285+i]. Their square coordinates are (ra,ca) and (rb,cb).
- Bifid even/selector symbol = square[5*ra+rb]; Bifid odd/payload symbol = square[5*ca+cb].
- Remove pairs only when the odd/payload symbol is I or O. Preserve original source_pair i; do not reset indices.
- Compare full256 with after_Z (source_pair >= 49), matching the prior fixed objects.

## Registered measurements

For each object, group labels remain the original retained-output index // 16. The selector class remains the aligned even-rail symbol B/C/D/E. Measure the same Pearson contingency statistic (group × symbol value) for:
1. post-Bifid payload symbol value (23-letter sorted alphabet);
2. pre-Bifid source rail A symbol value (a..i);
3. pre-Bifid source rail B symbol value (a..i);
4. selector square-cell index (5*ra+rb);
5. payload square-cell index (5*ca+cb).

The script must reproduce the stored 072 full256 payload statistic exactly within 1e-6 relative tolerance before interpreting any new statistic.

For each measurement, calibrate with 10,000 deterministic shuffles restricted within (source segment × selector class), preserving each cell's symbol multiset. Segment 0 is source_pair < 49; segment 1 is source_pair >= 49. This is a descriptive conditional null, not a global significance correction.

## Controls and interpretation

- A hand-computed 2×2 fixture must return chi-square 8.0.
- Construction assertions verify every source-coordinate equation and exact payload/selector reconstruction against `order_report.json`.
- A measurement is not a key and a small p-value is not a decode.
- If the pre-Bifid rails carry comparable structure, prioritize the exact source-position mechanism; if only post-Bifid payload does, prioritize the coordinate recombination and alphabet completion.
- No private-key derivation, external submission, or transaction signing is performed.

## Expected outputs

`results/p01_source_order_provenance_report.json`

The puzzle remains **NOT SOLVED** unless a primary-supported derivation yields an independently verified exact target-address match or sustained structured plaintext with planted/inverse controls.
