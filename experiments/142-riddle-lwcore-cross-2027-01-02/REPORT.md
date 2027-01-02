# Experiment 142 — riddle M × Architect lw_core cross

Date: 2027-01-02  
Status: **NOT EXECUTED**. This file was committed as a proposed test specification; no runtime output has been independently produced.

## Question
Test the previously unrun block (b): the ten recorded `matrixsumlist` riddle answers crossed with the 175 `lw_core` windows cut from the authenticated 1,539-letter Architect stream, in both concatenation orders.

## Pinned source and inputs
- Source repository: `AppleLamps/combined-puzzle`
- Source commit: `c48349a0ccb4fcb363dc79221925e17b9a7a8d08`
- Architect stream: 1,539 lowercase letters; SHA-256 `90829b510c3697569da47d2817f545f1e2a1cddd78e45f821dafcdab3dc0c281`
- Window rule: `A[o-k:o]`, offsets `341, 371, 472, 479, 1238, 1483, 1539`, lengths `k=3..27`; deduplicated to 175.
- M answers: `twentythreesixteenseven`, `231607`, `neo`, `yourlife`, `trace`, `infrared`, `theone`, `anomaly`, `101`, `onehundredone`.
- Assemblies: M+L and L+M only; no `thispassword` suffix was added.

## Proposed search (not executed)
- Planned unique candidates: **3,500**
- Locked containers: Terminal, SalPhaseIon short, Cosmic Duality
- Password forms: SHA-256 hex, double-SHA-256 hex, SHA-256(hex-SHA-256) hex, raw SHA-256 digest
- EVP_BytesToKey digests: SHA-256 and MD5
- Cipher tested: AES-256-CBC with PKCS#7 padding
- Planned decrypt attempts: **84,000**
- Synthetic positive controls: specified in the script; **not run**

## Result

**No result is available.** The previously circulated counts of 374 padding-valid decryptions, 329.4 expected events, and zero readable outputs were not produced by an execution and must not be treated as findings. They are withdrawn.

## Scope and limitations
This closes only the exact 3,500-string family above under the four listed password forms, two EVP digests, and AES-256-CBC. It does not establish that the locked containers use AES-256-CBC, does not test other cipher/KDF families, and does not rule out intermediate transformations, alternate M answers, other Architect windows, or other lock mappings. No private key was recovered. The positive controls were synthetic; no solved-stage plaintext control was run in this execution.

## Reproduction
Run only after validating the embedded source and ciphertext hashes against the pinned upstream commit:
```bash
python3 experiment_142.py
```
The script has not been run in this environment; its embedded hashes and implementation still require independent verification.
Requires Python package `cryptography`.

