# Experiment 108 — IBM-1141 encoding of the 140-character quote

**Date:** 2026-12-31  
**Status:** completed; no valid AES padding; no plaintext or prize-key hit.

## Why this test was opened

Experiment 105 records the preceding Architect words as `One for one, four for one.` and stores `ibm_code_page_hint: 1141`, but the experiment does not apply that code page. The same report identifies a 140-character, 23-word quotation from the “wise man above” passage. The numeric wording gives a direct, narrow reason to test IBM code page 1141 on that quote.

This test does not assume that the code-page hint is the solution. It tests only the direct EBCDIC representation of the authenticated quote, with source-preserving and normalized forms.

## Inputs and frozen variants

The quote's word-normalized form is exactly 140 characters (spaces retained):

`The future is fluid Each act each decision and each development creates new possibilities and eliminates others The future is ours to direct`

The letters-only form is 118 characters. Four representations were fixed before testing:
1. 140-character word-normalized quote, original case.
2. Same 140 characters, uppercase.
3. 118 letters only, original case.
4. Same 118 letters, uppercase.

Each representation was encoded with system `iconv -f UTF-8 -t IBM-1141`. The output length equaled the input character count (one byte per source character).

## B8 target

- B8 SHA-256: `291dfd6f3e759ec2e272b35a00c24907da70c3e7a9291b4c13605c7b0b4f3de9`.
- Salt: `b45a5e3d827593ca`.
- Ciphertext length: 80 bytes.

For each encoded representation, test the already-established:
- F1: EVP_BytesToKey/SHA-256 with B8 salt.
- F2: EVP_BytesToKey/MD5 with B8 salt.
- F3: SHA-256(encoded bytes) as AES-256 key with zero IV.
- F4 is inapplicable because the encoded quote is 118 or 140 bytes, not a 32-byte raw AES key.

## Results

All 12 applicable decryptions (4 variants × 3 forms) produced 80 raw bytes and failed strict PKCS#7 padding. No plaintext body was accepted. No scalar or address check was therefore run.

| Variant | Encoded bytes | Encoded SHA-256 | F1 padding | F2 padding | F3 padding |
|---|---:|---|---|---|---|
| quote140 original case | 140 | `7624230ee92f3e195e7a3f0072accb809ab3aa1e5627bf615f62bceeabf0b0aa` | fail | fail | fail |
| quote140 uppercase | 140 | `cbef3e13079d4a0dc502f6af3fceea135b158e2eb24da288ce3b553807eb2242` | fail | fail | fail |
| quote118 letters | 118 | `78ea6ce59ad541e6ef110535baa20e9c02ccec30eb4bdd768b1f0f659b6299bc` | fail | fail | fail |
| quote118 letters uppercase | 118 | `65a658e0f8129f64858809b43b7bc59a06cdf67acf8d495aabe39aaa42ede2d2` | fail | fail | fail |

## Conclusion

The direct IBM-1141 encoding of the 140-character quote and its three tightly related normalizations does not decrypt B8 under the established AES forms. This closes only this narrow interpretation of the 1141 clue; it does not disprove other uses of the clue elsewhere in the source chain.

Do not repeat these exact four representations and three AES forms. Keep the separate Experiment 107 carried-code negative result and Experiment 105 prize-gate result unchanged. No private key, WIF, plaintext, or secret candidate bytes are stored here.
