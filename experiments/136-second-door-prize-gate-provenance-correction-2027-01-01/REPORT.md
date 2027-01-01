# Experiment 136 — second-door audit target-gate provenance correction
Date: 2027-01-01

## Objective
Inspect the older `second_door_yellowblueprimes_audit.py` and its committed result before treating its NO_MATCH as evidence against the actual funded prize addresses.

## Pinned source
- Repository: AppleLamps/combined-puzzle
- Commit: c48349a0ccb4fcb363dc79221925e17b9a7a8d08
- Script: `puzle/gsmgio-5btc-puzzle-master/solver/second_door_yellowblueprimes_audit.py`
- Result: `puzle/gsmgio-5btc-puzzle-master/second_door_yellowblueprimes_audit.json`

## Verified source-code finding

The script's own docstring describes gate B as an exact P2PKH match to either prize address, but its imported target constants are:
`BETTER_ADDRESS` and `HALF_ADDRESS`.

The implementation confirms the mismatch:
- `PRIZE = {"Half": HALF_ADDRESS, "Better_Half": BETTER_ADDRESS}`
- `_prize_hit()` derives compressed and uncompressed P2PKH addresses and compares only against those two entries.
- It never loads or compares the funded target address(es) `1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe` and `17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa`.

The committed JSON says `status: NO_MATCH`, `aes_attempts: 4020`, and `prize_matches: []`; however, that NO_MATCH label is only valid for its Half/Better-Half gate. It is not a verified negative against the funded prize addresses.

## Scope distinction

The same script also tests AES/password interpretations against Cosmic, Chain4 and the short SalPhaseIon blob. Those AES checks are separate from the scalar target gate. Their lack of a legible/structured result cannot be converted into an exact funded-address negative.

The user's later Experiment 105 is a separate, correctly gated check against the two funded prize addresses:
- 546 materials
- 14,178 scalar derivations
- 10,693 unique scalars
- zero exact matches

Experiment 105 does not automatically cover every preimage produced by this older second-door script. The older script's preimage set and candidate-level scalar records are not preserved in its result JSON, so the two scopes cannot be equated.

## Decision / required correction

1. Do not cite the old second-door JSON's `NO_MATCH` as a negative against the funded prize addresses.
2. Keep its 4,020 AES attempts as a separate, bounded historical result only.
3. A valid continuation would need to regenerate the exact old preimage set, derive every scalar form, and gate each candidate against both funded addresses with positive controls. It must preserve candidate-level labels and hashes.
4. This turn inspected source and result artifacts only. No old script was executed or re-run, and no new scalar candidates were derived.

## Result
A target-gate provenance flaw was confirmed. This does not produce a key, but it prevents an invalid negative conclusion and identifies a precise, finite revalidation task. No prize match is claimed.
