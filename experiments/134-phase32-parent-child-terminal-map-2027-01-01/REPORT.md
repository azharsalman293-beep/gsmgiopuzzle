# Experiment 134 — Correct parent/child map for Phase 3.2 and Terminal
Date: 2027-01-01

## Purpose
Refine Experiment 132. The 2,448-byte phase3.2-aes.txt and 96-byte cell-18 blob are not unrelated Phase 3.2 alternatives: they occupy different levels in the same documented chain.

## Verified artifact hierarchy
Pinned source: dqbq/gsmgiopuzzle commit 406ccc92142cb775541540026d0a35ef43122951.

### Layer A — outer Phase 3.2 envelope
- Source file: raw/github/Naddiseo-gsmgio-5btc-puzzle/working/phase3-assets/phase3.2-aes.txt.
- 3,316 text characters; C03 inventory decodes it to 2,448 bytes.
- 16-byte Salted__ header/salt + 2,432-byte AES ciphertext = 152 AES blocks.
- SHA-256 of decoded blob: 9d172dc017034564b40eb381fa61e31421f509a08430864c77ccf86cfc8fe784.
- Salt: eefc4c5befc1656a.
- The 2019 notebook's first code cell reads phase3-assets/phase3.2.txt; its later cells parse that plaintext.

### Layer B — decrypted Phase 3.2 plaintext
- Source file: raw/github/Naddiseo-gsmgio-5btc-puzzle/working/phase3-assets/phase3.2.txt, 2,422 bytes.
- Notebook cells 0–15 recover the Architect speech from its first embedded binary region (CP1141, then Beaufort with THEMATRIXHASYOU).
- Cell 16 processes the 149-digit stream and the "fubcd-king & oracle-queen, thingky mvps" clue as a VIC checkerboard, yielding the Half/Better-Half funds sentence.
- The remaining final 96-byte block is then handled in cell 18.

### Layer C — inner Terminal container
- Exact 128-character Base64 block in notebook cell 18.
- 96 decoded bytes = 16-byte Salted__ header/salt + 80-byte ciphertext = 5 AES blocks.
- Salt: b45a5e3d827593ca.
- Notebook cell 17 explicitly says that this AES and the interpretation of the rest of the phase had not been solved at the time of that notebook.

## Separation from Chain-4
The 1,168-byte Salted__ + 1152 CT Chain-4 blob is a third, solver-derived object. C03 records it as path: null, blob_documented_no_file, with issue #68 / secondary-only provenance and no author source. It is not Layer A or Layer C and must not be used as a substitute for either.

## Implications for the 23/16/7 instruction
The Architect instruction is inside Layer B, after the outer envelope has been opened and before the Terminal block. It therefore describes work to be done after reading the speech, not the decryption recipe for the 2,432-byte outer ciphertext. Nor does the 24×3×16 dimensional coincidence on the Chain-4 derived object prove the intended selection mechanism.

The correct source-backed sequence is:
1. Open the outer Phase 3.2 envelope (Layer A) to obtain Layer B.
2. Read the Architect instruction and solve the VIC message in Layer B.
3. Reach the inner Terminal container (Layer C).
4. Interpret the instruction's source-code / prime-reinsertion / 23-16-7 selection procedure using authenticated objects; do not transfer Chain-4 dimensions without primary provenance.

## Result / next action
This resolves the file hierarchy, not the final key. Next work must identify the intended Layer-C Terminal key/operation and the post-speech selection step from creator-authenticated material. Existing tests for the 96-byte Terminal blob and its candidate key materials must be treated as prior work, not repeated. No candidate key was derived in this audit.
