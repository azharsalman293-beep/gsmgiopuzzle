# Experiment 140 — independently reproduce F73D92 scalar/gate equivalence

Date: 2027-01-02  
Base: `main` at `e3f0c34f245746167f68aa3329236e1b1a609a0d`  
Branch: `codex/experiment-140-f73d92-gate-equivalence-20270102`

## Question

Does the yin-yang joint audit's actual prize-gate expansion contain the same three scalar candidates produced by the direct colour-stream audit for the canonical packed preimage `F73D92`?

This is a deliberately narrow test. It is not a new key search and does not close the remaining colour-stream family.

## Pinned source evidence

External source repository: `AppleLamps/combined-puzzle`  
Source commit: `c48349a0ccb4fcb363dc79221925e17b9a7a8d08`

- `puzle/gsmgio-5btc-puzzle-master/solver/color_stream_password_audit.py`
- `puzle/scripts/second_door_yinyang_joint_audit.py`
- `puzle/derived/second_door_yinyang_joint_audit.json`

The direct audit tests `SHA256(password)` for three password forms: raw preimage, SHA-256 digest, and lowercase hexadecimal SHA-256 text. Its target helper interprets each digest as a big-endian integer modulo secp256k1 `N`.

The joint audit expands `markers/F73D92` into raw, SHA-256, and SHA-256-lowerhex materials. Its prize gate tests raw 32-byte material and SHA-256(material), with exact scalar range checking.

## Method

A standalone Python 3 standard-library script independently calculates the three direct-audit candidate digests and traces each to the joint audit's gate route:

1. Raw password: `SHA256(F73D92)` appears as SHA256 of the raw marker material.
2. SHA-256 digest password: `SHA256(SHA256(F73D92))` appears as SHA256 of the expanded SHA-256 material.
3. SHA-256 lowercase-hex password: `SHA256(hex(SHA256(F73D92)))` appears as SHA256 of the expanded lowercase-hex material.

The script also checks that all three 256-bit integers are already in `[1, N-1]`; therefore modulo reduction in the direct audit does not alter these particular candidates.

## Result

<badge>PASS — 3/3 exact derivations</badge>

| Password form | Candidate scalar (hex) | Gate route |
|---|---|---|
| raw | `2bd15e7de582e7faf485cd9e0e4c02c930698e8c8611f272bf57d7c2b4e75913` | SHA256(raw marker) |
| SHA-256 digest | `220738229b6af8d7995c14b403718ab036aec88a27df161955a2eaeae7862cb1` | SHA256(expanded SHA-256 marker) |
| SHA-256 lowercase hex | `a139053eefb2ac35e9fa32b387e5fab7d7f4e80f3d5b0f22ac38057e43ab46f0` | SHA256(expanded SHA-256-hex marker) |

All three candidates are nonzero and less than `N`. Each direct-audit candidate is byte-for-byte equal to the candidate produced by the corresponding joint-audit gate route.

## Disposition

- The F73D92 overlap claim is now independently reproduced, not merely inferred from matching labels.
- The three canonical F73D92 scalar candidates are confirmed as covered by the joint audit's full Half/Better-Half gate.
- This does **not** establish coverage of the other 39 preimages or all 40-preimage representations.
- No new prize match, AES plaintext, or private key was found.
- No conclusion is made about the exact number of remaining unique scalar candidates.

## Reproduction

From repository root:

```bash
python3 experiments/140-f73d92-gate-equivalence-2027-01-02/verify_f73d92_gate_equivalence.py
```

The script uses only Python's standard library. Its output is deterministic JSON and contains the per-form candidate digest and gate route.


## Critical provenance correction (2027-01-02 follow-up)

A source-level audit found that the joint audit does not independently discover
`F73D92` from the image: it explicitly inserts it into the candidate bank
with `expand("markers/F73D92", bytes.fromhex("F73D92"), bank)`.
Therefore the 3/3 result above proves only that the three transformations of
this preselected seed are routed through the gate as described. It is **not**
an independent confirmation that the image-derived marker stream was
reconstructed by the joint audit, and it is not new search coverage.

A separate direct calculation confirms why this seed is not new information:
the low bit of each ASCII character in
`gsmg.io/theseedisplanted` packs to `F73D92` exactly (24 bits,
15 ones, 9 zeroes). The seed is the URL's character-parity stream. This is
consistent with the source audit's conclusion that the 24 blue/yellow markers
are redundant with the already-decoded URL.

**Corrected disposition:** retain the arithmetic equivalence as a reproducible
unit check, but do not count it as a puzzle advance, an independently derived
candidate, or evidence toward the prize key. The next experiment must start
from a source-authenticated input not explicitly hardcoded into the candidate
bank.
