# Experiment 119 — corrected common-flaw direct prize-gate check
Date: 2027-01-01

## Question
The corrected cross-camp common-flaw assembly contains 600 strings, including 144 previously omitted `L+M+thispassword` forms. Before any encrypted-container work, do any of these exact candidates directly derive the funded prize key under the project's established single- or double-SHA answer-to-scalar conventions?

## Sources and exact construction
- Pinned source: `AppleLamps/combined-puzzle@c48349a0ccb4fcb363dc79221925e17b9a7a8d08`.
- `gsmg-puzzle-kit/claude/common-flaw/gen.py` and `cross.txt`.
- `gsmg-puzzle-kit/claude/common-flaw/README.md`.
- `gsmg-puzzle-kit/claude/118-correctness-audit-remediation.md`.
- `gsmg-puzzle-kit/tools/README-tools.md` (shared prize-gate target and scalar convention).

The generator was reproduced exactly:
- M: 24 unique row/column sum strings from the 14x14 poster bit grid, with F forced to 0 or 1; six renderings per row/column list (digits, comma, comma-space, spaces, Python list repr, compact JSON).
- L: the six exact strings in `gen.py`.
- Four ordered pair assemblies per M/L pair: M+L, L+M, M+L+thispassword, L+M+thispassword.
- 24 M strings + 24×6×4 = 600 unique strings.
- Newly omitted historical family: exactly 24×6 = 144 L+M+thispassword strings.

## Test performed
For all 600 strings (including all 144 newly added candidates), compute:
1. `SHA256(candidate UTF-8 bytes)` as the 32-byte secp256k1 scalar;
2. `SHA256(SHA256(candidate UTF-8 bytes))` as the scalar.

For each valid scalar, derive compressed and uncompressed secp256k1 public keys and compare HASH160 against the puzzle target `a9553269572a317e39f0f518cb87c1a0ee1dbae4`.

Implementation was an independent pure-Python secp256k1 point-multiplication and HASH160 gate. Control: private key 1 produced the known compressed HASH160 `751e76e8199196d454941c45d1b3a323f1433bd6` and uncompressed HASH160 `91b24bf9f5288532960ac687abb035127b1d28a5`.

## Result
- Candidates: 600 unique.
- Scalar derivations: 1,200.
- Invalid secp256k1 scalars: 0.
- Direct prize HASH160 matches: **0**.
- The 144 omitted L+M+thispassword candidates: included in the above 600 and produced **0** direct matches.

## Scope and interpretation
This is a direct answer-to-private-scalar gate only. It does **not** test any candidate as an encrypted-container password, does not establish that the mixed-source pair is the intended assembly, and does not validate an encrypted runtime. Therefore it closes only the direct single-/double-SHA prize-key interpretation for this exact 600-string set. It is not a null result for the corrected encrypted candidate campaign.

The encrypted rerun remains separate: doc 118 records that encrypted runtime validation was blocked and must not be bypassed. No substitute encryption/decryption implementation was used here.

No private-key candidate was produced; no wallet was accessed or transaction attempted.
