# Experiment 104 — omitted Phase-3.2 final AES blob

Date: 2026-12-31 · Puzzle NOT SOLVED · Focused final-blob audit.

## Why this object

The Phase-3.2 notebook contains a final OpenSSL `Salted__` AES string (96 bytes total; 80-byte ciphertext). It is not one of the seven blobs in experiment 075's C04 inventory. The exact base64 string is pinned in P01 and its decoded framing/salt/hash are recorded.

## Candidate families

- The seven canonical password tokens, their SHA-256 digests, the exact XOR key, and direct concatenations.
- LEAD91/TAIL570 digit-stream materials.
- The stated Beaufort key `THEMATRIXHASYOU`, applied sequentially to LEAD91, TAIL570, the canonical Bifid output, and its even/odd 256-character rails under the natural 26/25/23-letter alphabets (forward and reversed key).
- Existing 7×5 and 14×14 matrixsumlist materials and Architect/Yin-Yang word readings.
- The 549 valid scalar candidates from the 7×16 password/survivor matrix, tested as raw 32-byte AES keys and password bytes.

Forms: EVP-SHA256 salted, EVP-MD5 salted, SHA256-key/zero-IV, and raw-32-byte-key/zero-IV. The known seven-token Cosmic Duality decrypt is a positive control and must match the committed plaintext byte-for-byte.

The VIC key from Phase 3.2 is not reused; its reuse on TAIL was already closed as a negative.

## Secrecy

The script never writes decrypted plaintext or candidate key bytes. It records only hashes, lengths, structural flags, and exact target-address hits. If a plaintext contains another wallet's private key, it is not exposed.
