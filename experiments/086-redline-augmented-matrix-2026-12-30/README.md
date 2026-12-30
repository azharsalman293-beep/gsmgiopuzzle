# Red-line / 210-cell prime extraction probe

Status: bounded structural test; no key material is emitted.

## Preregistered construction
1. Read the preserved full poster at `raw/github/Naddiseo-gsmgio-5btc-puzzle/working/puzzle.png`.
2. Sample the 14x14 grid from the top 1048x1048 square using cell centres.
3. Apply the standard resistor digits already used in the source audit:
   black=0, white=9, blue=6, yellow=4, off-white=0 (the explicit zeroing clue).
4. Treat the full-width red divider immediately below the grid as one added row
   with 14 red entries, each value 2. This is the only new geometric assumption.
5. Read the resulting 15x14 matrix row-major. Select 1-based prime positions
   2..199. There must be 46 selected nibbles, i.e. 23 bytes.
6. Report the exact nibble stream, 23-byte hex, printable-text view, SHA-256,
   and whether the off-white cell (1-based position 103) and red-row prime
   positions 197 and 199 are selected.
7. Also report row/column sums and the 1-based prime-position subset of the
   29-entry row-sums-then-column-sums list.

## Why this is bounded
- The red line is the only extra object added; no arbitrary insertion offset.
- Row-major is fixed by the image's natural reading order.
- Prime positions are 1-based, matching the documented off-white cell at
  flattened position 103 (a prime).
- No alternate transpositions, offsets, salts, or wordlists are searched.
- The 919 total and 919th Architect character are diagnostics, not proof.

## Acceptance criteria
A coherent 23-byte payload or independently corroborated second-door path would
promote the construction. A merely valid SHA-256 digest or a prime total is not
enough. The script never prints a private key or broadcasts/submits anything.

Execution note: the probe's repository-root path was corrected before the verified rerun.

Geometry note: the source grid is cropped at 1047x1047; the verified red stripe follows it.

Execution note: divider pixels are detected by their red RGB range, then geometry is asserted.

Geometry note: the grid edge is resolved from the measured divider position, not assumed.

Sampling note: classify each 3x-upscaled 75px cell by majority colour, not its centre pixel.

The canonical 23-byte payload and its 46-character hex-text form are also checked against the two authenticated SalPhaseIon envelopes and exact prize/door address gates. Reports suppress all private-key bytes.

Additional preregistered test: interpret the first creator hint answer literally as HASHTHETEXT and test its direct, SHA-256-hex, and SHA-256-raw forms against the small, phase-3.2, and Cosmic Duality envelopes.

The answer-too follow-up also tests only previously published answers: the phase-1 form password, causality, and the first rabbit URL, each with the oracle's direct and SHA-256 forms.

Next bounded branch: apply the already preregistered B07 reinsertion rules (8 outputs x 2 exact material encodings) as direct/SHA-256 password material to the three authenticated Salted__ envelopes under the existing AES-256-CBC oracle. This is explicitly only one encryption family, not a claim to have tested the full 16.

Implementation note: load the exact eight B07 rules dynamically; no new insertion positions are introduced.

Padding-only events are classified by printable-byte fraction and boundary bytes only; no plaintext or key material is emitted.

The B07 password probe report records only padding quality indicators (printable fraction and boundary bytes), never decrypted plaintext.

New bounded family: the original 14x14 matrix (not the speculative red-row extension) is summed by rows and columns; both list orders, ASCII-byte, decimal, CSV, and 1-based prime-index subsets are tested against the same three envelopes.

Red-line interpretation refined: besides the speculative 15th-row diagnostic, test the red divider as one single resistor-coded value 2 appended to the original 28 row/column sums. This is the natural one-object interpretation and is separately reported.

Hill test: decode the original 28-entry row/column sum stream with the exact Phase 3.2 VIC board, reshape each 49-letter output as a 7x7 matrix, and test both row/column block conventions in both directions against only the five B07 reinsertion outputs of length 476 (68 blocks of seven). Report language markers and hashes only, never transformed text.

Convention control: repeat the same 7x7 Hill test with the A=1..26 letter convention (the source's a..i=1..9 notation) as well as standard A=0..25. No extra offsets or key permutations are searched.

Seven-password test: use the seven 7-character rows or columns of each VIC-derived 7x7 key as seven separate keys, applying Beaufort or Vigenere to the 476-letter reinserted source as seven contiguous 68-letter chunks or seven interleaved 68-letter streams. Only scores, marker hits, and hashes are emitted.

Additional schedule: cycle the seven 7-letter row/column keys over the 68 consecutive 7-letter blocks, alongside the contiguous-chunk and interleaved-stream layouts.

The seven-key model also tests blockwise transposition: each consecutive 7-letter source block is permuted using the corresponding row/column key, cycling through all seven keys across 68 blocks, in both directions.

Half/better-half test: take the R2 junction insertion (two prime basics land on each side of the original 236/236 split), split the 476-letter result into 238/238, split the 49-letter VIC matrix key into 25/24, and test the two halves with Beaufort/Vigenere in both key orders.

Direct follow-up: test the full 49-character VIC matrix key and its 25/24 halves as password material and candidate scalar derivation inputs against the three authenticated envelopes/prize checks.

Password list control: test each of the seven 7-character VIC rows and seven columns individually, plus the seven special two-digit-code letters and code digits, as direct/SHA-256 password or scalar material.

Final Hill layout control: treat the 476-letter reinserted source as seven interleaved streams of 68 characters, then apply the 7x7 VIC-derived matrix to each aligned 7-letter column (68 blocks), with both A=0/A=1 and row/column vector conventions.

Final literal-answer check: test the exact decoded SalPhaseIon words and Architect terminal token, each directly and in SHA-256 forms.

OpenSSL family test: 16 supported block ciphers (AES, ARIA, Camellia, 3DES, Blowfish, CAST5, SEED) with EVP_BytesToKey MD5/SHA-256; candidates are the eight prime-reinsertion outputs, VIC 7x7 row/column/full/half materials, and exact decoded instruction strings, each direct and SHA-256-hex. A synthetic encrypt/decrypt positive control validates the wrapper. Only plaintext quality metadata is emitted.

KDF closure: repeat the 16-cipher family with standard OpenSSL PBKDF2-SHA256 at 10,000 iterations, in addition to EVP_BytesToKey MD5/SHA-256.

Last-words hypothesis: the seven final words of the Phase 3.2 plaintext are AND THEY ALSO NEED FUNDS TO LIVE. Test each word and natural concatenated/spaced/reversed/interleaved forms as password material, and use the seven words as a seven-key Beaufort/Vigenere schedule on the five 476-letter reinsertion outputs.

The seven-word schedule is tested in the Phase 3.2 sentence order; no alternate word order is searched unless evidence supports it.
