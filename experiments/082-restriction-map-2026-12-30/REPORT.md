# Experiment 082 — Cut relation map

Date: 2026-12-30 · Status: **SCRIPT WRITTEN; CI PENDING** · Puzzle: **NOT SOLVED**

## Question

Experiment 081/J05 established that the within-selector-class ordering of after_Z (source_pair >= 49) is exactly the restriction of full256's ordering: D=0 in all four classes. J05/J06 were control-verified; J06 found no corresponding signal in LEAD91 or suffix472 at its registered null.

This experiment maps the same exact relation across both primary cuts:
- full256 -> after_SHA_header (source_pair >= 10; 247 positions)
- full256 -> after_Z (source_pair >= 49; 211 positions)
- after_SHA_header -> after_Z (nested restriction)

## Method

For each selector class B/C/D/E, sort original payload indices by (letter value, original index). Restrict the parent order to child-surviving indices, then compare it with the child's independently computed order. D is the sum of per-class Kendall discordant-pair counts. Verdict YES iff D=0.

Each relation also receives 10,000 within-class shuffle calibration trials (seed 20261230; p is the fraction D_null <= D_observed). The calibration is descriptive; the exact D=0 test is the structural verdict.

Controls verify exact payload/selector reconstruction against order_report.json, expected object sizes, and synthetic YES/NO fixtures (D=0 and D=2). No address derivation or elliptic-curve math is performed.

## CI status

Pending. Do not infer results from the script or from J05 alone. Read the generated JSON at:
`experiments/082-restriction-map-2026-12-30/results/k01_cut_relation_map_report.json`

## Interpretation discipline

A YES confirms an exact order-restriction relationship for the two fixed objects. It does **not** establish why the cut occurred, identify a cipher/key, or solve the puzzle. If the full256 -> after_SHA_header relation is YES, the relation is present at both cuts; if NO, the after_Z relationship may be specific to the later cut. The nested relation determines whether the second cut preserves the first child's ordering.
