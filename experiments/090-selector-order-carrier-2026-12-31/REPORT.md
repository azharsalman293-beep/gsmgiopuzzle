# Experiment 090 — report

Status: CI verified; Puzzle NOT SOLVED.

P01 reads the selector rail's stable sort permutation, inverse rank, and Lehmer code in both directions. It runs 216 registered attempts against six pinned blobs under the two established EVP digests, after construction, blob, known-answer, and planted-round-trip controls.

CI report artifact was generated and summarized in `results/p01_selector_order_carrier_summary.json`.
\n## CI result — run 52849513107\n\n- Focused workflow completed successfully. The input reconstruction, all six blob pins, Phase-2 known-answer decrypt, planted round-trip, permutation bijection, rank inverse and Lehmer round-trip controls passed.\n- All 216 registered attempts executed: 0 valid-padding decryptions, 0 plaintext-gate passes, 0 prize hits.\n- Verdict: this selector stable-order permutation family is negative at the registered forms. The rail-interleaving permutation remains open.\n