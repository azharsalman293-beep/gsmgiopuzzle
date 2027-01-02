# Experiment 162 — Bifid rail parity and downstream control-status clarification

Date: 2027-01-02
Status: source-level reconciliation; no new key or plaintext.

## Question

Does the reported 256-symbol Bifid payload contradict the claim that one parity rail contains no I/O?

## Primary implementation checked

Read the exact source implementations in the public analysis repository:

- `experiments/069-prime-balance-2026-10-13/bifid_audit.py`
- `experiments/070-binary-partitions-2026-10-13/probe.py`

The Bifid output is split using Python zero-based slicing:

- `yin = output[::2]` — zero-based even indices (1-based odd positions).
- `yang = output[1::2]` — zero-based odd indices (1-based even positions).

The implementation proves the first rail is restricted to `{B,C,D,E}` for the selected square and A–I source alphabet. The second rail is the one filtered for I and O:

`keep = [i for i, c in enumerate(yang) if c not in "IO"]`

The retained letters are extracted from `yang`, and the aligned `yin` positions form the four-state selector. The retained payload has length 256 and alphabet size 23, with a pinned SHA-256 in the source script.

## Finding

There is no mathematical contradiction in the two claims. The apparent conflict was terminology: one report calls the locked B/C/D/E rail the “odd stream” using one-based position numbering, while the 256-symbol construction removes I/O from the other rail, which is odd-indexed under zero-based Python slicing (even positions under one-based counting). The 256-symbol construction is internally consistent under the exact code inspected.

This resolves the parity-wording issue only. It does not independently re-extract the original live capture in this experiment, and it does not establish that the 256-symbol payload is the creator-intended key object.

## Downstream status caveat

The independent repository's experiment 079 report records a failed planted-control assertion (G09 P2). Its row-level localisation conclusions are therefore inconclusive under that batch's own continuation protocol, not negative or confirmed. Its continuation file directs a repaired control before accepting those readings.

The experiment 081 report is labelled awaiting CI in the retrieved snapshot; its pre-CI findings are not treated as verified results.

## Next step

Use the user's primary capture to rebuild both Bifid rails and their exact source positions, then compare byte-for-byte with the pinned payload and selector hashes before designing any new positional operation. Preserve the one-based/zero-based parity labels explicitly in all future reports.

No prize-address match, private key, or sustained plaintext was recovered.
