# Experiment 091 — Bifid rail-interleaving permutation

Date: 2026-12-31 · Puzzle NOT SOLVED · Preregistered scope.

## Basis
081/CONTINUE Branch 8(b) names the Bifid rail-interleaving permutation after the selector-rail order carrier. Experiment 090 tested the selector stable-order representations and found no gate pass with all controls valid.

## Exact construction
From the exact primary TAIL570 and LEAD91 square, reproduce the full-period Bifid coordinate stream. For each ciphertext character, Bifid emits (row,column), giving 1,140 interleaved coordinates. Its exact split operation changes (r0,c0,r1,c1,...) into (r0,...,r569,c0,...,c569). The split-order permutation is therefore [0,2,...,1138,1,3,...,1139].

Read only the split-order permutation, its inverse-rank, and its Lehmer code. Serialize each 0..1139 integer as unsigned 16-bit big-endian. Test forward and byte-reversed forms.

## Candidate scope
Six materials × three established password forms × six C03-pinned blobs × two established EVP digests = 216 attempts. No new cipher, KDF, offset, mask, or fitted permutation.

## Controls
Reuse 081/J04's exact reconstruction, blob pins, Phase-2 known-answer decrypt, and planted round-trip. Add Bifid output prefix/length, coordinate count, permutation bijection, inverse-rank and Lehmer round-trip assertions.

## Interpretation
A gate pass requires fresh independent verification. A negative closes only these exact representations and established blob/KDF family. No private key or decrypted plaintext is written to the report.
