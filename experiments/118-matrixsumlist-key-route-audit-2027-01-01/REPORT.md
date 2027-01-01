# Experiment 118 — matrixsumlist-as-encryption-key route audit
Date: 2027-01-01

## Question
Can the unresolved `matrixsumlist` stage now be tested as a cryptographic key, rather than as text or an index list?

## Primary evidence checked
- Source commit: `AppleLamps/combined-puzzle@c48349a0ccb4fcb363dc79221925e17b9a7a8d08`.
- `gsmg-puzzle-kit/claude/GSMG-PUZZLE-DOSSIER.md`, §§7.1, 8.1, 9, 10.
- `gsmg-puzzle-kit/tools/README-tools.md`, pool definitions and fit tests.
- `gsmg-puzzle-kit/tools/pools.py`, exact poster encodings and list-generation rules.
- `gsmg-puzzle-kit/claude/119-current-evidence-ledger.md`, §§2–4.
- `gsmg-puzzle-kit/claude/120-full-padding-gate-and-shared-prize-gate.md`, scope of the later envelope test.
- Creator messages #5952/#5960/#5966/#5969/#6509 in `jrk_messages.txt`.

## Verified facts
1. Creator pipeline #8446 explicitly names `matrixsumlist`; the creator's accidental-hint exchange #5966/#5969 says solvers were already at the “prime part”. #6509 says an unforeseen hint had already been given, but does not state its operation.
2. The poster tooling defines 17 cell encodings and many row, column, prime-position, diagonal, block, spiral, cumulative and window sum lists. Forms include digit, comma, space, alphabetic, mod-10, ASCII, hex and total; forward and reverse forms are generated.
3. Historical tests already screened broad sum-list families, direct residue/key-material readings, selector readings into puzzle texts, and a 256-bit scalar assembled from row/column/diagonal sums. Those reported tests were null within their declared grammars.
4. The evidence ledger still marks the operand, operation, receiver, selection, assembly and serialization as unresolved. The creator's “prime” hint supports a prime-related operation, but does not specify an encryption algorithm or a key-derivation/serialization rule.
5. The nearby “AND OR logic gates” wording is a solver contribution, not a creator-endorsed instruction. The creator's “prime part” reply does not endorse that gate proposal.

## Decision
**No cryptographic-key experiment was run.** There is no source-grounded rule that determines:
- which sum list is the key material;
- whether values are concatenated, packed, reduced, or otherwise encoded;
- which cipher/KDF/mode and which envelope it would unlock.

Choosing among these after the fact would be an arbitrary cipher/serialization sweep, contrary to the project's retrodiction and no-sweep rules. The earlier direct-key and sum-list tests must not be described as exhaustive proof that matrixsumlist has no key role.

## Result and next gate
Status: **underdetermined — not a null cryptographic test**.

The route can be reopened only when a primary clue or recovered artifact specifies at least one missing mapping (operand, exact operation, or key serialization) that yields a bounded, falsifiable test. Until then, do not generate arbitrary keys or run a cipher catalogue. Continue from a separate source-grounded unresolved clue rather than repeating poster sum-list families.

No private-key candidate was produced; no wallet, phase verifier, or external account was accessed.
