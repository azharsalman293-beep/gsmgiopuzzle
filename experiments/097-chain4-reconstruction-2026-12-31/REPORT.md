# Experiment 097 — report

<badge color="success">Reproduction passed</badge> Workflow run 52853624454.

## Reconstructed Chain4
- Cosmic source: 1327 bytes, SHA-256 `4f7a1e4efe4bf6c5581e32505c019657cb7b030e90232d33f011aca6a5e9c081`.
- Slice `[158:1327]` = 1169 bytes; drop last = 1168.
- Repeating XOR mask `b657264f2f6e6921` yields Salted__ with salt `5bbd88ac32481bca` and 1152-byte ciphertext.
- Raw32 password components E_C(15) || E_S(15) || E_B[:2](2), with E_B[:2] read from Cosmic[64:66] = `59cc`.
- EVP-MD5 / AES-256-CBC / PKCS#7 yields 1151 bytes, SHA-256 `e4269ed5fbb202a81e5e1aa6b5190fdd1ea126b2c8547ea7cdbdf45387ea135b`.
- Byte0 is `+`; bytes1:31 match the documented 30-byte operand hash; bytes31:1151 contain 35 32-byte candidate-x blocks.
- Exactly 22/35 blocks are valid secp256k1 x-coordinates; 13 are invalid. Blocks containing 0x77 are indices `[0,2,3,8,9,12,26]`.

## Reconstructed 35-byte selector
- Bifid TAIL570 decode reproduces the 285-character odd stream; leftover after 35 groups is `DDDCE`.
- Selecting 1-indexed positions 2,3,5,7 from each group of eight and mapping D=00/B=01/C=10/E=11, MSB-first, yields selector:
  `be64aa422c6ae065f5dd0ba67b5c67ded6a0af80865b0d1bbbc7ae2140bebab7a0804b`
- Selector SHA-256: `3d93078c454bacb3a96c046f44053d18b99cfb8932579a4756e6417fa5f1dd20`.
- Residues mod5 counts: 0→9, 1→8, 2→4, 3→7, 4→7.

The report contains hashes/counts only; no plaintext, raw password, operand bytes or candidate-x blocks are persisted. The XOR mask is secondary-provenance, so this is a reproducibility result, not proof of author intent.
