# Experiment 148 — exact ITA2 fragment against known envelopes

Date: 2027-01-02  
Status: **PREREGISTERED; awaiting execution**  
Puzzle status: **NOT SOLVED**

## Rationale

Experiment 147 produced one candidate fragment, `NOTE E ETNAHC AO`, from the rabbit bitmap after prime-indexed deletion and standard ITA2 decoding. This experiment tests only that exact fragment and direct representations of its 28-code / 140-bit source against the existing registered AES envelope inventory. It does not invent additional phrases or reorder the text.

## Frozen candidate representations

1. Visible text with spaces: `NOTE E ETNAHC AO`.
2. Visible text without spaces.
3. The 28 raw ITA2 code bytes, including NUL/CR/LF control values.
4. The 140-bit prime-deleted stream packed into 18 bytes.

For each representation, test raw bytes, SHA-256 digest, SHA-256 hex ASCII, and double-SHA-256 digest. Duplicate byte materials are deduplicated.

## Frozen targets and controls

- Seven established C04 blobs B1–B7, built by the existing pinned C04 source.
- B8, the distinct 96-byte Salted__ Phase-3.2 notebook AES blob pinned by Experiment 104.
- Four established forms only: F1 EVP SHA-256 Salted__, F2 EVP MD5 Salted__, F3 SHA-256 key / zero IV, F4 raw 32-byte key / zero IV.
- The full existing C04 positive/negative control suite must pass before candidate results are accepted.

No new KDF, arbitrary phrase expansion, word reversal, Caesar shift, anagram, or new ciphertext source is permitted.
