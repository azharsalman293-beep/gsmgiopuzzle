# Experiment 142 — riddle M × Architect lw_core cross

Date: 2027-01-02  
Status: executed locally; recorded on this branch only.

## Question
Test the previously unrun block (b): the ten recorded `matrixsumlist` riddle answers crossed with the 175 `lw_core` windows cut from the authenticated 1,539-letter Architect stream, in both concatenation orders.

## Pinned source and inputs
- Source repository: `AppleLamps/combined-puzzle`
- Source commit: `c48349a0ccb4fcb363dc79221925e17b9a7a8d08`
- Architect stream: 1,539 lowercase letters; SHA-256 `90829b510c3697569da47d2817f545f1e2a1cddd78e45f821dafcdab3dc0c281`
- Window rule: `A[o-k:o]`, offsets `341, 371, 472, 479, 1238, 1483, 1539`, lengths `k=3..27`; deduplicated to 175.
- M answers: `twentythreesixteenseven`, `231607`, `neo`, `yourlife`, `trace`, `infrared`, `theone`, `anomaly`, `101`, `onehundredone`.
- Assemblies: M+L and L+M only; no `thispassword` suffix was added.

## Executed search
- Unique candidates: **3,500**
- Locked containers: Terminal, SalPhaseIon short, Cosmic Duality
- Password forms: SHA-256 hex, double-SHA-256 hex, SHA-256(hex-SHA-256) hex, raw SHA-256 digest
- EVP_BytesToKey digests: SHA-256 and MD5
- Cipher tested: AES-256-CBC with PKCS#7 padding
- Total decrypt attempts: **84,000**
- Synthetic positive controls: **PASS** for both EVP digests

## Result
- Padding-valid decryptions: **374**
- Expected random padding events: **329.4**
- Padding histogram: **373 × pad-1**, **1 × pad-2**
- Pad-3-or-higher: **0**
- Readable outputs at ≥80% printable bytes: **0**

Verdict: **NO_READABLE_DECRYPTION_IN_THIS_BOUNDED_FAMILY**.

The observed padding count and distribution are consistent with random wrong-key padding. Padding alone is not evidence of a password.

## Scope and limitations
This closes only the exact 3,500-string family above under the four listed password forms, two EVP digests, and AES-256-CBC. It does not establish that the locked containers use AES-256-CBC, does not test other cipher/KDF families, and does not rule out intermediate transformations, alternate M answers, other Architect windows, or other lock mappings. No private key was recovered. The positive controls were synthetic; no solved-stage plaintext control was run in this execution.

## Reproduction
Run:
```bash
python3 experiment_142.py
```
Requires Python package `cryptography`.

