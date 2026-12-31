# Experiment 083 — audit correction (2026-12-31)

The committed `reproduce.py` reconstructs the Bifid source pairing, first ten odd-rail symbols, 49-pair prefix, and the two aligned 236-character source spans.

It does **not** implement the bounded 1:4 prime-weighted group test described as completed in the original `REPORT.md`. The inspected generic CI runs executed K01, but no 083-specific script, workflow, or artifact proving the 1:4 negative result was found.

Correct status:
- Bifid pairing/boundary reconstruction: source code exists and can be reproduced; do not overstate it as an independently verified CI result unless a run is attached.
- Bounded 1:4 prime-weighted negative claim: **REPORT-ONLY / EXECUTION UNVERIFIED**.
- Do not use the claimed negative result to close that family until the actual test code and output are located.
