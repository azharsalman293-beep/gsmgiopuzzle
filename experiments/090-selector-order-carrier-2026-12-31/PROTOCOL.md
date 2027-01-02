# Experiment 090 — Selector rail as an order carrier

Date: 2026-12-31 · Puzzle: NOT SOLVED · Preregistered scope.

## Basis
081/CONTINUE Branch 8 names the selector rail's own within-position order structure as the next primary object after payload-rail order, subsets, and cell readings. The selector is the aligned B/C/D/E rail of the canonical 256-position Bifid output.

## Exact question
Does the selector rail's stable sorting permutation carry a sustained plaintext or open one of the six pinned final blobs under already-established EVP forms?

## Construction
Sort original positions 0..255 by (selector class B<C<D<E, original position). Derive only:
1. permutation bytes (sorted original indices),
2. inverse-rank bytes (rank at each original position),
3. Lehmer digits of that permutation.
Test each in forward and byte-reversed order. No offset scans, no class-order permutations, no new cipher/KDF, and no payload-letter arithmetic.

## Candidate reading
Six materials × three established password forms (raw bytes, SHA-256 hex ASCII, SHA-256 raw) × six C03-pinned blobs × two established EVP digests (MD5, SHA-256) = 216 attempts.

## Controls
Reuse 081/J04's exact input reconstruction, six blob size/hash/salt pins, Phase-2 known-answer decrypt, and planted encryption/decryption round-trip. Add permutation bijection, Lehmer inverse, and rank inverse checks. Controls run before candidate attempts.

## Interpretation
A gate pass is a candidate instruction requiring fresh verification. A negative closes only these exact selector-permutation representations and this exact blob/KDF family. It does not close the separate Bifid rail-interleaving permutation or key-square geometry. No private key or decrypted plaintext is written to the report.
