# Experiment 088 — prime-residue source-position test

Date: 2026-12-31 · Status: **CI PENDING** · Puzzle: **NOT SOLVED**

## Question

Do the explicit prime hints (2, 3, 5, 7) identify a position-dependent structure in the original paired TAIL570 source, rather than only a post-Bifid symbol pattern?

This is a narrow follow-up to 087. It does not search arbitrary periods, offsets, permutations, or ciphers.

## Fixed construction

- Primary input: raw/web/live/salphaseion/response.bin (SHA-256 checked against the canonical capture).
- LEAD91 = compact[0:91]; TAIL570 = compact[195:765].
- Bifid square key = first-occurrence order in LEAD91; use the established full-period decode.
- For each source pair i in 0..284, retain the pair unless its payload is I or O.
- Keep the original source_pair index; do not renumber after deletion.
- Full object = all 256 retained pairs. after_Z = retained pairs whose source_pair >= 49.

## Registered test

For each object, test the symbol-value association with original source_pair modulo exactly 2, 3, 5, and 7. These four moduli are fixed solely by the explicit creator hint "primes"; no period or offset scan is allowed.

Features:
1. payload symbol after Bifid (23-symbol sorted alphabet);
2. source rail A square rank (25 values);
3. source rail B square rank (25 values).

Statistic: Pearson chi-square between residue class (source_pair mod p) and feature value.

Conditional null: 10,000 deterministic trials. Within each object, jointly permute the aligned feature rows only inside (source_pair < 49 or >=49) × (selector symbol) cells. This preserves segment, selector alignment, and the cross-feature dependence within each row. Apply the same row permutation to all three features. For each trial, retain the maximum chi-square across all 24 registered comparisons; report both raw Monte Carlo p and family-wise max-statistic p. Use add-one correction; p cannot be zero.

## Controls and interpretation

- Reconstruct and exactly compare payload and selector strings with experiments/072/order_report.json.
- Assert 256 retained pairs and 211 after_Z pairs.
- Validate a hand-computed 2×2 chi-square fixture equals 8.
- No post-hoc prime, offset, grouping, or period scans.
- A low max-statistic p indicates a conditional position association only. It does not identify plaintext, author intent, or a private key.
- A null result closes this specific prime-residue model, not all possible position-dependent operations.

No key derivation, elliptic-curve operation, signature, transaction, or external submission is performed.
