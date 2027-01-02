# Experiment 097 — reproduce Chain4 from repository sources

Date: 2026-12-31 · Puzzle NOT SOLVED · Reproduction only.

## Inputs and exact operations
- Cosmic decrypted bytes: `experiments/004-cosmic/cosmic_decrypted.bin`, exactly 1327 bytes.
- Extract `cosmic[158:1327]` (1169 bytes), drop the final byte (1168).
- XOR every byte with the repeating 8-byte mask `b657264f2f6e6921`; require OpenSSL `Salted__` header and salt `5bbd88ac32481bca`.
- Raw 32-byte EVP password = E_C (15 bytes) || E_S (15 bytes) || E_B[:2] (2 bytes). E_B[:2] is read from `cosmic[64:66]` and pinned as `59cc`.
- EVP_BytesToKey MD5, AES-256-CBC, PKCS#7 unpad. Require 1151-byte plaintext SHA-256 `e4269ed5fbb202a81e5e1aa6b5190fdd1ea126b2c8547ea7cdbdf45387ea135b`.
- Require byte0 '+'; bytes1:31 exact 30-byte operand; bytes31:1151 are 35 32-byte candidate-x blocks; 22 valid secp256k1 x-coordinates; 0x77 block indices `[0,2,3,8,9,12,26]`.

## Selector reconstruction
Rebuild the Bifid TAIL570 decode from J04's source. Take the odd stream `decoded[0::2]` (285 chars), group into 35 full groups of 8, and select 1-indexed positions 2,3,5,7. Map D=00, B=01, C=10, E=11, MSB first. Require leftover `DDDCE`. The resulting 35-byte selector is recorded by hash, hex and mod-5 counts.

## Safety / interpretation
The script records hashes/counts only; it never writes the 1151 plaintext, 30-byte operand, raw password, or 35 candidate-x blocks. The XOR mask has secondary provenance. This reproduces a documented chain, not author intent or a final key.
