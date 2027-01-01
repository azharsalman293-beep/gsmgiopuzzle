# Experiment 133 — Provenance gate for the 24×3×16 bridge
Date: 2027-01-01

## Finding
The 24×3×16 arithmetic is exact, but its 1,152-byte input layer is a solver-derived Chain-4 artifact whose critical construction is documented as secondary-only, not an author-sourced ciphertext. Therefore it must not be promoted to a primary clue or assumed to be the intended object named by the 2019 Architect speech.

## Evidence cross-check (pinned public archive)
At commit `406ccc92142cb775541540026d0a35ef43122951`:

1. `experiments/075-digitstream-blobs-2026-11-29/scripts/c03_blob_inventory.py` explicitly classifies the Chain-4 mystery blob as `blob_documented_no_file`, with `path: null`; provenance is issue #68 / secondary-only, "NO author source". The described XOR mask `b657264f2f6e6921` produces `Salted__ + 1152 ct`.
2. `experiments/075-digitstream-blobs-2026-11-29/results/c03_blob_inventory_report.json` repeats that provenance and records 1,168 bytes total (16-byte Salted__ header/salt + 1,152 ciphertext).
3. `discoveries.md` describes the full Chain-4 path: the 1,152-byte layer comes from a 1,327-byte Cosmic-derived stream, slicing/field extraction, and the secondary-only XOR mask; then a composite EVP-MD5 password yields a 1,151-byte plaintext. The Chain-4 re-derivation can be byte-exact without establishing that the creator intended this path.
4. The independent C03 inventory identifies a separate, creator-published `phase3-assets/phase3.2-aes.txt`: 2,448 bytes total (16-byte header/salt + 2,432 ciphertext), SHA-256 `9d172dc017034564b40eb381fa61e31421f509a08430864c77ccf86cfc8fe784`, salt `eefc4c5befc1656a`.
5. The 2019 `phase3.2.ipynb` contains yet another AES object at cell 18: 96 bytes total (16-byte header/salt + 80 ciphertext), salt `b45a5e3d827593ca`. Cell 17 says that AES and the rest of the phase were unsolved at that time.

## Correction to Experiment 131/132 interpretation
- The equation 1,152 = 24×3×16 describes the secondary-derived Chain-4 ciphertext layer only.
- It does not describe the 2,432-byte ciphertext in the creator-published `phase3.2-aes.txt`.
- It does not describe the 80-byte ciphertext in the notebook's cell-18 blob.
- The 23/16/7 instruction is authenticated in the recovered Architect speech, but the numerical resemblance to 24×3×16 cannot by itself establish a link to Chain-4.

## Decision
Downgrade the 24×3×16 bridge from "best next route" to a conditional secondary hypothesis pending primary provenance. The next search should center on the author-published 2,432-byte phase3.2 ciphertext, its actual capture context, and the 23/16/7 instruction's intended object. Do not repeat broad password sweeps already recorded across the six blob inventory. Do not spend further cycles on Chain-4's 1,152-byte layer unless a primary-source link is found.

## Result
No key candidate derived; no funded address matched. This is a provenance correction that changes research priority, not a cryptographic solution.
