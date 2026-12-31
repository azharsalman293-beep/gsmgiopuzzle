# Experiment 107 — Phase 3.2 carried-code check

**Date:** 2026-12-31  
**Status:** completed; no valid AES padding; no plaintext or prize-key hit.

## Question

Experiment 105 records a 32-byte carried code and describes it as the SHA-256 password used to decrypt the preceding Phase 3.2 material. Experiment 104's 1,443-material inventory did not include this exact carried-code value as a separately named candidate. Test that single clue-derived candidate against the final B8 Salted__ AES blob before expanding the search.

## Provenance

- Experiment 105 report: `experiments/105-yinyang-479-prize-gate-2026-12-31/results/p01_yinyang_479_prize_gate_report.json`.
- Carried-code bytes are defined in the Experiment 105 source as `PHASE32_AES_KEY`; this report records only SHA-256 fingerprints, not the candidate bytes.
- Experiment 104 artifact: workflow run `52937559039`, artifact `18318253301`.
- B8 blob SHA-256: `291dfd6f3e759ec2e272b35a00c24907da70c3e7a9291b4c13605c7b0b4f3de9`; length 96; Salted__ header; salt `b45a5e3d827593ca`; ciphertext length 80.
- Candidate raw-byte SHA-256: `1895813605eb16799e8c4cbb8eb503611c0082f806f6145b4f78cf8c65540783`.
- Candidate lowercase-hex ASCII SHA-256: `e06146aee02e11ba83a2d0e2f4a6ada7e0bd9a501e7f5fde0208211be4ae740b`.

## Frozen test

Use the exact EVP_BytesToKey implementation from Experiment 075 and the four already-established AES forms from Experiment 104:

1. F1: EVP_BytesToKey/SHA-256 with B8 salt.
2. F2: EVP_BytesToKey/MD5 with B8 salt.
3. F3: SHA-256(password) as AES-256 key, zero IV.
4. F4: raw 32-byte password as AES-256 key, zero IV.

Test both the 32-byte candidate and its lowercase 64-character ASCII-hex representation. F4 is applicable only to the 32-byte raw representation. No new KDF, cipher, offset, or candidate family was introduced.

## Results

| Representation | Form | Attempt | Strict PKCS#7 padding |
|---|---|---:|---:|
| raw 32 bytes | F1 | yes | fail |
| raw 32 bytes | F2 | yes | fail |
| raw 32 bytes | F3 | yes | fail |
| raw 32 bytes | F4 | yes | fail |
| lowercase hex ASCII | F1 | yes | fail |
| lowercase hex ASCII | F2 | yes | fail |
| lowercase hex ASCII | F3 | yes | fail |
| lowercase hex ASCII | F4 | not applicable (64 bytes) | skipped |

All seven applicable decryptions produced 80 raw bytes but failed strict PKCS#7 validation. No plaintext body was accepted, so no scalar parsing or Bitcoin-address derivation was attempted.

## Conclusion

The Experiment 105 carried code, in raw-byte and lowercase-hex password representations, does **not** decrypt B8 under any of the four established AES forms. This is a bounded negative result, not proof that the carried code is irrelevant to the puzzle. Do not repeat this exact candidate/form/representation matrix.

The 140-character quote observation remains a separate primary-text clue. Experiment 105's 546-material / 14,178-derivation prize-gate family had no exact match; the present check does not change that result.

## Reproduction details

The EVP_BytesToKey recurrence is the same as Experiment 075:
`D_i = HASH(D_{i-1} || password || salt)`, concatenating digest blocks until 48 bytes are available, then splitting 32-byte AES key and 16-byte IV. AES-CBC decryption was checked with the repository's strict PKCS#7 rule. The B8 bytes and salt were taken from the exact Experiment 104 source constant. The known Cosmic positive control remains the Experiment 104 control; this test did not alter or replace it.

No private key, WIF, plaintext, or secret candidate bytes are stored in this report.
