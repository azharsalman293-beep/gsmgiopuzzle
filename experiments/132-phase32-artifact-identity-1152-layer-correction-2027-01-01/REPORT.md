# Experiment 132 — Phase 3.2 artifact identity and 1152-byte layer correction
Date: 2027-01-01

## Purpose
Resolve a provenance ambiguity exposed while following Experiment 131's 24×3×16 bridge. The phrase "phase3.2" labels multiple different artifacts in the public archive. They must not be treated as one ciphertext.

## Primary-source notebook audit
Pinned source: `dqbq/gsmgiopuzzle` commit `406ccc92142cb775541540026d0a35ef43122951`.

The archived `raw/github/Naddiseo-gsmgio-5btc-puzzle/working/phase3.2.ipynb` has 20 cells. Its sequence is:
- Cells 0–15: recover the 26-byte-symbol blob using CP1141 (the "one for one, four for one" hint), then Beaufort with THE MATRIX; output is the Architect speech.
- Cell 16: a 162-digit numeric stream and the phrase "fubcd-king & oracle-queen, thingky mvps"; the notebook says the stream likely uses VIC and derives the plaintext in the same cell.
- Cell 17 explicitly says the AES and interpretation of the rest of this phase were not solved at that time.
- Cell 18 contains a distinct two-line Base64 `Salted__` blob:
  `U2FsdGVkX1+0Wl49gnWTyiimluu7V3+vl7st0gUt9sWDzNLxDmlPMsDSiuW2a46z`
  `gKlIi8aaqY5gpJPPEzW1n9n3/26qs4zstWtPKF8Zs/BTNN4IiEh4qu18mdC0NAv4`
  This is 128 Base64 characters = 96 decoded bytes = 16-byte Salted__ header/salt + 80-byte ciphertext (5 AES blocks). The pinned archive's independent oracle script confirms this exact blob and salt `b45a5e3d827593ca`.

## Three different artifacts — do not conflate

1. **Notebook cell-18 small blob**: 96 decoded bytes, 80-byte ciphertext, salt `b45a5e3d827593ca`. This is the AES object shown in the 2019 notebook.
2. **`phase3-assets/phase3.2-aes.txt`**: separate large Base64 file, 3,316 text characters, decoded by the archive's C03 inventory to 2,448 bytes = 16-byte Salted__ header/salt + 2,432-byte ciphertext (152 AES blocks), SHA-256 `9d172dc017034564b40eb381fa61e31421f509a08430864c77ccf86cfc8fe784`, salt `eefc4c5befc1656a`. This is the source asset used by the six-blob inventory and later key-material experiments.
3. **1152-byte ciphertext layer in H-DIM-003**: this is not either of the above raw Base64 assets. It is the derived Chain-4 intermediate documented in the public timeline: 1327-byte stream → XOR/mask transformation → `Salted__ + 1152-byte CT` → 1151-byte parsed output. The 24×3×16 relation applies to this derived 1152-byte layer (72 AES blocks), not to the 96-byte notebook blob or the 2,432-byte `phase3.2-aes.txt` ciphertext.

The C03 inventory additionally lists the small 63+64-character fragment construction as a separate object; it is not the same as the notebook's cell-18 blob.

## What this changes
- Experiment 131's phrase "24 groups of three AES blocks" is a structural hypothesis about the derived Chain-4 1152-byte layer only.
- It is incorrect to assume that this immediately describes the original 2019 notebook's cell-18 AES ciphertext or the separate 2,432-byte phase3.2 asset.
- The notebook's own 23/16/7 sentence is part of the recovered Architect speech, followed by the numeric/VIC stage and then a note that AES remained unsolved. This sequence is now explicitly recorded; it does not by itself specify a 24-group address function.
- Existing key-material work across the six inventory blobs and later experiments must be consulted before proposing any new password/decryption sweep. No such sweep was performed here.

## Decision
Keep the 24×3×16 bridge confined to its authenticated derived Chain-4 intermediate. The next source-level task is to trace exactly how the 2,448-byte phase3.2 source asset and the Chain-4 1,152-byte derived layer relate (or do not relate), using the pinned construction scripts and byte hashes. Do not transfer a selector or candidate from one layer to another.

## Result
No key candidate derived and no prize address matched. This audit resolves artifact provenance and prevents a category error in subsequent experiments.
