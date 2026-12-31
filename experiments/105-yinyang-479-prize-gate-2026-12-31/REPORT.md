# Experiment 105 — primary-hint Yin-Yang 479 prize-address gate

**Status: REPRODUCTION PASS / NO EXACT MATCH IN ENUMERATED FAMILY.**

This experiment reuses the existing bounded 479 continuation candidate generator but corrects its acceptance gate: instead of testing the secondary Half / Better Half wallets, it tests the two funded prize addresses.

- Branch: `fix/experiment-104-cosmic-control-id-20261231`
- Tested commit: `1beb746c21d35e79caea8a825f5ef438af9015ea`
- Push run: [52933012751](https://github.com/azharsalman293-beep/gsmgiopuzzle/actions/runs/52933012751)
- Artifact ID: `18317475130`
- Workflow positive controls: PASS.

## Scope

- Creator-associated first-image marker stream: 24 colours mapped to consecutive primes 2..89.
- Verified sums: Blue 484, Yellow 479, difference 5; zeroing the blue 5 balances 479=479.
- Verified zero-based Architect anchor: `PRIVATEKEY` at offset 479.
- 546 clue-derived materials across ten families:
  clue tokens, combined KDF inputs, heart-centre slices, indexed Architect text, last words, prime reinsertion, 23/16/7 quote partitions, quote-partition pairs, source-code encodings, and the 140-character Jacque Fresco quote.
- Expanded to 14,178 scalar derivations, 10,693 unique scalar values.
- No Cosmic or Chain-4 bytes, labels, passwords, or plaintext enter this experiment.

## Gate verification

Positive controls passed:
- Scalar 1 compressed public-key HASH160: `751e76e8199196d454941c45d1b3a323f1433bd6`.
- Scalar 1 uncompressed public-key HASH160: `91b24bf9f5288532960ac687abb035127b1d28a5`.
- Base58Check decoding of prize 1 yields HASH160 `a9553269572a317e39f0f518cb87c1a0ee1dbae4`.
- Base58Check decoding of prize 2 yields HASH160 `4bc468447fe1b048ad030a2f9a125478eabc4ed6`.

## Result

| Measure | Result |
|---|---:|
| Materials | 546 |
| Scalar derivations | 14,178 |
| Unique scalar values | 10,693 |
| Valid WIF inputs | 0 |
| Prize-address matches | **0** |

Both funded addresses were tested under compressed and uncompressed P2PKH serialization. `matches=[]`.

This closes only the enumerated family. It does not prove that the 479 anchor is false or that all possible post-479 operations have been tested. The exact balance and the `PRIVATEKEY` index remain reproducible structural observations; the operation that turns them into the prize scalar remains unknown.
