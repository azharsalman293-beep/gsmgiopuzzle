# Experiment 104 — continuation point

**Current state:** helper sources 096–103 restored to the experiment-104 branch; the full ordered replay passed on commit `3b062ad3fbfa0d1a89939253378500a96127f940`. See [REPORT.md](REPORT.md).

## Do not repeat

- Do not rerun the same 1,443 materials against B8 with the same four AES forms; that exact scope has now been executed.
- Do not promote the ten PKCS#7 padding events: all are 79-byte bodies, fail both plaintext gates, contain no tracked instruction marker, and yield no scalar observation.
- Do not treat experiment 097's successful reconstruction as proof of creator intent; EC/ES/mask inputs remain secondary provenance.
- Do not merge PR #17 without explicit user instruction.

## Next research priority

Recover primary provenance for the Chain4 operands and rule before widening cryptographic sweeps. Specifically investigate the origin and exact source bytes for EC, ES, the 8-byte XOR mask, and the asserted 1168-byte Chain4 ciphertext. Compare only against authenticated creator captures or creator statements; community issue comments and solver notes remain secondary. Preserve exact byte offsets, hashes, and source provenance.

If primary provenance cannot be recovered, keep the current Chain4 family classified as a reproducible secondary construction and pivot to a fresh primary-census of creator hints rather than inventing more key schedules.

## Acceptance gate

A candidate is not a solution because it decrypts with valid padding or resembles text. Require a 32-byte scalar (or an explicitly supported serialization), validate it through the independent oracle, and confirm exact equality to the target address under the correct compressed/uncompressed serialization.
